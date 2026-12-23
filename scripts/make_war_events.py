"""
The war's events each soldier was part of, for the line under the facts in his record dialog and memorial card
(lib/warEvents.ts; the user's decisions of 2026-10-30): one file per unit, website/data/events/<unit data file>,
soldier_id -> [WarEvent, ...] in the order they happened, which scripts/prepare-data.ts merges into the records.

  - igman: the Prva proleterska's column on Igman, 27-28 January 1942 (scripts/make_igman_list.py, build()).
  - neretva: the battle of the Neretva, February and March 1943: every man an entry of whose says he was in it (NERETVA).
  - kozara (June-July 1942), drvar (the raid of 25 May 1944), beograd (its liberation, October 1944), srem (the Srem
    front, October 1944 - April 1945), trst (the fighting for Trieste, April-May 1945): the same, by TEXT_EVENTS.
  - sutjeska: the battle of the Sutjeska, May and June 1943: every man an entry of Viktor Kučan's Borci Sutjeske holds
    (borci-sutjeske-<unit>.pdf), his own, merged into his record, or his record's in another unit he is linked to.
    The book is the roll of everyone in the battle, so it is sure. It lists the small children who marched with their
    mothers too: one whose entry opens with "dete", "dečak" or "devojčica" gets `child` (CHILD), and his card says he
    was a child with the brigade, not that he took part in the battle (the user, 2026-12-23). A courier or a fighter of
    eleven ("kurir-dečak", "borac-dečak") took part.

    python scripts/make_war_events.py           # after the units' records change (a merge, a link, a new unit);
                                                # it also writes those units' life events again (each event a step)
"""
from __future__ import annotations
from safe_write import write_text

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
sys.stdout.reconfigure(encoding='utf-8')
from name_utils import BRIGADE_CONFIGS           # noqa: E402
from cleanup_text_fields import live_json_files   # noqa: E402
import make_igman_list                            # noqa: E402
import extract_life_events                        # noqa: E402

OUT = ROOT / 'website' / 'data' / 'events'
SUTJESKA_BOOK = 'borci-sutjeske-'


# a family's account that he fought at the Sutjeska (Porodična arhiva, the record's own entry or a reference): what a
# family tells of the war goes into the card's line (the user, 2026-11-23, Divljak Živko: "dodati ucesnik bitke na
# sutjesci u zivotni put, uvesti to pravilo od porodicnih feedbackova")
FAMILY_SUTJESKA = re.compile(r'\b(?:bitk|bic|bitc|borb)\w*\s+na\s+(?:\w+\s+i\s+)?Sutjesc', re.I)


# the battle of the Neretva, February and March 1943 (the user, 2026-11-24, Žujić-Torbica Zora: "add bitka na neretvi
# just like we have for sutjeska igmanski mars"): an entry of his that says he was in it, a family's account or a
# book's ("Učestvovala u bici na Neretvi", "učesnik bitke na Neretvi", "u bitkama na Neretvi i Sutjesci"); no roll of
# the battle exists, so a unit's being there is not enough
NERETVA = re.compile(r'\b(?:bitk|bic|bitc|bitak)\w*\s+(?:na|za)\s+Neretv|\bBitk\w*\s+za\s+ranjenike', re.I)

# More of the war's events, the same way: an entry of his that says he took part (the user adopted them 2026-11-24,
# docs/claude/feedback-rules.md, rule 5), in the order they happened. Belgrade and Trieste count only where he was in
# the fighting, not "po oslobođenju Beograda vraćen ..." (AFTER)
TEXT_EVENTS = {
    'kozara': re.compile(r'\b(?:bitk|bic|bitc|borb|ofanziv)\w*\s+na\s+Kozar|\bkozarsk\w+\s+(?:ofanziv|bitk|bic|epope|proboj)'
                         r'|\bproboj\w*\s+(?:iz\s+)?(?:neprijateljskog\s+)?(?:obruč\w*\s+)?(?:na|sa|s)\s+Kozar', re.I),
    'neretva': NERETVA,
    'drvar': re.compile(r'\bdesant\w*\s+na\s+Drvar|\bdrvarsk\w*\s+desant|\bodbran\w*\s+(?:Vrhovnog\s+štaba\s+)?(?:u|na|kod)\s+Drvar'
                        # "Ranjen 1944. u bici za Drvar" (Jeličić's family, 05, 2026-11-24): only with 1944 in its sentence,
                        # since Drvar was fought over in 1941-1942 too (SENTENCE_NEEDS)
                        r'|\b(?:bitk|bic|bitc|borb)\w*\s+(?:za|kod|oko|na|u)\s+Drvar', re.I),
    'beograd': re.compile(r'\b(?:oslobođenj|oslobodjenj|oslobađanj|oslobadjanj|borb|bitk|bic|bitc)\w*\s+(?:za\s+)?'
                          r'(?:oslobođenje\s+|oslobodjenje\s+)?Beograd|\bBeogradsk\w+\s+operacij', re.I),
    'srem': re.compile(r'\bSremsk\w*\s+front', re.I),
    'trst': re.compile(r'\b(?:oslobođenj|oslobodjenj|borb|bitk|bic|bitc)\w*\s+(?:za\s+)?(?:oslobođenje\s+|oslobodjenje\s+)?Trst'
                       r'|\bTr[šs][ćč]ansk\w+\s+operacij', re.I),
}
AFTER = re.compile(r'\b(?:po|posle|poslije|nakon|do|od|prije|pre|pred|iza)\s+$', re.I)
# every event, in the order they happened (a soldier's list is in this order)
EVENT_ORDER = ['igman', 'kozara', 'neretva', 'sutjeska', 'drvar', 'beograd', 'srem', 'trst']


# a battle of a place fought over more than once counts only where its sentence names the year of the event, unless the
# phrase itself is the event's ("desant na Drvar")
SENTENCE_NEEDS = {'drvar': (re.compile(r'desant|drvarsk', re.I), re.compile(r'1944'))}


# a battle a book puts a man in and his family knows he wasn't: the family's report wins (the user's rule)
NOT_THERE = {'0047000297': {'sutjeska'}}      # Nožinić Mićo died of typhus on the Neretva (his grandson, 2026-12-14)


# a small child with a unit at the Sutjeska: what his entry, the book's or his brigade's, calls him first, after a
# nickname ("zvana Šanja; devojčica u intendanturi brigade")
CHILD = re.compile(r'^\s*(?:zvan[ai]?\s+[^;]{1,40};\s*)?(?:dete|dijete|dečak|dječak|devojčica|djevojčica)\b', re.I)
CENTRAL_HOSPITAL, SUPREME_STAFF = 117, 112      # the units that are no brigade: the sentence names what he was with


def child_with(s: dict, code: int) -> str:
    """What a small child was with ('brigada', 'bolnica', 'stab'), '' for a fighter"""
    texts = [e.get('additional_info') or '' for e in [s] + list(s.get('other_sources') or [])]
    own = next((t for t in texts if CHILD.search(t)), '')
    if not own:
        return ''
    if code == CENTRAL_HOSPITAL or re.search(r'Centraln\w+ bolnic', own):
        return 'bolnica'
    return 'stab' if code == SUPREME_STAFF else 'brigada'


def at_event(s: dict, rx: re.Pattern, kind: str = '') -> bool:
    own, need = SENTENCE_NEEDS.get(kind, (None, None))
    for e in [s] + list(s.get('other_sources') or []):
        text = e.get('additional_info') or ''
        for m in rx.finditer(text):
            if AFTER.search(text[max(0, m.start() - 12):m.start()]):
                continue
            if need and not own.search(m.group(0)):
                start = max(text.rfind('.', 0, m.start() - 6) + 1, 0)      # (not the "1944." just before it)
                end = text.find('.', m.end())
                if not need.search(text[max(0, start - 8):end if end > 0 else len(text)]):
                    continue
            return True
    return False


def at_neretva(s: dict) -> bool:
    return at_event(s, NERETVA)


def at_sutjeska(s: dict) -> bool:
    entries = [s] + list(s.get('other_sources') or [])
    return any((e.get('pdf_file') or '').startswith(SUTJESKA_BOOK) or
               ((e.get('source_url') or '').startswith('porodica:') and FAMILY_SUTJESKA.search(e.get('additional_info') or ''))
               for e in entries)


def main():
    live = live_json_files()
    counts = Counter()
    written = set()
    for code, cfg in sorted(BRIGADE_CONFIGS.items()):
        name = cfg['json_file']
        if name not in live:
            continue
        soldiers = json.loads((ROOT / 'website' / 'public' / name).read_text(encoding='utf-8'))
        events: dict[str, list[dict]] = {}
        if code == 1:
            for sid, e in make_igman_list.build(soldiers)[3].items():
                events.setdefault(sid, []).append(e)
                counts['igman'] += 1
        for s in soldiers:
            found = [k for k, rx in TEXT_EVENTS.items() if at_event(s, rx, k)]
            if at_sutjeska(s):
                found.append('sutjeska')
            found = [k for k in found if k not in NOT_THERE.get(s['soldier_id'], ())]
            for kind in sorted(found, key=EVENT_ORDER.index):
                event = {'e': kind, 'sure': True}
                child = child_with(s, code) if kind == 'sutjeska' else ''
                if child:
                    event['child'] = child
                    counts['children'] += 1
                events.setdefault(s['soldier_id'], []).append(event)
                counts[kind] += 1
        path = OUT / name
        had = path.exists()
        if events:
            OUT.mkdir(parents=True, exist_ok=True)
            write_text(path, json.dumps(events, ensure_ascii=False, separators=(',', ':')) + '\n')
            written.add(path.name)
        elif had:
            path.unlink()
        # each event is a step of the record's "Životni put": the unit's life events read again with them
        if events or had:
            extract_life_events._war_cache.pop(code, None)
            lines = extract_life_events.write_events({code: (name, soldiers)})
            counts['lines'] += lines.get(name, 0)
    print(', '.join(f'{k} {counts[k]}' for k in EVENT_ORDER) + f" ({counts['children']} of them children), in {len(written)} unit files ({OUT.relative_to(ROOT)}); "
          f"life lines rewritten for those units: {counts['lines']} soldiers")


if __name__ == '__main__':
    main()
