"""
*Водањ - село код Смедерева* (Библиотека "Хроника села" 356; Poreklo library, doc 00000545), a book across units, on
Vodanj by Smederevo. From its chapter on the war (scan pp. 49-52, book pp. 45-48): the 28 people of Vodanj who lost
their lives in the war, Cyrillic, the father's genitive before the given name: "Алексијевић Благоја Милан, рођен 1911.
у Водњу, земљорадник. Погинуо 27. августа 1944. у Селевцу као командант 2. батаљона Космајског партизанског одреда."

By the mixed lists' rule (_poreklo_bios.kind) a fighter, an officer or a man who fell fighting the Chetniks is taken
as a fighter (so is one wounded and taken, and those killed in 1945 on the Srem front or after), the village's guards
the Chetniks shot on 13 April 1944 as participants; the soldier of the April war, a hostage, a man the Chetniks
killed and one the Ljotić men shot with no word of his part are out.

Output: data-extraction/poreklo/vodanj-entries.json (IDs 9165xxxxxx, in the list's order).
Usage: python data-extraction/parse_vodanj.py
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

BOOK = 'vodanj.json'
OUT = HERE / 'poreklo' / 'vodanj-entries.json'
PREFIX = '9165'
OFFSET = 4
TITLE = 'Vodanj - selo kod Smedereva'
LIST = 'U toku rata život su izgubili Vodnjani'
VILLAGE = 'Vodanj, Smederevo'
START = re.compile(r'^[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+\s+[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+(?:\s+[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)?(?:\s+[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)?,?\s+(?:рођен|роћен|погинуо)')


def main():
    V.corpus()
    book = load(BOOK)
    items = B.paragraphs(book, range(49, 53), START, begin='То су:', any_line=True)
    entries, counts = [], Counter()
    for no, r in enumerate(items, 1):
        t = re.sub(r'\s+', ' ', r['text']).replace('Борђевић', 'Ђорђевић').replace('роћен', 'рођен').replace('Ј агњ', 'Јагњ')
        t = re.sub(r'\s+\d{2}$', '', t)
        p = B.person(t)
        if not p:
            print('UNREAD', t[:80])
            continue
        rest = p['rest']
        if re.search(r'стражар|13\. априла 1944', rest):
            role = 'participant'                         # the guards the Chetniks shot when they came to the village
        elif re.search(r'сукобу са четницима|чишћења терена|милиције|Сремском фронту|рањен|погинуо 1945|приликом напада', rest):
            role = None
        else:
            role = B.kind(rest)
        if role == 'out' or 'априлском' in rest:
            counts['out'] += 1
            print('  out:', t[:90])
            continue
        d = V.death(latin(rest))
        death = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': d.get('place', '') or B.died_at(rest),
                 'type': 'ubijen' if re.search(r'стрељ|заклали', rest) else 'umro' if 'умро' in rest else 'poginuo'}
        born_elsewhere = re.search(r'рођен\s+\d{4}\.?\s*(?:год\.\s*|године\.?\s*)?у\s+(?!Водњу)', rest)
        entries.append(B.record(f'{PREFIX}{no:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                list_title=LIST, info=f'{LIST}: {latin(t)}', born_in='' if born_elsewhere else VILLAGE,
                                death=death, role=role))
        counts[role or 'fighter'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))


if __name__ == '__main__':
    main()
