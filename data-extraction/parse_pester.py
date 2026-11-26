"""
*Пештерско-штавички вихори* (Библиотека "Хроника села" 206; Poreklo library, doc 00000248), a book across units, on
the Tutin district (Pešter and Štavica). Its list "8. 9. Погинули и умрли (од последица ратовања) борци НОР-а из
овога среза на путу до слободе" (scan pp. 355-359, book pp. 353-357), numbered, Cyrillic: "1. Абдуловић (Рама) Рахман
Покрвеник. У НОВ од јула 1944, погинуо августа 1944. на Копаонику у борби против четника." The surname, the father in
brackets, the given name, the village; when he joined, when and where he fell, at times his brigade.

The list before it (8. 8., the victims of fascist terror) is out.

Output: data-extraction/poreklo/pester-entries.json (IDs 9147xxxxxx, in the list's order).
Usage: python data-extraction/parse_pester.py [--sample N]
"""
from __future__ import annotations

import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _poreklo_bios as B  # noqa: E402
import _poreklo_lists as L  # noqa: E402
import _village_books as V  # noqa: E402
from _parser_scaffold import cyrillic_to_latin as latin  # noqa: E402
from poreklo_text import load  # noqa: E402

BOOK = 'pester.json'
OUT = HERE / 'poreklo' / 'pester-entries.json'
PREFIX = '9147'
OFFSET = 2
TITLE = 'Peštersko-štavički vihori'
LIST = 'Poginuli i umrli (od posledica ratovanja) borci NOR-a iz ovoga sreza na putu do slobode'
CU, CL = 'А-ЯЂЈЉЊЋЏ', 'а-яђјљњћџ'
START = re.compile(rf'^\d{{1,3}}\.\s*[{CU}"\']|^[{CU}][{CL}]+\s+(?:\([^)]*\)\s*|[{CU}]\.\s*)?[{CU}ћ][{CL}]+\s+(?:из\s+)?'
                   rf'["\'{CU}][^,]*?\.(?:\s|$)')
PERSON = re.compile(rf'^(?:\d{{1,3}}\.\s*)?(?P<last>[{CU}][{CL}]+)\s+(?:\((?P<father>[^)]*)\)\s*|(?P<init>[{CU}])\.\s*)?'
                    rf'(?:"|\x27)?(?P<given>[{CU}ћ][{CL}]+)?\s*(?:из\s+)?(?P<village>(?:[ДГ]\.\s*|Гор\.\s*|Дон\.\s*)?[^.]*?)\.\s*(?P<rest>.*)$')
FIX = [("'Бер", 'Ђер'), ('"Бер', 'Ђер'), ("'Бери", 'Ђери'), ('Г урд', 'Гурд'), ('ћазим', 'Ћазим'), ('Ј аб', 'Јаб')]


def main():
    V.corpus()
    book = load(BOOK)
    items = B.paragraphs(book, range(355, 360), START, begin='Погинули и умрли', end='Извор:', any_line=True)
    entries, counts = [], Counter()
    for no, r in enumerate(items, 1):
        text = r['text']
        for a, b in FIX:
            text = text.replace(a, b)
        m = PERSON.match(text)
        if not m:
            print('UNREAD', r['page'], text[:90])
            continue
        fat = m.group('father') or m.group('init') or ''
        given = m.group('given')
        if not given and ' ' in fat:                                   # "(Мехмеда Хасан) из Граца": a slip
            fat, given = fat.split(None, 1)
        if not given:
            print('UNREAD', r['page'], text[:90])
            continue
        p = {'last': V.name_word(m.group('last')), 'father': latin(fat), 'given': V.given_word(given),
             'nick': '', 'born': ''}
        village = latin(m.group('village')).strip(' ,')
        village = re.sub(r'^\)?\s*iz\s+', '', village)
        village = re.sub(r'^([A-ZČĆŽŠĐ]) (?=[a-zčćžšđ])', r'\1', village)          # "G ujića"
        village = re.sub(r'^–\w+\s+', '', village)                                    # a nickname before it
        if not re.fullmatch(r'(?:[DG]\. )?[A-ZČĆŽŠĐ][a-zčćžšđ]+(?: [A-ZČĆŽŠĐ][a-zčćžšđ]+)?', village):
            village = re.sub(r',.*', '', village) if re.match(r'[A-ZČĆŽŠĐ][a-zčćžšđ]+,', village) else ''
        rest = m.group('rest')
        d = V.death(latin(rest))
        death = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': d.get('place', '') or B.died_at(rest),
                 'type': 'umro' if re.search(r'\bумр|утопио', rest) else 'ubijen' if 'стрељан' in rest else 'poginuo'}
        body = re.sub(r'^\d{1,3}\.\s*', '', text)
        info = f'{LIST}: {latin(body)}'
        entries.append(B.record(f'{PREFIX}{no:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                list_title=LIST, info=info, born_in=f'{village}, Tutin' if village else '', death=death))
        counts['fell'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    if '--sample' in sys.argv:
        random.seed(5)
        for e in random.sample(entries, min(int(sys.argv[sys.argv.index('--sample') + 1]), len(entries))):
            print(f"  {e['name']} [{e['born_in']}] † {e.get('death_date', e['death_year'])} {e.get('death_place', '')!r} "
                  f"{e['units']} | {e['additional_info'][90:190]}")


if __name__ == '__main__':
    main()
