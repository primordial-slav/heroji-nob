"""
*Гојмановац* (Библиотека "Хроника села" 383; Poreklo library, doc 00000848), a book across units, on Gojmanovac by
Svrljig. Its "Списак лица која су била у рату и заробљеништву у II светском рату" (scan pp. 46-47, book pp. 44-45),
numbered (the OCR lost the first twenty numbers), Cyrillic, the given name first: "29. Слободан Д. Стојановић, рођ.
1927. погинуо на Сремском фронту", "24. Доче Л. Рашић, рођ. 1919. припадник Нишког подручја".

A man on the Srem front, of the Niš military area or of the NOR's brigades is a fighter; the prisoners of war and the
border guards taken to Germany in 1941 are out. The book's lists of the fallen and the survivors of 1912-1918 are out.

Output: data-extraction/poreklo/gojmanovac-entries.json (IDs 9178xxxxxx, in the list's order).
Usage: python data-extraction/parse_gojmanovac.py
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

BOOK = 'gojmanovac.json'
OUT = HERE / 'poreklo' / 'gojmanovac-entries.json'
PREFIX = '9178'
OFFSET = 2
TITLE = 'Gojmanovac'
LIST = 'Spisak lica koja su bila u ratu i zarobljeništvu u II svetskom ratu'
VILLAGE = 'Gojmanovac, Svrljig'
START = re.compile(r'^\S*?\s?(?:\d{1,2}\.\s*)?[А-ЯЂЈЉЊЋЏC][а-яђјљњћџ0-9a-z]+\s+(?:"[^"]+"\s+)?(?:[А-ЯЂЈЉЊЋЏBC7][5.]?\.?\s*)?["\']?[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+,\s*\'?рођ')
NAME = re.compile(r'^\S*?\s?(?:\d{1,2}\.\s*)?(?P<given>[А-ЯЂЈЉЊЋЏC][а-яђјљњћџ0-9a-z]+)\s+(?:"(?P<nick>[^"]+)"\s+)?(?:(?P<init>[А-ЯЂЈЉЊЋЏBC7][5]?)\.?\s*)?'
                  r'["\']?(?P<last>[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+),\s*\'?рођ\.?\s*(?P<born>1[89]\d\d)\.?\s*(?P<rest>.*)$')


def main():
    V.corpus()
    book = load(BOOK)
    items = B.paragraphs(book, (46, 47), START, begin='БИЛА У РАТУ И ЗАРОБ', end='ДОБРИЛА М. СТАМБОЛИ', any_line=True,
                         skip=re.compile(r'^\.$|^\d{2}$'))
    entries, counts = [], Counter()
    for r in items:
        t = re.sub(r'\s+', ' ', r['text']).replace('Cp6ucnae', 'Србислав').replace('Тикослав', 'Тихослав').replace('Вукоспав', 'Вукослав')
        m = NAME.match(t)
        if not m:
            print('UNREAD', t[:80])
            continue
        rest = m.group('rest').strip(' .')
        if re.search(r'заробљеништв|граничар', rest):
            counts['out'] += 1
            continue
        given = m.group('given').replace('C', 'С')
        last = m.group('last').replace('Борђ', 'Ђорђ')
        init = (m.group('init') or '').replace('B', 'В').replace('C', 'С').replace('75', 'Б').replace('7', 'Т')
        p = {'last': V.name_word(last), 'father': latin(init), 'given': V.given_word(given), 'nick': latin(m.group('nick') or ''),
             'born': m.group('born')}
        fell = 'погинуо' in rest
        d = V.death(latin(rest)) if fell else {}
        death = {'year': d.get('year', '') or (re.search(r'(194\d)', rest) or [None, ''])[1], 'date': d.get('date', ''),
                 'place': B.died_at(rest), 'type': 'poginuo'} if fell else None
        body = re.sub(r'^\S*?\s?(?=[А-ЯЂЈЉЊЋЏ])', '', re.sub(r'^\d{1,2}\.\s*', '', t)) if not re.match(r'^\d', t) else re.sub(r'^\d{1,2}\.\s*', '', t)
        entries.append(B.record(f'{PREFIX}{len(entries) + 1:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                list_title=LIST, info=f'{LIST}: {latin(body)}', born_in=VILLAGE, death=death, survived=not fell))
        counts['fell' if fell else 'fought'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    print(' | '.join(f"{e['name']} {e['birth_year']}" for e in entries))


if __name__ == '__main__':
    main()
