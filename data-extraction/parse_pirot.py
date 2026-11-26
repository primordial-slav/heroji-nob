"""
*Пиротска гимназија 1879-1979* (Poreklo library, doc 00008518), a book across units. Its chapter "Ученици гимназије
изгинули у Народноослободилачком рату" (scan pp. 363-366, book pp. 291-294): the 25 names of former pupils on the
marble plaque of 1951 in the school's hall, in two columns ("1. Предраг М. Бошковић  14. Милорад В. Живковић"), then
short bios of some of them ("СЛОБОДАН М. ЈОВАНОВИЋ погинуо као комесар чете."), joined here to their names.

Two names of the plaque (nos. 20 and 21) the OCR lost past reading wait for the scan. The school's teachers and pupils
the Chetniks killed, named after the bios as victims, are out.

Output: data-extraction/poreklo/pirot-entries.json (IDs 9182xxxxxx, by the plaque's number).
Usage: python data-extraction/parse_pirot.py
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

BOOK = 'pirot.json'
OUT = HERE / 'poreklo' / 'pirot-entries.json'
PREFIX = '9182'
OFFSET = 72
TITLE = 'Pirotska gimnazija 1879-1979'
LIST = 'Učenici gimnazije izginuli u Narodnooslobodilačkom ratu (spomen-ploča iz 1951. u auli Gimnazije)'
ITEM = re.compile(r"(?P<no>\d{1,2})\s*[.–·“-]\s*(?P<given>[А-ЯЂЈЉЊЋЏ][а-яђјљњћџА-Я]+)\s+(?:(?P<init>[А-ЯЂЈЉЊЋЏCBO\"'][Б]?)\s*[.–·-]\s*)?(?P<last>[А-ЯЂЈЉЊЋЏT][А-ЯЂЈЉЊЋЏа-яђјљњћџ/ImuаЗPHM]+)")
PLAQUE = {6: ('Србислав', '', 'Танчић'), 4: ('Светозар', 'Б', 'Пантелић'), 24: ('Борисав', 'В', 'Митровић'),
          23: ('Десимир', 'А', 'Видановић'), 2: ('Драгутин', 'С', 'Костић'), 3: ('Предраг', 'С', 'Костић'),
          7: ('Александар', 'П', 'Ђирић'), 5: ('Никола', 'Ђ', 'Димитријевић'), 17: ('Александар', '', 'Златковић'),
          16: ('Љубисав', 'Ч', 'Петровић')}


def main():
    V.corpus()
    book = load(BOOK)
    names: dict[int, tuple] = {}
    on = False
    for ln in page_lines(book, 363)[0]:
        t = re.sub(r'\s+', ' ', ln.text.strip())
        if 'од 1941. до 1945. године:' in t:
            on = True
            continue
        if not on:
            continue
        if re.match(r'^[А-ЯЂЈЉЊЋЏ]{3,} [А-Я]\. [А-Я]', t):
            break
        for m in ITEM.finditer(t):
            no = int(m.group('no'))
            if 1 <= no <= 25:
                names.setdefault(no, (m.group('given'), (m.group('init') or '').strip('"\''), m.group('last')))
    names.update(PLAQUE)                                  # the names the OCR mangled, read on the page as printed
    bios: dict[str, str] = {}
    text = []
    for p in range(363, 367):
        for ln in page_lines(book, p)[0]:
            text.append(re.sub(r'\s+', ' ', ln.text.strip()))
    full = ' '.join(text)
    full = full[:full.find('Осим бораца изгинулих')] if 'Осим бораца изгинулих' in full else full
    for m in re.finditer(r"([А-ЯЂЈЉЊЋЏ]{3,})\s+(?:[А-Я]\.\s+)?([А-ЯЂЈЉЊЋЏ]{3,}(?:ВИ[БТ]:?|ИБ|ИТ:)?)\s*:?\s*(.*?)(?=\s[А-ЯЂЈЉЊЋЏ]{3,}\s+(?:[А-Я]\.\s+)?[А-ЯЂЈЉЊЋЏ]{4,}|$)", full):
        key = (m.group(1)[:5] + re.sub(r'(?:ВИ[БТ]:?|ИБ|ИТ:)$', '', m.group(2))[:5]).upper()
        bios.setdefault(key, m.group(3).strip())
    entries, counts = [], Counter()
    for no in sorted(names):
        given, init, last = names[no]
        last = re.sub(r'(?:И[БТ]:?|ИБ|ИЋ|И/Ih)$', 'ИЋ', last.upper()).capitalize() if last.isupper() else last
        p = {'last': V.name_word(last), 'father': latin(init.replace('C', 'С').replace('B', 'В').replace('O', 'О')), 'given': V.given_word(given),
             'nick': '', 'born': ''}
        bio = next((b for k, b in bios.items() if k.startswith(given.upper()[:5]) and last.upper()[:4] in k), '')
        info = f"{LIST}: {no}. {latin(given)} {latin(init) + '. ' if init else ''}{p['last']}." + (f' {latin(bio)}' if bio else '')
        fell = re.search(r'погину|умро|убијен|стрељан', bio)
        y = re.search(r'(194[1-5])', bio)
        death = {'year': y.group(1) if y else '', 'type': 'umro' if 'Умро' in bio or 'умро' in bio else 'poginuo'}
        entries.append(B.record(f'{PREFIX}{no:06d}', p, book=book, page=363, offset=OFFSET, title=TITLE, list_title=LIST,
                                info=info, death=death))
        counts['with bio' if bio else 'name only'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    print(' | '.join(e['name'] for e in entries))


if __name__ == '__main__':
    main()
