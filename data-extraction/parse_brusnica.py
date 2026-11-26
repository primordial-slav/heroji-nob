"""
*Брусница под Рудником* (Библиотека "Хроника села" 114; Poreklo library, doc 00008201), a book across units, on
Brusnica by Gornji Milanovac. Its list "Погинули, умрли и нестали грађани Бруснице у другом светском рату" (scan pp.
81-85), numbered, Cyrillic, the father's genitive before the given name: "4. Васовић Јовише Љубинко, земљорадник,
рођен 1925, неожењен, борац Друге пролетерске бригаде. Погинуо децембра 1944. године ... на сремском фронту."

The list holds all the village's dead of the war: the partisans are taken (the mixed lists' rule, _poreklo_bios.kind);
the civilians, the prisoners of war, the Chetniks and the soldiers of the April war are out.

Output: data-extraction/poreklo/brusnica-entries.json (IDs 9183xxxxxx, by the list's number).
Usage: python data-extraction/parse_brusnica.py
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

BOOK = 'brusnica.json'
OUT = HERE / 'poreklo' / 'brusnica-entries.json'
PREFIX = '9183'
OFFSET = 0
TITLE = 'Brusnica pod Rudnikom'
LIST = 'Poginuli, umrli i nestali građani Brusnice u Drugom svetskom ratu'
VILLAGE = 'Brusnica, Gornji Milanovac'
START = re.compile(r'^\d{1,2}\.\s*[А-ЯЂЈЉЊЋЏ]')


def main():
    V.corpus()
    book = load(BOOK)
    items = B.paragraphs(book, range(81, 86), START, begin='према расположивим подацима', any_line=True,
                         skip=re.compile(r'^\d{2,3}$|Спомен–чесма'))
    entries, counts = [], Counter()
    for r in items:
        t = re.sub(r'\s+', ' ', r['text']).replace('Њуб', 'Љуб')
        nm = re.match(r'^(\d{1,2})\.\s*', t)
        body = t[nm.end():]
        p = B.person(body)
        if not p:
            print('UNREAD', t[:80])
            continue
        rest = p['rest']
        role = B.kind(rest)
        if role == 'out' or re.search(r'четник|заробљеништв|бивше југословенске војске|као цивил', rest) and not re.search(r'борац|бригад|НОВЈ', rest):
            counts['out'] += 1
            continue
        fell = re.search(r'[Пп]огину|умро|[Уу]мро|стрељан|нестао', rest)
        d = V.death(latin(rest)) if fell else {}
        death = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': d.get('place', '') or B.died_at(rest),
                 'type': 'umro' if re.search(r'умро|Умро', rest) else 'poginuo'} if fell else None
        if death and death['year'] and death['year'] > '1945':
            death = None
        entries.append(B.record(f'{PREFIX}{int(nm.group(1)):06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                list_title=LIST, info=f'{LIST}: {latin(body)}', born_in=VILLAGE, death=death, role=role,
                                survived=not death))
        entries[-1].pop('source_page')
        counts[role or 'fighter'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    print(' | '.join(f"{e['name']} † {e['death_year']}" for e in entries))


if __name__ == '__main__':
    main()
