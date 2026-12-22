"""What a soldier's books say together, for the rows of the record dialog and the memorial card (the user's decisions of
2026-10-27). apply_corrections.py runs it.

- `borrowed`: the fields a record took from the same man's record in another unit (a link) or from a book across units
  whose columns are clean (the census, `FILL_BOOKS`). They are put back on every run before the unit's own books are
  read (`put_back`), and taken again after the references and links, so a link or a reference taken off takes its
  fields along, and a field the record's own books come to give wins over them.
- The census and the column books fill the rows the unit's books and the linked records leave empty (`fill_from`): the
  birth year and place, the nationality, and the death; never the death of a man his own list has living, nor one
  whose year differs from the death the record gives.
- `birth_date`: the day of birth (or the month) where any of the record's entries prints it, its own first
  (extract_life_events.birth_day).
- `variants`: the birth years and the deaths the unit's other books, the same man's records in other units, and the
  census's and the column books' columns give otherwise, which the card shows after "ili" ("1915 ili 1918";
  "05.03.1943, kod Gornjeg Vakufa ili 06.1943, Sutjeska"; "10.09.1944, Žumberak ili 1944, Bosiljevo slove"): another
  year, month or day, or another place in the same year too (2026-11-19, the user's "use family report always and
  there should be also an option for alternative location if there's a mismatch"), where both places lie on the map
  further apart than NEAR_KM (same_place: a village and its town, a misspelling, the census's cut-off column, a region,
  or an area and a place inside it, "Kozara" and Bosanska Dubica, are no other place). A value a family's correction set shows alone (FAMILY_REASON; the user's rule of
  2026-11-21: the books' versions stay in their references as printed). The other books across units only fill. Borci drugih jedinica has
  them from its own books (each one book among the others: the census's columns may have given its fields); the
  census's parts, one entry each, none.
"""
from __future__ import annotations

import math
import os
import re
import unicodedata
from functools import lru_cache

import extract_structured_fields as structured
from extract_life_events import birth_day, born_phrase, read_entry
from name_utils import BRIGADE_CONFIGS, OSTALI_CODES, extract_birth_info
from standardize_fields import date_form, standard

CENSUS_BOOK = 'zrtve-rata-1964-'
NOT_DEATHS = {'zarobljen', 'ranjen'}            # a fate that is no death (lib/deathDay.ts)
DEATH_FIELDS = ('death_type', 'death_date', 'death_place')
UNIT_NO_PLACE = re.compile(r'brig|\bdiv\b|\bdiv\.|diviz|odred|bataljon|korpus|pogrešan', re.I)


def put_back(soldiers: list[dict], manual: dict) -> int:
    """Take off the fields each record borrowed on the last run (a field corrections set stays); how many"""
    n = 0
    for s in soldiers:
        keys = s.pop('borrowed', None)
        for k in keys or ():
            if k not in manual.get(s.get('soldier_id'), ()):
                s.pop(k, None)
                n += 1
    return n


def borrow(s: dict, k: str, v) -> None:
    s[k] = v
    s['borrowed'] = sorted(set(s.get('borrowed', ())) | {k})


def borrowed(s: dict) -> set:
    return set(s.get('borrowed', ()))


def own_only(s: dict) -> dict:
    """The record as its unit's books give it, without what it borrowed: what the matchers compare, so that a birth
    year the census gave is no proof that the man is another book's entry too"""
    lent = s.get('borrowed')
    return {k: v for k, v in s.items() if k not in lent} if lent else s


# ── the census and the column books fill empty rows ─────────────────────────
def fill_books() -> set:
    import build_ostali_borci
    return build_ostali_borci.COLUMN_BOOKS


def reference_fields(book: str, e: dict) -> dict:
    """A census or column book's entry as the record's fields (as build_ostali_borci.py gives Ostali borci's)"""
    import build_ostali_borci as ob
    # the book's name goes along: column_fields gives no death where a book of FATE_UNSTATED states none (until 2026-12-14
    # it was missing here, and 55 men of units' records, Šibl Ivan and Belinić Marko among them, were "poginuo")
    out = ob.census_fields(e) if book.startswith(CENSUS_BOOK) else ob.column_fields({**e, '_book': book})
    # the unit the census's column names (a division, a brigade) is Ostali borci's sub-unit, never a unit's record's
    out.pop('unit_detail', None)
    if re.fullmatch(r'1[89]\d\d', str(e.get('birth_year') or '')):
        out['birth_year'] = str(e['birth_year'])
    if out.get('ethnicity'):
        out['ethnicity'] = standard('ethnicity', out['ethnicity'])            # the census's "Šiptar": Albanac
    if out.get('death_date'):
        out['death_date'] = date_form(out['death_date'])
    return out


def column_values(book: str, e: dict) -> dict:
    """A census or column book's entry as the fields it lends, in the site's forms"""
    vals = reference_fields(book, e)
    # the census's column of the place of death often holds his unit, no place ("Cankarjeva brigada", "1 brigada 1
    # divizija", "11.brigada 26.div.", "Pogrešan od 9.1944"): nothing to lend (2026-10-30, check_fields.py's list)
    from standardize_fields import UNIT_COLUMN
    if UNIT_NO_PLACE.search(vals.get('death_place') or '') or UNIT_COLUMN.match(vals.get('death_place') or ''):
        vals.pop('death_place')
    elif vals.get('death_place'):
        # written as the site writes the census's places ("Otok-srem" Otok, Srem; standardize_fields.py runs before this)
        from standardize_fields import place_form
        vals['death_place'] = place_form(vals['death_place']) or ''
    if vals.get('birth_place'):
        from standardize_fields import birth_place_form            # "Maribor (del), Maribor-Center"
        vals['birth_place'] = birth_place_form(vals['birth_place'])
    return vals


def no_death_lent(s: dict) -> bool:
    """A man his own list has living, or whose death the record puts after the war, or a fate that is no death: no
    book's death is lent to him, nor shown after "ili\""""
    import find_source_duplicates as fsd
    return fsd.fate(s) == 'lived' or bool(s.get('death_after_war')) or s.get('death_type') in NOT_DEATHS


def fill_rank(book: str, e: dict) -> int:
    """The order the census and the column books fill a record's empty rows in (the user's rule of 2026-11-23: "yes, if
    exact date. Family record trumping all of it"): a column book's day of death and its place first, then the census,
    then the column books that give the year alone (the Spomenica), as build_ostali_borci.py fills Borci drugih jedinica;
    a family's correction stands over all (fill_from fills empty rows only). It also keeps a record's borrowed death from
    passing between the census and a column book from one run to the next"""
    import build_ostali_borci as ob
    if ob.is_column(book, e) and ob.EXACT_DAY.fullmatch(e.get('death_date') or ''):
        return 0
    return 1 if book.startswith(CENSUS_BOOK) else 2


def fill_from(s: dict, book: str, e: dict, part: str = '', fixed: set = frozenset()) -> list[str]:
    """Fill s's empty fields from a reference of a census or column book; the fields filled. part: 'death' for the
    death's rows alone, 'rest' for the others (apply_corrections.py fills the death in fill_rank's order, the rest in the
    corrections'), '' for all. fixed: the fields corrections set (a family's report among them), which stay"""
    import build_ostali_borci
    if part == 'death' and not (book.startswith(CENSUS_BOOK) or build_ostali_borci.is_column(book, e)):
        return []
    if not (book.startswith(CENSUS_BOOK) or build_ostali_borci.is_column(book, e)):
        # any other book (or a column book's list printed as text: Crna Trava's heroes): only where he is from, as its
        # parser read it (2026-11-03)
        if s.get('birth_place') or not e.get('born_in'):
            return []
        place = structured.born_in_form(e['born_in'], e.get('additional_info') or '')
        if not place:
            return []
        borrow(s, 'birth_place', place)
        return ['birth_place']
    vals = column_values(book, e)
    year = re.search(r'1[89]\d\d', s.get('death_date') or '')
    other = re.search(r'1[89]\d\d', vals.get('death_date') or '')
    if no_death_lent(s) or (year and other and year.group(0) != other.group(0)):
        # (a death of another year is shown after "ili", variants())
        vals = {k: v for k, v in vals.items() if k not in DEATH_FIELDS}
    if part:
        vals = {k: v for k, v in vals.items() if (k in DEATH_FIELDS) == (part == 'death')}
    taken = [k for k, v in vals.items() if v and not s.get(k)]
    # a column book's day of the year the record's own book prints alone takes its place (the user's "yes, if exact
    # date", 2026-11-23, as 00-TEAM LEAD read it for a unit's record: Badovinac S Branko's "1943, Ludbreg" is Ludbreg's
    # list's 3. 10. 1943): the same year only, never over a value a correction set, nor over a year another record lent
    if (vals.get('death_date') and fill_rank(book, e) == 0 and year and re.fullmatch(r'1[89]\d\d\.?', s['death_date'])
            and year.group(0) == other.group(0) and 'death_date' not in fixed | borrowed(s)):
        taken.append('death_date')
    for k in taken:
        borrow(s, k, vals[k])
    return taken


def fill_death(s: dict, refs: list, fixed: set = frozenset()) -> list[str]:
    """A unit record's death from its census and column book references (book, entry), in fill_rank's order; the fields
    filled. Then 00-TEAM LEAD's two rules of 2026-11-24 (board 36):
    - a type a column book doesn't state (its parser's poginuo where the list prints no verb: Crna Trava's) gives way to
      the type the census states, of any year: a stated type beats a default (build_ostali_borci.type_stated);
    - the census's place where the map can't put it ("Krivašije", "Kod Podgoricaa", its column cut and misspelt) gives
      way to the place of a column book of the year alone, of the same year (the 1. bokeljska's Obilović V Božo:
      "Crkvice", not the census's "Krivašije", though the map knows neither); the census's then shows after "ili" only
      where it says otherwise (variants)"""
    import build_ostali_borci as ob
    refs = sorted(refs, key=lambda r: fill_rank(*r))
    taken, lent = [], {}
    for book, e in refs:
        for k in fill_from(s, book, e, part='death', fixed=fixed):
            taken.append(k)
            lent[k] = (book, e)
    census = [(b, e) for b, e in refs if b.startswith(CENSUS_BOOK) and ob.type_stated(e)]
    src = lent.get('death_type')
    if src and not src[0].startswith(CENSUS_BOOK) and not ob.type_stated(src[1]) and census:
        kind = column_values(*census[0]).get('death_type')
        if kind and kind != s.get('death_type'):
            borrow(s, 'death_type', kind)
    src = lent.get('death_place')
    if src and src[0].startswith(CENSUS_BOOK):
        books = [column_values(book, e) for book, e in refs if fill_rank(book, e) == 2 and ob.is_column(book, e)]
        spot = census_gives_way(s['death_place'], s.get('death_date'), books, unit_file(s))
        if spot:
            borrow(s, 'death_place', spot)
    return taken


def census_gives_way(place: str, date: str, books: list[dict], unit: str = '', strict: bool = False) -> str:
    """The place of a column book of the year alone that shows over the census's place (place, of the year in date), or
    '': books, the fields of each such book's entry in their order, the first that a rule takes decides. Lent where the
    census's place says less (board 36; build_ostali_borci.py gives Borci drugih jedinica the same, board 67):
    - the census's place the map can't put ("Krivašije", "Kod Podgoricaa", its column cut at 15 letters and misspelt)
      gives way to such a book's place of the same year, whether or not the map can put it (00-TEAM LEAD's rule of
      2026-11-24, after Obilović V Božo of the 1. bokeljska: "Crkvice"); the census's then shows after "ili" where it
      says otherwise (variants);
    - a census's place that names a region alone ("Dolenjsko", "Srem", "Lika") gives way to such a book's settlement
      (00-TEAM LEAD, 2026-11-26: Strah Franc of the Cankarjeva, Brezovica); the census lends its region only where no
      book gives a place, and keeps it where the map puts the book's settlement far outside it (FAR_KM: Backović
      Mitrov Vaso's "Lika", not the Spomenica's Smederevo) or the book's place is a form of the region ("Sremski
      font": in_words);
    - where the two are one place (one_spot: "Bos Petrovac" and "Bos. Petrovac", "Konjica" and Konjic) the form that
      says more shows ("Bosanska Dubica" over "Bos. Dubica", "Radosavac, Pljevalja" over "Radosavac": says_more), and
      where neither does, the book's printed form (00-TEAM LEAD, 2026-11-26).
    Never a region or a land alone for a place ("Gornje badežišt" is no Hercegovina), nor a form the scan split
    ("Kamni ška Bistrica" for the census's "Kamniš bistrica": scan_split), nor a town for the village the census names
    before it ("Plana kod bileć" is no Bileća: names_more; board 67).
    strict (Borci drugih jedinica, 00-TEAM LEAD's answer on board 67, 2026-11-26): there the map knows few places
    (Njeguši, Žabljak, Mokrine are off it), so off the map is no sign of a garble, and the census's place off the map
    gives way only where it is shown to be worse: to the same place in another form (same_words: "Kučaevica",
    Kučajevica), the form chosen as above, but never a form with letters no name has (odd_letters: the Spomenica's
    "Lubvnice" for the census's "Lubnice-ivangra"), and nothing after "ili". Elsewhere the census's place stays first
    ("Mokrine", not "X. Novi"; "Zagorač", not Danilovgrad) and the book's shows after "ili" (variants); so does a
    mountain or a river ("Ivan sedlo", not Bitovnja), a region ("Srbija", not "Sremski front"), and a column cut at 15
    letters, which clips what follows a whole village ("Tvrdinići, Saraj", not Jahorina; "Tović kod nikši", not Lukovo)"""
    year = re.search(r'1[89]\d\d', date or '')
    if not (place and year):
        return ''
    off_map, wide = not points_of(place, unit), region_only(place)
    for vals in books:
        other = re.search(r'1[89]\d\d', vals.get('death_date') or '')
        spot = vals.get('death_place')
        if not (spot and other and year.group(0) == other.group(0)) or region_only(spot) or scan_split(spot, place):
            continue
        if off_map and strict:
            if same_words(place, spot):
                if (spot == place or says_more(place, spot, unit) or names_more(place, spot)
                        or (odd_letters(spot) and not odd_letters(place))):
                    return ''
                return spot
            continue
        if off_map:
            return '' if spot == place or names_more(place, spot) else spot
        if (wide and settlement(spot, unit) and not in_words(spot, place) and (beyond(place, spot, unit) or 0) <= FAR_KM) or (
                spot != place and not wide and one_spot(place, spot, unit) and not says_more(place, spot, unit)):
            return spot
    return ''


FAR_KM = 100        # a settlement this far beyond a region's ground is another place, not a finer one ("Lika", Smederevo)


def same_words(a: str, b: str) -> bool:
    """One place in two forms, by its words: each word of one is a word of the other ("Lubnice-ivangra" and Lubnice,
    "Kučaevica" and Kučajevica, "Murovica" and "Murovica nad Dolskim"; same_word allows the scan's slips), beginning
    with the same letter (Srbica is no Vrbica, nor "Lješanska Nahija" the scan's "JBešanska nahija")"""
    wa, wb = place_words(a), place_words(b)

    def has(x, ys):
        return any(same_word(x, y) and x[0] == y[0] for y in ys)
    return bool(wa and wb) and (all(has(x, wa) for x in wb) or all(has(x, wb) for x in wa))


def odd_letters(v: str) -> bool:
    """v has three letters in a row that no place the map resolved has in its name: the scan's ("Lubvnice", "bvn")"""
    known = _trigrams()
    return any(w[i:i + 3] not in known for w in re.findall(r'[a-z]+', fold(v)) for i in range(len(w) - 2))


@lru_cache(maxsize=1)
def _trigrams() -> frozenset:
    """Every three letters in a row in the names of the places the map resolved (folded)"""
    return frozenset(w[i:i + 3] for text in _spellings() for w in re.findall(r'[a-z]+', fold(text))
                     for i in range(len(w) - 2))


def in_words(spot: str, region_name: str) -> bool:
    """spot is a form of the region itself, no settlement in it (the census's "Sremski font" for Srem)"""
    return any(same_word(x, y) for x in place_words(spot) for y in place_words(region_name))


# the small words of a place that name no part of it, in telling which of two forms of one place says more
FORM_FILLER = {'kod', 'u', 'v', 'na', 'pri', 'iz', 'pod', 'ispod', 'iznad', 'izmedu', 'izmedju', 'preko', 'selo', 'selu',
               'sela', 'blizu', 'kraj', 'okolini', 'okolina', 'okolici', 'podrucju', 'mesto', 'mjesto', 'mestu', 'mjestu',
               'grad', 'gradu', 'polozaju', 'polozaj'}


def _form_words(v: str) -> list[tuple[str, str]]:
    return [(fold(w), dot) for w, dot in re.findall(r'(\w+)(\.?)', v or '') if fold(w) not in FORM_FILLER]


def _fits(short: list, long: list) -> bool:
    """Each word of short is, in order, a word of long or its abbreviation (with a dot, or of three letters: "D." Donji,
    "Bos" Bosanska)"""
    i = 0
    for w, dot in short:
        while i < len(long) and not (long[i][0] == w or (len(w) < len(long[i][0]) and long[i][0].startswith(w)
                                                         and (dot or len(w) <= 3))):
            i += 1
        if i == len(long):
            return False
        i += 1
    return True


def says_more(a: str, b: str, unit: str = '') -> bool:
    """Of two forms of one place, a says more than b (board 67, 00-TEAM LEAD's "the one that says more"): b's words are
    a's or their abbreviations and a has more ("Donji Vakuf" for "D. Vakuf", "Radosavac, Pljevalja" for "Radosavac");
    the same letters in fewer words, b's having a word the scan split ("Žužemberk" for "Žužem berk"); or a spelling the
    map knows where only a mark differs ("Cerkno" for the census's "Čerkno", "Konjic" for "Konjić"). Neither says more
    of "Bos Petrovac" and "Bos. Petrovac", or "Plevlja" and "Pljevlja\""""
    wa, wb = _form_words(a), _form_words(b)
    fa, fb = _fits(wb, wa), _fits(wa, wb)
    if fa != fb:
        return fa
    la, lb = (''.join(w for w, _ in x) for x in (wa, wb))
    if la == lb and len(wa) != len(wb):
        return len(wa) < len(wb)
    if fold(a) == fold(b) and a.lower() != b.lower():
        # (the map folds the marks away: the spelling the units' books print more often among the places it resolved)
        n = _spellings()
        return n[a.strip().lower()] > n[b.strip().lower()]
    return False


@lru_cache(maxsize=1)
def _spellings():
    """How many units print each place, as written (lower case), among the places the map resolved"""
    import resolved_places
    from collections import Counter
    n = Counter()
    for fields in resolved_places.load()['units'].values():
        for field in ('death_place', 'birth_place'):
            n.update(text.strip().lower() for text in fields.get(field, {}))
    return n


def names_more(a: str, b: str) -> bool:
    """a names a place before the one b names first: the census's village before its municipality ("Plana kod bileć"
    for Bileća, "Roda g. vakuf" for Gornji Vakuf, "Žuma nikšić" for Nikšić), a book's village before its town
    ("na Biću kod Priboja" for "Priboj na Limu", "Gornje Selo, Pljevalja" for Pljevlja: extract_structured_fields.
    own_place_first), not the village b names in a's form ("Lubnice-ivangra" for Lubnice)"""
    # (b's "Donji", "Gornji", "Novi" say which of two places of the name, not that it is another: "Doljani kod lap"
    # for Donji Lapac)
    wa, wb = [w for w, _ in _form_words(a)], [w for w, _ in _form_words(b) if w not in PLACE_FILLER]

    def match(x, y):
        return same_word(x, y) or (min(len(x), len(y)) <= 3 and (x.startswith(y) or y.startswith(x)))
    hits = [i for i, x in enumerate(wa) if any(match(x, y) for y in wb)]
    return bool(hits) and 0 not in hits and bool(wb) and any(match(x, wb[0]) for x in wa)


def scan_split(v: str, other: str) -> bool:
    """v prints a word of other cut in two by the scan ("Kamni ška Bistrica" for "Kamniš bistrica", "Žužem berk" for
    "Zužemberg")"""
    ws, wo = re.findall(r'[a-z]+', fold(v)), re.findall(r'[a-z]+', fold(other))
    return any(same_word(ws[i] + ws[i + 1], o) and abs(len(ws[i] + ws[i + 1]) - len(o)) <= 2
               and len(ws[i]) < len(o) and len(ws[i + 1]) < len(o)
               for i in range(len(ws) - 1) for o in wo if o not in (ws[i], ws[i + 1]))


# the regions a census's place may name alone, for fill_death: REGIONS with the Slovene lands' other forms
# ("Dolenjsko", "Štajersko", "Koroško"), word for word (not region()'s spellings: "Šumane" is no Šumadija, "Zagorač"
# no Zagorje)
WIDE = {'bela krajina', 'belokrajina', 'dolenjsko', 'gorenjsko', 'stajersko', 'primorsko', 'notranjsko', 'korosko'}


def region_only(v: str) -> bool:
    """A place that names a region, a land or a country alone ("Dolenjsko", "Srem", "Lika", "Sandžak")"""
    words = place_words(v)
    return bool(words) and ' '.join(words) in REGIONS | WIDE


def settlement(v: str, unit: str = '') -> bool:
    """A place that is no region and no area the map knows (a mountain, a river): a village or a town, or a name the
    map doesn't know"""
    return bool(place_words(v)) and not region_only(v) and not any(p[2] for p in points_of(v, unit))


def one_spot(a: str, b: str, unit: str = '') -> bool:
    """Two forms of one place (00-TEAM LEAD, 2026-11-26): the same once dots, spaces and case are dropped ("Bos
    Petrovac", "Bos. Petrovac"), or both as written put by the map at one point, a settlement ("Konjica" and Konjic;
    not "Grebice, Nikšić" and Nikšić, which only its municipality puts there)"""
    if re.sub(r'[\s.]', '', a).lower() == re.sub(r'[\s.]', '', b).lower():
        return True
    pa = _points(a, unit) or _points(death_place_of(a), unit)
    pb = _points(b, unit) or _points(death_place_of(b), unit)
    return any(km(x, y) < 1 for x in pa for y in pb if not x[2] and not y[2])


def unit_file(s: dict) -> str:
    """The record's unit's file name, which tells points_of the region a name of several places is likeliest in"""
    cfg = BRIGADE_CONFIGS.get(int(s['soldier_id'][:4]))
    return cfg['json_file'] if cfg else ''


# the census's line, as parse_zrtve_rata_1964.py writes it after the birth: "Srbin, poginuo 1944. u NOBu, Bosiljevo
# slove", "Hrvat, poginuo od ustaša 1942. u NOBu, Glina", "Srbin, umro 1945. kao zarobljenik prip. NOV i POJ, Jasenovac"
CENSUS_LINE = re.compile(r'(?P<year>1[89]\d\d)\.\s+(?:u NOBu|u NORu|kao zarobljenik prip\. NOV i POJ)(?:,\s*(?P<place>.*))?$')


def census_entry(e: dict) -> dict:
    """A census entry another record holds (its text only) as the census's columns: the year and place of death"""
    text = e.get('additional_info') or ''
    m = CENSUS_LINE.search(text)
    return {'additional_info': text, 'death_year': m['year'], 'death_place': (m['place'] or '').strip()} if m else {}


_COLUMN_ENTRIES: dict = {}


def column_entry(sid: str, book: str = '') -> tuple[str, dict]:
    """A column book's entry by its id, from the book's entries file (loaded once): (book, entry), or ('', {})"""
    if not _COLUMN_ENTRIES:
        from match_references import entries_path
        for name in sorted(fill_books()):
            path = entries_path(name)
            if path.exists():
                import json
                import build_ostali_borci
                for x in json.loads(path.read_text(encoding='utf-8')):
                    if build_ostali_borci.is_column(name, x):         # (not Crna Trava's heroes: COLUMN_LISTS)
                        _COLUMN_ENTRIES[x['soldier_id']] = (name, x)
        _COLUMN_ENTRIES.setdefault('', ('', {}))
    got = _COLUMN_ENTRIES.get(sid, ('', {}))
    return got if not book or got[0] == book else ('', {})


def column_facts(o: dict) -> dict | None:
    """The death a census or column book's entry gives (its columns), or None where the entry is no such book's"""
    book = o.get('ref_book') or ''
    if book.startswith(CENSUS_BOOK) or structured.CENSUS in (o.get('source_url') or ''):
        e, book = census_entry(o), CENSUS_BOOK
        if not e:
            return {}
    else:
        # (a book across units' entries are numbered 9 + the book's number: a unit's own entry is never a column book's)
        if (book and book not in fill_books()) or not (o.get('soldier_id') or '').startswith('9'):
            return None
        book, e = column_entry(o['soldier_id'], book)
        if not e:
            return None
    vals = column_values(book, e)
    out = {k: vals[k] for k in ('death_date', 'death_place') if vals.get(k)}
    if out.get('death_place'):
        out['death_place'] = death_place_of(out['death_place'])
    # (marked: never lent to a man the record has living, no_death_lent)
    out = {**out, 'columns': True} if out.get('death_date') or out.get('death_place') else {}
    # the census's year of birth, after "ili" where it differs (the user's rule of 2026-11-23, after Mulić Ramiz's 1927
    # and the census's 1929: "census birth year should be ili unless stated by family which trumps all"); a year of
    # birth only, never lent to the record
    born = re.match(r'\s*rođen[a]?\s+(1[89]\d\d)\b', e.get('additional_info') or '') if book == CENSUS_BOOK else None
    if born:
        out['birth_year'], out['census_birth'] = born.group(1), True
    return out


# ── a biography's day or month of death ─────────────────────────────────────
# books of biographies whose dates of death stand in their entries as the parser read them, each date that a card lacks
# read by hand against its text: they go before a bare year, as a column book's day does (the user's "yes, if exact date",
# 2026-11-23; board 93). Šibenik's: "Poginuo je u srpnju 1944. godine" had shown the census's "1944", since the field
# reader doesn't know every form of the book's dates; the 696 cards they could change read on 2026-12-14 (parse_sibenik.DEATHS holds
# those the parser had wrong). Only the date and, where the record has none, how he died; never the place
DATED_BOOKS = {'sibenik-zrtvama-do-pobjede-i-slobode'}


BARE_DATE = re.compile(r'(?:(?:\d\d\.)?\d{4})?')             # no date, a year or a month


@lru_cache(maxsize=1)
def _dated_entries() -> dict:
    """The entries of DATED_BOOKS with a month or a day of death: id -> entry"""
    import json
    from match_references import entries_path
    return {x['soldier_id']: x for book in sorted(DATED_BOOKS)
            for x in json.loads(entries_path(book).read_text(encoding='utf-8')) if '-' in (x.get('death_date') or '')}


def lend_dated(s: dict, code: int, fixed: set, by_id: dict, ex) -> bool:
    """The month or day of death a DATED_BOOKS entry of the record gives, where the record has no date or a less exact one
    that agrees with it (a year, or the month of that day; "krajem maja 1943" stays as its book prints it) and no other
    book of his gives another month or day; fixed: the fields corrections, a family or a hand set. In Borci drugih jedinica the date is the
    record's own (its books are its entries), elsewhere borrowed"""
    if 'death_date' in fixed or no_death_lent(s) or not BARE_DATE.fullmatch(s.get('death_date') or ''):
        return False
    held = [o.get('soldier_id') or '' for o in s.get('other_sources', ())]
    if code in OSTALI_CODES:
        held += sorted(own_entry_ids((s.get('former_ids') or [s['soldier_id']])[0]))
    mine, best = date_parts(s.get('death_date') or ''), None
    for e in (_dated_entries().get(i) for i in held):
        if not e:
            continue
        y, mo, *day = (int(x) for x in e['death_date'].split('-'))
        theirs = (y, mo, (day[0], day[0]) if day else None)
        if precision(theirs) > max(precision(mine), precision(best and best[0])) and not dates_differ(mine, theirs):
            best = theirs, e
    if not best:
        return False
    (y, mo, day), e = best
    others = [o for o in s.get('other_sources', ()) if o.get('soldier_id') != e['soldier_id']]
    for f in sources({**s, 'other_sources': others}, by_id, ex):
        theirs = date_parts(f.get('death_date') or '')
        if precision(theirs) > 1 and dates_differ(best[0], theirs):
            return False
    new = {'death_date': day_form((y, mo, day and day[0]))}
    if not s.get('death_type') and e.get('death_type') and 'death_type' not in fixed:
        new['death_type'] = e['death_type']
    for k, v in new.items():
        if code in OSTALI_CODES:
            s[k] = v
        else:
            borrow(s, k, v)
    return True


def lend_dates(soldiers: list[dict], by_id: dict, manual: dict, family: dict) -> int:
    """lend_dated on each record; how many. Run over every unit before `apply`, whose "ili" compares the deaths of
    linked records, so the units' order changes nothing"""
    ex = structured.get_extractor()
    return sum(lend_dated(s, structured.read_code(s, int(s['soldier_id'][:4])),
                          {*manual.get(s['soldier_id'], ()), *family.get(s['soldier_id'], ()), *(s.get('manual_fields') or ())},
                          by_id, ex) for s in soldiers)


# ── what the books say otherwise ────────────────────────────────────────────
def fold(text: str) -> str:
    return ''.join(c for c in unicodedata.normalize('NFD', (text or '').lower()) if not unicodedata.combining(c))


# the words of a place that say nothing of which place it is: prepositions, the kind of place, "Gornji", "Novi"
PLACE_FILLER = {'kod', 'u', 'v', 'na', 'pri', 'iz', 'od', 'do', 'pod', 'nad', 'ispod', 'iznad', 'blizu', 'kraj', 'oko',
                'izmedu', 'ispred', 'preko', 'selo', 'selu', 'sela', 's', 'okolini', 'okolina', 'okolici', 'podrucju',
                'mesto', 'mjesto', 'mestu', 'mjestu', 'grad', 'gradu', 'gornji', 'gornja', 'gornje', 'gornjem', 'gornjoj',
                'gornjeg', 'donji', 'donja', 'donje', 'donjem', 'donjoj', 'donjeg', 'g', 'd', 'gor', 'gornj', 'donj',
                'veliki', 'velika', 'veliko', 'velikom', 'vel', 'mali', 'mala', 'malo', 'malom', 'novi', 'nova', 'novo',
                'novom', 'stari', 'stara', 'staro', 'starom', 'sveti', 'sveta', 'sv', 'i', 'ili', 'bolnica', 'bolnici',
                'logor', 'logoru', 'nob', 'nobu', 'nor', 'b', 'sl', 'bos', 'st', 'n', 'm', 'gr',
                'nepoz', 'nepoznato', 'nepoznat', 'nepoznata', 'negdje', 'negde'}      # ("Crna gora, Nepoz": a region)
# a region, a land or a country says where no place of it does otherwise ("Srem" beside "Ilinci", "Bosna" beside
# "Sutjeska"); the regions a man may fall in, not a mountain or a river's valley, which name a battle's place
REGIONS = {'srem', 'srijem', 'sremski front', 'bosna', 'lika', 'kordun', 'banija', 'slavonija', 'dalmacija',
           'hercegovina', 'crna gora', 'sandzak', 'srbija', 'hrvatska', 'slovenija', 'makedonija', 'kosovo', 'metohija',
           'kosovo metohija', 'vojvodina', 'istra', 'gorski kotar', 'zagorje', 'hrvatsko zagorje', 'primorje',
           'hrvatsko primorje', 'podravina', 'posavina', 'moslavina', 'backa', 'banat', 'baranja', 'sumadija', 'krajina',
           'bosanska krajina', 'istocna bosna', 'zapadna bosna', 'centralna bosna', 'srednja bosna', 'jugoslavija',
           'bih', 'bosna hercegovina', 'stajerska', 'stajerskem', 'koroska', 'gorenjska', 'dolenjska', 'notranjska',
           'primorska', 'lici', 'c gora', 'italija', 'nemacka', 'njemacka', 'austrija', 'madarska', 'albanija', 'bugarska', 'grcka'}
NEAR_KM = 30            # a village and the town it belongs to, or one battle's two places: no other version
# An area covers ground, so a place inside it is no other place (the user's correction of 2026-11-19: "one might be a
# region and the other could be a place within the region"): how far from its GeoNames point a place may lie and still
# be in it, by the feature's code (data-extraction/places/areas.json, scripts/area_places.py): a region, a mountain
# range ("Kozara" and Bosanska Dubica at its foot, 31 km), a plain, an island, a river along its course ("Neretva" and
# Jablanica, Konjic or Mostar), a single mountain, a valley; a hill, a peak or a spring hardly more than a village
AREA_KM = {'RGN': 50, 'ADM1': 60, 'ADM2': 60, 'ADM3': 30, 'MTS': 35, 'HLLS': 35, 'PLN': 30, 'PLAT': 30, 'AREA': 25,
           'ISL': 25, 'STM': 60, 'STMI': 15, 'MT': 20, 'VAL': 20, 'DPR': 20}
AREA_SMALL_KM = 10      # any other area: a hill, a peak, a ridge, a locality, a spring
# a river a hundred km long or more is no point ("na Drini": Foča, Višegrad, Zvornik): it covers LONG_RIVER_KM, still no
# place 400 km off ("Lim" is not Vinkovci; the Neretva is the battle's ground by Jablanica, NAMED_AREAS)
LONG_RIVER_KM = 100
LONG_RIVERS = {'Drina', 'Ibar', 'Južna Morava', 'Kupa', 'Lim', 'Una', 'Vrbas', 'Sana', 'Tara', 'Morača', 'Beli Drim',
               'Bregalnica', 'Sutla', 'Треска', 'Stara Drava'}
# the areas a place of death names that GeoNames places nowhere or as something else (a village of the name in Serbia,
# a peak of the name): their point and ground, so "Zelengora" or "Tjentište" beside "Sutjeska" is that battle's place
# and "Jablanica" beside it another battle's, and "Bosiljevo" lies outside Žumberak (37 km from its middle, 20 km
# past its southern edge)
NAMED_AREAS = {'sutjeska': (43.354, 18.692, 35), 'neretva': (43.660, 17.760, 60), 'romanija': (43.850, 18.700, 35),
               'igman': (43.750, 18.250, 20), 'piva': (43.250, 18.830, 35), 'zelengora': (43.370, 18.500, 35),
               'durmitor': (43.130, 19.030, 35), 'grmec': (44.750, 16.330, 35), 'kozara': (44.970, 17.090, 35),
               'vucevo': (43.300, 18.800, 20),      # (the Sutjeska's Vučevo, not the village of Pljevlja GeoNames gives)
               'zumberak': (45.730, 15.450, 25)}    # (the region, not the peak Žumberak GeoNames gives)


@lru_cache(maxsize=1)
def _areas() -> dict:
    import json
    from pathlib import Path
    path = Path(__file__).resolve().parent.parent / 'data-extraction' / 'places' / 'areas.json'
    return json.loads(path.read_text(encoding='utf-8'))['areas'] if path.exists() else {}


def ground(gid) -> float:
    """How far from its point a place may lie inside the resolved place gid: 0 for a settlement"""
    a = _areas().get(str(gid))
    if not a:
        return 0
    if a[1] in ('PCLI', 'PCL'):
        return 500
    return LONG_RIVER_KM if a[2] in LONG_RIVERS else AREA_KM.get(a[1], AREA_SMALL_KM)


def place_words(v: str) -> list[str]:
    return [w for w in re.findall(r'[a-z]+', fold(v)) if w not in PLACE_FILLER]


def same_word(a: str, b: str, spelling: bool = True) -> bool:
    """One word of a place in two cases or two spellings: "Žumberak" and "Žumberku", "Dvor" and "Dvora", "Čačak" and
    "Čačku", "Bosiljevo" and "Bosiljevu"; not "Bar" and "Barilović". spelling: a misspelling too (not "Sutjeska" for
    the region "Štajerska")"""
    if a == b:
        return True
    if min(len(a), len(b)) >= 4 and (a.startswith(b) or b.startswith(a)):
        return True                 # the census cuts its column at 15 letters: "Negdje u zeleng", "MiljevinaBosna"
    if min(len(a), len(b)) < 3 or abs(len(a) - len(b)) > 3:
        return False
    common = len(os.path.commonprefix([a, b]))
    if common >= max(3, min(len(a), len(b)) - 2):
        return True
    import difflib
    return spelling and min(len(a), len(b)) >= 5 and difflib.SequenceMatcher(None, a, b).ratio() >= 0.8


def region(words: list[str]) -> bool:
    return any(len(r.split()) == len(words) and all(same_word(x, y, False) for x, y in zip(r.split(), words))
               for r in REGIONS)


@lru_cache(maxsize=1)
def _resolved() -> tuple[dict, dict]:
    """The resolved places (data-extraction/places/resolved.json): by unit file and folded text, the GeoNames ids; and
    by folded text, how many units' fields resolved it to each place"""
    import resolved_places
    from collections import Counter
    units, votes = {}, {}
    for unit, fields in resolved_places.load()['units'].items():
        d = units.setdefault(unit, {})
        for field in ('death_place', 'birth_place'):
            for text, v in fields.get(field, {}).items():
                gid = v[0] if isinstance(v, list) else v
                d.setdefault(fold(text).strip(), set()).add(gid)
                votes.setdefault(fold(text).strip(), Counter())[gid] += 1
    return units, votes


def _points(text: str, unit: str) -> list[tuple]:
    """Where a place may lie: as the record's own unit's places resolved it (its region decides a name of several
    places), else where most units' places put the name (two fields or more, two in three of them: "Bosiljevo" is by
    Karlovac for four fields and by Ivanić-Grad for two); nothing for a name the units read as several places. The
    resolved places have their slips (Opčine by Trieste put in Montenegro), so two places are told apart only where
    every reading of each lies far from the other's (same_place). Each point is (lat, lon, the ground it covers)"""
    import resolved_places
    key = fold(text).strip()
    if key in NAMED_AREAS:
        return [NAMED_AREAS[key]]
    units, votes = _resolved()
    gids = units.get(unit, {}).get(key)
    if not gids:
        vote = votes.get(key)
        # (not a case after a preposition, which the census's parts resolved as they could: "Kod zagreba" far off)
        if not vote or sum(vote.values()) < 2 or re.match(r'(?:kod|u|na|pri|blizu|iznad|ispod|pod)\s', key):
            return []
        gid, n = vote.most_common(1)[0]
        if n * 3 < sum(vote.values()) * 2:
            return []
        gids = {gid}
    points = [(*p[:2], ground(g)) for g, p in ((g, resolved_places.coords(g)) for g in sorted(gids)) if p]
    # (a unit whose birthplaces and places of death read one name as two places: neither)
    return [] if any(km(points[0], p) > 5 for p in points[1:]) else points


def points_of(v: str, unit: str = '') -> list[tuple]:
    """Where a place may lie (_points): the place as written, in the nominative, a part of it from the last, its
    municipality ("Ozren, Tjentište" is by Tjentište, not on the Ozren of Doboj; not a region's point: "Lipovac
    (Srem)"), or its first words where the rest is the scan's or cut off ("Bosiljevo slove")"""
    parts = [p.strip() for p in re.split(r'[,()]', v or '') if p.strip()]
    words = parts[0].split() if parts else []
    heads = [' '.join(words[:n]) for n in range(len(words) - 1, 0, -1)
             if place_words(words[n - 1]) and words[n - 1][0].isupper()]
    parts = [p for p in reversed(parts) if not region(place_words(p))]
    for text in [v, death_place_of(v)] + parts + heads:
        got = text and _points(text, unit)
        if got:
            return got
    return []


def nearest(a: str, b: str, unit: str = '') -> float | None:
    """How far apart two places lie at the nearest of their readings; None where one can't be put on the map"""
    pa, pb = points_of(a, unit), points_of(b, unit)
    return min(km(x, y) for x in pa for y in pb) if pa and pb else None


def beyond(a: str, b: str, unit: str = '') -> float | None:
    """How far two places lie apart beyond what one place may span, at the nearest of their readings: the distance less
    NEAR_KM or the ground the larger of them covers (an area, ground()); 0 or less where one may lie in the other or
    beside it; None where one can't be put on the map"""
    pa, pb = points_of(a, unit), points_of(b, unit)
    if not (pa and pb):
        return None
    return min(km(x, y) - max(NEAR_KM, x[2], y[2]) for x in pa for y in pb)


def km(a, b) -> float:
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


def words_match(wa: list, wb: list) -> bool:
    import difflib                  # (and "Bela Krajina" and "Belokrajina", "Zelen gora" and "Zelengora")
    return bool(wa and wb and (any(same_word(x, y) for x in wa for y in wb)
                               or difflib.SequenceMatcher(None, ''.join(wa), ''.join(wb)).ratio() >= 0.85))


def one_place(a: str, b: str, unit: str = '') -> bool:
    """Two places of death that name one place: a word of one is a word of the other in another case or spelling ("Šid"
    and "Sid", "Crnac" and "u s. Crnac — Slavonija", "Šujica" and "Šujica, Livno", "Žumberak" and "u Žumberku"), or a
    village and its town a few km apart (the resolved places, NEAR_KM); not an area and a place in it, which the card
    names each in its own words ("Kozara" is not Bosanska Dubica)"""
    if words_match(place_words(a), place_words(b)):
        return True
    pa, pb = points_of(a, unit), points_of(b, unit)
    return any(km(x, y) <= NEAR_KM for x in pa for y in pb if not x[2] and not y[2])


def same_place(a: str, b: str, unit: str = '') -> bool:
    """Two places of death that don't say otherwise: unless both lie where the resolved places put them, further apart
    than NEAR_KM and than the ground an area among them covers (beyond: "Kozara" and Bosanska Dubica at its foot,
    "Neretva" and Konjic, "Sutjeska" and Miljevina say the same), and no word of one is a word of the other, and neither
    is a region or a land ("Srem" beside "Ilinci"). A place the site can't put on the map says nothing against another:
    the census's column, cut at 15 letters and often misspelt ("Podrav slatina", "Lukovo kod bolj"), or a village of a
    name several bear. "Žumberak" and "Bosiljevo slove" are two places (Bosiljevo lies 37 km from Žumberak's middle);
    so are "Neretva" and "Sutjeska", two battles 80 km apart"""
    wa, wb = place_words(a), place_words(b)
    if not wa or not wb or region(wa) or region(wb) or words_match(wa, wb):
        return True
    d = beyond(a, b, unit)
    return d is None or d <= 0


def date_parts(v: str):
    """(year, month, (first day, last day)) of a date in the stored form ("05.03.1943", "03-08.06.1943", "06.1943",
    "1943"); a date printed otherwise ("krajem 1942") gives its year alone; None without a year"""
    v = (v or '').strip()
    m = re.fullmatch(r'(?:(\d\d)(?:[-/](\d\d))?\.)?(\d\d)\.(\d{4})', v)
    if m:
        days = (int(m[1]), int(m[2] or m[1])) if m[1] else None
        return int(m[4]), int(m[3]), days
    m = re.search(r'(?<!\d)(1[89]\d\d)(?!\d)', v)
    return (int(m[1]), None, None) if m else None


def precision(d) -> int:
    return 0 if not d else 3 if d[2] else 2 if d[1] else 1


def dates_differ(a, b) -> bool:
    if not a or not b:
        return False
    if a[0] != b[0]:
        return True
    if a[1] and b[1] and a[1] != b[1]:
        return True
    return bool(a[2] and b[2] and (a[2][1] < b[2][0] or b[2][1] < a[2][0]))


def since_in_unit(s: dict) -> str:
    """When a record's entries say he came to the unit ("u brigadi od juna 1943": "1943-06"), for the card's order of his units"""
    entries = [s] + [o for o in s.get('other_sources', ()) if not o.get('unit_file') and not o.get('ref_book')]
    for e in entries:
        for step in read_entry(e.get('additional_info') or ''):
            if step.get('k') == 'unit' and step.get('d'):
                return step['d']
    return ''


def misprinted_year(a, b) -> bool:
    """The same day and month, one in the war and the other long after it: the misprint "poginuo 4. 6. 1963", no other death"""
    return bool(a and b and a[1:] == b[1:] and a[2] and min(a[0], b[0]) <= 1945 and max(a[0], b[0]) > 1950)


def death_place_of(v: str) -> str:
    if not v:
        return ''
    import resolved_places
    v = structured.tidy_death_place(structured.fix_place(v))
    return resolved_places.case_nominative(v) or v


def entry_facts(e: dict, code: int, ex) -> dict:
    """An entry's birth year and day and its death, read from its text by the unit's rules"""
    if e.get('pdf_file') in structured.NAME_LISTS | structured.ROSTERS or structured.CENSUS in (e.get('source_url') or ''):
        return {}
    text = e.get('additional_info') or ''
    if structured.PARTIZANKE in (e.get('source_url') or ''):
        text = structured.her_own_deaths(text)
    out = {}
    year = extract_birth_info(text)[1]
    if year:
        out['birth_year'] = year
        b = born_phrase(text, year)
        if b and b[2][1]:
            out['birth_date'] = day_form(b[2])
    got = ex.extract(text, code, read=not structured.parser_set(code, e)) if text else {}
    if got.get('death_date'):
        out['death_date'] = date_form(got['death_date'])
        out['death_place'] = death_place_of(got.get('death_place') or '')
    return out


def record_facts(rec: dict) -> dict:
    """A linked record's own fields (not those it borrowed, perhaps from this very record)"""
    lent = borrowed(rec)
    out = {}
    if rec.get('birth_year') and 'birth_year' not in lent:
        out['birth_year'] = rec['birth_year'][:4]
        if rec.get('birth_date'):
            out['birth_date'] = rec['birth_date']
    if rec.get('death_date') and 'death_date' not in lent:
        out['death_date'] = rec['death_date']
        out['death_place'] = rec.get('death_place') if 'death_place' not in lent else ''
    return out


def day_form(d: tuple) -> str:
    y, m, day = d
    return f'{day:02d}.{m:02d}.{y}' if m and day else f'{m:02d}.{y}' if m else str(y)


_OWN_IDS: dict = {}


def own_entry_ids(sid: str) -> set:
    """A record of Borci drugih jedinica's entries by their books' ids (data-extraction/ostali_borci_ids.json)"""
    if not _OWN_IDS:
        import json
        from pathlib import Path
        path = Path(__file__).resolve().parent.parent / 'data-extraction' / 'ostali_borci_ids.json'
        for entry, rec in json.loads(path.read_text(encoding='utf-8')).items():
            _OWN_IDS.setdefault(rec, set()).add(entry)
        _OWN_IDS.setdefault('', set())
    return _OWN_IDS.get(sid, set())


def facts_of(e: dict, code: int, ex) -> dict:
    """An entry's facts: a census or column book's columns, else its text read by the unit's rules"""
    col = column_facts(e)
    return entry_facts(e, code, ex) if col is None else col


def own_facts(s: dict, code: int, ex) -> dict:
    """The record's own entry's facts; in Borci drugih jedinica its entry may be a column book's, whose id the record
    doesn't carry"""
    if code in OSTALI_CODES and structured.CENSUS not in (s.get('source_url') or ''):
        merged = {o.get('soldier_id') for o in s.get('other_sources', ())}
        for eid in sorted(own_entry_ids((s.get('former_ids') or [s['soldier_id']])[0]) - merged):
            if column_entry(eid)[1]:
                return column_facts({'soldier_id': eid}) or {}
    return facts_of({k: s.get(k) for k in ('soldier_id', 'additional_info', 'pdf_file', 'source_url')}, code, ex)


def sources(s: dict, by_id: dict, ex, own: bool = False) -> list[dict]:
    """The facts of each of the record's other entries: the unit's other books, the same man's records in other units
    and their books, and the census's and the column books' columns (their death; not the other books across units);
    own: the record's own entry first"""
    code = structured.read_code(s, int(s['soldier_id'][:4]))
    out = [own_facts(s, code, ex)] if own else []
    for o in s.get('other_sources', ()):
        oid = o.get('soldier_id') or ''
        if o.get('ref_book') == 'porodicna-arhiva':
            # a family's account referenced on the record where no correction set the fields from it: its death after
            # "ili", the row marked as the family's (the user, 2026-11-23, Dejanović Dušan: "keep the exact date, then
            # 1943 next to it with house"); where a family's correction set them, they stand alone (variants)
            f = {k: v for k, v in entry_facts(o, 122, ex).items() if k in ('death_date', 'death_place')}
            if f:
                out.append({**f, 'family': True})
            continue
        if o.get('ref_book'):
            col = column_facts(o)
            if col:
                out.append(col)
        elif o.get('unit_file') and oid in by_id:
            out.append(record_facts(by_id[oid][1]))
        else:
            # an entry by its own unit's rules (a linked record's merged entry, 0001200318 in the Druga proleterska's
            # record, is the Prva proleterska's: the Druga proleterska's parser sets its fields and reads none); in Borci
            # drugih jedinica every entry is a book across units', read by 122's rules as its fields are
            out.append(facts_of(o, code if code in OSTALI_CODES else int((oid or s['soldier_id'])[:4]), ex))
    return out


def plausible_birth(year: int, s: dict) -> bool:
    died = date_parts(s.get('death_date') or '')
    # 1936: the youngest the entries print (a child with her family in the 5. proleterska); "u NOB od ;1941" read as a birth is none
    return 1850 <= year <= 1936 and not (died and year >= died[0])


# a correction that gives a family's report ("Family (B. Batalo, 2026-11-19) names him ...", "Form 2026-11-19 (a
# great-nephew ...)", "Visitor form", "the family (B. Batalo)"): its values win on the card, alone: what the books say
# otherwise stays in their references (the user's rule of 2026-11-21, which took back the "ili" of 2026-11-19 for a
# family's report); a correction that mends a reading doesn't make the misreading another version
FAMILY_REASON = re.compile(r"\bfamil(?:y|ies)(?:'s)?\s*(?:\(|biography|report|letter|papers|says|said|sent|wrote|names)|"
                           r'\b(?:visitor\s+)?form\s+20\d\d-\d\d-\d\d|\bvisitor\s+form\b|'
                           r'\bgrand(?:son|daughter|child)\b|\bgreat-(?:nephew|niece|grand\w+)\b', re.I)
# (not "the Zakrajšek family above it", "a Livno family", "the family nickname": a book's words, no family's report)
# a family's own report, not a neighbour's or a reader's form: the card marks the rows it set (the user's choice of
# 2026-11-23, `family_fields`)
FAMILY_ONLY = re.compile(r"\bfamil(?:y|ies)(?:'s)?\s*(?:\(|biography|report|letter|papers|says|said|sent|wrote|names)|"
                         r'\bgrand(?:son|daughter|child)\b|\bgreat-(?:nephew|niece|grand\w+)\b', re.I)
# the fields each card row shows: only these are marked
MARKED_FIELDS = {'fathers_name', 'middle_name', 'mothers_name', 'birth_year', 'birth_date', 'birth_place', 'ethnicity',
                 'occupation', 'unit_detail', 'rank', 'party', 'death_type', 'death_date', 'death_place'}


def variants(s: dict, by_id: dict, ex, family: set = frozenset(), fixed: set = frozenset()) -> dict:
    """The birth years and the deaths the record's other books, linked records, the census and the column books give
    otherwise. family: the fields a family's correction set on the record; fixed: those other corrections set. The
    record's own entry is one book among the others in Borci drugih jedinica (the census's columns may have given its
    fields), and in a unit's record where a family's correction set the field; a man Borci drugih jedinica gave his unit
    is one of its records here (structured.read_code)"""
    code = structured.read_code(s, int(s['soldier_id'][:4]))
    if code in OSTALI_CODES and code != 122:
        return {}                   # the census's parts: one entry each, its columns the fields
    own_death = (code == 122 or bool(family & set(DEATH_FIELDS))) and not (fixed - family) & set(DEATH_FIELDS)
    own_birth = (code == 122 or 'birth_year' in family) and 'birth_year' not in fixed - family
    facts = sources(s, by_id, ex, own=own_death or own_birth)
    own = facts[0] if own_death or own_birth else {}
    out = {}
    year = (s.get('birth_year') or '')[:4]
    born, seen = [], {year}
    # the census's years after the books', so a book's day of the same year is the one shown ("08.05.1923", not "1923")
    for f in sorted(facts, key=lambda f: bool(f.get('census_birth'))):
        if f is own and not own_birth:
            continue
        # the census's year only beside a year: where a book prints the day, the day stands alone (the user, 2026-11-23)
        if f.get('census_birth') and s.get('birth_date'):
            continue
        y = (f.get('birth_year') or '')[:4]
        if y and y not in seen and year and plausible_birth(int(y), s):
            seen.add(y)
            born.append(f.get('birth_date') or y)
    # a year a correction names beside the record's (`born_also`): a book across units that prints another year gives no
    # "ili" by itself (they only fill); Butorajac Antona Nikola 0060000282, "1921 ili 1912" by Duga Resa's list (the
    # user, 2026-12-01: "yes, show 1921 ili 1912")
    for y in s.get('born_also') or ():
        y = str(y)
        if y[:4] not in seen:
            seen.add(y[:4])
            born.append(y)
    # a field a family's report set shows the family's value alone, the books' in their references as printed (the user's
    # rule of 2026-11-21, after Ivanović Špiro's "1976 ili 1984": it replaces the "ili" of 2026-11-19 for a family's
    # report; books that disagree with each other, no family speaking, keep their "ili")
    if born and not {'birth_year', 'birth_date'} & family:
        out['born'] = born
    deaths = []
    unit = BRIGADE_CONFIGS[code]['json_file'] if code in BRIGADE_CONFIGS else ''
    mine = date_parts(s.get('death_date') or '')
    here = s.get('death_place') or ''
    lent = not no_death_lent(s)
    for f in facts:
        if (f is own and not own_death) or (f.get('columns') and not lent):
            continue
        theirs = date_parts(f.get('death_date') or '')
        place = f.get('death_place') or ''
        other_day = dates_differ(mine, theirs) and not misprinted_year(mine, theirs)
        # another place, in the same year too (the user's rule of 2026-11-19): where the record names a place
        other_place = bool(place and here and not same_place(here, place, unit))
        if not (other_day or other_place):
            continue
        d = {'date': f['death_date']} if f.get('death_date') else {}
        if f.get('family'):
            d['family'] = True
        if place:
            # the record's own spelling where the two name one place, so the card can say it once
            d['place'] = here if here and one_place(here, place, unit) else place
        # two books that agree with each other ("08.1944" and "10.08.1944", "Bosiljevo" and "u Bosiljevu"): one, the
        # day where one gives it
        like = next((x for x in deaths if not dates_differ(date_parts(x.get('date', '')), theirs)
                     and same_place(x.get('place', ''), place, unit)), None)
        if like is None:
            deaths.append(d)
            continue
        if precision(theirs) > precision(date_parts(like.get('date', ''))):
            like['date'] = d['date']
        if 'place' in d and 'place' not in like:
            like['place'] = d['place']
        if d.get('family'):
            like['family'] = True
    if deaths and not family & set(DEATH_FIELDS):
        out['death'] = deaths
    return out


def apply(soldiers: list[dict], by_id: dict, manual: dict | None = None, family: dict | None = None) -> dict:
    """Set each record's birth_date and variants (rebuilt on every run); counts. manual: soldier_id -> the fields
    corrections set; family: those a family's correction set (FAMILY_REASON)"""
    ex = structured.get_extractor()
    manual, family = manual or {}, family or {}
    counts = {'birth_date': 0, 'born': 0, 'death': 0}
    for s in soldiers:
        sid = s['soldier_id']
        # a day a family's report sets stays (his own papers: Radenković Živan's autobiography, 2026-11-20); the day
        # older corrections set (units 2 and 7, "31. 7. 1907.") is still read again from the entries; so does a day set by
        # hand on a record of 122 or a census part (manual_fields, scripts/patch_record.py): Benić Antun's 19. 5. 1924 from
        # the parish register and Črv Ivan's 15. 2. 1915 from his grandson had been dropped on every run (05, 2026-11-25)
        if 'birth_date' not in family.get(sid, ()) and 'birth_date' not in (s.get('manual_fields') or ()):
            s.pop('birth_date', None)
        s.pop('variants', None)
        day = None if s.get('birth_date') else birth_day(s)
        if day:
            s['birth_date'] = day_form(day[3])
            counts['birth_date'] += 1
        v = variants(s, by_id, ex, set(family.get(sid, ())), set(manual.get(sid, ())))
        if v:
            s['variants'] = v
            for k in v:
                counts[k] += 1
    return counts
