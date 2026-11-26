"""
*Село Босут у Срему (1706 - 2006.)* (Poreklo library, doc 00001716), a book across units, on Bosut by Sremska
Mitrovica. From its chapter on the war (scan pp. 134-140, book pp. 133-139), Cyrillic, the father's name (nominative)
in brackets:

    the village's partisans by unit, after the official lists: "Борци Босутске чете" (the company of July 1942), "Борци
        Друге/Треће/Четврте/Шесте војвођанске бригаде", "Борци Мачванског партизанског одреда", each a short bio:
        "5. Дрмановић (Нега) Светозар – Цвеја Пура, Босут, 1916, земљорадник. Ступио у Босутску чету августа 1942, а
        погинуо априла 1943. у Босуту.";
    those Ilinka Čekerinac's book "Село Босут у рату" names and the official lists do not, by the year they joined:
        "Ступили у партизане 1942. године: Малешевић (Јован) Жика (1923-1942)", "Миражић Драгољуб, борац".

A man of the company who left it in August 1942 and went to the Chetniks or vanished among them is a deserter and
gets no record (one who left it and came back to fight does); the pages after the lists, on the Bosut men of the
other side, are out.

Output: data-extraction/poreklo/bosut-entries.json (IDs 9151xxxxxx: the unit lists from 1, the year lists from 301).
Usage: python data-extraction/parse_bosut.py [--sample N]
"""
from __future__ import annotations

import json
import random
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

BOOK = 'bosut.json'
OUT = HERE / 'poreklo' / 'bosut-entries.json'
PREFIX = '9151'
OFFSET = 1
TITLE = 'Selo Bosut u Sremu (1706-2006.)'
VILLAGE = 'Bosut, Sremska Mitrovica'
CU, CL = 'А-ЯЂЈЉЊЋЏ', 'а-яђјљњћџ'
NAME = rf'[{CU}][{CL}]+(?:\s*[–-]\s*[{CU}][{CL}]+)?\s+(?:\([{CU}][{CL}]+\)\s*|[{CU}]\.\s*)?[{CU}][{CL}]+'
START = re.compile(rf'^\S*?(?:\d{{1,3}}\.\s*)?{NAME}(?:\s*[–-]\s*[{CU}][{CL}]+(?:\s+[{CU}][{CL}]+)?)?\s*(?:,|\(|$)')
HEAD = re.compile(r'^(Борци [^:]+?|Ступили\s*у\s*партизане 194\d\. године):?\s*\S{0,3}$')
UNITS = {'Друге војвођанске': [18], 'Треће војвођанске': [57], 'Четврте војвођанске': [76],
         'Шесте војвођанске': [83], 'Мачванског': [109], 'Босутске чете': []}
SKIP = re.compile(r'^\d{2} [А-ЯA-Z]|^\d{2} Исто|^Илинка Чекеринац|^Према попису|^Следећи борци|^бораца:$|партизан\. Од тога')
DESERTED = re.compile(r'напустио чету(?!.*(?:вратио|погинуо|борио))|нестао у четницима|прешао у четнике|у четнике')


def main():
    V.corpus()
    book = load(BOOK)
    items = B.paragraphs(book, range(134, 141), START, begin='Борци Босутске чете', end='Мањи број Босућана',
                         head=HEAD, skip=SKIP, any_line=True)
    entries, counts, n = [], Counter(), {'unit': 0, 'year': 300}
    split = []
    for r in items:                                  # two lines of a year list the OCR read as one
        r['text'] = re.sub(r'(?<=[а-яђјљњћџ])Џ', 'џ', r['text'])
        for part in re.split(rf'(?:(?<=\d\))|(?<=борац))\s+(?:\S+\s+)?(?={NAME}(?:\s*[–-]\s*[{CU}][{CL}]+)?\s*(?:,|\(|$))',
                             r['text']) if r['head'].startswith('Ступили') else [r['text']]:
            split.append({**r, 'text': part})
    for r in split:
        text = re.sub(r'^\S*?(?=[А-ЯЂЈЉЊЋЏ][а-я])', '', r['text'], count=1) if not re.match(r'^\d', r['text']) else r['text']
        text = re.sub(r'^\d{1,3}\.\s*', '', text)
        text = re.sub(r'\s*\d{2}(?=\s|$)(?<=[а-я.]\d\d)', '', text)                         # a footnote's number
        text = re.sub(rf'^([{CU}][{CL}]+)\s*[–-]\s*([{CU}][{CL}]+)(?=\s+[{CU}(])', r'\1-\2', text)   # "Спаић – Будисављевић"
        m = re.match(rf'^(?P<last>[{CU}][{CL}]+(?:-[{CU}][{CL}]+)?)\s+(?:\((?P<father>[{CU}][{CL}]+)\)\s*|(?P<init>[{CU}])\.\s*)?'
                     rf'(?P<given>[{CU}][{CL}]+)(?:\s*[–-]\s*(?P<nick>[{CU}][{CL}]+(?:\s+[{CU}][{CL}]+)?))?\s*(?P<rest>.*)$', text)
        if not m:
            print('UNREAD', r['page'], text[:90])
            continue
        rest = m.group('rest').strip(' ,')
        if DESERTED.search(rest):
            counts['deserter'] += 1
            continue
        yrs = re.match(r'^\((1[89]\d\d)\s*[–-]\s*(1[89]\d\d)\)', rest)
        born = yrs.group(1) if yrs else (re.search(r'\b(1[89]\d\d)\b', rest[:40]) or [None, ''])[1] or ''
        last = '-'.join(V.name_word(x) for x in m.group('last').split('-'))
        p = {'last': last, 'father': V.given_word(m.group('father')) if m.group('father') else latin(m.group('init') or ''), 'given': V.given_word(m.group('given')),
             'nick': latin(m.group('nick') or ''), 'born': born}
        head = re.sub(r'Ступили\s*у\s*', 'Ступили у ', r['head'])
        year_list = head.startswith('Ступили')
        units = next((u for k, u in UNITS.items() if k in head), [])
        if year_list:
            key, title = 'year', f'{latin(head)} (iz knjige „Selo Bosut u ratu”, a nema ih u zvaničnim spiskovima)'
        else:
            key, title = 'unit', latin(head)
        n[key] += 1
        died = yrs.group(2) if yrs else ''
        fell = bool(re.search(r'погинуо|погинула|убијен|умро од|стрељан', rest)) or (bool(died) and int(died) <= 1945)
        d = V.death(latin(rest)) if fell else {}
        death = {'year': d.get('year', '') or died, 'date': d.get('date', ''),
                 'place': d.get('place', '') or B.died_at(rest), 'type': 'umro' if 'утопио' in rest or 'Умро' in rest else
                 'ubijen' if 'убијен' in rest else 'poginuo'} if fell else None
        info = f'{title}: {latin(text)}'
        entries.append(B.record(f'{PREFIX}{n[key]:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                list_title=title, info=info, born_in=VILLAGE, death=death,
                                survived=not fell and bool(died), units=units or None))
        counts[(key, 'fell' if fell else 'lived')] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    if '--sample' in sys.argv:
        random.seed(5)
        for e in random.sample(entries, min(int(sys.argv[sys.argv.index('--sample') + 1]), len(entries))):
            print(f"  {e['name']} {e['birth_year']} † {e['death_year']} {e.get('death_place', '')!r} {e['units']} | "
                  f"{e['additional_info'][:130]}")


if __name__ == '__main__':
    main()
