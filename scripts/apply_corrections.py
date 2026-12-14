"""
Apply manual corrections to soldier JSON data files.

Reads corrections.json from the project root and applies edits, deletes,
and splits to the brigade JSON files in website/public/. Automatically
updates soldierCount in website/app/data/units.ts.

Designed to run as the LAST step before build, after normalize and
extract_pdf_positions, so corrections always win.

Afterwards, empty structured fields (birth_place, death_date, rank, ...) are read
from each record's additional_info (scripts/extract_structured_fields.py). When a
correction rewrites additional_info, values that had been read from the old text
are dropped and read again from the new one; values set by corrections stay.

Last, every unit on the site gets its entries' highlight boxes (pdf_x_end,
pdf_y_end, pdf_x_left) recomputed from the PDFs by data-extraction/entry_boxes.py,
so they follow the final positions. Those fields are always computed: a value a
correction sets for them is overwritten.

Then the dated steps of each soldier's life (the dialog's line) are read from the
final records of the units processed into website/data/life-events/
(scripts/extract_life_events.py); a failure there only warns.

Usage:
    python scripts/apply_corrections.py              # dry run
    python scripts/apply_corrections.py --apply      # apply changes

Correction actions:
    edit   - Update fields on an existing soldier
    delete - Remove a soldier record
    split  - Replace one merged record with multiple new records
    add    - Insert a soldier the parser missed, after the record `soldier_id`,
             under the fixed id `new_id`. Once that id exists the record is not
             inserted again, but it gets back the fields the correction sets
             (except those a later edit sets), so normalize_all_json.py cannot
             undo them.
    merge  - `merge_id` is the same soldier as `soldier_id`, from another book
             of the unit (or another list in the same book): its entry moves
             into soldier_id's `other_sources` (printed name, text, place on
             the page), fields soldier_id lacks are taken from it, and the
             record merge_id is removed. `merge_name` (merge_id's full_name)
             guards against a re-parse that gave the id to someone else.
    link   - `link_id` is the same soldier as `soldier_id`, in another unit's
             book: both records stay in their units, each gets the other's
             entries in other_sources (marked with unit_file) and the fields
             it lacks (apply_links; `link_name` guards like merge_name).
"""
import time
import sys
import os
import json
import re
import argparse
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# Add scripts dir for imports (and data-extraction, for entry_boxes; at module
# level so entry_boxes' worker processes can import it too)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data-extraction'))

from name_utils import BRIGADE_CONFIGS, extract_birth_info
from soldier_id_utils import generate_soldier_id, parse_soldier_id
import extract_structured_fields as structured
import resolved_places
from safe_write import write_text
import standardize_fields
import feminine_alias
import entry_boxes
import record_sources

POSITION_FIELDS = ('pdf_file', 'pdf_page', 'pdf_x', 'pdf_y')

# The Lika battalion and the Kordun odred named after Ognjen Prica come out "Ognjen Priča" and "»O. Priča«" in the
# entries (Druga lička, the Karlovac lists, Ostali borci); the user asked for Prica everywhere (2026-10-17). Put right
# in every string of every record written, merged and referenced entries too; one letter for one, so the life
# events' offsets into the text stay put.
PRICA = re.compile(r'(?i)\b((?:ognjen\w*|o\.)[\s»«„“"]*pri)(č)')


def fix_names(value):
    if isinstance(value, str):
        return PRICA.sub(lambda m: m.group(1) + ('C' if m.group(2) == 'Č' else 'c'), value)
    if isinstance(value, list):
        return [fix_names(v) for v in value]
    if isinstance(value, dict):
        return {k: fix_names(v) for k, v in value.items()}
    return value


def load_corrections(corrections_path):
    """Load and validate corrections from JSON file."""
    if not corrections_path.exists():
        print(f"  No corrections file found at {corrections_path}")
        return []

    with open(corrections_path, 'r', encoding='utf-8') as f:
        corrections = json.load(f)

    if not corrections:
        print("  No corrections to apply.")
        return []

    # Validate each correction
    valid = []
    for i, c in enumerate(corrections):
        if 'action' not in c:
            print(f"  WARNING: Correction #{i} missing 'action', skipping")
            continue
        if c['action'] not in ('edit', 'delete', 'split', 'add', 'merge', 'link', 'reference'):
            print(f"  WARNING: Correction #{i} unknown action '{c['action']}', skipping")
            continue
        if c['action'] == 'add' and ('record' not in c or 'new_id' not in c):
            print(f"  WARNING: Correction #{i} add missing 'record' or 'new_id', skipping")
            continue
        if 'soldier_id' not in c:
            print(f"  WARNING: Correction #{i} missing 'soldier_id', skipping")
            continue
        if c['action'] == 'split' and 'into' not in c:
            print(f"  WARNING: Correction #{i} split missing 'into', skipping")
            continue
        if c['action'] == 'link' and 'link_id' not in c:
            print(f"  WARNING: Correction #{i} link missing 'link_id', skipping")
            continue
        if c['action'] == 'reference' and ('ref_book' not in c or 'ref_id' not in c):
            print(f"  WARNING: Correction #{i} reference missing 'ref_book' or 'ref_id', skipping")
            continue
        if c['action'] == 'merge' and 'merge_id' not in c:
            print(f"  WARNING: Correction #{i} merge missing 'merge_id', skipping")
            continue
        if c['action'] == 'edit' and 'fields' not in c:
            print(f"  WARNING: Correction #{i} edit missing 'fields', skipping")
            continue
        valid.append(c)

    return valid


def get_brigade_code_from_id(soldier_id):
    """Extract brigade code (int) from a 10-digit soldier ID."""
    return int(soldier_id[:4])


def get_json_path_for_brigade(brigade_code, public_dir):
    """Get the JSON file path for a brigade code."""
    config = BRIGADE_CONFIGS.get(brigade_code)
    if not config:
        return None
    return public_dir / config['json_file']


def get_next_sequence(soldiers, brigade_code):
    """Find the next available sequence number for a brigade."""
    prefix = f"{brigade_code:04d}"
    max_seq = 0
    for s in soldiers:
        sid = s.get('soldier_id', '')
        if sid.startswith(prefix) and len(sid) == 10:
            seq = int(sid[4:])
            if seq > max_seq:
                max_seq = seq
    return max_seq + 1


def rebuild_computed_fields(soldier, skip_birth_year=False):
    """Recalculate full_name and birth_year from other fields."""
    # Rebuild full_name
    parts = [soldier.get('last_name', '')]
    if soldier.get('middle_name'):
        parts.append(soldier['middle_name'])
    if soldier.get('first_name'):
        parts.append(soldier['first_name'])
    soldier['full_name'] = ' '.join(p for p in parts if p)

    # Rebuild birth_year from additional_info (unless correction explicitly set it)
    if not skip_birth_year:
        info = soldier.get('additional_info', '')
        if info:
            _, birth_year = extract_birth_info(info)
            if birth_year:
                soldier['birth_year'] = birth_year

    return soldier


MANUAL_FIELDS = {}   # soldier_id -> structured fields some correction sets explicitly
SET_FIELDS = {}      # soldier_id -> every field some edit or add correction sets
FAMILY_FIELDS = {}   # soldier_id -> the fields a family's report set (record_sources.FAMILY_REASON): the books' other
                     # versions show after "ili" on the card
OVERRIDE_MARK = {}   # the same from the overrides of 122 and the census parts (data-extraction/ostali_overrides.json)
FAMILY_MARK = {}     # soldier_id -> the card rows' fields a family's own report set (record_sources.FAMILY_ONLY): the
                     # card marks them (`family_fields`, the user's choice of 2026-11-23)
EDITED_FIELDS = {}   # soldier_id -> fields some edit correction sets
DELETED = {}         # soldier_id -> the record a delete correction removed in this run
MERGED_IDS = set()   # ids a merge correction folds into another record: their earlier edits are done (after a re-parse
                     # they apply before the merge), so a later run finds nothing to edit and that is fine


# The unit's records by id, so that an edit or a merge finds its record at once instead of walking the list (2026-11-21:
# walking it took about a minute of a run over Prva proleterska's 12,000 edits). A merge marks the record it folds in as
# gone instead of copying the list without it; the list sheds the gone records before any correction that counts or
# places records (delete, add, split) and after the unit's last correction, so every correction sees the list it saw
# before.
_INDEX = {}     # soldier_id -> the records with that id, in the list's order
_GONE = set()   # id() of the records merges folded in, still in the list until the next _flush


def _reindex(soldiers):
    _INDEX.clear()
    _GONE.clear()
    for s in soldiers:
        _INDEX.setdefault(s.get('soldier_id'), []).append(s)


def _first(sid):
    """The first record with this id that no merge folded in, as a walk through the list would find it."""
    return next((s for s in _INDEX.get(sid, ()) if id(s) not in _GONE), None)


def _flush(soldiers):
    """The list without the records merges folded in."""
    if not _GONE:
        return soldiers
    soldiers = [s for s in soldiers if id(s) not in _GONE]
    _reindex(soldiers)
    return soldiers


def apply_edit(soldiers, correction):
    """Apply an edit correction. Returns (soldiers, applied)."""
    sid = correction['soldier_id']
    fields = correction['fields']

    s = _first(sid)
    if s is not None:
        reason = correction.get('reason', '')
        name_before = s.get('full_name', f"{s.get('last_name', '')} {s.get('first_name', '')}")
        old_info = s.get('additional_info', '')

        if any(k in fields for k in POSITION_FIELDS):
            # the old box belongs to the old position; entry_boxes draws the new one
            for k in entry_boxes.BOX_FIELDS:
                s.pop(k, None)
        for key, value in fields.items():
            s[key] = value
        if 'additional_info' in fields and fields['additional_info'] != old_info:
            # re-read from the new text below; fields any correction sets for this soldier stay
            structured.forget_stale(s, old_info, keep=MANUAL_FIELDS.get(sid, set()) | set(fields))

        # Skip birth_year rebuild if correction explicitly sets it (the record is changed in place)
        rebuild_computed_fields(s, skip_birth_year='birth_year' in fields)

        name_after = s.get('full_name', '')
        print(f"    EDIT {sid}: {name_before} -> {name_after}")
        if reason:
            print(f"         Reason: {reason}")
        return soldiers, True

    if sid in MERGED_IDS:
        # merged into another record: its entry's text lives in that record's other_sources (an edit that came
        # before the merge set it already; one that came after, such as trimming a glued entry, sets it there), and
        # so does its place and box where the list's parser draws the boxes (entry_boxes.INLINE_ENTRIES: the Dalmatinci list),
        # and `name`, the name the card prints over the entry (2026-12-14: 44 of Borci Sutjeske's cut surnames had been
        # merged with the cut name, "Uković" over Vuković's entry)
        kept = {k: v for k, v in fields.items() if k in ('name', 'additional_info', 'pdf_x', 'pdf_y') or k in entry_boxes.BOX_FIELDS}
        if kept:
            for s in soldiers:
                if id(s) in _GONE:
                    continue
                for o in s.get('other_sources', ()):
                    if o.get('soldier_id') == sid and not o.get('unit_file') and any(o.get(k) != v for k, v in kept.items()):
                        o.update(kept)
                        print(f"    EDIT {sid}: merged entry of {s.get('full_name', '')}, {', '.join(sorted(kept))}")
        return soldiers, True
    print(f"    WARNING: Soldier {sid} not found for edit")
    return soldiers, False


def apply_delete(soldiers, correction):
    """Apply a delete correction. Returns (soldiers, applied)."""
    sid = correction['soldier_id']
    reason = correction.get('reason', '')

    soldiers = _flush(soldiers)
    target = _first(sid)
    for i, s in enumerate(soldiers if target is not None else ()):
        if s is target:
            name = s.get('full_name', f"{s.get('last_name', '')} {s.get('first_name', '')}")
            DELETED[sid] = soldiers.pop(i)
            _INDEX[sid] = [x for x in _INDEX[sid] if x is not s]
            print(f"    DELETE {sid}: {name}")
            if reason:
                print(f"         Reason: {reason}")
            return soldiers, True

    print(f"    WARNING: Soldier {sid} not found for delete")
    return soldiers, False


FILL_ON_MERGE = False   # the unit being processed is on the site: a merge reads the record's own bio first
SOURCE_FIELDS = ('pdf_file', 'pdf_page', 'pdf_x', 'pdf_y') + entry_boxes.BOX_FIELDS + ('source_url', 'source_page')
# what the soldier's entry takes from another book's entry when its own is empty
MERGE_FILL = ('middle_name', 'fathers_name', 'birth_year') + tuple(structured.FIELDS)
# and from another unit's record: not its battalion or company, which belong to that unit, nor its duty there (the
# Treća proleterska's "komandant bataljona" is no duty of his in the 13. proleterska; 2026-10-27). They are borrowed
# (scripts/record_sources.py): put back on the next run, so a link taken off takes them along
LINK_FILL = tuple(k for k in MERGE_FILL if k not in ('unit_detail', 'rank', 'middle_name', 'fathers_name'))
# the father is kept for good, as before: the full name holds him, and merges and links check it by name
LINK_FATHER = ('middle_name', 'fathers_name')


def apply_merge(soldiers, correction):
    """Apply a merge correction: `merge_id` is the same soldier as `soldier_id`, read from another book (or another
    list in the same book). Its entry becomes one of soldier_id's other_sources (the printed name, the text and its
    place on the page), fields soldier_id lacks are taken from it, and the record merge_id is removed.
    Returns (soldiers, applied); once merged, re-applying finds the source already there."""
    sid, mid = correction['soldier_id'], correction['merge_id']
    keep = _first(sid)
    gone = _first(mid)
    if keep is None:
        print(f"    WARNING: Soldier {sid} not found for merge")
        return soldiers, False
    if gone is None:
        if any(o.get('soldier_id') == mid for o in keep.get('other_sources', ())):
            return soldiers, True
        print(f"    WARNING: Soldier {mid} not found for merge into {sid}")
        return soldiers, False
    expect = correction.get('merge_name')
    if expect and gone.get('full_name') != expect:
        # a re-parse gave the id to someone else: the correction must be checked, not applied blindly
        print(f"    WARNING: {mid} is {gone.get('full_name')!r}, not {expect!r}; merge into {sid} skipped")
        return soldiers, False

    source = {'soldier_id': mid, 'name': gone.get('full_name', ''), 'additional_info': gone.get('additional_info', '')}
    source.update({k: gone[k] for k in SOURCE_FIELDS if gone.get(k) not in (None, '')})
    others = [o for o in keep.get('other_sources', ()) if o.get('soldier_id') != mid]
    # a soldier merged into `gone` earlier comes along
    others += [o for o in gone.get('other_sources', ()) if o.get('soldier_id') != sid]
    if FILL_ON_MERGE:
        # the record's own bio first, as the final fill reads it: two edits of its text drop the fields read from it
        # on every run (forget_stale), and the other book's values would take their place for good
        structured.fill([keep])
    keep['other_sources'] = others + [source]
    taken = [k for k in MERGE_FILL if not keep.get(k) and gone.get(k)]
    if 'middle_name' in taken and 'fathers_name' not in taken:
        taken.append('fathers_name')                   # the father comes as a pair: as printed, and nominative
    for k in taken:
        keep[k] = gone[k]
    rebuild_computed_fields(keep, skip_birth_year=True)
    _GONE.add(id(gone))                                 # out of the list at the next _flush
    print(f"    MERGE {mid} into {sid}: {gone.get('full_name')} -> {keep.get('full_name')}"
          + (f" (took {', '.join(taken)})" if taken else ''))
    if correction.get('reason'):
        print(f"         Reason: {correction['reason']}")
    return soldiers, True


def apply_references(refs, units, fills=None):
    """Books across units (the Zbornik narodnih heroja): a soldier the book portrays gets its entry in other_sources,
    with ref_book, as a merged entry from another book (the text, and the page in the Poreklo library, or for a
    znaci.org book the PDF's page and the entry's box). The entries are read by the book's parser into
    data-extraction/{poreklo,znaci}/<book>-entries.json, matched by scripts/match_references.py, and rebuilt on every
    run. units: {code: soldiers}, changed in place. fills: a list the census's and the column books' references are
    appended to, (record, book, entry), whose columns fill the record's empty rows after the links
    (record_sources.fill_from). Returns how many references were applied."""
    from match_references import entries_path
    books = {}
    by_id = {s['soldier_id']: s for soldiers in units.values() for s in soldiers}
    for s in by_id.values():
        if any(o.get('ref_book') for o in s.get('other_sources', ())):
            s['other_sources'] = [o for o in s['other_sources'] if not o.get('ref_book')]
            if not s['other_sources']:
                del s['other_sources']
    # an entry data-extraction/build_ostali_borci.py already gave this record (unit_record_ids.json: a man it put in a
    # unit's range) is not added again by a reference (board 80 (4), 2026-11-29; the builder keeps the record too)
    reg_path = Path(__file__).resolve().parents[1] / 'data-extraction' / 'unit_record_ids.json'
    built = json.loads(reg_path.read_text(encoding='utf-8')) if reg_path.exists() else {}
    applied, already = 0, []
    for c in refs:
        s = by_id.get(c['soldier_id'])
        if s is None:
            continue                                                  # a unit not processed in this run
        if built.get(c['ref_id']) == c['soldier_id']:
            already.append(c)
            continue
        book = books.get(c['ref_book'])
        if book is None:
            path = entries_path(c['ref_book'])
            book = books[c['ref_book']] = {e['soldier_id']: e for e in json.loads(path.read_text(encoding='utf-8'))}
        e = book.get(c['ref_id'])
        if e is None or (c.get('ref_name') and e['name'] != c['ref_name']):
            print(f"    WARNING: reference {c['ref_id']} of {c['ref_book']} is "
                  f"{e['name'] if e else 'missing'!r}, not {c.get('ref_name')!r}; skipped")
            continue
        entry = {'soldier_id': e['soldier_id'], 'name': e['name'], 'additional_info': e['additional_info']}
        entry.update({k: e[k] for k in SOURCE_FIELDS if e.get(k) not in (None, '')})
        if e.get('role'):
            entry['role'] = e['role']        # 'activist': a mixed list's man of the movement who was no fighter
        entry['ref_book'] = c['ref_book']
        s['other_sources'] = s.get('other_sources', []) + [entry]
        if fills is not None:
            fills.append((s, c['ref_book'], e))
        applied += 1
    if already:
        print(f"    {len(already)} references skipped: the builder already gave the record that entry")
        for c in already:
            print(f"      reference {c.get('id')}: {c['ref_id']} on {c['soldier_id']}")
    return applied


# links skipped because the linked record's name is no longer the correction's link_name: a rename (one caron) drops
# the link on both records with no other sign, so --apply stops on them unless --allow-link-skips (05, 2026-11-26:
# the diacritics batch's first apply lost 23 links this way)
LINK_NAME_SKIPPED = []
# soldier_id -> the fields an edit marked keep_blank empties: no linked record lends them either (board 98: a man
# his own book has fallen in 1944 at no known place was given the Sutjeska of another book's 1943)
KEPT_BLANK = {}


def apply_links(links, units):
    """The same soldier in two units' books: each record keeps its place in its own unit and gets the other units'
    entries in other_sources (with unit_file, the other unit's data file; that record's own merged entries come
    along), and fields it lacks are filled from them (borrowed: put back on the next run, and never passed on from a
    record that borrowed them itself). Linked records form groups (a soldier in three units). The linked entries are
    rebuilt on every run. units: {code: soldiers}, changed in place.
    Returns how many links were applied."""
    by_id = {s['soldier_id']: (code, s) for code, soldiers in units.items() for s in soldiers}
    for soldiers in units.values():
        for s in soldiers:
            if any(o.get('unit_file') for o in s.get('other_sources', ())):
                s['other_sources'] = [o for o in s['other_sources'] if not o.get('unit_file')]
                if not s['other_sources']:
                    del s['other_sources']
    parent = {}

    def root(x):
        while parent.get(x, x) != x:
            x = parent[x]
        return x

    applied = 0
    for c in links:
        a, b = by_id.get(c['soldier_id']), by_id.get(c['link_id'])
        if a is None or b is None:
            print(f"    WARNING: link {c['soldier_id']} - {c['link_id']}: "
                  f"{c['soldier_id'] if a is None else c['link_id']} not found")
            continue
        name = c.get('link_name') or ''
        rec = b[1]
        # the father may have been filled in from the other record since: surname and given name decide
        if name and rec.get('full_name') != name and not (name.startswith(rec.get('last_name') or '\0')
                                                         and name.endswith(rec.get('first_name') or '\0')):
            print(f"    WARNING: {c['link_id']} is {b[1].get('full_name')!r}, not {c['link_name']!r}; link skipped")
            LINK_NAME_SKIPPED.append((c['id'], c['soldier_id'], c['link_id'], rec.get('full_name'), name))
            continue
        parent[root(c['soldier_id'])] = root(c['link_id'])
        applied += 1
    groups = {}
    for sid in list(parent):
        groups.setdefault(root(sid), set()).add(sid)
    for members in groups.values():
        members |= {root(next(iter(members)))}
        recs = sorted((by_id[m] for m in members), key=lambda cs: cs[1]['soldier_id'])
        for code, s in recs:
            linked = []
            for other_code, o in recs:
                if o is s:
                    continue
                unit_file = BRIGADE_CONFIGS[other_code]['json_file']
                entry = {'soldier_id': o['soldier_id'], 'name': o.get('full_name', ''), 'additional_info': o.get('additional_info', '')}
                entry.update({k: o[k] for k in SOURCE_FIELDS if o.get(k) not in (None, '')})
                # the card's line for that unit: his sub-unit and duty there, and when he came, where it is printed
                entry.update({k: o[k] for k in ('unit_detail', 'rank') if o.get(k)})
                since = record_sources.since_in_unit(o)
                if since:
                    entry['since'] = since
                linked.append({**entry, 'unit_file': unit_file})
                linked += [{**e, 'unit_file': unit_file} for e in o.get('other_sources', ())
                           if not e.get('unit_file') and not e.get('ref_book')]   # a book across units: its own match
                lent = record_sources.borrowed(o)
                for k in LINK_FILL:
                    if k == 'death_place' and structured.another_year(s.get('death_date'), o.get('death_date')):
                        continue                # that record's place goes with its own death
                    if k in KEPT_BLANK.get(s['soldier_id'], ()):
                        continue                # read by hand to be left empty: that place goes with the other book's year
                    if not s.get(k) and o.get(k) and k not in lent:
                        record_sources.borrow(s, k, o[k])
                for k in LINK_FATHER:
                    if not s.get(k) and o.get(k):
                        s[k] = o[k]
            s['other_sources'] = s.get('other_sources', []) + linked
            rebuild_computed_fields(s, skip_birth_year=True)
    return applied


def restore_added(soldier, correction):
    """An added soldier that exists already gets back the fields its correction sets, so that the correction wins
    over the pipeline for it as an edit does ("(...)kolić" is not cleaned, "Stevo" not reset). Returns True when a
    field changed."""
    sid = soldier['soldier_id']
    fields = {k: v for k, v in correction['record'].items()
              if k not in entry_boxes.BOX_FIELDS and k not in EDITED_FIELDS.get(sid, ())}   # a later edit wins
    changed = {k for k, v in fields.items() if soldier.get(k) != v}
    if not changed:
        return False
    old_info = soldier.get('additional_info', '')
    if changed & set(POSITION_FIELDS):
        for k in entry_boxes.BOX_FIELDS:
            soldier.pop(k, None)
    soldier.update(fields)
    if 'additional_info' in changed:
        structured.forget_stale(soldier, old_info, keep=MANUAL_FIELDS.get(sid, set()) | set(fields))
    rebuild_computed_fields(soldier, skip_birth_year='birth_year' in fields)
    print(f"    RESTORE {sid}: {soldier['full_name']} ({', '.join(sorted(changed))})")
    return True


def apply_add(soldiers, correction):
    """Apply an add correction. Returns (soldiers, applied). Once new_id exists the add is not applied again, but
    the record gets back the fields the correction sets (restore_added)."""
    new_id = correction['new_id']
    soldiers = _flush(soldiers)
    existing = _first(new_id)
    if existing is not None:
        restore_added(existing, correction)
        return soldiers, False

    record = {'soldier_id': new_id, 'last_name': '', 'middle_name': '', 'first_name': '', 'fathers_name': '',
              'full_name': '', 'additional_info': '', 'birth_year': ''}
    record.update(correction['record'])
    record = rebuild_computed_fields(record, skip_birth_year='birth_year' in correction['record'])
    # an id deleted earlier in this run and added again (a parse error's id reused for a missing soldier): the
    # entries of other books merged into it stay with it
    before = DELETED.pop(new_id, None)
    if before and before.get('other_sources'):
        record['other_sources'] = before['other_sources']

    anchor = next((i for i, s in enumerate(soldiers) if s.get('soldier_id') == correction['soldier_id']), len(soldiers) - 1)
    soldiers.insert(anchor + 1, record)
    _reindex(soldiers)
    print(f"    ADD {new_id}: {record['full_name']}")
    if correction.get('reason'):
        print(f"         Reason: {correction['reason']}")
    return soldiers, True


def apply_split(soldiers, correction):
    """Apply a split correction. Returns (soldiers, applied, new_count)."""
    sid = correction['soldier_id']
    into = correction['into']
    reason = correction.get('reason', '')
    brigade_code = get_brigade_code_from_id(sid)
    soldiers = _flush(soldiers)

    # Find the soldier to split
    target_idx = None
    for i, s in enumerate(soldiers):
        if s.get('soldier_id') == sid:
            target_idx = i
            break

    if target_idx is None:
        print(f"    WARNING: Soldier {sid} not found for split")
        return soldiers, False, 0

    original = soldiers[target_idx]
    original_name = original.get('full_name', f"{original.get('last_name', '')} {original.get('first_name', '')}")

    # Copy PDF position from original to all new records
    pdf_fields = {}
    for key in ('pdf_page', 'pdf_y', 'pdf_x', 'pdf_file'):
        if key in original:
            pdf_fields[key] = original[key]

    # Generate new records
    next_seq = get_next_sequence(soldiers, brigade_code)
    new_records = []

    standard_keys = {'last_name', 'middle_name', 'first_name', 'fathers_name',
                      'full_name', 'additional_info', 'birth_year',
                      'pdf_page', 'pdf_y', 'pdf_x', 'pdf_file'}

    for j, entry in enumerate(into):
        new_soldier = {
            'soldier_id': generate_soldier_id(brigade_code, next_seq + j),
            'last_name': entry.get('last_name', ''),
            'middle_name': entry.get('middle_name', ''),
            'first_name': entry.get('first_name', ''),
            'fathers_name': entry.get('fathers_name', ''),
            'full_name': '',
            'additional_info': entry.get('additional_info', ''),
            'birth_year': '',
        }
        # Copy PDF position from original
        new_soldier.update(pdf_fields)
        # Override PDF fields if specified in the correction
        for key in ('pdf_page', 'pdf_y', 'pdf_x', 'pdf_file'):
            if key in entry:
                new_soldier[key] = entry[key]
        # Copy extra structured fields (birth_place, ethnicity, etc.)
        for key, val in entry.items():
            if key not in standard_keys and key not in new_soldier:
                new_soldier[key] = val

        new_soldier = rebuild_computed_fields(new_soldier)
        new_records.append(new_soldier)

    # Replace original with new records
    soldiers[target_idx:target_idx + 1] = new_records
    _reindex(soldiers)

    new_names = [r.get('full_name', '') for r in new_records]
    print(f"    SPLIT {sid}: {original_name} -> {', '.join(new_names)}")
    if reason:
        print(f"         Reason: {reason}")

    # Net change in soldier count (new records minus the one removed)
    return soldiers, True, len(new_records) - 1


def update_units_ts(units_ts_path, count_updates):
    """Update soldierCount values in units.ts.

    units.ts format per brigade block:
        soldierCount: 3172,
        dataFile: '/ljubljanska-soldiers.json',

    Returns {brigade_code: (old, new)} for the counts that changed.
    """
    changed = {}
    if not count_updates:
        return changed

    with open(units_ts_path, 'r', encoding='utf-8') as f:
        content = f.read()

    for brigade_code, new_count in count_updates.items():
        config = BRIGADE_CONFIGS.get(brigade_code)
        if not config:
            continue
        json_file = config['json_file']

        # Pattern: soldierCount number on line before dataFile reference
        pattern = rf"(soldierCount:\s*)(\d+)(,\s*\n\s*dataFile:\s*'/{re.escape(json_file)}')"
        m = re.search(pattern, content)
        if m and int(m.group(2)) != new_count:
            changed[brigade_code] = (int(m.group(2)), new_count)
            content = re.sub(pattern, rf"\g<1>{new_count}\g<3>", content)

    if changed:
        write_text(units_ts_path, content)
    return changed


def main():
    parser = argparse.ArgumentParser(description='Apply corrections to soldier JSON data')
    parser.add_argument('--apply', action='store_true',
                        help='Actually write changes (default: dry run)')
    parser.add_argument('--brigade', type=int, nargs='+',
                        help='Only these units (default: every unit with corrections and every unit on the site)')
    parser.add_argument('--allow-link-skips', action='store_true',
                        help="Write even if a link is skipped because the linked record's name is not its link_name")
    args = parser.parse_args()

    # Find project root
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    corrections_path = project_root / 'corrections.json'
    public_dir = project_root / 'website' / 'public'
    units_ts_path = project_root / 'website' / 'app' / 'data' / 'units.ts'

    if not args.apply:
        print("\n  *** DRY RUN - no files will be modified ***")
        print("  Use --apply to write changes\n")

    print("Loading corrections...")
    global OVERRIDE_MARK
    try:
        overrides = json.loads((Path(__file__).resolve().parents[1] / 'data-extraction' / 'ostali_overrides.json').read_text(encoding='utf-8'))
    except FileNotFoundError:
        overrides = {}
    for v in overrides.values():
        if record_sources.FAMILY_ONLY.search(v.get('reason') or ''):
            OVERRIDE_MARK.setdefault(v['for'], set()).update(set(v.get('fields', {})) & record_sources.MARKED_FIELDS)
    # a family's papers (Porodična arhiva) joined to a record of 122 by the builder: the fields its entry sets are the
    # family's, alone on the card (no "ili") and marked, as a family's correction's are (Čelebić Ilije Novak's 1946, 2026-11-23)
    root = Path(__file__).resolve().parents[1]
    try:
        registry = json.loads((root / 'data-extraction' / 'ostali_borci_ids.json').read_text(encoding='utf-8'))
        family_entries = json.loads((root / 'data-extraction' / 'porodica' / 'porodicna-arhiva-entries.json').read_text(encoding='utf-8'))
    except FileNotFoundError:
        registry, family_entries = {}, []
    for e in family_entries:
        rid, fields = registry.get(e.get('soldier_id')), set(e.get('fields') or {})
        if rid and fields:
            FAMILY_FIELDS.setdefault(rid, set()).update(fields)
            FAMILY_MARK.setdefault(rid, set()).update(fields & record_sources.MARKED_FIELDS)
    corrections = load_corrections(corrections_path)
    print(f"Found {len(corrections)} correction(s)\n")

    for c in corrections:
        set_fields = set(c.get('fields', {})) | set(c.get('record', {}))
        MANUAL_FIELDS.setdefault(c.get('new_id') or c['soldier_id'], set()).update(set_fields & set(structured.FIELDS))
        if c['action'] in ('edit', 'add'):
            SET_FIELDS.setdefault(c.get('new_id') or c['soldier_id'], set()).update(set_fields)
            if record_sources.FAMILY_REASON.search(c.get('reason') or ''):
                FAMILY_FIELDS.setdefault(c.get('new_id') or c['soldier_id'], set()).update(set_fields)
            if record_sources.FAMILY_ONLY.search(c.get('reason') or ''):
                FAMILY_MARK.setdefault(c.get('new_id') or c['soldier_id'], set()).update(set_fields & record_sources.MARKED_FIELDS)
        # a field the review page's answer leaves empty stays so (scripts/review_fields.py); so does one a family's report
        # empties: Aničić Dragoljub, whom both his books print fallen and his family knows survived (the user, 2026-11-22);
        # and one an edit marked keep_blank empties, where an entry still reads another man's value: Bućan Aleksandar,
        # whose merged bio's "od kojih je jedan poginuo" (a brother, 1943) was read as his death (05, 2026-11-25)
        if 290061 <= c['id'] <= 293060 or (c['action'] == 'edit' and (
                c.get('keep_blank') or record_sources.FAMILY_REASON.search(c.get('reason') or ''))):
            for k, v in c.get('fields', {}).items():
                blanked = structured.BLANKED.setdefault(c['soldier_id'], set())
                (blanked.add if k in structured.FIELDS and v == '' else blanked.discard)(k)
                if c.get('keep_blank') and v == '':
                    KEPT_BLANK.setdefault(c['soldier_id'], set()).add(k)
        if c['action'] == 'edit':
            EDITED_FIELDS.setdefault(c['soldier_id'], set()).update(c['fields'])
        elif c['action'] == 'merge':
            MERGED_IDS.add(c['merge_id'])

    links = [c for c in corrections if c['action'] == 'link']
    refs = [c for c in corrections if c['action'] == 'reference']
    corrections = [c for c in corrections if c['action'] not in ('link', 'reference')]

    # Group corrections by brigade
    by_brigade = {}
    for c in corrections:
        brigade_code = get_brigade_code_from_id(c['soldier_id'])
        by_brigade.setdefault(brigade_code, []).append(c)

    live_files = structured.live_json_files()   # brigades on the site (preview-only brigades are left alone)
    # which given names are women's, read from every unit's bios (feminine_alias); the same reading of the files gives
    # the field reader its kept vocabulary when that is current (extract_structured_fields.build_extractor), else it is
    # learned when first needed, as before
    live = structured.load_live()
    names = feminine_alias.name_genders([s for _, d in live.values() for s in d])
    if structured.use_kept_vocabulary(live):
        print("Field reader: the kept vocabulary is current")
    del live

    live_codes = {code for code, cfg in BRIGADE_CONFIGS.items() if cfg['json_file'] in live_files}
    box_cache = entry_boxes.PageCache()
    # the case forms the gazetteer keyed for the Ostali borci files, kept for when build_ostali_borci.py writes them anew
    if args.apply and resolved_places.remember():
        print(f"  Kept the Ostali borci files' new case forms: {resolved_places.KEPT.name}")

    # Track count changes for units.ts
    count_updates = {}  # brigade_code -> new_count
    total_applied = 0
    total_skipped = 0

    results = {}         # brigade_code -> (json_path, original_text, soldiers), written after the link pass

    # Process each brigade with corrections, and every brigade on the site (entry boxes)
    codes = args.brigade or sorted(set(by_brigade) | live_codes)
    for brigade_code in codes:
        brigade_corrections = by_brigade.get(brigade_code, [])
        config = BRIGADE_CONFIGS.get(brigade_code)
        brigade_name = config['name'] if config else f"Brigade {brigade_code}"
        json_path = get_json_path_for_brigade(brigade_code, public_dir)

        if not json_path or not json_path.exists():
            print(f"\n  WARNING: JSON file not found for brigade {brigade_code}")
            total_skipped += len(brigade_corrections)
            continue

        print(f"\n  {brigade_name} ({json_path.name}):")

        with open(json_path, 'r', encoding='utf-8') as f:
            original_text = f.read()
        soldiers = json.loads(original_text)
        # the fields set by hand on a record of Borci drugih jedinica or a census part (manual_fields, kept by entry in
        # data-extraction/ostali_overrides.json; a man moved to his unit carries them): as a correction's, they stay
        for s in soldiers:
            if s.get('manual_fields'):
                MANUAL_FIELDS.setdefault(s['soldier_id'], set()).update(set(s['manual_fields']) & set(structured.FIELDS))
                SET_FIELDS.setdefault(s['soldier_id'], set()).update(s['manual_fields'])
        original_count = len(soldiers)
        original_boxes = entry_boxes.box_snapshot(soldiers)
        # the fields borrowed from other units' records and the census on the last run go back: the unit's own books
        # are read first, the links and references give them again after (scripts/record_sources.py)
        put_back = record_sources.put_back(soldiers, MANUAL_FIELDS)
        _reindex(soldiers)

        global FILL_ON_MERGE
        FILL_ON_MERGE = json_path.name in live_files
        applied_count = 0
        for c in brigade_corrections:
            action = c['action']

            if action == 'edit':
                soldiers, applied = apply_edit(soldiers, c)
            elif action == 'delete':
                soldiers, applied = apply_delete(soldiers, c)
            elif action == 'split':
                soldiers, applied, _ = apply_split(soldiers, c)
            elif action == 'add':
                soldiers, applied = apply_add(soldiers, c)
            elif action == 'merge':
                soldiers, applied = apply_merge(soldiers, c)
            else:
                applied = False

            if applied:
                applied_count += 1
            else:
                total_skipped += 1

        soldiers = _flush(soldiers)
        total_applied += applied_count
        new_count = len(soldiers)

        if json_path.name in live_files:
            women = feminine_alias.apply(soldiers, names)
            if women:
                print(f"    Women's nicknames: 'zvana' in {women} record(s)")

        if (applied_count > 0 or put_back) and json_path.name in live_files:
            filled = structured.fill(soldiers)
            if filled:
                print(f"    Structured fields read from the bio for {filled} record(s)")

        # a birthplace or place of death resolved through a case gets its village in the nominative
        # (scripts/resolved_places.py); values corrections set stay
        if json_path.name in live_files:
            moved = resolved_places.apply(json_path.name, soldiers, MANUAL_FIELDS)
            if moved:
                print(f"    Places put in the nominative: {', '.join(f'{k} {n}' for k, n in moved.items())}")
            # a place of death without the bio's words run on after it ("Sutjeska, u sastavu Centralne bolnice"); values
            # corrections set stay
            tidied = 0
            for s in soldiers:
                v = s.get('death_place')
                if v and 'death_place' not in MANUAL_FIELDS.get(s.get('soldier_id'), ()):
                    new = structured.tidy_death_place(v)
                    if new != v:
                        if new:
                            s['death_place'] = new
                        else:                   # a unit or the bio's sentence, no place ("u Petrovačkom bataljonu")
                            s.pop('death_place')
                        tidied += 1
            if tidied:
                print(f"    Places of death tidied: {tidied}")
            # the fields in one form, whatever book they came from: dates in numbers, the fate after a capture, a
            # death after the war, the census's words (scripts/standardize_fields.py)
            standard = standardize_fields.apply(soldiers, MANUAL_FIELDS)
            if standard:
                print(f"    Fields standardized: {', '.join(f'{k} {n}' for k, n in standard.items())}")

        # units.ts follows the file, also when a re-parse (not a correction) changed its size
        count_updates[brigade_code] = new_count
        if new_count != original_count:
            print(f"    Count: {original_count} -> {new_count} ({new_count - original_count:+d})")

        if json_path.name in live_files:
            box_stats = entry_boxes.fill_boxes(soldiers, box_cache, keep_given=brigade_code == 122)
            changed = sum(1 for sid, box in entry_boxes.box_snapshot(soldiers).items()
                          if original_boxes.get(sid) != box)
            print(f"    Entry boxes: {entry_boxes.describe(box_stats, changed)}")

        results[brigade_code] = (json_path, original_text, soldiers)

    box_cache.save()

    # Books across units (references), before the links, which leave them out: the units processed in this run
    fills = []
    if refs:
        n = apply_references(refs, {code: res[2] for code, res in results.items()}, fills)
        print(f"\n  References from books across units: {n} applied")
        total_applied += n

    # The same soldier in two units (links): every unit file is read, the processed ones from this run
    units = {code: res[2] for code, res in results.items()}
    for code, cfg in BRIGADE_CONFIGS.items():
        path = public_dir / cfg['json_file']
        if code not in units and cfg['json_file'] in live_files and path.exists():
            units[code] = json.loads(path.read_text(encoding='utf-8'))
    if links:
        n = apply_links(links, units)
        print(f"\n  Links between units: {n} applied")
        total_applied += n
        total_skipped += len(links) - n
        if LINK_NAME_SKIPPED:
            print(f"\n  !!! {len(LINK_NAME_SKIPPED)} link(s) SKIPPED: the linked record's name is not the correction's "
                  f"link_name, so both records lose the link. A rename? Give the link corrections the new name "
                  f"(link_name, merge_name), then apply over every unit they touch:")
            for cid, sid, lid, now, was in LINK_NAME_SKIPPED:
                print(f"      correction {cid}: {sid} - {lid}: {lid} is {now!r}, link_name {was!r}")
            if args.apply and not args.allow_link_skips:
                print("\n  Nothing written (--allow-link-skips to write anyway).")
                sys.exit(2)

    # The census's and the column books' columns fill the rows the unit's books and the linked records leave empty
    filled = {}
    for s, book, e in fills:                        # the rows but the death: in the corrections' order
        for k in record_sources.fill_from(s, book, e, part='rest'):
            filled[k] = filled.get(k, 0) + 1
    # the death: a column book's day first, then the census, then the other column books (record_sources.fill_death:
    # fill_rank's order, each rank in the corrections' order; a stated type over a default, a place the map knows over
    # the census's it doesn't), each record with all its references at once
    by_record = {}
    for s, book, e in fills:
        by_record.setdefault(id(s), (s, []))[1].append((book, e))
    for s, refs in by_record.values():
        for k in record_sources.fill_death(s, refs, fixed=MANUAL_FIELDS.get(s['soldier_id'], set())):
            filled[k] = filled.get(k, 0) + 1
    if filled:
        print(f"\n  Rows filled from the census and the column books: "
              f"{', '.join(f'{k} {n}' for k, n in sorted(filled.items()))}")

    # The day of birth from any entry, and the birth years and deaths the record's books give otherwise ("ili")
    by_id = {s['soldier_id']: (code, s) for code, soldiers in units.items() for s in soldiers}
    dated = sum(record_sources.lend_dates(soldiers, by_id, SET_FIELDS, FAMILY_FIELDS)
                for json_path, _, soldiers in results.values() if json_path.name in live_files)
    print(f"\n  Months and days of death from the biographies' books (DATED_BOOKS): {dated}")
    told = {}
    for code, (json_path, _, soldiers) in results.items():
        if json_path.name in live_files:
            for k, n in record_sources.apply(soldiers, by_id, SET_FIELDS, FAMILY_FIELDS).items():
                told[k] = told.get(k, 0) + n
        # the rows a family's own report set, marked on the card; a record of 122 or a census part has them from the
        # overrides' reasons (scripts/patch_record.py)
        for s in soldiers:
            marked = FAMILY_MARK.get(s['soldier_id'], set()) | OVERRIDE_MARK.get(s['soldier_id'], set())
            if marked:
                s['family_fields'] = sorted(marked)
            else:
                s.pop('family_fields', None)
    print(f"\n  Birth days and the books' other years and deaths: {', '.join(f'{k} {n}' for k, n in told.items())}")

    for brigade_code, (json_path, original_text, soldiers) in results.items():
        soldiers[:] = [fix_names(s) for s in soldiers]
        new_text = json.dumps(soldiers, ensure_ascii=False, indent=2)
        if args.apply and new_text != original_text:
            # beside the file, then swapped in, with retries (safe_write): the dev server's watcher may hold the file a
            # moment (Windows: "Invalid argument"), and a write that fails half-way must not leave it empty (2026-11-19:
            # running out of memory while writing emptied ostali-borci-vojvodina.json)
            write_text(json_path, new_text)
            print(f"    Written: {json_path}")

    # The dated steps of each soldier's life for the dialog's line (website/data/life-events/), from the final
    # records; a failure here only warns, the unit files above are written
    if args.apply:
        try:
            import extract_life_events
            written = extract_life_events.write_events(
                {code: (path.name, soldiers) for code, (path, _, soldiers) in results.items() if path.name in live_files})
            print(f"\n  Life events: {sum(written.values())} soldiers with a line, in {len(written)} unit file(s)")
        except Exception as e:                                           # noqa: BLE001
            print(f"\n  WARNING: life events not written ({e.__class__.__name__}: {e})")

    # The fields checked against their entries (scripts/check_fields.py: a word read as a sub-unit's number, "i četa"):
    # nothing is changed, the problems are listed in data-extraction/.cache/field_checks.json
    try:
        import check_fields
        checked = {path.name: soldiers for code, (path, _, soldiers) in results.items() if path.name in live_files}
        found = check_fields.run(checked)
        if args.apply:
            check_fields.write_report(found, checked)
        print(f"\n  Field checks: {check_fields.describe(found)}")
    except Exception as e:                                               # noqa: BLE001
        print(f"\n  WARNING: field checks not run ({e.__class__.__name__}: {e})")

    # The answers given on the review pages, checked against the data as it now stands (scripts/check_answers.py): a
    # reader, rule or matcher that undoes one is listed here; nothing is changed
    try:
        import check_answers
        found = check_answers.run(units, load_corrections(corrections_path))
        if args.apply:
            check_answers.write_report(found)
        print(f"\n  Your answers: {check_answers.describe(found)}")
        check_answers.show([f for f in found if f['status'] == check_answers.BROKEN], 10)
    except Exception as e:                                               # noqa: BLE001
        print(f"\n  WARNING: answers not checked ({e.__class__.__name__}: {e})")

    # The site tells women from men by the same names (website/app/data/name-genders.json)
    if args.apply and feminine_alias.write_site(names, project_root):
        print(f"\n  Written: {feminine_alias.SITE_FILE}")

    # Update units.ts counts
    changed = {}
    if args.apply and count_updates:
        changed = update_units_ts(units_ts_path, count_updates)
        if changed:
            print(f"\n  Updated units.ts soldier counts:")
        for bc, (oc, nc) in changed.items():
            name = BRIGADE_CONFIGS.get(bc, {}).get('name', f'Brigade {bc}')
            print(f"    {name}: soldierCount {oc} -> {nc}")

    # Summary
    print(f"\n{'='*50}")
    print(f"  Applied: {total_applied}")
    print(f"  Skipped: {total_skipped}")
    if changed:
        print(f"  Counts updated: {len(changed)} brigade(s)")
    print(f"{'='*50}")

    if not args.apply and total_applied > 0:
        print(f"\n  *** DRY RUN complete. Use --apply to write changes ***")


if __name__ == '__main__':
    main()
