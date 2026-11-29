"""
*Ljubinje i Popovo Polje 1941-1945.* (Poreklo library, doc 00001567), a book across units: its list "Poginuli borci
1941-1945. godine" (scan pp. 347-361, book pp. 355-369), by the municipalities of the old Ljubinje district, Bobani,
Popovo Polje, Ljubinje and Ravno, one man a line or two, Latin: "Obradović Sava, Sedlari, poginuo 15. V 1944, Stepen,
kom. bataljona;" the surname, the given name, his village, when and where he fell (or was hanged), his duty.

Every man of the list is a fighter (its title); a man the book names "obješen" was hanged by the enemy as a fighter.

Output: data-extraction/poreklo/ljubinje-entries.json (IDs 9144xxxxxx, in the list's order).
Usage: python data-extraction/parse_ljubinje.py [--sample N]
"""
from __future__ import annotations

import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'scripts'))
import _karlovac_lists as kl  # noqa: E402
import _village_books as V  # noqa: E402
import parse_ofanziva_1942 as ofz  # noqa: E402
from poreklo_text import load, page_lines, viewer_url  # noqa: E402

BOOK = 'ljubinje.json'
OUT = HERE / 'poreklo' / 'ljubinje-entries.json'
PREFIX = '9144'
OFFSET = -8                                  # scan page minus the book's page
TITLE = 'Ljubinje i Popovo Polje 1941-1945.'
LIST = 'Poginuli borci 1941-1945. godine'
PAGES = range(347, 362)
U, L = 'A-ZČĆŽŠĐ', 'a-zčćžšđ'
LATIN = str.maketrans('аеорсухАВЕКМНОРСТХтј', 'aeopcyxABEKMHOPCTXtj')
FIXES = [(r'\bВиго\b|\bBuro\b|\bB[иu][гr]o\b', 'Đuro'), (r'Бaja:', 'Baja'), (r"l'ecelj", 'Pecelj'),
         (r',\s*-(?=[A-Z])', ', '), (r',:', ','), (r'poginuno', 'poginuo'),(r'\bDC\)|\bD6\b', 'Do'), (r'\.lovo\b', 'Jovo'), (r"'I'ubić", 'Tubić'),
         (r"Bakotic'", 'Bakotić'), (r'\bIIrasno\b', 'Hrasno'), (r'\b111\b', 'III'), (r'\bvm\b', 'VIII'), (r'VII\]', 'VIII'),
         (r'(?<=\d\. )Х\b', 'X'), (r'Pcdalo', 'Pedalo'), (r'Scdlari', 'Sedlari'), (r'Pržinc', 'Pržine'),
         (r'Ziemljc', 'Zemlje'), (r'Krcšcvo', 'Kreševo'), (r'Cicrina', 'Cerina'), (r'Žeguija', 'Žegulja'),
         (r"Kovilja'ća", 'Koviljača'), (r'Nicdar', 'Niedar'), (r'Dvrsnica', 'Dvrsnica'), (r'Cihorić\. M\.', 'Čihorić M.')]
HEAD = re.compile(r'POGINULI BORCI .*?(?:GODINE|GOD\.)\s*[–—·\s-]*([A-ZČĆŽŠĐ ]+)$')
ENTRY = re.compile(rf"^([{U}][{L}]+(?:-[{U}][{L}]+)?)\s+(?:([{U}])\.\s+)?([{U}][{L}]+),\s*([{U}{L}][{L}]+(?:\s+[{U}][{L}]+)?),+\s*"
                   rf"(poginuo|poginula|obješen|obješena|umro|umrla|strijeljan|nestao|ubijen)\s+(.*)$")
START = re.compile(r"^\S+\s+(?:\S\.\s+)?\S+,\s*[^,]+,+\s*(?:pogin|obješ|umr|strijelj|nesta|ubij)")
MUNICIPALITY = {'BOBANI': 'Bobani', 'POPOVO POLJE': 'Popovo', 'LJUBINJE': 'Ljubinje', 'RAVNO': 'Ravno'}
ROMAN = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6, 'VII': 7, 'VIII': 8, 'IX': 9, 'X': 10, 'XI': 11, 'XII': 12}


def clean(t: str) -> str:
    t = t.translate(LATIN)
    for a, b in FIXES:
        t = re.sub(a, b, t)
    return t.replace(',,', ',').replace(",'", ', ').replace(',poginuo', ', poginuo')


def raw(book: dict) -> list[tuple[int, str, str]]:
    """(page, municipality, text) of each entry, its lines joined"""
    out, muni, cur = [], '', None
    for p in PAGES:
        for ln in page_lines(book, p)[0]:
            t = clean(ln.text.strip())
            if re.fullmatch(r'\d{3}|24 Ljubinje.*', t):
                continue
            h = HEAD.search(t)
            if h:
                muni = MUNICIPALITY[h.group(1).strip()]
                continue
            if not muni:
                continue
            if cur is None or START.match(t):
                cur = [p, muni, t]
                out.append(cur)
            elif re.search(r'[—–-]$', cur[2]) and re.match(rf'[{L}]', t):
                cur[2] = re.sub(r'\s*[—–-]$', '', cur[2]) + t
            else:
                cur[2] += ' ' + t
    return [tuple(x) for x in out]


def main():
    ofz.corpus()
    book = load(BOOK)
    entries, counts = [], Counter()
    for no, (page, muni, text) in enumerate(raw(book), 1):
        text = re.sub(r'\s*[;:.]+\s*:?$', '', text).strip()
        m = ENTRY.match(text)
        if not m:
            print('UNREAD', page, text)
            counts['unread'] += 1
            continue
        sur, init, given, village, verb, rest = m.groups()
        last = '-'.join(kl.spelled(w, 'last') for w in sur.split('-'))
        first = kl.spelled(given, 'first')
        parts = [x.strip(" '-") for x in re.split(r'[,;]', rest)]
        when = re.sub(r'\bll\b', '11', parts[0].replace('П', 'II'))
        when = re.sub(r'(?<=\d)\s+(?=[IVX1]+\s+19)', '. ', when)                    # "18 X 1943"
        when = re.sub(r'(?<=\. )(1{1,3})(?= 19)', lambda m: 'I' * len(m.group(1)), when)   # the Roman months read as 1, 11
        when = re.sub(r'^(?:u\s+)?(?:maju)\s+', 'V ', when)
        place = ', '.join(parts[1:-1]) if len(parts) > 2 else ''
        duty = parts[-1] if len(parts) > 1 else ''
        dm = re.match(r'"?(?:(\d{1,2})\.\s*)?(?:([IVX]+)\s+)?(19\d\d)$', when)
        year = dm.group(3) if dm else ''
        date = f'{year}-{ROMAN[dm.group(2)]:02d}-{int(dm.group(1)):02d}' if dm and dm.group(1) and dm.group(2) in ROMAN else ''
        f = f' {init}.' if init else ''
        info = f'{LIST}: {sur}{f} {given}, {village}, {verb} {rest}.'
        e = {'soldier_id': f'{PREFIX}{no:06d}', 'name': ' '.join(x for x in (last, init or '', first) if x),
             'last_name': last, 'also': [], 'first_name': first, 'nick': '', 'fathers_name': init or '',
             'birth_year': '', 'born_in': f'{village}, {muni}' if village[0].isupper() else muni, 'death_year': year, 'survived': False,
             'units': V.units_of(text), 'additional_info': info, 'list': LIST, 'book_title': TITLE,
             'source_url': viewer_url(book, page), 'source_page': page - OFFSET}
        if date:
            e['death_date'] = date
        if place:
            e['death_place'] = place
        e['death_type'] = 'umro' if verb.startswith('umr') else 'nestao' if verb.startswith('nesta') else \
            'ubijen' if verb.startswith(('obješ', 'strijelj', 'ubij')) else 'poginuo'
        entries.append(e)
        counts[muni] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    if '--sample' in sys.argv:
        random.seed(4)
        for e in random.sample(entries, min(int(sys.argv[sys.argv.index('--sample') + 1]), len(entries))):
            print(f"  {e['name']} | {e['born_in']} † {e.get('death_date', e['death_year'])} {e.get('death_place', '')!r} "
                  f"| {e['additional_info'][:120]}")


if __name__ == '__main__':
    main()
