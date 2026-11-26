"""
*На матури револуције II* (Poreklo library, doc 00010004), a book across units: memoirs of the gymnasium pupils of
Kragujevac and Šumadija in the war. Its list of the book's authors, "Аутори књиге „На матури револуције“" (scan pp.
430-436, book pp. 424-430), Cyrillic, the surname first, then what each was when the book appeared: "Хаџић Ната,
носилац Партизанске споменице 1941, Београд". Those the list names holders of the spomenica 1941 are taken; the other
authors are not (the list says nothing of their war).

Output: data-extraction/poreklo/matura-entries.json (IDs 9179xxxxxx, in the list's order).
Usage: python data-extraction/parse_matura.py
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

BOOK = 'matura.json'
OUT = HERE / 'poreklo' / 'matura-entries.json'
PREFIX = '9179'
OFFSET = 6
TITLE = 'Na maturi revolucije II'
LIST = 'Autori knjige „Na maturi revolucije”, nosioci Partizanske spomenice 1941'
NAME = re.compile(r"^[\[\"'”]?(?P<last>[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+(?:\s*[–-]\s*[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)?)\s+(?P<given>[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)"
                  r"(?:\s*[–-]\s*(?P<nick>[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+))?\s*[,|\]Ј]\s*(?P<rest>.*)$")
FIX = [('Тоцосије', 'Тодосије'), ('ВитаЈносилац', 'Вита, носилац'), ('Раденко,|', 'Раденко,'), ('”byth', 'Ђурић'), ('екић Рајица', 'Јекић Рајица')]


def main():
    V.corpus()
    book = load(BOOK)
    rows, on = [], False
    for p in range(430, 437):
        for ln in page_lines(book, p)[0]:
            t = re.sub(r'\s+', ' ', ln.text.strip())
            for a, b in FIX:
                t = t.replace(a, b)
            if 'АУТОРИ КЊИГЕ' in t:
                on = True
                continue
            if not on or re.fullmatch(r'\d{3}|„НА МАТУРИ РЕВОЛУЦИЈЕ“', t):
                continue
            m = NAME.match(t)
            if m and ln.x0 < 700:
                rows.append({'page': p, 'm': m, 'rest': m.group('rest')})
            elif rows and not m:
                rows[-1]['rest'] += ' ' + t
    entries, counts = [], Counter()
    for r in rows:
        rest = re.sub(r'\s+', ' ', r['rest'])
        if 'споменице' not in rest and 'Споменице' not in rest:
            counts['no spomenica'] += 1
            continue
        m = r['m']
        p = {'last': '-'.join(V.name_word(x) for x in re.split(r'\s*[–-]\s*', m.group('last'))), 'father': '',
             'given': V.given_word(m.group('given')), 'nick': V.given_word(m.group('nick')) if m.group('nick') else '', 'born': ''}
        info = f"{LIST}: {latin(m.group('last'))} {latin(m.group('given'))}" + (f" – {latin(m.group('nick'))}" if m.group('nick') else '') + \
               f", {latin(rest.strip(' ,.'))}."
        entries.append(B.record(f'{PREFIX}{len(entries) + 1:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                list_title=LIST, info=info, survived=True))
        counts['spomenica'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    print(' | '.join(e['name'] for e in entries))


if __name__ == '__main__':
    main()
