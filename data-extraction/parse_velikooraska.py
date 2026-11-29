"""
*Великоорашка црква и парохија* (Poreklo library, doc 00003290), a book across units, on Veliko Orašje by Velika
Plana and its parish's village Kruševo. From its chapter on the war (scan pp. 225-236, book pp. 223-234), Cyrillic,
one paragraph a man, the father's genitive between surname and given name:

    "Погинули Великоорашани и Крушевљани 1944. и 1945. године": "Андрејић Живана Милан, р. 1924, келнер, погинуо
        5. маја 1945. близу Загреба." (book pp. 223-225);
    the lists of the local veterans' association (SUBNOR): "Борци НОР-а који су умрли од 1945. до 1983. године" and
        its list of 24 November 1985: "Павковић Ранка Војислав (1922–1987), земљорадник, од 24. јануара 1944, 1.
        војвођанска бригада 10. дивизије." (book pp. 225-234).

The lists mix fighters with others (the mixed lists' rule, _poreklo_bios.kind): the boy the Germans killed for a
partisan, prisoners of the April war, the Salonika veterans the association took in later and men who came to the
village after the war are not taken; the movement's people who never fought are activists or participants.

Output: data-extraction/poreklo/velikooraska-entries.json (IDs 9145xxxxxx: the fallen from 1, the veterans from 101).
Usage: python data-extraction/parse_velikooraska.py [--sample N]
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

BOOK = 'velikooraska.json'
OUT = HERE / 'poreklo' / 'velikooraska-entries.json'
PREFIX = '9145'
OFFSET = 2
TITLE = 'Velikooraška crkva i parohija'
FELL = 'Poginuli Velikoorašani i Kruševljani 1944. i 1945. godine'
VETS = 'Borci NOR-a iz spiskova SUBNOR-a Veliko Orašje'
SKIP = re.compile(r'^\d{3} [А-Я]|^\d{3} Историјски|^СУБНОР ВЕЛИКО ОРАШЈЕ|^[А-ЯЂЈЉЊЋЏ][а-я]+ [А-ЯЂЈЉЊЋЏ][а-я]+$(?<!ић)')
NOT_FELL = re.compile(r'убили га Немци|несрећним случајем')


def born_in(rest: str) -> str:
    if 'Крушев' in rest and 'Крушевц' not in rest:
        return 'Kruševo, Velika Plana'
    if re.search(r'(?:р\.|рођен\w*)\s*(?:1[89]\d\d\.?\s*)?(?:у|од)\s', rest):
        return ''
    return 'Veliko Orašje, Velika Plana'


def main():
    V.corpus()
    book = load(BOOK)
    fell = B.paragraphs(book, range(225, 228), begin='ВЕПИКООРАШАНИ', end='Међу жртвама рата', skip=SKIP)
    vets = B.paragraphs(book, range(227, 237), begin='УМРПИ од 1945', end='Ови спискови бораца', skip=SKIP)
    entries, counts = [], Counter()
    for no, (lst, items) in enumerate(((FELL, fell), (VETS, vets))):
        for i, r in enumerate(items, 1 if no == 0 else 101):
            r['text'] = r['text'].replace('Пазар', 'Лазар')
            p = B.person(r['text'])
            if not p:
                print('UNREAD', r['page'], r['text'][:90])
                continue
            text = re.sub(r'\s*\d{3}$', '', r['text']).strip()
            info = f'{lst}: {latin(text)}'
            death = {}
            role = None
            if lst == FELL:
                if NOT_FELL.search(text):
                    role = B.kind(text.replace('погинуо', ''))
                    if role == 'out' or 'убили га Немци' in text:
                        counts['out'] += 1
                        continue
                else:
                    d = V.death(latin(p['rest']))
                    death = {'year': p['died'] or d.get('year', ''), 'date': d.get('date', ''),
                             'place': d.get('place', '') or B.died_at(text), 'type': 'umro' if 'умро' in text else 'poginuo'}
            else:
                role = B.kind(text)
                if role == 'out':
                    counts['out'] += 1
                    print('  out:', text[:100])
                    continue
            entries.append(B.record(f'{PREFIX}{i:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                    list_title=lst, info=info, born_in=born_in(p['rest']), death=death,
                                    survived=lst == VETS, role=role))
            counts[(lst[:8], role or 'fighter')] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    if '--sample' in sys.argv:
        random.seed(5)
        for e in random.sample(entries, min(int(sys.argv[sys.argv.index('--sample') + 1]), len(entries))):
            print(f"  {e['name']} {e['birth_year']} [{e['born_in']}] {e.get('role', '')} † {e['death_year']} "
                  f"{e.get('death_place', '')!r} {e['units']} | {e['additional_info'][:110]}")


if __name__ == '__main__':
    main()
