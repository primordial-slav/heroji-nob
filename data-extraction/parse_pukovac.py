"""
*Пуковац* (Библиотека "Хроника села" 361; Poreklo library, doc 00000549), a book across units, on Pukovac by Doljevac.
Its table "Преглед учесника Народно ослободилачког рата од 1941 до 1945. године" (scan pp. 117-125, book pp. 115-123),
Cyrillic: the surname, at times the father's initial, the given name, the day he was born, the day he joined, his duty
and a note (his decorations, his death): "Алексић М Миливоје 13.3.1922 15.9.1944 борац".

A man whose duty is a fighter's or an officer's is a fighter; one the table calls an activist is one; the note tells
who fell. One medic, "Цветковић Б", born 2.3.1910, whose given name the OCR garbled, waits for a reading of the
scan. The list after it, "Списак жртава рата" (book p. 124 on), is out.

Output: data-extraction/poreklo/pukovac-entries.json (IDs 9152xxxxxx, in the table's order).
Usage: python data-extraction/parse_pukovac.py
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

BOOK = 'pukovac.json'
OUT = HERE / 'poreklo' / 'pukovac-entries.json'
PREFIX = '9152'
OFFSET = 2
TITLE = 'Pukovac'
LIST = 'Pregled učesnika Narodno oslobodilačkog rata od 1941 do 1945. godine'
VILLAGE = 'Pukovac, Doljevac'
CU, CL = 'А-ЯЂЈЉЊЋЏ', 'а-яђјљњћџ'
DATE = r'\d{1,2}\.\s?\d{1,2}\.\s?\d{4}|(?:[А-Яа-я]+\.?\s*)?(?:19|18)\d\d|[-–]'
ROW = re.compile(rf"^(?P<name>[{CU}'][{CL}]+[А-Я]?(?:\s+[{CU}]\.?)?(?:\s+['{CU}][{CL}]+)?(?:\s+[-–]\s*)?)\s+"
                 rf"(?P<born>{DATE})?\s*(?P<joined>{DATE})?\s*(?P<rest>.*)$")
# lines the OCR split or garbled (read in the table's order: "Стефановић Никодије" stands just above)
LINE_FIX = {'Станковић борац Умро маја': 'Станковић Александар 1925 9.1944 борац Умро маја 1945',
            'Александар 1925 9.1944 1945': '', 'Стес ановић Живадин': 'Стефановић Живадин',
            'ТаировићАШаип': 'Таировић А Шаип',
            'Стаменковић 1904 борац Погинуо': 'Стаменковић Александар 1904 1.1941 борац Погинуо 18.8.1944.год',
            'Александар 1.1941 18.8.1944.год': '', 'Стојковић K Славко борац Погинуо': 'Стојковић К Славко 1912 8.1944 борац Погинуо крајем августа 1944.',
            '1912 8.1944 крајем': '', 'августа 1944.': '',
            'Радосављевић борац Погинуо': 'Радосављевић Добривоје 1926 9.1944 борац Погинуо 1944.',
            'Добривоје 1926 9.1944 1944': '', 'Илић ИЈшја': 'Илић Илија'}
FIGHT = re.compile(r'борац|водник|десетар|курир|офиц|командир|комесар|чет|вод|пушкомитр|бомбаш|болничар|интендант|'
                   r'референт|заменик|шеф|сани|минер|топник|нишанџ|ПОРУЧ|поруч|капетан|мајор|старешина', re.I)


def main():
    V.corpus()
    book = load(BOOK)
    rows, on = [], False
    for p in range(117, 126):
        for ln in page_lines(book, p)[0]:
            t = ln.text.strip()
            for a, b in LINE_FIX.items():
                t = (b if t == a else t) if not b else t.replace(a, b)
            if not t:
                continue
            if 'Преглед учесника' in t:
                on = True
                continue
            if 'Списак жртава' in t:
                break
            if not on or re.fullmatch(r'\d{3}|1945\. године\d*|Презиме и име.*', t):
                continue
            m = ROW.match(t)
            if ln.x0 < 1000 and m and (m.group('born') or m.group('joined') or re.search(r'[а-я]{3}', m.group('rest'))):
                rows.append({'page': p, 'name': m.group('name').strip(' -–'), 'born': m.group('born') or '',
                             'joined': m.group('joined') or '', 'rest': m.group('rest')})
            elif rows:
                if ln.x0 < 1000 and re.fullmatch(rf'[{CU}][{CL}]+', t.split()[0]) and len(rows[-1]['name'].split()) < 2:
                    rows[-1]['name'] += ' ' + t.split()[0]                        # "Здравковић / Александар"
                    rows[-1]['rest'] += ' ' + ' '.join(t.split()[1:])
                else:
                    rows[-1]['rest'] += ' ' + t
    entries, counts, seen = [], Counter(), set()
    for no, r in enumerate(rows, 1):
        if re.fullmatch(rf'[{CU}][{CL}]+ [{CU}]', r['name']):              # the given name went to the next line
            tail = re.search(rf'([{CU}][{CL}]{{3,}})\s*$', r['rest'])
            if tail:
                r['name'] += ' ' + tail.group(1)
                r['rest'] = r['rest'][:tail.start()].strip()
        if (r['name'], r['born']) in seen:
            continue
        seen.add((r['name'], r['born']))
        r['name'] = r['name'].replace("'Борђе", 'Ђорђе').replace('Борђевић', 'Ђорђевић').replace('Борћевић', 'Ђорђевић')
        r['name'] = re.sub(r'([а-я])([А-Я])$', r'\1 \2', r['name'])                       # "КитановићА"
        p = B.person(r['name'])
        if not p:
            print('UNREAD', r)
            continue
        born = re.search(r'(1[89]\d\d)', r['born'])
        p['born'] = born.group(1) if born else ''
        rest = re.sub(r'\s+', ' ', r['rest']).strip()
        duty = rest.split(' Мед')[0]
        fell = bool(re.search(r'Погинуо|Пог\.|погинуо|Стрељан|стрељан|Убијен|убијен', rest))
        role = 'activist' if re.search(r'[Аа]ктивист', rest) else None if FIGHT.search(duty) else 'participant'
        joined = r['joined'] if r['joined'] not in ('-', '–') else ''
        info = f"{LIST}: {latin(r['name'])}" + (f", rođen {r['born']}" if r['born'] and r['born'] not in '-–' else '') + \
               (f", u NOR-u od {latin(joined)}" if joined else '') + (f", {latin(rest)}" if rest else '') + '.'
        d = V.death(latin(rest)) if fell else {}
        death = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': d.get('place', '') or B.died_at(rest),
                 'type': 'ubijen' if re.search(r'трељан|бијен', rest) else 'poginuo'} if fell else None
        entries.append(B.record(f'{PREFIX}{no:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                list_title=LIST, info=info, born_in=VILLAGE, death=death, role=role))
        counts[('fell' if fell else 'lived', role or 'fighter')] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries[::12]:
        print(f"  {e['name']} {e['birth_year']} {e.get('role', '')} | {e['additional_info'][len(LIST) + 2:150]}")


if __name__ == '__main__':
    main()
