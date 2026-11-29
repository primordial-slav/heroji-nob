"""
*Календеровци* (Poreklo library, doc 00002110), a book across units, on Kalenderovci by Derventa. The names on the
monument "Слава палим борцима са подручја општине Календеровци за ослобођење наше земље у току II свјетског рата и наше
револуције" (scan pp. 36-37, book pp. 36-37), two columns of the surname, the father's initial and the given name:
"Бобар Р. Јово  Гвозденовић Г. Жарко" (37 fighters, the book: "пало је под оружјем и у борбама широм Југославије").

The OCR's marks for Ђ and Ћ in the capitals are read here ("Т)." Ђ., "hypo Ђуро, "bople Ђорђе). The list of the
area's civilian victims after it is out.

Output: data-extraction/poreklo/kalenderovci-entries.json (IDs 9166xxxxxx, the left column, then the right).
Usage: python data-extraction/parse_kalenderovci.py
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

BOOK = 'kalenderovci.json'
OUT = HERE / 'poreklo' / 'kalenderovci-entries.json'
PREFIX = '9166'
OFFSET = 0
TITLE = 'Kalenderovci'
LIST = 'Pali borci sa područja opštine Kalenderovci (spomenik palim borcima NOR-a)'
FIX = [('Т).', 'Ђ.'), ('T).', 'Ђ.'), ('"ћ.', 'Ћ.'), ('"hypo', 'Ђуро'), ('"bople', 'Ђорђе'), ('"Вукић', 'Ђукић'), ('Ј оканић', 'Јоканић'),
       ('Ј арчевић', 'Јарчевић'), ('ћекић', 'Ћекић'), (' O. ', ' О. '), ('Ковачевић И Стојан', 'Ковачевић И. Стојан')]
PAIR = re.compile(r'([А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)\s+([А-ЯЂЈЉЊЋЏ])\.\s*([А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)')


def main():
    V.corpus()
    book = load(BOOK)
    left, right, on = [], [], False
    for p in (36, 37):
        for ln in page_lines(book, p)[0]:
            t = ln.text.strip()
            for a, b in FIX:
                t = t.replace(a, b)
            if 'пишу имена бораца' in t:
                on = True
                continue
            if not on or re.fullmatch(r'\d{2}', t):
                continue
            if 'Споменик палим' in t:
                on = False
                break
            found = PAIR.findall(t)
            for i, m in enumerate(found):
                (left if i == 0 else right).append((p, m))
    entries, counts = [], Counter()
    for no, (p, (last, init, given)) in enumerate(left + right, 1):
        rec = {'last': V.name_word(last), 'father': latin(init), 'given': V.given_word(given), 'nick': '', 'born': ''}
        entries.append(B.record(f'{PREFIX}{no:06d}', rec, book=book, page=p, offset=OFFSET, title=TITLE, list_title=LIST,
                                info=f'{LIST}: {latin(last)} {latin(init)}. {latin(given)}.', death={'type': 'poginuo'}))
        counts['fell'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    print(' '.join(e['name'] for e in entries))


if __name__ == '__main__':
    main()
