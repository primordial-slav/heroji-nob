"""
*Љубање и Збојштица* (Данило Станојевић; Poreklo library, doc 00004275), a book across units, on Ljubanje and
Zbojštica by Užice. From its chapter on the war (scan pp. 202-210), Cyrillic, the given name first, the father's
initial or name in brackets, the surname:

    the local people's liberation committee (MNOO) of Ljubanje, from 18 October 1944: "Милутин Д. Лазаревић, секретар
        одбора," (p. 202);
    "Учесници НОБ-а 1944 - 1945:", the men who joined the NOV in November and December 1944 or were mobilized into its
        operational, rear and building units: "Добросав С. Васиљевић" (pp. 205-207);
    "Погинули у Другом светском рату 1941 – 1945. из Љубања:", numbered, a short bio each: "4. Милан (Милорад) Ђурић,
        рођен у Љубањама 1917. Живео у Београду. Борац Тринаесте пролетерске бригаде, погинуо 28. ... 1945 код Новске".

A man in several lists is one record. The war's dead are read by the mixed lists' rule (_poreklo_bios.kind): the
committee's secretary the Germans shot in Norway is an activist, the Chetniks, the soldiers of the old army lost in the
April war, the civilians killed, the occupation's municipal president, a special policeman and a man the partisans
killed in 1941 are out. The municipal court of 1945 is not the movement and is not taken.

Output: data-extraction/poreklo/ljubanje-entries.json (IDs 9159xxxxxx, by first appearance).
Usage: python data-extraction/parse_ljubanje.py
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

BOOK = 'ljubanje.json'
OUT = HERE / 'poreklo' / 'ljubanje-entries.json'
PREFIX = '9159'
TITLE = 'Ljubanje i Zbojštica'
VILLAGE = 'Ljubanje, Užice'
MNOO = 'Mesni narodnooslobodilački odbor Ljubanje (od 18. oktobra 1944)'
NOB = 'Učesnici NOB-a 1944-1945'
DEAD = 'Poginuli u Drugom svetskom ratu 1941-1945. iz Ljubanja'
CU, CL = 'А-ЯЂЈЉЊЋЏ', 'а-яђјљњћџ'
FIX = [('Г уаурић', 'Гудурић'), ('Г ууурић', 'Гудурић'), ('Гуаурић', 'Гудурић'), ('Г урурић', 'Гудурић'), ('Гудурић', 'Гудурић'),
       ('ВиШоровић', 'Виторовић'), (' 75. ', ' '), ('СПасоје', 'Спасоје'), ('Раио B.', 'Раио В.'), ('М улић', 'Мулић'),
       ("'Битић", 'Ђитић'), ('"Битић', 'Ђитић'), ('Бити/т', 'Битић'), ('ЈБубомир', 'Љубомир'), ('Њуб', 'Љуб'), ('Г ор', 'Гор'),
       ('Млађем', 'Млађен'), (' љубојевић', ' Љубојевић'), (') ћитић', ') Ђитић'), ('PaToan', 'Ратоје'), ('"Бурић', 'Ђурић'), ('Бурић', 'Ђурић'), ('"Борђе', 'Ђорђе'), ('Борђе', 'Ђорђе')]
NAME = re.compile(rf'^(?:\d{{1,2}}\.\s*)?(?P<given>[{CU}][{CL}]+)(?:\s*[-·–]?\s*(?:"|\x27)?(?P<given2>[{CU}][{CL}]+)(?=\s+\())?\s+'
                  rf'(?:(?P<init>[{CU}]\.?)\s+|\((?P<father>[^)]+)\)\s+)?(?P<last>[{CU}][{CL}]+)\b(?P<rest>.*)$')


def fixed(t: str) -> str:
    for a, b in FIX:
        t = t.replace(a, b)
    return re.sub(r'\s+', ' ', t).strip()


def main():
    V.corpus()
    book = load(BOOK)
    people: dict[tuple, dict] = {}
    order = []

    def add(m, part, page, role=None, death=None, born=''):
        given, last = V.given_word(m.group('given')), V.name_word(m.group('last'))
        key = (last, given, (m.group('init') or (m.group('father') or '')[:1]).strip('.'))
        person = people.get(key)
        if not person:
            person = people[key] = {'page': page, 'parts': [], 'role': role, 'death': None, 'born': '',
                                    'father': latin(m.group('father') or m.group('init') or '').strip('.'),
                                    'nick': V.given_word(m.group('given2')) if m.group('given2') else ''}
            order.append(key)
        elif person['role'] and role is None:
            person['role'] = None
        person['parts'].append(part)
        person['death'] = person['death'] or death
        person['born'] = person['born'] or born
        return person

    for ln in page_lines(book, 202)[0]:                              # the committee
        t = fixed(ln.text)
        m = NAME.match(t)
        if ln.x0 > 4000 and m and re.search(r'одбор', m.group('rest')):
            add(m, f'{MNOO}: {latin(t.rstrip(",."))}', 202, role='activist')
    on = False
    for p in (205, 206, 207):                                         # the participants
        for ln in page_lines(book, p)[0]:
            t = fixed(ln.text)
            if 'Учесници Н' in t:
                on = True
                continue
            if 'Погинули у Другом' in t:
                on = False
            m = NAME.match(t)
            if on and ln.x0 > 3900 and m and not m.group('rest').strip(' .'):
                add(m, f'{NOB}: {latin(t)}', p)
    items = B.paragraphs(book, range(207, 211), re.compile(r'^\d{1,2}\.\s*[А-ЯЂЈЉЊЋЏ]'), begin='Погинули у Другом', any_line=True,
                         head=re.compile(r'Погинули у Другом светском рату.*?(из [А-ЯЂЈЉЊЋЏ][а-я]+)'),
                         skip=re.compile(r'^\d{3}\.? |^\d{4}\. '))
    for r in items:
        t = fixed(r['text'])
        t = re.sub(r'(?<=[^\s\d])\d{3}["“?]*(?=[\s.,]|$)', '', t)               # the footnotes' numbers
        m = NAME.match(t)
        if not m:
            print('UNREAD', r['page'], t[:80])
            continue
        rest = m.group('rest').strip(' ,')
        role = None if 'Сремском фронту' in rest else 'out' if 'Председник општине Љубање од децембра 1941' in rest else B.kind(rest)      # "... јануара 1945. код Шида на Сремском фронту"
        if role == 'out':
            print('  out:', t[:100])
            continue
        born = re.search(r'рођен\w*\s+(?:у\s+\S+\s+)?(1[89]\d\d)', rest)
        fell = bool(re.search(r'погину|умро|стрељан|Стрељан|убијен|Убили', rest))
        d = V.death(latin(rest)) if fell else {}
        death = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': d.get('place', '') or B.died_at(rest),
                 'type': 'ubijen' if re.search(r'трељан|бијен|Убили', rest) else 'umro' if 'умро' in rest else 'poginuo'} if fell else None
        body = latin(re.sub(r'^\d+\.\s*', '', t))
        zb = 'Збојшт' in r['head'] or 'Збојштиц' in rest[:40]
        add(m, f"{DEAD.replace('iz Ljubanja', 'iz Zbojštice') if 'Збојшт' in r['head'] else DEAD}: {body}", r['page'], role=role, death=death,
            born=born.group(1) if born else '')
    entries, counts = [], Counter()
    for no, key in enumerate(order, 1):
        person = people[key]
        last, given, _ = key
        p = {'last': last, 'father': person['father'], 'given': given, 'nick': person['nick'], 'born': person['born']}
        entries.append(B.record(f'{PREFIX}{no:06d}', p, book=book, page=person['page'], offset=0, title=TITLE,
                                list_title=person['parts'][0].split(':')[0], info='. '.join(person['parts']) + '.',
                                born_in=VILLAGE, death=person['death'], role=person['role']))
        entries[-1].pop('source_page')
        counts[('fell' if person['death'] else 'lived', person['role'] or 'fighter')] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries[::9]:
        print(f"  {e['name']} {e['birth_year']} {e.get('role', '')} † {e['death_year']} | {e['additional_info'][:120]}")


if __name__ == '__main__':
    main()
