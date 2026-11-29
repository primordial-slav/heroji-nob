"""
*Змајево: Прилози за монографију* (Poreklo library, doc 00009056), a book across units, on Zmajevo by Vrbas. From its
chapter on the war (scan pp. 145-149):

    the men of Zmajevo taken to forced labour who fled in 1943 and joined the Soviet partisans, and the movement's
        people the occupiers killed ("Тодор А. Бујандрић, ухапшен у Тителу као активни сарадник НОП, одведен у Сегедин
        и убијен након мучења");
    "За време II светског рата, у оружаним јединицама НОВЈ-е или партизанским одредима учествовали су Змајевчани и то:",
        the given name first: "Стеван Ж. Степанов, земљорадник, борац од 1944, погинуо ...".

The OCR reads л as д and Л as А in this book ("Мидан", "ААекса"): the names are read as the site's names know them
best, the common words mended. A man in both lists is one record; the men of the Soviet partisan units the book counts
among Zmajevo's fighters of the NOVJ and the partisan detachments, as it does. The victims of the raids with no word
of their part are out.

Output: data-extraction/poreklo/zmajevo-entries.json (IDs 9177xxxxxx, by first appearance).
Usage: python data-extraction/parse_zmajevo.py
"""
from __future__ import annotations

import itertools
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
import parse_trebinjci_pali as T  # noqa: E402
from _parser_scaffold import cyrillic_to_latin as latin  # noqa: E402
from poreklo_text import load, page_lines  # noqa: E402

BOOK = 'zmajevo.json'
OUT = HERE / 'poreklo' / 'zmajevo-entries.json'
PREFIX = '9177'
OFFSET = 0
TITLE = 'Zmajevo: Prilozi za monografiju'
NOVJ = 'U oružanim jedinicama NOVJ ili partizanskim odredima učestvovali su Zmajevčani'
SOVIET = 'Odvedeni na prinudni rad koji su 1943. pobegli i priključili se sovjetskim partizanima'
KILLED = 'Aktivisti NOP-a iz Zmajeva koje je okupator ubio'
VILLAGE = 'Zmajevo, Vrbas'
WORDS = {'посде': 'после', 'сдужбеник': 'службеник', 'стодар': 'столар', 'биди': 'били', 'иди': 'или', 'бидо': 'било',
         'учествовади': 'учествовали', 'стојхар': 'столар', 'стрељан': 'стрељан', 'Аустра': 'Аустра', 'сарад–': 'сарад–',
         'МаАом': 'Малом', 'Аошињу': 'Лошињу', 'Аахауу': 'Дахауу', 'ТитеАу': 'Тителу', 'отпочеАо': 'отпочело'}
NAME = re.compile(r"^[·.]?\s*(?P<given>[А-ЯЂЈЉЊЋЏ][А-ЯЂЈЉЊЋЏа-яђјљњћџ]+)\s+(?:(?P<init>[А-ЯЂЈЉЊЋЏЗCA-Z3])\s?\.\s*|·\s*(?P<init2>[А-Я])\.\s*)?"
                  r"[„>]?(?P<last>[А-ЯЂЈЉЊЋЏ>][А-ЯЂЈЉЊЋЏа-яђјљњћџ]+)\s*[,.]?\s*(?P<rest>.*)$")


def best(w: str, table) -> str:
    """the reading of a name the site knows best, д read as л and A as Л where it helps"""
    w = w.replace('>К', 'Ж').replace('Бура', 'Ђура').replace('Борће', 'Ђорђе')
    w = re.sub(r'^АА', 'Ал', w)
    spots = [i for i, c in enumerate(w) if c in 'дА']
    tries = {w} | ({'Д' + w[1:], 'Л' + w[1:]} if w.startswith('А') else set())
    for combo in itertools.product((0, 1), repeat=min(len(spots), 5)):
        v = list(w)
        for i, on in zip(spots, combo):
            if on:
                v[i] = 'л' if w[i] == 'д' else 'Л'
        tries.add(''.join(v))
    return max(tries, key=lambda x: (table[latin(x.upper())], x == w))


def mend(t: str) -> str:
    return ' '.join(WORDS.get(x, x) for x in t.split())


def main():
    V.corpus()
    book = load(BOOK)
    people: dict[tuple, dict] = {}
    order = []
    section, prose, last_was_name = None, '', False
    for p in range(145, 150):
        for ln in page_lines(book, p)[0]:
            t = re.sub(r'\s+', ' ', ln.text.strip())
            if re.fullmatch(r'\d{3}|·', t):
                continue
            m = NAME.match(t)
            is_name = bool(m) and ln.x0 > 700 and re.search(r',|\.$|ступио|борац', t) and not re.search(r'учествовади су|То су|биди:', t)
            if not is_name:
                if last_was_name and ln.x0 > 700:            # a new paragraph after a list: a new section's prose
                    prose = ''
                if order and last_was_name and ln.x0 < 700:
                    people[order[-1]]['cur'][2] += ' ' + t   # an entry's second line
                    continue
                prose += ' ' + t
                last_was_name = False
                continue
            if not last_was_name:                            # the prose before this list tells what it is
                section = (SOVIET if 'совјетским партизанима' in prose else NOVJ if 'НОВЈ' in prose else
                           KILLED if re.search(r'сарадни|убијен|стрељан', prose) and 'заробљ' not in prose else 'out')
            last_was_name = True
            if section == 'out':
                counts_out = 1
            last = latin(best(m.group('last'), T._names)).capitalize()
            given = latin(best(m.group('given'), T._given)).capitalize()
            init = (m.group('init') or m.group('init2') or '').replace('3', 'З').replace('C', 'С')
            rest = m.group('rest')
            sec = section
            if section in (SOVIET, KILLED) and re.search(r'ухапшен|стрељан|убијен|спаљен', rest):
                sec = KILLED if re.search(r'сарадни|НОП|партиз', rest) else 'out'
            key = (last, given)
            person = people.get(key)
            if not person:
                person = people[key] = {'page': p, 'parts': [], 'init': latin(init), 'sec': sec}
                order.append(key)
            person['parts'].append([sec, f'{given} {latin(init) + ". " if init else ""}{last}', rest])
            person['cur'] = person['parts'][-1]
    entries, counts = [], Counter()
    for no, key in enumerate(order, 1):
        person = people[key]
        parts = [x for x in person['parts'] if x[0] != 'out']
        if not parts:
            counts['out'] += 1
            continue
        last, given = key
        texts = [f"{sec}: {name}, {latin(mend(re.sub(r'[–-] ', '', rest).strip(' ,.')))}" for sec, name, rest in parts]
        role = 'activist' if all(sec == KILLED for sec, _, _ in parts) else None
        alltext = ' '.join(r for _, _, r in parts)
        fell = re.search(r'погину|убијен|нестао|стрељан|спаљен', alltext)
        d = V.death(latin(alltext)) if fell else {}
        death = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': d.get('place', '') or B.died_at(alltext),
                 'type': 'nestao' if 'нестао' in alltext else 'ubijen' if re.search(r'убијен|стрељан|спаљен', alltext) else 'poginuo'} if fell else None
        rec = {'last': last, 'father': person['init'], 'given': given, 'nick': '', 'born': ''}
        entries.append(B.record(f'{PREFIX}{no:06d}', rec, book=book, page=person['page'], offset=OFFSET, title=TITLE,
                                list_title=parts[0][0], info='. '.join(texts) + '.', born_in=VILLAGE, death=death,
                                survived=not fell and 'живи' in alltext, role=role))
        entries[-1].pop('source_page')
        counts[role or 'fighter'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    print(' | '.join(e['name'] for e in entries))


if __name__ == '__main__':
    main()
