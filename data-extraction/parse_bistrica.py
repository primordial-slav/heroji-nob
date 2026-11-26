"""
*Бистрица кроз време* (Библиотека "Хронике села" 253; Poreklo library, doc 00000258), a book across units, on
Bistrica by Nova Varoš: "Погинули Бистричани у току Другог светског рата", "а) Погинули у партизанима:" (scan pp.
134-135, book pp. 132-133), the given name first and how he fell: "Милош Власоњић, у борби са Немцима,". The lists
after it, "б) погинули у четницима" and "в) Погинули, убијени изван борбе - жртве рата", are not taken.

Output: data-extraction/poreklo/bistrica-entries.json (IDs 9140xxxxxx in the list's order).
Usage: python data-extraction/parse_bistrica.py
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

BOOK = 'bistrica.json'
OUT = HERE / 'poreklo' / 'bistrica-entries.json'
PREFIX = '9140'
OFFSET = 2
TITLE = 'Bistrica kroz vreme'
VILLAGE = 'Bistrica, Nova Varoš'
LIST = 'Poginuli Bistričani u toku Drugog svetskog rata: poginuli u partizanima'
CU, CL = L.CU, L.CL


def main():
    V.corpus()
    book = load(BOOK)
    rows, on = [], False
    for page in (134, 135):
        for l in page_lines(book, page)[0]:
            if l.x0 > 1290:
                continue                                  # (the page's other column, the chapter before)
            t = l.text.strip().replace('Доборсав', 'Добросав')
            if 'Погинули у партизанима' in t:
                on = True
                continue
            if 'погинули у четн' in t:
                on = False
            if not on or re.fullmatch(r'\d{1,3}', t) or not re.search(rf'[{CL}]', t):
                continue
            rows.append((page, t))
    entries, i = [], 0
    pending = ''
    # "Боранијашевић, у борби са Немцима," is set above its given name "Раденко": put them in the list's order
    for k in range(len(rows) - 1):
        if re.fullmatch(rf'[{CU}][{CL}]+', rows[k + 1][1]) and re.match(rf'^[{CU}][{CL}]+,', rows[k][1]):
            rows[k], rows[k + 1] = rows[k + 1], rows[k]
    for page, t in rows:
        if re.fullmatch(rf'[{CU}][{CL}]+', t):           # "Раденко", the given name of the line before it
            pending = t
            continue
        m = re.match(rf'^([{CU}][{CL}]+)\s+(?:([{CU}]|Њ)\.\s+)?([{CU}][{CL}]+(?:-[{CU}][{CL}]+)?)\s*,?\s*(.*)$', t)
        if not m:
            m2 = re.match(rf'^([{CU}][{CL}]+(?:-[{CU}][{CL}]+)?)\s*,\s*(.*)$', t)
            if m2 and pending:
                m = None
                given, init, last, how = pending, '', m2.group(1), m2.group(2)
                pending = ''
            else:
                print('UNREAD', t)
                continue
        else:
            given, init, last, how = m.group(1), m.group(2) or '', m.group(3), m.group(4)
            if given == 'Власоњић':                     # "Власоњић Њ. Славо": the surname first
                given, last = last, given
        p = {'last': V.name_word(last) if '-' not in last else '-'.join(V.name_word(x) for x in last.split('-')),
             'father': L.latin(init) if init else '', 'given': V.given_word(given), 'nick': ''}
        how = L.read(how).strip(' ,.')
        how = re.sub(r'\b(?:četn|četš|četng)\w*', 'četnicima', how)                # the scan's "четнштма"
        how = re.sub(r'\bNem(?:t|š)\w*', 'Nemcima', how)
        year = re.search(r'(19[34]\d)', how)
        i += 1
        f = f" {p['father']}." if p['father'] else ''
        entries.append(L.entry(f'{PREFIX}{i:06d}', p, book=book, page=page, offset=OFFSET, title=TITLE, list_title=LIST,
                               born_in=VILLAGE, info=f"{LIST}: {p['given']}{f} {p['last']}" + (f", {how}" if how else '') + '.',
                               death_year=year.group(1) if year else '', fell=True,
                               death_type='umro' if how.startswith('umro') else 'ubijen' if 'ubijen' in how else 'poginuo'))
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name)
    for e in entries:
        print(f"  {e['soldier_id']} {e['name']} | {e['additional_info'][len(LIST) + 2:][:80]}")


if __name__ == '__main__':
    main()
