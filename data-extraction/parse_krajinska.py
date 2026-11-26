"""
*Крајинска насеља Доњег Тимока (Рогљево, Смедовац, ...)* (Библиотека "Хроника села" 062; Poreklo library, doc
00000114), a book across units, on the villages of the lower Timok by Negotin. Its "Списак погинулих учесника НОР-а
1941-1945. године" (scan pp. 296-299, book pp. 282-285), by village, Cyrillic, the father's genitive before the given
name: "Гавриловић Божидара Живота рођен 1924. године у Рогљеву. Погинуо као борац 9 бригаде, септембра 1944. године
код Салаша."

The list's title makes them all participants of the NOR: one the bio calls a fighter is a fighter, a rear worker an
activist, the others (hostages shot at Kraljevica, men the Chetniks or the field guard killed) participants.

Output: data-extraction/poreklo/krajinska-entries.json (IDs 9162xxxxxx, in the list's order).
Usage: python data-extraction/parse_krajinska.py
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

BOOK = 'krajinska.json'
OUT = HERE / 'poreklo' / 'krajinska-entries.json'
PREFIX = '9162'
OFFSET = 14
TITLE = 'Krajinska naselja Donjeg Timoka'
LIST = 'Spisak poginulih učesnika NOR-a 1941-1945. godine'
START = re.compile(r'^(?:\d{1,2}\.\s*|\.\s*)?["\']?[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+,?\s+(?:[А-Я]\.\s*)?[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+,?\s.*(?:рођен|рбђен)')
HEAD = re.compile(r'^([А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+(?: [А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)?)$')
FIX = [("'Бокић", 'Ђокић'), ('Борђевић', 'Ђорђевић'), ('рбђен', 'рођен'), ('П пролетерске', '2. пролетерске'), ('г0дине', 'године'),
       ('Станојев Владимира, Станоје', 'Станојев Владимира Станоје')]


def main():
    V.corpus()
    book = load(BOOK)
    items = B.paragraphs(book, range(296, 300), START, begin='Списак погинулих учесника', head=HEAD, any_line=True,
                         skip=re.compile(r'^\.$'))
    entries, counts = [], Counter()
    for no, r in enumerate(items, 1):
        t = r['text']
        for a, b in FIX:
            t = t.replace(a, b)
        t = re.sub(r'\s+', ' ', re.sub(r'^\d{1,2}\.\s*', '', t)).strip()
        p = B.person(t)
        if not p:
            print('UNREAD', r['page'], t[:80])
            continue
        rest = p['rest']
        village = latin(r['head'])
        fought = re.search(r'борац|бригад|одред|КНОЈ|партизан', rest)
        role = None if fought else 'activist' if re.search(r'позадинск|сарадни|одборни|СКОЈ|КПЈ', rest) else 'participant'
        d = V.death(latin(rest))
        died_later = re.search(r'1946', rest)
        death = None if died_later else {'year': d.get('year', ''), 'date': d.get('date', ''),
                                        'place': d.get('place', '') or B.died_at(rest),
                                        'type': 'umro' if 'Умро' in rest or 'умро' in rest else
                                        'ubijen' if re.search(r'Убијен|убијен|стрељан', rest) else 'poginuo'}
        entries.append(B.record(f'{PREFIX}{no:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                list_title=LIST, info=f'{LIST}, {village}: {latin(t)}',
                                born_in=f'{village}, Negotin' if village else '', death=death, role=role))
        counts[role or 'fighter'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts), sorted({e['born_in'] for e in entries}))
    for e in entries[::6]:
        print(f"  {e['name']} {e['birth_year']} {e.get('role', '')} † {e['death_year']} {e.get('death_place', '')!r} {e['units']}")


if __name__ == '__main__':
    main()
