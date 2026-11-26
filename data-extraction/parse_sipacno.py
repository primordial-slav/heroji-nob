"""
*Шипачно код Невесиња* (Poreklo library, doc 00002664), a book across units, on Šipačno by Nevesinje. Two of its lists
(scan pp. 61-63, book pp. 66-68), Cyrillic, the father's genitive before the given name:

    "Списак бораца Шипачке ударне чете 1941. године", by family, the surname once and the men under it: "Дамјанац
        Ђорђа Лука командир чете / Риста Владо / Риста Бориша ...";
    "Погинули борци на страни партизана у рату 1941-1945.": "Дамјанац Обрена Васо, рођен 1920. године, погинуо 8.
        новембра 1944. године у селу Пустољане код Невесиња."

A man in both lists is one record. Five lines of the company's list under Дамјанац hold a father's name with no given
name (the OCR lost it: Вула, Стојана, Крста, Тривка twice) and wait for the scan. The lists after them, the colonists
the Balli Kombëtar shot in Kosovo in 1941 and the victims of the Italian bombing and of the Ustaše, are out.

Output: data-extraction/poreklo/sipacno-entries.json (IDs 9158xxxxxx, by first appearance).
Usage: python data-extraction/parse_sipacno.py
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

BOOK = 'sipacno.json'
OUT = HERE / 'poreklo' / 'sipacno-entries.json'
PREFIX = '9158'
OFFSET = -5
TITLE = 'Šipačno kod Nevesinja'
VILLAGE = 'Šipačno, Nevesinje'
COMPANY = 'Spisak boraca Šipačke udarne čete 1941. godine'
FELL = 'Poginuli borci na strani partizana u ratu 1941-1945.'
CU, CL = 'А-ЯЂЈЉЊЋЏ', 'а-яђјљњћџ'


def word(w: str) -> str:
    w = w.strip('"\'').replace('ћор', 'Ђор').replace('Бор', 'Ђор').replace('ћет', 'Ћет').replace('Bojo', 'Војо')
    w = w.replace('"hypo', 'Ђуро').replace('hypo', 'Ђуро').replace('Бој а', 'Боја').replace('Г аврипа', 'Гаврила')
    return w.replace('Бер', 'Ђер') if w.startswith('Бер') else w


def main():
    V.corpus()
    book = load(BOOK)
    people: dict[tuple, dict] = {}
    order = []
    # the company's list
    surname, on = '', False
    for p in (61, 62):
        for ln in page_lines(book, p)[0]:
            t = re.sub(r'\s+', ' ', ln.text.strip()).replace('Бој а', 'Боја').replace('Г аврипа', 'Гаврила').replace('Ј евта', 'Јевта')
            if 'Списак бораца' in t:
                on = True
                continue
            if not on or re.fullmatch(r'\d{2}', t):
                continue
            if t.startswith('в)'):
                on = False
                break
            parts = [word(x) for x in t.split()]
            if ln.x0 < 4500:                                              # a family's first line: its surname
                surname, parts = parts[0], parts[1:]
            if len(parts) < 2 or not re.fullmatch(rf'[{CU}][{CL}]+', parts[1]):
                continue                                                  # a father with no given name (the OCR)
            fat, given, duty = parts[0], parts[1], ' '.join(parts[2:]).strip(' .')
            key = (surname, fat, given)
            people[key] = {'page': p, 'parts': [f'{COMPANY}: {latin(surname)} {latin(fat)} {latin(given)}' +
                                                (f', {latin(duty)}' if duty else '')], 'death': None, 'born': ''}
            order.append(key)
    # the fallen
    items = B.paragraphs(book, (62, 63), re.compile(rf'^["\']?[{CU}][{CL}]+ ["\'{CU}][{CL}]+ [{CU}]'), begin='в) ',
                         end='г) ', any_line=True)
    for r in items:
        t = re.sub(r'\s+', ' ', r['text'])
        m = re.match(rf'^["\']?(?P<last>[{CU}][{CL}]+) (?P<fat>["\'{CU}ћ]\S+) (?P<given>[{CU}][{CU}{CL}]+),? (?P<rest>.*)$', t)
        if not m:
            print('UNREAD', t[:80])
            continue
        last, fat, given = word(m.group('last')), word(m.group('fat')), word(m.group('given')).capitalize()
        rest = m.group('rest')
        key = (last, fat, given)
        person = people.get(key)
        if not person:
            person = people[key] = {'page': r['page'], 'parts': [], 'death': None, 'born': ''}
            order.append(key)
        person['parts'].append(f'{FELL}: {latin(last)} {latin(fat)} {latin(given)}, {latin(rest)}')
        born = re.search(r'рођен\w*\s+(1[89]\d\d)', rest)
        person['born'] = born.group(1) if born else ''
        d = V.death(latin(rest))
        person['death'] = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': d.get('place', '') or B.died_at(rest),
                           'type': 'poginuo'}
    entries, counts = [], Counter()
    for no, key in enumerate(order, 1):
        last, fat, given = key
        person = people[key]
        p = {'last': V.name_word(last), 'father': latin(fat), 'given': V.given_word(given), 'nick': '', 'born': person['born']}
        entries.append(B.record(f'{PREFIX}{no:06d}', p, book=book, page=person['page'], offset=OFFSET, title=TITLE,
                                list_title=person['parts'][0].split(':')[0], info='. '.join(person['parts']) + '.',
                                born_in=VILLAGE, death=person['death']))
        counts['fell' if person['death'] else 'company'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries[::5]:
        print(f"  {e['name']} {e['birth_year']} † {e['death_year']} {e.get('death_place', '')!r} | {e['additional_info'][:130]}")


if __name__ == '__main__':
    main()
