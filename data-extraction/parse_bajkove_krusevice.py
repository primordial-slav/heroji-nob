"""
*Бајкове Крушевице* (Др Милан Р. Милановић; Библиотека "Хронике села" 67а; Poreklo library, doc 00000124), a book
across units: its appendix 20, "Крушевичани погинули као борци и жртве рата 1941-1945." (scan p. 243, book p. 241),
"ПОГИНУЛИ БОРЦИ:" (22), the father's initial, then where and when he fell: "Радовић Б. Јанко Церовик (Кривошије),
7. децембра 1941." (the scan lost the numbers), then the victims of terror and three who lost their lives otherwise,
which are not taken. The village's company of 1941/42 is in the book too (appendix 19), but the site has that roll from
Murišić's *Kruševice* (9120).

Output: data-extraction/poreklo/bajkove-krusevice-entries.json (IDs 9135xxxxxx in the list's order).
Usage: python data-extraction/parse_bajkove_krusevice.py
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

BOOK = 'bajkove.json'
OUT = HERE / 'poreklo' / 'bajkove-krusevice-entries.json'
PREFIX = '9135'
OFFSET = 2
TITLE = 'Bajkove Kruševice'
VILLAGE = 'Kruševice, Herceg Novi'
LIST = 'Kruševičani poginuli kao borci i žrtve rata 1941-1945. Poginuli borci'
CU, CL = L.CU, L.CL
MONTHS = r'(?:јан\w*|феб\w*|мар\w*|апр\w*|мај\w*|јун\w*|јул\w*|авг\w*|сеп\w*|окт\w*|нов\w*|дец\w*|[IVXХ1]+)'


def main():
    V.corpus()
    book = load(BOOK)
    rows, on = [], False
    for l in page_lines(book, 243)[0]:
        t = l.text.strip()
        if t.startswith('ПОГИНУЛИ БОРЦИ'):
            on = True
            continue
        if t.startswith('ЖРТВЕ ФАШИСТИЧКОГ'):
            break
        if not on:
            continue
        t = re.sub(r'^[^.]*?[←·][^.]*\.\s+', '', t)               # the scan's noise where the numbers were
        t = re.sub(r'^[.\s]+', '', t).replace('"Вировић', 'Вировић').replace('·', '-')
        t = t.replace('Томашевић\n', 'Томашевић ')
        if re.match(rf'^[{CU}][{CL}]+\s+(?:[{CU}]\.|Драгица)', t):
            rows.append(t)
        elif t.endswith('Томашевић') and len(t) < 40:
            rows.append('Томашевић')
            continue
        elif t.startswith('Томашевић') and len(t.split()) == 1:
            rows.append(t)                                   # "Томашевић" / "Г. Душан Рањен ..." on the next line
        elif rows and rows[-1] == 'Томашевић':
            rows[-1] = 'Томашевић ' + t
        elif t.startswith('Г. Душан') and rows and rows[-1] == 'Томашевић':
            rows[-1] = 'Томашевић ' + t
        elif rows and re.match(rf'^[({CU}{CL}]', t) and not re.search(r'\d{4}', rows[-1][-12:]):
            rows[-1] += ' ' + t
    entries = []
    for t in rows:
        m = re.match(rf'^([{CU}][{CL}]+)\s+(?:([{CU}])\.\s+)?([{CU}][{CL}]+)(?:\s*\(([{CU}{CL}]+)\)|\s*-\s*([{CU}][{CL}]+))?\s+(.*)$', t)
        if not m:
            print('UNREAD', t)
            continue
        p = {'last': V.name_word(m.group(1)), 'father': L.latin(m.group(2)) if m.group(2) else '',
             'given': V.given_word(m.group(3)), 'nick': V.given_word(m.group(4) or m.group(5) or '') if (m.group(4) or m.group(5)) else ''}
        where = L.read(m.group(6)).strip(' .,')
        year = re.search(r'(19[34]\d)', where)
        place = re.split(r',|\s(?=\d)|\s(?=(?:januar|februar|mart|april|maj|jun|jul|avgust|septemb|oktob|novemb|decemb))', where)[0].strip()
        if place.lower().startswith(('ranjen', 'nepoznato')):
            m2 = re.search(r'umro (?:na|u) ([A-ZČĆŽŠĐ]\w+)', where)
            place = m2.group(1) if m2 else ''
        place = place.rstrip('.')
        f = f" {p['father']}." if p['father'] else ''
        nick = f" ({p['nick']})" if p['nick'] else ''
        e = L.entry(f'{PREFIX}{len(entries) + 1:06d}', p, book=book, page=243, offset=OFFSET, title=TITLE, list_title=LIST,
                    born_in=VILLAGE, info=f"{LIST}: {p['last']}{f} {p['given']}{nick}, {where}.",
                    death_year=year.group(1) if year else '', death_place=place if place and place != 'nepoznato' else '',
                    fell=True, death_type='umro' if 'umro' in where else 'poginuo')
        entries.append(e)
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name)
    for e in entries:
        print(f"  {e['soldier_id']} {e['name']} | {e['death_year']} {e.get('death_place', '')} | {e['additional_info'][60:150]}")


if __name__ == '__main__':
    main()
