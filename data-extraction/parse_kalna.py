"""
*Кална црнотравска* (Poreklo library, doc 00006527), a book across units, on Kalna by Crna Trava. Its list "Преживели
борци НОР-а 1941 – 1945. године" (scan pp. 412-416, book pp. 408-412), numbered, Cyrillic, the surname and the given
name in capitals, the father's genitive between: "АРИЗАНОВИЋ Жике РАДОМИР, 1925, борац, 27. срп. бригада." The year of
birth, the duty, the unit, at times the rank he retired with.

The OCR reads Ћ as Б, 'ћ, 'Б or Т: in the capitals (mended before name_word reads them); the surname of no. 31, Стеве
РУЖА, a medical officer of the 12th Serbian brigade, is garbled past reading and waits for the scan.

Output: data-extraction/poreklo/kalna-entries.json (IDs 9156xxxxxx, in the list's order).
Usage: python data-extraction/parse_kalna.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _poreklo_bios as B  # noqa: E402
import _village_books as V  # noqa: E402
from _parser_scaffold import cyrillic_to_latin as latin  # noqa: E402
from poreklo_text import load, page_lines  # noqa: E402

BOOK = 'kalna.json'
OUT = HERE / 'poreklo' / 'kalna-entries.json'
PREFIX = '9156'
OFFSET = 4
TITLE = 'Kalna crnotravska'
LIST = 'Preživeli borci NOR-a 1941-1945. godine'
VILLAGE = 'Kalna, Crna Trava'
CAPS = "А-ЯЂЈЉЊЋЏ'ћ:"
START = re.compile(rf"^[^А-Я'\"]*?(?:\d{{1,3}}\.(?:а\.)?\s*)?[\"']?([{CAPS}\"'Б]{{3,}}\S*?)\s+[\"']?([А-ЯЂЈЉЊЋЏ'\"][а-яђјљњћџ]+|МИКИЦе)\s+"
                   rf"([{CAPS}B ]{{2,}}?)\s*[,.]\s*(1[89]\d\d.*)$")
UNITS = {'12. срп': [90], '7. срп': [85], '8. срп': [87]}


def mend(w: str) -> str:
    w = w.strip('"\'')
    w = w.replace("'ћ", 'Ћ').replace("'Б", 'Ћ').replace("'B", 'Ћ').replace('Т:', 'Ћ').replace('ТЈ', 'Ђ').replace('Тл', 'Ћ')
    w = re.sub(r'(?:ВИ|И)(?:Т[:)хлп]|ТП|[БТ])$', lambda m: ('ВИЋ' if m.group(0).startswith('ВИ') else 'ИЋ'), w)
    w = re.sub(r"^'?БОР'?[БТ]?Ј?БЕВИ|^БОРТЈЕВИ", 'ЂОРЂЕВИ', w)
    w = re.sub(r'^Б(?=И)', 'Ђ', w).replace('ВЕСЕПИН', 'ВЕСЕЛИН')                               # "БИКИЋ" is Ђикић
    return w.replace("'", '')


def main():
    V.corpus()
    book = load(BOOK)
    rows = []
    for p in range(412, 417):
        for ln in page_lines(book, p)[0]:
            t = ln.text.strip().replace("MMXAJHOBI/I'Fn", 'МИХАЈЛОВИЋ').replace('TOMU/115', 'ТОШИЋ')
            if re.match(r'^\d{3}\)|^У прегледу преживелих', t):
                break
            m = START.match(t)
            if m:
                rows.append({'page': p, 'm': m.groups(), 'rest': m.group(4)})
            elif rows and ln.x0 > 2200:
                rows[-1]['rest'] = B.mend(rows[-1]['rest'], t)
    entries, counts = [], Counter()
    for no, r in enumerate(rows, 1):
        last, fat, given, _ = r['m']
        fat = fat.strip('\'"').replace('Бор', 'Ђор').replace('Бур', 'Ђур').replace('ћор', 'Ђор').replace('МИКИЦе', 'Микице')
        rest = re.sub(r'\s+', ' ', r['rest']).replace('. ', ', ')
        born = re.match(r'(1[89]\d\d)', rest)
        p = {'last': V.name_word(mend(last).capitalize()), 'father': latin(fat),
             'given': V.given_word(mend(given.replace('B', 'В').replace(' ', '')).capitalize()), 'nick': '',
             'born': born.group(1) if born else ''}
        units = sorted({u for k, us in UNITS.items() if re.search(r'(?<!\d)' + re.escape(k), rest) for u in us})
        role = 'activist' if re.search(r'НОО|одбор|ОЗН|позадин', rest) and not re.search(r'борац|бригад|чет|вод|батаљон', rest) else None
        info = f"{LIST}: {p['last'].upper()} {latin(fat)} {p['given'].upper()}, {latin(rest)}"
        entries.append(B.record(f'{PREFIX}{no:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                list_title=LIST, info=info, born_in=VILLAGE, survived=True, role=role,
                                units=units or None))
        counts[role or 'fighter'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries[::8]:
        print(f"  {e['name']} {e['birth_year']} {e.get('role', '')} {e['units']} | {e['additional_info'][40:130]}")


if __name__ == '__main__':
    main()
