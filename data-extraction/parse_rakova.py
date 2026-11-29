"""
*Ракова - село крај Мораве* (Жарко Крупеж; Библиотека "Хроника села" 158; Poreklo library, doc 00000216), a book
across units, on Rakova by Čačak (scan pp. 259-262, book pp. 251-254):

    the fighters who survived, named in one sentence ("Вера Крупеж, Милостива Крупеж, ... Никола Стојанић и други"),
    the two holders of the spomenica 1941 among them, and the 42 dead of 1941-1945 whose names the monument by the
    village hall bears, the father in brackets: "14. Крупеж (Милована) Живко, погинуо на Копаонику 16.07.1944. године".

The monument's list mixes fighters with others (the mixed lists' rule): a man who fell in a battle or died of his
wounds is a fighter; the hostages the Germans shot at Čačak in December 1941, the dead of the camps, those the Ustaše
or the Germans killed in the village or at home, and two men the Chetniks killed in 1947 are not taken.

Output: data-extraction/poreklo/rakova-entries.json (IDs 9133xxxxxx: the dead by their number, the survivors from 101).
Usage: python data-extraction/parse_rakova.py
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
import _poreklo_lists as L  # noqa: E402
import _village_books as V  # noqa: E402
from poreklo_text import load, page_lines  # noqa: E402

BOOK = 'rakova.json'
OUT = HERE / 'poreklo' / 'rakova-entries.json'
PREFIX = '9133'
OFFSET = 8
TITLE = 'Rakova - selo kraj Morave'
VILLAGE = 'Rakova, Čačak'
DEAD = 'Poginuli 1941-1945. (imena na spomeniku ispred seoskog doma)'
ALIVE = 'Aktivni borci za slobodu koji su preživeli rat'
FOUGHT = re.compile(r'poginu\w* (?:na|kod|u selu|u Bosni|u Bosanskom|u Komaran)|umr\w* od posledica ranjavanja|ranili ga', re.I)
# the survivors' sentence as printed (p. 259; the scan scatters "Секу-ла" and "Је-лић" over three lines)
SURVIVORS = ['Вера Крупеж', 'Милостива Крупеж', 'Милка Крупеж', 'Предраг – Шиштег Крупеж', 'Секула Крупеж',
             'Мирко Крупеж', 'Саво Крупеж', 'Веселин Јелић', 'Велибор Ристић', 'Сретен Бошковић', 'Милош Весковић',
             'Радич Стојанић', 'Никола Стојанић']
NOT = re.compile(r'streljal|streljan|logor|zaklal|zaklana|mučenja|ubili ga Nemci|ubijen od četnika|ubili ga četnici|'
                 r'u Rakovi|od granate', re.I)


def main():
    V.corpus()
    book = load(BOOK)
    text = {p: [l.text.strip() for l in page_lines(book, p)[0]] for p in range(259, 263)}
    lines, page_of = [], {}
    on = False
    for p in range(259, 263):
        for t in text[p]:
            if 'сеоског дома' in t:
                on = True
                continue
            if t.startswith('Требало је записати'):
                on = False
            if on and not re.fullmatch(r'\d{1,3}', t):
                lines.append(t)
                for n in L.items([t], 1):
                    page_of.setdefault(n, p)
    got = L.items(lines, 1)
    entries, counts = [], Counter()
    for n in sorted(got):
        t = got[n]
        p = L.person(t)
        if not p:
            print('UNREAD', n, t)
            continue
        rest = L.read(p['rest']).strip(' ,.')
        fought = bool(FOUGHT.search(rest)) and not NOT.search(rest)
        if not fought:
            counts['out'] += 1
            continue
        d = V.death(rest)
        f = f" ({p['father']})" if p['father'] else ''
        e = L.entry(f'{PREFIX}{n:06d}', p, book=book, page=page_of.get(n, 260), offset=OFFSET, title=TITLE,
                    list_title=DEAD, born_in=VILLAGE, info=f"{DEAD}: {p['last']}{f} {p['given']}, {rest}.",
                    death_year=d.get('year', ''), death_place=d.get('place', ''), fell=True,
                    death_type='umro' if rest.startswith('umr') else 'poginuo')
        if d.get('date'):
            e['death_date'] = d['date']
        entries.append(e)
        counts['fell'] += 1
    # the survivors and the two holders of the spomenica (p. 259)
    holders = {'Предраг', 'Секула'}
    names = SURVIVORS
    for i, nm in enumerate(names, 101):
        parts = re.sub(r'\s*[–-]\s*\S+', '', nm).split()       # "Предраг – Шиштег Крупеж"
        nick = re.search(r'[–-]\s*(\S+)', nm)
        if len(parts) < 2:
            continue
        given, last = parts[0], parts[-1]
        p = {'last': V.name_word(last), 'father': '', 'given': V.given_word(given),
             'nick': V.given_word(nick.group(1)) if nick else ''}
        spom = given in holders and last.startswith('Круп')
        info = f"{ALIVE}: {p['given']} {p['last']}" + (f" - {p['nick']}" if p['nick'] else '') + '.' + \
            (' Od preživelih boraca sela Rakove nosilac spomenice 1941. godine.' if spom else '')
        entries.append(L.entry(f'{PREFIX}{i:06d}', p, book=book, page=259, offset=OFFSET, title=TITLE,
                               list_title=ALIVE, born_in=VILLAGE, info=info, survived=True))
        counts['survived'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries:
        print(f"  {e['soldier_id']} {e['name']} | {e.get('death_date', e['death_year'])} {e.get('death_place', '')} | {e['additional_info'][:110]}")


if __name__ == '__main__':
    main()
