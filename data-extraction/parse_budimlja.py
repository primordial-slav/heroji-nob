"""
*Будимља* (Радомир П. Губеринић; Библиотека "Хронике села"; Poreklo library, doc 00000075), a book across units, on
Budimlja by Berane. Its "Рекапитулација погибија" (scan pp. 232-234, book pp. 230-232) gives every man of the village
who died in 1941-1945 by the side he died on, the surname first, the given name, the father's possessive, the years
and where: "5. Бабовић Милован Милијин (1923–1943), пог. у Србији (III цр. бриг.)". Taken: "II – Погибије у борби
против окупатора прије раскола" (the uprising of July 1941, 4) and "III – Погибије под заставом КПЈ и Тита" (23).
Section IV, the dead on the Chetniks' side, and the civil war in Spain before it are not taken.

Output: data-extraction/poreklo/budimlja-entries.json (IDs 9137xxxxxx: section II 1-4, section III from 101).
Usage: python data-extraction/parse_budimlja.py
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

BOOK = 'budimlja.json'
OUT = HERE / 'poreklo' / 'budimlja-entries.json'
PREFIX = '9137'
OFFSET = 2
TITLE = 'Budimlja'
VILLAGE = 'Budimlja, Berane'
II = 'Pogibije u borbi protiv okupatora prije raskola (1941)'
III = 'Pogibije pod zastavom KPJ i Tita'
CU, CL = L.CU, L.CL
ROMAN = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6, 'VII': 7, 'VIII': 8}
LOOK = str.maketrans({'У': 'V', 'Ш': 'III', 'Ј': 'I', 'Г': 'I', '1': 'I', 'І': 'I', '!': 'I', 'Х': 'X'})


def brigade(t):
    """the Montenegrin brigade in brackets: "(III цр. бриг.)", "(1У цр. бриг.)" is the IV, "(УП бриг.)" the VII"""
    m = re.search(r'\(([^()]{1,6}?)\s*(?:цр\.\s*)?бриг', t)
    if not m:
        return ''
    r = m.group(1).replace(' ', '').translate(LOOK).replace('IIII', 'III')
    r = r.replace('VII', 'VII').replace('IV', 'IV')
    n = ROMAN.get(r) or ROMAN.get(r.replace('P', 'II').replace('П', 'II'))
    if not n and r.startswith('V') and r[1:] in ('П', 'P', 'II'):
        n = 7
    return f'{n}. crnogorska brigada' if n else ''


def main():
    V.corpus()
    book = load(BOOK)
    sec, rows = None, {'II': [], 'III': []}
    for page in (232, 233, 234):
        for l in page_lines(book, page)[0]:
            t = l.text.strip()
            if 'прије' in t and 'раскола' in t or t.startswith('И –') and 'Погибије у борби' in t:
                sec = 'II'
                continue
            if 'заставом КПЈ' in t:
                sec = 'III'
                continue
            if 'на страни четника' in t or t.startswith('Тачно мјесто'):
                sec = None
                continue
            if sec and not re.fullmatch(r'(19[34]\d\.? године|\d{1,3})', t):
                rows[sec].append((page, t))
    entries = []
    for key, base, title in (('II', 0, II), ('III', 100, III)):
        items, page_of = {}, {}
        last = None
        for page, t in rows[key]:
            m = re.match(r'^[,.]?\s*(\d{1,2})\s*\.\s*(.*)$', t)
            if m:
                last = int(m.group(1))
                items[last] = m.group(2)
                page_of[last] = page
            elif last is not None:
                items[last] += ' ' + t
        for n in sorted(items):
            t = re.sub(r'\bЈ (?=[а-я])', 'Ј', items[n]).replace("'Бураншовић", 'Ђурашковић').replace('Милоњии', 'Милоњин')
            t = t.replace("'Гомо", 'Томо').replace("'Бура", 'Ђура').replace('Бураншовић', 'Ђурашковић') \
                .replace('Бурашковић', 'Ђурашковић').replace("'Борђијев", 'Ђорђијев').replace('Т омов', 'Томов')
            m = re.match(rf'^([{CU}][{CL}]+)\s+([{CU}][{CL}]+)\s+([{CU}][{CL}]+)\s*\((\d{{4}})\D+?(?:\d{{1,2}}\.\s*\S+\s*)?(19[34]\d)\)\s*,?\s*(.*)$', t)
            if not m:
                print('UNREAD', key, n, t)
                continue
            p = {'last': V.name_word(m.group(1)), 'given': V.given_word(m.group(2)), 'father': L.read(m.group(3)), 'nick': ''}
            rest = L.read(m.group(6)).strip(' .')
            unit = brigade(m.group(6))
            place = re.sub(r'^(?:pog\.|ranjen, umro)\s*', '', rest)
            place = re.sub(r'\s*\(.*$', '', place).strip(' ,.')
            place = re.sub(r'^u ustanku\s+', '', place)
            place = re.sub(r'^(?:u|na|kod|više)\s+', '', place)
            place = re.split(r'\s+u odbr', place)[0]
            if place[:1].islower():
                place = ''
            info = f"{title}: {p['last']} {p['given']} {p['father']} ({m.group(4)}–{m.group(5)}), {rest}."
            e = L.entry(f'{PREFIX}{base + n:06d}', p, book=book, page=page_of[n], offset=OFFSET, title=TITLE, list_title=title,
                        born_in=VILLAGE, info=info, birth=m.group(4), death_year=m.group(5),
                        death_place=place if len(place) < 40 else '', fell=True,
                        death_type='umro' if 'umro' in rest else 'poginuo', units=V.units_of(unit) if unit else ())
            entries.append(e)
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name)
    for e in entries:
        print(f"  {e['soldier_id']} {e['name']} | {e['birth_year']}-{e['death_year']} {e.get('death_place', '')} {e['units']} | {e['additional_info'][:100]}")


if __name__ == '__main__':
    main()
