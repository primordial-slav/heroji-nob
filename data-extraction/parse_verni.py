"""
*Верни отаџбини и позиву: Активне старешине Југословенске војске у Народноослободилачком рату* (Иван Матовић;
Poreklo library, doc 00010144), a book across units. Its fifth part, "Погинули на ратним задацима" (scan pp. 179-201,
book pp. 177-199): 135 officers and NCOs of the prewar army who died in the war, the names in capitals, a short bio
each: "БЕГОВИЋ МИЛОШ Новак (1910), наредник ЈВ. Са групом антифашиста избегао из окупираног Београда, па ратовао на
југу Србије у саставу Расинског, Топличког и Јабланичког одреда. Погинуо у Црној Трави 1944, на дужности команданта
Војног курса." Then the author's supplement: the prewar officers and NCOs of today's Podgorica municipality who fell
in the NOVJ, a name and a year each: "БОГОЈЕВИЋ М. НИКОЛА (1909)".

The OCR reads Ћ as Б, Љ as Њ and Л as П in the capitals (name_word and given_word read them as the site's names).
Who never fought in the liberation war is not taken (the mixed lists' rule): the pilots and officers killed in the
April war of 1941 and the men who died in the prisoner-of-war camps; an officer who led the movement's organization
in a camp is an activist.

Output: data-extraction/poreklo/verni-entries.json (IDs 9148xxxxxx: the bios from 1, the supplement from 501).
Usage: python data-extraction/parse_verni.py [--sample N]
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

BOOK = 'verni.json'
OUT = HERE / 'poreklo' / 'verni-entries.json'
PREFIX = '9148'
OFFSET = 2
TITLE = 'Verni otadžbini i pozivu: Aktivne starešine Jugoslovenske vojske u Narodnooslobodilačkom ratu'
LIST = 'Poginuli na ratnim zadacima'
SUPP = 'Starešine JV rodom sa teritorije današnje opštine Podgorica poginule na ratnim dužnostima'
CU, CL = 'А-ЯЂЈЉЊЋЏ', 'а-яђјљњћџ'
CAPS = rf'[{CU}][{CU} ]*[{CU}]'
START = re.compile(rf'^>?\s*[{CU}]{{3,}}(?:[–-][{CU}]{{3,}})?\s+(?:[{CU}{CL}]\.\s*)?[{CU}]{{2,}}\b(?![а-я])')
SKIP = re.compile(r'Иван МА ?ТОВИ|ПОГИНУЛИ НА РАТНИМ|ВЕРНИ ОТАЏБИНИ|^Део Пети')
PERSON = re.compile(rf'^>?\s*(?P<last>[{CU}]{{3,}}(?:[–-][{CU}]{{3,}})?)\s+(?:(?P<init>[{CU}{CL}])\.\s*)?'
                    rf'(?P<given>[{CU}]{{2,}}(?:\s+[{CU}]{{2,}})?)(?:\s+(?P<father>[{CU}][{CL}]+))?\s*'
                    rf'(?:\((?P<born>\d{{4}})\))?\s*,?\s*(?P<rest>.*)$')
APRIL_ONLY = re.compile(r'Априлском рату|априла 1941|logor|логор|заробљени|заробљен')
FOUGHT = re.compile(r'НОР|НОВ|НОП|партизан|одред|бригад|устаник|Устаник|батаљон|дивизиј|корпус|штаб|илегал')


def given(w: str) -> tuple[str, str]:
    parts = w.split()
    return V.given_word(parts[0].capitalize()), (V.given_word(parts[1].capitalize()) if len(parts) > 1 else '')


def main():
    V.corpus()
    book = load(BOOK)
    bios = B.paragraphs(book, range(179, 202), START, begin='ПОГИНУЛИ НА', end='Ево тог', skip=SKIP, any_line=True)
    supp = B.paragraphs(book, range(199, 202), START, begin='Ево тог', skip=SKIP, any_line=True)
    entries, counts = [], Counter()
    for lst, items, first in ((LIST, bios, 1), (SUPP, supp, 501)):
        for i, r in enumerate(items, first):
            text = r['text'].lstrip('> ')
            m = PERSON.match(text)
            if not m:
                print('UNREAD', r['page'], text[:80])
                continue
            g, nick = given(m.group('given'))
            last = V.name_word(m.group('last').capitalize())
            p = {'last': last, 'father': latin(m.group('init') or m.group('father') or '').capitalize(),
                 'given': g, 'nick': nick, 'born': m.group('born') or ''}
            rest = m.group('rest')
            role = None
            if lst == LIST:
                if APRIL_ONLY.search(rest) and not FOUGHT.search(rest):
                    counts['out'] += 1
                    continue
                role = B.kind(rest)
                if role == 'out' and FOUGHT.search(rest):
                    role = 'participant'
                if role == 'out':
                    counts['out'] += 1
                    continue
            d = V.death(latin(rest))
            death = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': d.get('place', '') or B.died_at(rest),
                     'type': 'umro' if re.search(r'\bУмро|\bумро', rest) else 'poginuo'}
            if lst == SUPP:
                death = {'type': 'poginuo'}
            name = f"{p['last'].upper()} {p['father'] + '. ' if p['father'] else ''}{p['given'].upper()}"
            info = f'{lst}: {latin(text)}'
            e = B.record(f'{PREFIX}{i:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE, list_title=lst,
                         info=info, death=death, role=role)
            if lst == SUPP:
                e['born_in'] = 'Podgorica'
            entries.append(e)
            counts[(lst[:8], role or 'fighter')] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    if '--sample' in sys.argv:
        random.seed(5)
        for e in random.sample(entries, min(int(sys.argv[sys.argv.index('--sample') + 1]), len(entries))):
            print(f"  {e['name']} {e['birth_year']} {e.get('role', '')} † {e['death_year']} {e.get('death_place', '')!r} "
                  f"{e['units']} | {e['additional_info'][28:140]}")


if __name__ == '__main__':
    main()
