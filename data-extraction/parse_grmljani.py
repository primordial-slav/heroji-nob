"""
*Вријеме трајања и коријени опстајања: Село Грмљани* (Poreklo library, doc 00007962), a book across units, on Grmljani
by Trebinje (Bobani). Its lists of the village's people in the war (scan pp. 145-147, book pp. 141-143), Cyrillic:

    "Тако су из Грмљана у НОВЈ-е и ПОЈ-је учествовали и то:" 1-58, a name and what he was: "33. Ковач Ђорђо, борац",
        "14. Божић Анђелко, официр ОЗН-е", "16. Пјанић Сава – стари, одборник НОО-а" (the later ranks in the JNA too);
    "Погинули борци из Грмљана у НОВЈ-е": "4. Пјанић (Јовице) Урош, рођен 1920. погинуо 1942.г.";
    "Носиоци партизанске споменице 1941. године" (4);
    "Девојке омладинке активисти НОП-а (1941—1945)" (23) and "Припадници НОП-а чије су активности биле у селу" (17).

A man of the first list named in the fallen's or the spomenica's is one record (where the first list holds one man of
that name). A councillor of the NOO or a political worker with no word of fighting is an activist, and so are the
girls and the village's people of the movement. Those the enemy arrested (named in the lists before) add nothing;
those who died of hunger are out.

Output: data-extraction/poreklo/grmljani-entries.json (IDs 9157xxxxxx: the first list by its number, the rest from 101).
Usage: python data-extraction/parse_grmljani.py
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

BOOK = 'grmljani.json'
OUT = HERE / 'poreklo' / 'grmljani-entries.json'
PREFIX = '9157'
OFFSET = 4
TITLE = 'Vrijeme trajanja i korijeni opstajanja: Selo Grmljani'
VILLAGE = 'Grmljani, Trebinje'
L1 = 'Iz Grmljana su u NOVJ i POJ učestvovali'
L2 = 'Poginuli borci iz Grmljana u NOVJ'
L3 = 'Nosioci partizanske spomenice 1941. godine'
L4 = 'Devojke omladinke aktivisti NOP-a (1941-1945)'
L5 = 'Pripadnici NOP-a čije su aktivnosti bile u selu'
HEADS = [('учествовали и то', L1), ('Погинули борци из', L2), ('Носиоци партизанске', L3), ('Девојке омладинке', L4),
         ('Припадници НОП-а чије', L5), ('Хапшени од стране', None), ('Умрли од глади', None)]
CU, CL = 'А-ЯЂЈЉЊЋЏ', 'а-яђјљњћџ'
ITEM = re.compile(rf'(?:^|\s)(?:\d{{1,2}}а?\.\s*)?(?P<last>[{CU}]\s?[{CL}]+)\s+(?:\((?P<father>[^)]+)\)\s*)?(?P<given>["\'“]?[{CU}][{CL}]+)'
                  rf'(?:\s*[–—-]+\s*["\'“]?(?P<nick>[{CU}][{CL}]+))?(?P<rest>(?:(?!\s\d{{1,2}}\.\s)[^\d])*(?:\d{{4}}[^\d]*(?:\d{{4}}[^\d]*)?)?)')


def given_of(w: str) -> str:
    w = w.strip('"\'“')
    return V.given_word(re.sub(r'^Б(?=[ое]р|ур|уро)', 'Ђ', w).replace('Еуро', 'Ђуро'))


def main():
    V.corpus()
    book = load(BOOK)
    lists: dict[str, list] = {k: [] for _, k in HEADS if k}
    cur = None
    for p in range(145, 148):
        for ln in page_lines(book, p)[0]:
            t = re.sub(r'\s+', ' ', ln.text.strip()).replace('П јанић', 'Пјанић').replace('Ј ов', 'Јов').replace('Ј ове', 'Јове')
            for key, name in HEADS:
                if key in t:
                    cur = name
                    t = ''
                    break
            if not t or cur is None or re.fullmatch(r'\d{3}', t):
                continue
            t = re.sub(r'^[^\d.А-Я]+\.?\s*', '', t)                    # the OCR's junk where numbers stood
            for m in ITEM.finditer(t):
                lists[cur].append({'page': p, **m.groupdict()})
    people, counts = [], Counter()
    by_name: dict[tuple, list] = {}
    for no, r in enumerate(lists[L1], 1):
        rest = r['rest'].strip(' ,.')
        p = {'last': V.name_word(r['last'].replace(' ', '')), 'father': '', 'given': given_of(r['given']),
             'nick': V.given_word(r['nick']) if r['nick'] else '', 'born': ''}
        role = None if re.search(r'борац|официр|подофицир|интендант|итедант', rest) else 'activist'
        person = {'id': no, 'p': p, 'page': r['page'], 'parts': [f"{L1}: {latin(r['last'])} {latin(r['given'].strip(chr(34)))}" +
                  (f" – {latin(r['nick'])}" if r['nick'] else '') + (f", {latin(rest)}" if rest else '')], 'role': role, 'death': None}
        people.append(person)
        by_name.setdefault((p['last'], p['given']), []).append(person)
    extra = 100
    for lst in (L2, L3, L4, L5):
        for r in lists[lst]:
            rest = r['rest'].strip(' ,.')
            p = {'last': V.name_word(r['last'].replace(' ', '')), 'father': latin(r['father'] or '').capitalize(),
                 'given': given_of(r['given']), 'nick': '', 'born': ''}
            born = re.search(r'рођен\w*\s+(1[89]\d\d|10\d\d)', rest)
            p['born'] = born.group(1).replace('10', '19', 1) if born and born.group(1).startswith('10') else (born.group(1) if born else '')
            part = f"{lst}: {latin(r['last'])}" + (f" ({latin(r['father'])})" if r['father'] else '') + f" {latin(r['given'])}" + \
                   (f", {latin(rest)}" if rest else '')
            same = by_name.get((p['last'], p['given']), [])
            if lst in (L2, L3) and len(same) == 1:
                person = same[0]
                person['parts'].append(part)
                person['p']['father'] = person['p']['father'] or p['father']
                person['p']['born'] = person['p']['born'] or p['born']
            else:
                extra += 1
                person = {'id': extra, 'p': p, 'page': r['page'], 'parts': [part], 'death': None,
                          'role': 'activist' if lst in (L4, L5) else None}
                people.append(person)
                by_name.setdefault((p['last'], p['given']), []).append(person)
            if lst == L2:
                y = re.search(r'погинуо\s+(19\d\d)', rest)
                person['death'] = {'year': y.group(1) if y else '', 'type': 'poginuo'}
                person['role'] = None
    entries = []
    for person in people:
        death = person['death']
        info = '. '.join(person['parts']) + '.'
        entries.append(B.record(f"{PREFIX}{person['id']:06d}", person['p'], book=book, page=person['page'], offset=OFFSET,
                                title=TITLE, list_title=person['parts'][0].split(':')[0], info=info, born_in=VILLAGE,
                                death=death, role=person['role']))
        counts[('fell' if death else 'lived', person['role'] or 'fighter')] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts), {k: len(v) for k, v in lists.items()})
    for e in entries[::7]:
        print(f"  {e['name']} {e['birth_year']} {e.get('role', '')} † {e['death_year']} | {e['additional_info'][:140]}")


if __name__ == '__main__':
    main()
