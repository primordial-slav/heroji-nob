"""
*Цетина на ветрометини* (Poreklo library, doc 00007068), a book across units, on Cetina at the river's source
(Civljane, by Vrlika). Its "списак палих бораца у току НОР-а" of the local community of Cetina (scan pp. 39-41, book
pp. 36-38), numbered, Cyrillic, the father's genitive before the given name: "5) Баришић Ђуре Лука, рођен 1925. –
погинуо 1942. Бања Лука" (born, the year and place of death).

The list before it, the victims of fascist terror of Cetina (27), is out.

Output: data-extraction/poreklo/cetina-entries.json (IDs 9161xxxxxx, by the list's number).
Usage: python data-extraction/parse_cetina.py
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
from poreklo_text import load  # noqa: E402

BOOK = 'cetina.json'
OUT = HERE / 'poreklo' / 'cetina-entries.json'
PREFIX = '9161'
OFFSET = 3
TITLE = 'Cetina na vetrometini'
LIST = 'Spisak palih boraca u toku NOR-a sa područja Mesne zajednice Cetina'
VILLAGE = 'Cetina, Civljane'
START = re.compile(r'^[\]ЗО\d]{1,2}\.?\)\s*\S')
FIX = [("'Буре", 'Ђуре'), ('"Буре', 'Ђуре'), ('“Еуро', 'Ђуро'), ('"Еуро', 'Ђуро'), ('”Hypo', 'Ђуро'), ('"Бурађ', 'Ђурађ'),
       ('П реочанин', 'Преочанин'), ('Тоцора', 'Тодора'), ('Шпнре', 'Шпире'), ('Шппре', 'Шпире'), ('погтп–туо', 'погинуо'),
       ('1043', '1943'), ('1.924', '1924'), ('1.944', '1944'), ('"Вукић', 'Вукић'), ('Ш иклош', 'Шиклош'), ('Сремс нт', 'Сремски фронт'), ('Сремски нт', 'Сремски фронт'), ('Сремск фронт', 'Сремски фронт'),
       ('Шицс фронт', 'Шид, фронт')]


def main():
    V.corpus()
    book = load(BOOK)
    items = B.paragraphs(book, range(39, 42), START, begin='списак палих бораца', end='Закључно са редним', any_line=True)
    split = []
    for r in items:                                     # "... Лика 8) Четник Илије Ђуро, ..." (two on one line)
        for part in re.split(r'\s+(?=[\dЗО]{1,2}\)\s*[А-ЯЂЈЉЊЋЏ])', r['text']):
            split.append({**r, 'text': part})
    entries, counts = [], Counter()
    for r in split:
        t = r['text']
        for a, b in FIX:
            t = t.replace(a, b)
        t = re.sub(r'\s+', ' ', t).strip()
        nm = re.match(r'^([\]ЗО\d]{1,2})\.?\)\s*', t)
        no = int(nm.group(1).replace(']', '1').replace('З', '3').replace('О', '0')) if nm else len(entries) + 1
        body = t[nm.end():] if nm else t
        body = re.sub(r'\s+\d{1,2}\)$', '', body)                      # the next number at the line's end
        p = B.person(body)
        if not p:
            print('UNREAD', r['page'], body[:80])
            continue
        rest = p['rest']
        d = re.search(r'погинул?[оа]\s*(?:у борби\s*)?(19\d\d)\.?\s*[–·-]*\s*(.*)$', rest)
        place = re.sub(r'^(?:у борби\s*(?:са\s+\S+)?|од\s+\S+)\s*[–-]?\s*', '', d.group(2)).strip(' .,–-') if d else ''
        death = {'year': d.group(1) if d else '', 'place': latin(place) if place and len(place) < 40 else '', 'type': 'poginuo'}
        entries.append(B.record(f'{PREFIX}{no:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                list_title=LIST, info=f'{LIST}: {latin(body)}', born_in=VILLAGE, death=death))
        counts['fell'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries[::5]:
        print(f"  {e['name']} {e['birth_year']} † {e['death_year']} {e.get('death_place', '')!r} | {e['additional_info'][68:140]}")


if __name__ == '__main__':
    main()
