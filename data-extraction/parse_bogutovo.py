"""
*Богутово Село - село које о(п)стаје* (Poreklo library, doc 00002096), a book across units, on Bogutovo Selo by
Ugljevik. Of its lists of the village's dead ("Спискови погинулих Богутоваца", scan pp. 135-140), the table "Партизани
погинули у антифашистичком рату 1941-1945. године" (scan pp. 136-137, book pp. 130-131), Cyrillic, the surname, the
given name and the years of birth and death: "Деспотовић Милорад 1922-1944."

The lists of those interned in Jasenovac in 1941, of the victims of fascist terror, of the village's Chetniks and of
those the 13th SS division killed in 1944 are out.

Output: data-extraction/poreklo/bogutovo-entries.json (IDs 9181xxxxxx, in the table's order).
Usage: python data-extraction/parse_bogutovo.py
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

BOOK = 'bogutovo.json'
OUT = HERE / 'poreklo' / 'bogutovo-entries.json'
PREFIX = '9181'
OFFSET = 6
TITLE = 'Bogutovo Selo – selo koje o(p)staje'
LIST = 'Partizani poginuli u antifašističkom ratu 1941-1945. godine'
VILLAGE = 'Bogutovo Selo, Ugljevik'
ROW = re.compile(r"^(?P<last>['\"]?[А-ЯЂЈЉЊЋЏTћ][а-яђјљњћџmth]+)\s*(?:(?P<init>[А-Я])\.\s*)?(?P<given>['\"]?[А-ЯЂЈЉЊЋЏ11][а-яђјљњћџ]+)\s+(?P<b>1[89]\d\d)\s*[–—-]\s*(?P<d>19\d\d)")
FIX = [('Јосиповић11икола', 'Јосиповић Никола'), ('ћдиловановић11еро', 'Миловановић Перо'), ('Tmth Бранко', 'Ђурић Бранко'),
       ("Лазић 'Боко", 'Лазић Ђоко')]


def main():
    V.corpus()
    book = load(BOOK)
    entries, counts, on = [], Counter(), False
    for p in (136, 137):
        for ln in page_lines(book, p)[0]:
            t = re.sub(r'\s+', ' ', ln.text.strip())
            for a, b in FIX:
                t = t.replace(a, b)
            if 'Партизани погинули' in t:
                on = True
                continue
            if 'Жртве фашистичког' in t:
                on = False
            m = ROW.match(t)
            if on and m:
                rec = {'last': V.name_word(m.group('last')), 'father': latin(m.group('init') or ''),
                       'given': V.given_word(m.group('given')), 'nick': '', 'born': m.group('b')}
                entries.append(B.record(f'{PREFIX}{len(entries) + 1:06d}', rec, book=book, page=p, offset=OFFSET, title=TITLE,
                                        list_title=LIST, info=f'{LIST}: {latin(t.rstrip("."))}.', born_in=VILLAGE,
                                        death={'year': m.group('d'), 'type': 'poginuo'}))
                counts['fell'] += 1
            elif on and re.match(r'^[А-ЯЂЈЉЊЋЏT]', t) and not re.match(r'^(?:Презиме|Партизани|1941)', t):
                print('UNREAD', p, t)
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))


if __name__ == '__main__':
    main()
