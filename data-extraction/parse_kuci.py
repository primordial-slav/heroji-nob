"""
*Племе Кучи, етничка историја* (Миљан Јокановић; Poreklo library, doc 00003507), a book across units, on the Kuči
clan by Podgorica. From its chapter "Погинули Кучи у НОР-у ... у Другом свјетском рату 1941–1945." and the pages on
the Kuči men of the 1st Proletarian brigade (scan pp. 887-899, book pp. 886-898), Cyrillic, the father's possessive
between surname and given name:

    "а) Народни хероји" (15) and "б) Борци и старјешине" (324): "305. Рашовић Малишин Перо, 1903. Момче, 27. 7. 1943.
        Бар, стрељан." (born, village, the day and place of death);
    the Kuči men of the 1st Proletarian brigade on the day it was formed (21 December 1941), 54, and those who came to
        it from the overseas brigade: "29. Маровић Ников Мило, рођен, 1915. Брскут, пог. 21. 1. 1942. ..."

    "д) Кучи – носиоци Партизанске споменице 1941." (104), a short bio each (pp. 897-903).

A man in several lists is one record (his entries joined; the brigade's men are of the 1. proleterska). The victims of
fascist terror ("в) Жртве фашистичког терора") are out.

Output: data-extraction/poreklo/kuci-entries.json (IDs 9160xxxxxx, by first appearance).
Usage: python data-extraction/parse_kuci.py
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

BOOK = 'kuci.json'
OUT = HERE / 'poreklo' / 'kuci-entries.json'
PREFIX = '9160'
OFFSET = 1
TITLE = 'Pleme Kuči, etnička istorija'
HEROES = 'Poginuli Kuči u NOR-u 1941-1945: narodni heroji'
FELL = 'Poginuli Kuči u NOR-u 1941-1945: borci i starješine'
FIRST = 'Kuči u Prvoj proleterskoj brigadi na dan njenog formiranja, 21. decembra 1941.'
OVERSEAS = 'Kuči koji su iz Prekomorske brigade ušli u sastav Prve proleterske'
SPOMENICA = 'Kuči - nosioci „Partizanske spomenice 1941.”'
CU, CL = 'А-ЯЂЈЉЊЋЏ', 'а-яђјљњћџ'
START = re.compile(rf'^\S{{0,20}}?\s?(?:\d{{1,3}}\s?\.\s*)?[{CU}][{CL}]+\s+["\'{CU}ћ]\S*\s+["\'{CU}ћ]')
HEAD = re.compile(r'(НАРОДНИ\s+\S+|носиоци|БОР\S* И СТАРЈЕШИНЕ|формирања бригаде|из Прекоморске)')
NAME = re.compile(rf'^\S{{0,20}}?\s?(?:\d{{1,3}}\s?\.\s*)?(?P<last>[{CU}][{CL}]+)\s+(?:(?P<init>[{CU}])\.\s*|(?P<fat>["\'{CU}ћ][{CL}]*[{CU}]?[{CL}]+)\s+)'
                  rf'(?P<given>["\'{CU}ћ][{CL}]+(?:\s?[-–]\s?[{CU}][{CL}]+)?)\s*(?:\((?P<mother>[^)]+)\)\s*)?,?\s*(?P<rest>.*)$')
FIX = [('ћуров', 'Ђуров'), ("'ћуров", 'Ђуров'), ('"ћуров', 'Ђуров'), ("'Буров", 'Ђуров'), ("'Боков", 'Ђоков'), ("'Боко", 'Ђоко'),
       ("'Буро", 'Ђуро'), ('ћирков', 'Ћирков'), ("'ћирков", 'Ћирков'), ('Пстров', 'Петров'), ('Псгров', 'Петров'),
       ('Мија јлов', 'Мијајлов'), ('Ворђи ја', 'Ђорђија'), ("'ћорђије", 'Ђорђије'), ('Бељо', 'Вељо'), ('БоГданов', 'Богданов'),
       ('Николигг', 'Николин'), ('М итован', 'Милован'), ('Лак. Ђокова', 'Л. Ђокова'), ('М0јсија', 'Мојсија'),
       ('РадоваНОв', 'Радованов'), ("Сш'анишин", 'Станишин'), ('Сиаић', 'Спаић'), ('Cliaqu', 'Спаић'), ('Чараиић', 'Чарапић'),
       ('Чараћић', 'Чарапић'), ('Чарааић', 'Чарапић'), ('Llapaáuh', 'Чарапић'), ('Byjaltuh', 'Вујачић'), ('Поиовић', 'Поповић'),
       ('СИеван', 'Стеван'), ("Илијина 'Борђија", 'Илијина Ђорђија'), ('С Пасов', 'Спасов'), ('Г рујица', 'Грујица'), ('Брауновић ← ', 'Брауновић-'), ('Мирашсв', 'Мирашев'), ('ВукосавовРадомир', 'Вукосавов Радомир'), ('Итијин', 'Илијин')]


def fixed(t: str) -> str:
    for a, b in FIX:
        t = t.replace(a, b)
    return re.sub(r'\s+', ' ', t).strip()


def main():
    V.corpus()
    book = load(BOOK)
    lists = [(HEROES, FELL, B.paragraphs(book, range(887, 895), START, begin='НАРОДНИ', end='ЖРТВЕ ФАШИСТИЧКОГ', head=HEAD,
                                          any_line=True, skip=re.compile(r'ПЛЕМЕ КУЧИ|МиљАн ЈОКАНОВИ'))),
             (FIRST, OVERSEAS, B.paragraphs(book, range(896, 906), START, begin='формирана је 21. децембра', head=HEAD,
                                             any_line=True, skip=re.compile(r'ПЛЕМЕ КУЧИ|ППЕМЕ КУЧИ|МиљАн ЈОКАНОВИ|МИЊАН ЈОКАНОВИ|^Свега на дан|^Ван састава|^„ПАРТИЗАНСКЕ'),
                                             end='РЕГИСТАР'))]
    people: dict[tuple, dict] = {}
    order = []
    for first_title, second_title, items in lists:
        for r in items:
            t = fixed(r['text'])
            head = r['head']
            title = (HEROES if 'НАРОДНИ' in head else FELL) if first_title == HEROES else \
                    (SPOMENICA if 'носиоци' in head else OVERSEAS if 'Прекоморске' in head else FIRST)
            m = NAME.match(t)
            if not m:
                print('UNREAD', r['page'], t[:80])
                continue
            last = V.name_word(m.group('last'))
            fat = (m.group('fat') or m.group('init') or '').strip('"\'')
            given = V.given_word(re.split(r'\s?[-–]\s?', m.group('given').strip('"\''))[0])
            nick = re.split(r'\s?[-–]\s?', m.group('given'))[1] if re.search(r'[-–]', m.group('given')) else ''
            key = (last, latin(fat)[:4], given)
            rest = m.group('rest').strip(' ,.')
            body = re.sub(r'^\S{0,20}?\s?\d{1,3}\s?\.\s*', '', t)
            person = people.get(key)
            if not person:
                person = people[key] = {'page': r['page'], 'parts': [], 'death': None, 'born': '', 'village': '',
                                        'father': latin(fat), 'nick': V.given_word(nick) if nick else '', 'units': set(),
                                        'last': last, 'given': given}
                order.append(key)
            person['parts'].append(f'{title}: {latin(body)}')
            years = re.findall(r'\b(1[89]\d\d)\b', rest)
            person['born'] = person['born'] or (years[0] if years else '')
            vm = re.search(r'(?:1[89]\d\d|18_)\.?\s*(?:г\.\s*)?([ДГ]\.\s*)?([А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+(?:\s[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)?)', rest)
            if vm and not person['village']:
                person['village'] = latin((vm.group(1) or '') + vm.group(2))
            if title in (FIRST, OVERSEAS):
                person['units'].add(1)
            fell = title in (HEROES, FELL) or bool(re.search(r'\bпог|\bПог|погин', rest))
            if fell and not person['death'] and len(years) >= 2 or (title in (HEROES, FELL) and not person['death']):
                d = V.death(latin(rest))
                when = [y for y in years[1:] if '1941' <= y <= '1946']
                person['death'] = {'year': d.get('year') or (when[0] if when else ''), 'date': d.get('date', ''),
                                   'type': 'ubijen' if 'стрељ' in rest or 'стријељ' in rest else 'poginuo'}
    entries, counts = [], Counter()
    for no, key in enumerate(order, 1):
        person = people[key]
        p = {'last': person['last'], 'father': person['father'], 'given': person['given'], 'nick': person['nick'],
             'born': person['born']}
        village = person['village']
        entries.append(B.record(f'{PREFIX}{no:06d}', p, book=book, page=person['page'], offset=OFFSET, title=TITLE,
                                list_title=person['parts'][0].split(':')[0], info='. '.join(person['parts']) + '.',
                                born_in=f'{village}, Podgorica' if village and village not in ('Podgorica', 'Podgor') else
                                ('Podgorica' if village else ''), death=person['death'],
                                units=sorted(person['units']) or None))
        counts[('fell' if person['death'] else 'lived', bool(person['units']))] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries[::40]:
        print(f"  {e['name']} {e['birth_year']} [{e['born_in']}] † {e['death_year']} {e['units']} | {e['additional_info'][:120]}")


if __name__ == '__main__':
    main()
