"""
*Главинци: хроника и родослови* (Библиотека "Хроника села" 107; Poreklo library, doc 00000183), a book across units,
on Glavinci by Jagodina. Two lists of its chapter on the war (scan pp. 83-84, book pp. 81-82), Cyrillic:

    the men of Glavinci who fought in the Yugoslav army's last operations until 15 May 1945, the names run on in one
        paragraph ("Благојевић Ранђел, Васиљевић Живко, ...", read here from the page, its words mended where the OCR
        mixed two lines: Јевремовић Светозар, Константиновић Божидар), and the five of them wounded;
    "Током другог светског рата животе су изгубили:", numbered, the father in brackets: "6. Миленковић (Проке) Радашин,
        р. 10. 4. 1920, земљорадник, борац Беличке чете, у НОР–у од 1941, стрељан на Бањици 15. 2. 1942. године."

Of the war's dead those the bio names fighters are taken (the mixed lists' rule): a man shot at Banjica, one the
Chetniks killed in the village, one the Germans killed and a prisoner of war who died of his wounds after coming home
are not.

Output: data-extraction/poreklo/glavinci-entries.json (IDs 9163xxxxxx: the fighters from 1, the dead from 101).
Usage: python data-extraction/parse_glavinci.py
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

BOOK = 'glavinci.json'
OUT = HERE / 'poreklo' / 'glavinci-entries.json'
PREFIX = '9163'
OFFSET = 2
TITLE = 'Glavinci: hronika i rodoslovi'
VILLAGE = 'Glavinci, Jagodina'
FOUGHT = 'U završnim operacijama Jugoslovenske armije do 15. maja 1945. godine učestvovali su kao borci'
DEAD = 'Tokom Drugog svetskog rata živote su izgubili'
NAMES = ('Благојевић Ранђел, Васиљевић Живко, Васиљевић Славко, Васиљевић Станко, Ђорђевић Гаврило, Ђорђевић Драгољуб, '
         'Илић Живадин, Јевремовић Драгиша, Јевремовић Милашин, Јевремовић Радомир, Јевремовић Светозар, Јевтић Милан, '
         'Јовановић Животије, Јовановић Милан, Константиновић Божидар, Мијушковић Радосав, Мијаиловић Гаврило, Милић Радмило, '
         'Миладиновић Љубисав, Миладиновић Светислав, Миленковић Милун, Миленковић Радован, Милетић Животије, Милетић Сава, '
         'Милошевић Бранко, Милошевић Марко, Милошевић Милан, Милошевић Милун, Миљковић Живомир, Недељковић Ђурђе, '
         'Николић Василије, Николић Владимир, Обрадовић Десимир, Обрадовић Новица, Обрадовић Спира, Обрадовић Чедомир, '
         'Петровић Војислав, Петровић Живота, Танасковић Владимир, Танасковић Јован, Танасковић Петар, Танасковић Радоје, '
         'Филиповић Андреа')
WOUNDED = {'Јевремовић Драгиша': '', 'Миленковић Радован': ' два пута', 'Недељковић Ђурђе': '', 'Танасковић Радоје': '',
           'Филиповић Андреа': ''}


def main():
    V.corpus()
    book = load(BOOK)
    entries, counts = [], Counter()
    for no, name in enumerate(NAMES.split(', '), 1):
        last, given = name.split()
        info = f'{FOUGHT}: {latin(name)}.' + (f' Ranjen{latin(WOUNDED[name])}.' if name in WOUNDED else '')
        p = {'last': V.name_word(last), 'father': '', 'given': V.given_word(given), 'nick': '', 'born': ''}
        entries.append(B.record(f'{PREFIX}{no:06d}', p, book=book, page=83, offset=OFFSET, title=TITLE, list_title=FOUGHT,
                                info=info, born_in=VILLAGE))
        counts['fought'] += 1
    items = B.paragraphs(book, (83, 84), re.compile(r'^\d{1,2}\.\s*\S+\s+\('), begin='животе су изгубили', any_line=True,
                         end='Кроз Главинце', skip=re.compile(r'ХРОНИКА СЕЛА|^у од$|^од$'))
    for r in items:
        t = re.sub(r'\s+', ' ', r['text']).replace('10.06радовић', '10. Обрадовић').replace('НОР- у', 'НОР-у')
        t = re.sub(r'(\d{4}\. године\.)\d{2}$', r'\1', t)
        nm = re.match(r'^(\d{1,2})\.\s*', t)
        body = t[nm.end():]
        m = re.match(r'^(?:(?P<last>[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+) \((?P<f1>[^)]+)\) (?P<given>[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)|'
                     r'(?P<given2>[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+) \((?P<f2>[^)]+)\) (?P<last2>[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)),\s*(?P<rest>.*)$', body)
        if not m:
            print('UNREAD', body[:80])
            continue
        rest = m.group('rest').replace('пог.', 'погинуо')
        role = B.kind(rest)
        if role == 'participant' and re.search(r'pog\.|poginu', latin(rest)):
            role = None                                  # "у НОР–у 1944. године, пог. код Оџака у Босни"
        if role == 'out':
            counts['out'] += 1
            continue
        born = re.search(r'р\.\s*(?:\d{1,2}\.\s*\d{1,2}\.\s*)?(1[89]\d\d)', rest)
        if m.group('last') and not m.group('last').endswith('ић') and m.group('given').endswith('ић'):
            last, given = m.group('given'), m.group('last')              # "Слободан (Гвоздена) Јосијевић"
        else:
            last, given = m.group('last') or m.group('last2'), m.group('given') or m.group('given2')
        p = {'last': V.name_word(last), 'father': latin(m.group('f1') or m.group('f2')),
             'given': V.given_word(given), 'nick': '', 'born': born.group(1) if born else ''}
        d = V.death(latin(rest))
        death = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': d.get('place', '') or B.died_at(rest),
                 'type': 'umro' if 'умро' in rest else 'nestao' if 'нестао' in rest else
                 'ubijen' if 'стрељан' in rest else 'poginuo'}
        entries.append(B.record(f'{PREFIX}{100 + int(nm.group(1)):06d}', p, book=book, page=r['page'], offset=OFFSET,
                                title=TITLE, list_title=DEAD, info=f'{DEAD}: {latin(body)}', born_in=VILLAGE, death=death,
                                role=role))
        counts['fell'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries[-7:]:
        print(f"  {e['name']} {e['birth_year']} † {e.get('death_date', e['death_year'])} {e.get('death_place', '')!r} {e['units']}")


if __name__ == '__main__':
    main()
