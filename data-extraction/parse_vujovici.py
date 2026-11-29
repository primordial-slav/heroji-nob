"""
*Братство Вујовића из Убала Чевских* (Никола М. Вујовић; Poreklo library, doc 00006479), a book across units, on the
Vujović clan of Ubli by Čevo (Cetinje). Its four lists of the clan's men and women in the war (scan pp. 440-458, book
pp. 420-438), Cyrillic, one a line, the father's genitive between surname and given name:

    "Старјешине и борци Убаљске партизанске чете 1941–1942. године" (p. 420): "Вујовић Машана Голуб, командир чете,";
    "Носиоци признања за храброст ДРЈ, ФНРЈ и СФРЈ" and "Рат преживјели носиоци Споменице 1941." (p. 437);
    "Погинули у Народно-ослободилачком рату 1941–1945. год." (p. 438), the first 13 holders of the spomenica 1941.

A man in several lists is one record, his entries joined. Of the company of 1941, Radule Lukin fell in 1942 among
Krsto Popović's nationalists and Bajo Mijajlov went off with the Germans in 1945 (the book, p. 421): they get no record.

Output: data-extraction/poreklo/vujovici-entries.json (IDs 9149xxxxxx, by first appearance).
Usage: python data-extraction/parse_vujovici.py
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

BOOK = 'vujovici.json'
OUT = HERE / 'poreklo' / 'vujovici-entries.json'
PREFIX = '9149'
OFFSET = 20
TITLE = 'Bratstvo Vujovića iz Ubala Čevskih'
VILLAGE = 'Ubli, Cetinje'
LISTS = [  # (title, page, the heading its lines follow, the line that ends it)
    ('Starješine i borci Ubaljske partizanske čete 1941-1942. godine', 440, '1941–1942. ГОДИНЕ', None),
    ('Nosioci priznanja za hrabrost DRJ, FNRJ i SFRJ', 457, 'ДРЈ, ФНРЈ И СФРЈ', 'Одликовани су'),
    ('Rat preživjeli nosioci "Spomenice 1941."', 457, 'СПОМЕНИЦЕ 1941', 'Списак је сачињен'),
    ('Poginuli u Narodno-oslobodilačkom ratu 1941-1945. god.', 458, '1941–1945. ГОД', None),
]
LINE = re.compile(r'(?:^|[^а-я])Вујовић[а]?\s+(?P<father>[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)\s+(?P<given>[А-ЯЂЈЉЊЋЏћ][а-яђјљњћџ]+'
                  r'(?:-[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)?),?\s*(?P<rest>.*)$')
OUT_MEN = {('Луке', 'Радуле'), ('Мијајла', 'Бајо')}


def main():
    V.corpus()
    book = load(BOOK)
    people: dict[tuple, dict] = {}
    for title, page, after, stop in LISTS:
        on = False
        lines = []
        for ln in page_lines(book, page)[0]:
            t = ln.text.strip()
            if after in t:
                on = True
                continue
            if not on:
                continue
            if (stop and stop in t) or t.startswith('*'):
                if stop and stop in t:
                    break
                continue
            m = LINE.search(t)
            if m:
                lines.append([m.group('father'), m.group('given'), m.group('rest').strip(' ,.')])
            elif lines and re.match(r'^[а-яђјљњћџ(]|^Народн|^храбр', t):
                lines[-1][2] = (lines[-1][2] + ' ' + t).strip(' ,.')
        for fat, given, rest in lines:
            given = given.replace('ћорђија', 'Ђорђија')
            key = (fat, given)
            if key in OUT_MEN:
                continue
            rest = re.sub(r'\s+и$', '', rest)
            person = people.setdefault(key, {'page': page, 'parts': [], 'fell': False})
            person['parts'].append(f'{title}: Vujović {latin(fat)} {latin(given)}' + (f', {latin(rest)}' if rest else ''))
            if title.startswith('Poginuli'):
                person['fell'] = True
    entries, counts = [], Counter()
    for no, ((fat, given), person) in enumerate(people.items(), 1):
        g, _, nick = given.partition('-')
        p = {'last': 'Vujović', 'father': latin(fat), 'given': V.given_word(g), 'nick': V.given_word(nick) if nick else '',
             'born': ''}
        info = '. '.join(person['parts']) + '.'
        entries.append(B.record(f'{PREFIX}{no:06d}', p, book=book, page=person['page'], offset=OFFSET, title=TITLE,
                                list_title=person['parts'][0].split(':')[0], info=info, born_in=VILLAGE,
                                death={'type': 'poginuo'} if person['fell'] else None,
                                survived='преживјели' in info or 'preživjeli' in info))
        counts['fell' if person['fell'] else 'other'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries:
        print(f"  {e['name']} | {e['additional_info'][:160]}")


if __name__ == '__main__':
    main()
