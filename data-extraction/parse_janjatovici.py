"""
*Јањатовићи и Јањетовићи: Презимена на подручју Војне крајине и Босне* (Poreklo library, doc 00008097), a book across
units. Its list of the Janjetovićs of Svodna (Novi Grad) among the fighters of the NOR, after an earlier study (scan
pp. 111-113), numbered, Cyrillic, the father's genitive before the given name: "4. Јањетовић Васе Ђурађ, рођен 1922,
земљорадник, 1941. ступио у НОР, борац Другог крајишког одреда, погинуо јула 1942. на Козари."

The two soldiers of the royal army who came home in 1945, named before the list, are out.

Output: data-extraction/poreklo/janjatovici-entries.json (IDs 9180xxxxxx, by the list's number).
Usage: python data-extraction/parse_janjatovici.py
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

BOOK = 'janjatovici.json'
OUT = HERE / 'poreklo' / 'janjatovici-entries.json'
PREFIX = '9180'
OFFSET = 2
TITLE = 'Janjatovići i Janjetovići: Prezimena na području Vojne krajine i Bosne'
LIST = 'Janjetovići iz Svodne, borci NOR-a'
VILLAGE = 'Svodna, Novi Grad'
START = re.compile(r'^[\dб]{1,2}[.,]\s*\S')
NAME = re.compile(r"^(?P<no>[\dб]{1,2})[.,]\s*(?P<last>[јЈ]ањетовић)\s+(?P<fat>[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)\s+(?P<given>['\"]?[А-ЯЂЈЉЊЋЏБ][а-яђјљњћџ]+),\s*(?P<rest>.*)$")


def main():
    V.corpus()
    book = load(BOOK)
    items = B.paragraphs(book, range(111, 116), START, begin='списак бораца НОР', any_line=True,
                         skip=re.compile(r'^\d{3}$|^Мијатовића у Сводној'))
    entries, counts = [], Counter()
    for r in items:
        t = re.sub(r'\s+', ' ', r['text']).replace('HOP', 'НОР').replace('HOR', 'НОР').replace("'Буро", 'Ђуро').replace('Бурађ', 'Ђурађ')
        m = NAME.match(t)
        if not m:
            if re.match(r'^\d', t):
                print('UNREAD', t[:80])
            continue
        rest = m.group('rest')
        born = re.match(r'рођен\w*\s+(1[89]\d\d)', rest)
        fell = re.search(r'погину|умро од|стрељан', rest)
        d = V.death(latin(rest)) if fell else {}
        p = {'last': 'Janjetović', 'father': latin(m.group('fat')), 'given': V.given_word(m.group('given').strip('\'"')),
             'nick': '', 'born': born.group(1) if born else ''}
        death = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': d.get('place', '') or B.died_at(rest),
                 'type': 'poginuo'} if fell else None
        no = int(m.group('no').replace('б', '6'))
        body = latin(re.sub(r'^[0-9б]{1,2}[.,]\s*', '', t))
        entries.append(B.record(f'{PREFIX}{no:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE, list_title=LIST,
                                info=f'{LIST}: {body}', born_in=VILLAGE, death=death,
                                survived='преживео' in rest))
        counts['fell' if fell else 'lived'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    print(' | '.join(f"{e['name']} {e['units']}" for e in entries))


if __name__ == '__main__':
    main()
