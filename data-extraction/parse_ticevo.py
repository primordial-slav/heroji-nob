"""
*Тичево - између планина Шатора и Јадовника* (Библиотека "Хроника села" 278; Poreklo library, doc 00000438), a book
across units, on Veliko and Malo Tičevo by Bosansko Grahovo. Its appendix "Списак погинулих бораца 1941–1945. година"
(scan pp. 373-378, book pp. 371-376), by village, numbered, Cyrillic: "1. Вишекруна, Илије Душан, рођен 1922,
земљорадник, у НОБ–у од децембра 1942., подручни дрварски батаљон, па 10. крајишка бригада, 2. чета 4. батаљона,
борац. Погинуо 5. марта 1943. године на планини Шатору–Међугорје."

Each is checked by the mixed lists' rule (_poreklo_bios.kind); all 40 fought (a man of the village's insurgent
company of 1941 is a fighter). The list after it,
"Списак жртава фашистичког терора 1941–1945" (book p. 376 on), is out.

Output: data-extraction/poreklo/ticevo-entries.json (IDs 9146xxxxxx: Veliko Tičevo from 1, Malo Tičevo from 101).
Usage: python data-extraction/parse_ticevo.py [--sample N]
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
import _village_books as V  # noqa: E402
from _parser_scaffold import cyrillic_to_latin as latin  # noqa: E402
from poreklo_text import load  # noqa: E402

BOOK = 'ticevo.json'
OUT = HERE / 'poreklo' / 'ticevo-entries.json'
PREFIX = '9146'
OFFSET = 2
TITLE = 'Tičevo - između planina Šatora i Jadovnika'
LIST = 'Spisak poginulih boraca 1941-1945. godina'
START = re.compile(r'^(?:[\d>]{1,3}\.?\s*)?[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+,\s+[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+\s+[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+'
                   r'(?:\s*[·–-]+\s*[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)?,\s+рођен')
HEAD = re.compile(r'^(Велико Тичево|Мало Тичево)$')
VILLAGE = {'Велико Тичево': 'Veliko Tičevo, Bosansko Grahovo', 'Мало Тичево': 'Malo Tičevo, Bosansko Grahovo'}
NOT_FIGHT = re.compile(r'од немачке авијације|заостал\w* пешадијск|од хладноће')


def main():
    V.corpus()
    book = load(BOOK)
    items = B.paragraphs(book, range(373, 381), START, begin='Погинулих бораца', end='фашистичког терора', head=HEAD,
                         any_line=True,
                         skip=re.compile(r'^Прилози$'))
    entries, counts, n = [], Counter(), {'Велико Тичево': 0, 'Мало Тичево': 100}
    for r in items:
        text = re.sub(r'^[\d>]{1,3}\.?\s*', '', r['text'])
        text = re.sub(r'^([А-Я][а-я]+),\s+', r'\1 ', text)                 # "Вишекруна, Илије Душан"
        text = re.sub(r'\s*·+\s*', ' – ', text)
        p = B.person(text)
        if not p:
            print('UNREAD', r['page'], text[:80])
            continue
        n[r['head']] += 1
        role = B.kind(text)
        nofight = NOT_FIGHT.search(text) and not re.search(r'у НО[БВ]|бригад|одред|батаљон|чет[аи] села', text)
        if role == 'out' or nofight:
            counts['out'] += 1
            continue
        d = V.death(latin(p['rest']))
        death = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': d.get('place', '') or B.died_at(text),
                 'type': 'umro' if re.search(r'\bумр', text, re.I) else 'ubijen' if 'стрељан' in text else 'poginuo'}
        info = f'{LIST}, {latin(r["head"])}: {latin(text)}'
        entries.append(B.record(f'{PREFIX}{n[r["head"]]:06d}', p, book=book, page=r['page'], offset=OFFSET,
                                title=TITLE, list_title=LIST, info=info, born_in=VILLAGE[r['head']], death=death,
                                role=role))
        counts[role or 'fighter'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    if '--sample' in sys.argv:
        random.seed(5)
        for e in random.sample(entries, min(int(sys.argv[sys.argv.index('--sample') + 1]), len(entries))):
            print(f"  {e['name']} {e['birth_year']} {e.get('role', '')} † {e.get('death_date', e['death_year'])} "
                  f"{e.get('death_place', '')!r} {e['units']} | {e['additional_info'][44:150]}")


if __name__ == '__main__':
    main()
