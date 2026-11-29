"""
*Доњи Комрен* (Библиотека "Хроника села" 069; Poreklo library, doc 00000126), a book across units, on Donji Komren by
Niš. Its appendix "Погинули Доњокомренчани у Другом светском рату" (scan pp. 153-155), numbered, Cyrillic, the surname
and the given name in capitals, the father in brackets: "9. КОСТИЋ (Алексе) ГОРЧА, земљорадник, рођен 1921. године у
Доњем Комрену, ..." The OCR reads Ћ as Б, 'Б, Т1, Тт or Тх in the capitals (mended).

The appendix holds all the village's dead of the war: the fighters are taken, the movement's people as activists or
participants (the mixed lists' rule, _poreklo_bios.kind); the women and children killed in the bombing of April 1941
and of 1944, the hostages and the other civilians are out.

Output: data-extraction/poreklo/komren-entries.json (IDs 9172xxxxxx, by the appendix's number).
Usage: python data-extraction/parse_komren.py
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

BOOK = 'komren.json'
OUT = HERE / 'poreklo' / 'komren-entries.json'
PREFIX = '9172'
TITLE = 'Donji Komren'
LIST = 'Poginuli Donjokomrenčani u Drugom svetskom ratu'
VILLAGE = 'Donji Komren, Niš'
START = re.compile(r'^\d{1,2}\.\s*\S')
NAME = re.compile(r"^(?P<no>\d{1,2})\.\s*(?P<last>['\"]?[А-ЯЂЈЉЊЋЏ][^\s(]+)\s*(?:\((?P<fat>[^)]+)\)|(?P<init>[А-Я])\.)\s*(?P<given>['\"]?[А-ЯЂЈЉЊЋЏ'][А-ЯЂЈЉЊЋЏ' ]+?[А-ЯЂЈЉЊЋЏ)]*)\s*[,.]?\s*(?P<rest>(?:[а-я]|погин|рођ).*)$")


def surname(w: str) -> str:
    w = w.strip('"\'').replace('ИШ/Гћ', 'ИЛИЋ').replace("'Б", 'Ћ').replace('СГ ОЈ', 'СТОЈ').replace('СГОЈ', 'СТОЈ').replace('ТОЦОР', 'ТОДОР')
    w = re.sub(r'И(?:Т[1тх)]|Б|ћ|Ћ)$', 'ИЋ', w)
    return latin(w).capitalize()


def main():
    V.corpus()
    book = load(BOOK)
    items = B.paragraphs(book, range(153, 161), START, begin='ПОГИНУЛИ ДОЊОКОМРЕНЧАНИ', end='Прилози', any_line=True,
                         skip=re.compile(r'^\d{3}$|ХРОНИКА|^Прилог'))
    split = []
    for r in items:                                    # an entry whose number the OCR lost runs on in the one before
        for part in re.split(r"(?<!\d\.)\s(?=['\"]?[А-ЯЂЈЉЊЋЏ]{4,}\S*\s*\([А-ЯЂЈЉЊЋЏ][а-я]+\)\s*[А-ЯЂЈЉЊЋЏ']{3,})", r['text'].replace('Ј ОВ', 'ЈОВ')):
            split.append({**r, 'text': part if re.match(r'^\d', part) else f'99. {part}'})
    entries, counts, extra = [], Counter(), 900
    for r in split:
        t = re.sub(r'\s+', ' ', r['text']).replace('СГ ОЈ', 'СТОЈ').replace('Ј ОВ', 'ЈОВ').replace('Г РУЈ А', 'ГРУЈА')
        m = NAME.match(t)
        if not m:
            print('UNREAD', t[:90])
            continue
        rest = m.group('rest')
        role = None if re.search(r'погину\w* у НО[БР]', rest) else B.kind(rest)
        if role == 'out':
            counts['out'] += 1
            continue
        given = re.sub(r'[\'")\s]', '', m.group('given')).replace('ЊУБ', 'ЉУБ').replace('БОРЧЗЕ', 'ЂОРЂЕ').replace('БУРБА', 'ЂУРЂА')
        born = re.search(r'рођен\w*\s+(1[89]\d\d)', rest)
        d = V.death(latin(rest))
        place = d.get('place', '') or B.died_at(rest)
        death = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': '' if re.match(r'NO[BR]', place) else place,
                 'type': 'ubijen' if re.search(r'стрељ|убиј|заклан', rest) else 'poginuo'}
        p = {'last': surname(m.group('last')), 'father': latin(m.group('fat') or m.group('init') or ''),
             'given': V.given_word(given.capitalize()), 'nick': '', 'born': born.group(1) if born else ''}
        body = re.sub(r'^\d{1,2}\.\s*', '', t)
        no = int(m.group('no'))
        if no == 99:
            extra += 1
            no = extra
        entries.append(B.record(f'{PREFIX}{no:06d}', p, book=book, page=r['page'], offset=0, title=TITLE,
                                list_title=LIST, info=f'{LIST}: {latin(body)}', born_in=VILLAGE, death=death, role=role))
        entries[-1].pop('source_page')
        counts[role or 'fighter'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries:
        print(f"  {e['name']} {e['birth_year']} {e.get('role', '')} † {e['death_year']} {e.get('death_place', '')!r} | {e['additional_info'][49:140]}")


if __name__ == '__main__':
    main()
