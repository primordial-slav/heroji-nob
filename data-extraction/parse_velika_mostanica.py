"""
*Велика Моштаница* (Духомир Цветковић; Библиотека "Хроника села" 42; Poreklo library, doc 00000370), a book across
units: the village's first fighters of 1941 (scan p. 168, book p. 166), eight who joined the Ostružnica company in
October 1941 and four who went to the 4th company of the 2nd Posavina battalion later ("1. Табаковић М. Живојин"),
and "Пали борци - мештани Велике Моштанице од 1941. – 1945. године" (scan pp. 187-189, book pp. 185-187), 57 names
with the years of birth and death, the first given in words ("1. Костадиновић Л. Негослав, рођен 1922. - погинуо 1941.
године"), the rest in figures. A first fighter in the list of the fallen is one entry; Tabaković Ž. Bogoljub, "the
only first fighter of Velika Moštanica who survived" (p. 168), survived. The nine men of the village killed near
Lapovo in April 1941, "in the first battles against the Germans", fell in the April war and are not taken.

Output: data-extraction/poreklo/velika-mostanica-entries.json (IDs 9129xxxxxx: the fallen by their number, the
first fighters not among them from 9129000101).
Usage: python data-extraction/parse_velika_mostanica.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _poreklo_lists as L  # noqa: E402
import _village_books as V  # noqa: E402
from poreklo_text import load, page_lines  # noqa: E402

BOOK = 'mostanica.json'
OUT = HERE / 'poreklo' / 'velika-mostanica-entries.json'
PREFIX = '9129'
OFFSET = 2
TITLE = 'Velika Moštanica'
VILLAGE = 'Velika Moštanica, Čukarica'
FALLEN = 'Pali borci - meštani Velike Moštanice od 1941. – 1945. godine'
FIRST = 'Prvoborci iz Velike Moštanice'
# the OCR's names past the fixes, read from the first fighters' list and the bios (p. 168-172)
READ = {6: ('Šarčević', 'S', 'Ljubisav'), 33: ('Vlajković', '', 'Đorđe'), 44: ('Maksimović', '', 'Milutin')}
# a first fighter whose entry among the fallen the names alone don't tie: Kostadinović Nj. Negosav, killed in 1941
# (his bio, p. 175, "Negosav je sa još dva poginula partizana"), is no. 1, "Kostadinović L. Negoslav", 1922-1941
JOIN = {('Kostadinović', 'Negosav'): 1}


def lines(book, page, start=None, stop=None):
    out, on = [], start is None
    for l in page_lines(book, page)[0]:
        t = l.text.strip()
        if start and start in t:
            on = True
            continue
        if stop and stop in t:
            break
        if on and not re.fullmatch(r'\d{1,3}', t):
            out.append(t)
    return out


def main():
    V.corpus()
    book = load(BOOK)
    fallen = {}
    for page, start in ((187, 'Пали борци'), (188, None), (189, None)):
        got = L.items(lines(book, page, start, 'У центру села'), first=1)
        for n, t in got.items():
            fallen[n] = (page, t)
    entries = []
    for n in sorted(fallen):
        page, t = fallen[n]
        p = L.person(t)
        if n in READ:
            p = dict(p or {'nick': '', 'rest': t, 'years': re.findall(r'1[89]\d\d', t)})
            p['last'], p['father'], p['given'] = READ[n]
        if not p:
            print('UNREAD', n, t)
            continue
        years = p['years'] or re.findall(r'1[89]\d\d', t)
        born, died = (years + ['', ''])[:2]
        if len(years) == 1:
            born, died = '', years[0]
        f = f" {p['father']}." if p['father'] else ''
        info = f"{FALLEN}: {p['last']}{f} {p['given']}, rođen {born}, poginuo {died}."
        e = L.entry(f'{PREFIX}{n:06d}', p, book=book, page=page, offset=OFFSET, title=TITLE, list_title=FALLEN,
                    born_in=VILLAGE, info=info, birth=born, death_year=died, fell=True, death_type='poginuo')
        twin = next((x for x in entries if (x['last_name'], x['fathers_name'], x['first_name'], x['birth_year'])
                     == (e['last_name'], e['fathers_name'], e['first_name'], e['birth_year'])), None)
        if twin:            # the list prints him twice (no. 10 and no. 32, Kostadinović D. Milan, 1913, "1944" and "1945")
            twin['additional_info'] += f" (Ponovo pod br. {n}: {info.split(': ', 1)[1]})"
            continue
        entries.append(e)
    # the first fighters
    first = L.items(lines(book, 168, 'и то:', 'Касније'), 1)
    later = L.items(lines(book, 168, 'добровољца:', 'Табаковић Живојин'), 1)
    extra = 100
    for group, got in (('u Ostružničkoj četi od oktobra 1941', first), ('u 4. četi 2. posavskog bataljona', later)):
        for n, t in got.items():
            p = L.person(t)
            if not p:
                print('UNREAD first', n, t)
                continue
            f = f" {p['father']}." if p['father'] else ''
            nick = f" - {p['nick']}" if p['nick'] else ''
            line = f"{FIRST} ({group}): {p['last']}{f} {p['given']}{nick}."
            cands = [e for e in entries if e['soldier_id'] < f'{PREFIX}000100'
                     and L.same(e['last_name'], p['last']) and L.same(e['first_name'], p['given'])
                     and (not p['father'] or not e['fathers_name'] or L.same(e['fathers_name'], p['father'])
                          or {e['fathers_name'], p['father']} == {'Lj', 'Nj'})]
            exact = [e for e in cands if (e['last_name'], e['first_name']) == (p['last'], p['given'])]
            e = exact[0] if len(exact) == 1 else cands[0] if len(cands) == 1 else None
            if (p['last'], p['given']) in JOIN:
                e = next(x for x in entries if x['soldier_id'] == f"{PREFIX}{JOIN[(p['last'], p['given'])]:06d}")
            if e:
                e['additional_info'] = line + ' ' + e['additional_info']
                if p['nick'] and not e['nick']:
                    e['nick'] = p['nick']
                if p['father'] and not e['fathers_name']:
                    e['fathers_name'] = p['father']
                    e['name'] = f"{e['last_name']} {p['father']} {e['first_name']}"
                continue
            extra += 1
            alive = (p['last'], p['given']) == ('Tabaković', 'Bogoljub')
            info = line + (' Jedini preživeli prvoborac iz Velike Moštanice.' if alive else '')
            entries.append(L.entry(f'{PREFIX}{extra:06d}', p, book=book, page=168, offset=OFFSET, title=TITLE,
                                   list_title=FIRST, born_in=VILLAGE, info=info, survived=alive))
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name)
    for e in entries:
        print(f"  {e['soldier_id']} {e['name']} | {e['birth_year']}-{e['death_year']} | {e['additional_info'][:110]}")


if __name__ == '__main__':
    main()
