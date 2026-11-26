"""
*Дучина - хроника села* (Милоје М. Радојевић; Poreklo library, doc 00000863), a book across units, on Dučina by Sopot
(Kosmaj). Its tables of the village's people in the war (scan pp. 49-55, book pp. 47-53):

    "Ступили у НОБ (Партизански одред) 1941. и 1942." (p. 49): ten men, the year of birth, of joining, the odred and
    the year of death, "Ивковић П. Љубомир 1910 1941 Косм. парт. од. 1983" (the narodni heroj Ljubomir Ivković Šuca);
    the scan glued its names past reading ("ћдарковић ћ4.ћ4илорад"), so they are read here from the book's other
    tables ("Умарени и умрли у логорима", "Били у логорским затворима") and the bio of Stevan Milijanović Badžak (TABLE);
    "(теренац)" is a field worker and "(курир)" a courier, both activists by the mixed lists' rule;
    "Ратне жртве сарадници НОП-а" (p. 52), eight of the movement's helpers who were killed, activists;
    "Погинули борци НОВ ступили 1944. (мобилисани)" (p. 52), thirteen, "1. Банковић Ч. Раденко 1926–1944.".

The Chetniks' dead and the victims of the other armies are not taken.

Output: data-extraction/poreklo/ducina-entries.json (IDs 9132xxxxxx: the table 1-10, the helpers from 101, the
fallen of 1944 from 201).
Usage: python data-extraction/parse_ducina.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _poreklo_lists as L  # noqa: E402
import _village_books as V  # noqa: E402
from poreklo_text import load, page_lines  # noqa: E402

BOOK = 'ducina.json'
OUT = HERE / 'poreklo' / 'ducina-entries.json'
PREFIX = '9132'
OFFSET = 2
TITLE = 'Dučina - hronika sela'
VILLAGE = 'Dučina, Sopot'
T1 = 'Stupili u NOB (Partizanski odred) 1941. i 1942.'
T2 = 'Ratne žrtve saradnici NOP-a'
T3 = 'Poginuli borci NOV stupili 1944. (mobilisani)'
# (last, father, given, born, joined, odred, died, note, role)
TABLE = [
    ('Ivković', 'P', 'Ljubomir', '1910', '1941', 'Kosmajski partizanski odred', '1983', '', None),
    ('Marković', 'M', 'Milorad', '1904', '1941', 'Kosmajski partizanski odred', '1942', 'u logoru', None),
    ('Mišić', 'T', 'Miliša', '1920', '1941', 'Kosmajski partizanski odred', '1942', '', None),
    ('Milijanović', 'D', 'Stevan', '1903', '1941', 'Kosmajski partizanski odred', '1942', '', None),
    ('Milinković', 'S', 'Radisav', '1919', '1941', 'Kosmajski partizanski odred', '1941', '', None),
    ('Milinković', 'N', 'Milorad', '1908', '1941', 'Požarevački partizanski odred', '1942', '', None),
    ('Živanović', 'S', 'Ljubomir', '1923', '1941', 'Kosmajski partizanski odred', '1983', 'terenac', 'activist'),
    ('Ivković', 'P', 'Milorad', '1904', '1941', 'Kosmajski partizanski odred', '1943', 'terenac, u logoru', 'activist'),
    ('Ivković', 'P', 'Miodrag', '1905', '1941', 'Kosmajski partizanski odred', '1943', 'kurir', 'activist'),
    ('Stevanović', 'Ž', 'Milivoje', '1924', '1942', 'Kosmajski partizanski odred', '1943', '', None),
]
BADZAK = ('Stevan Milijanović Badžak, sin Dimitrija, pošao među prvima u Kosmajski partizanski odred 1941, '
          'puškomitraljezac; poginuo januara 1942. pri povratku Odreda u Šumadiju, negde na Maljenu')


def numbered(book, page, start, stop=None):
    out, on = [], False
    for l in page_lines(book, page)[0]:
        t = l.text.strip()
        if start in t:
            on = True
            continue
        if stop and stop in t:
            break
        if on and not re.fullmatch(r'\d{1,3}', t) and t != '(МОБИЛИСАНИ)':
            out.append(t)
    return out


def main():
    V.corpus()
    book = load(BOOK)
    entries = []
    for i, (last, f, given, born, joined, odred, died, note, role) in enumerate(TABLE, 1):
        p = {'last': last, 'father': f, 'given': given, 'nick': 'Badžak' if given == 'Stevan' else ''}
        alive = int(died) > 1945
        info = f"{T1}: {last} {f}. {given}, rođen {born}, stupio {joined}, {odred}" + (f" ({note})" if note else '') + \
            f", {'umro' if alive else 'poginuo' if 'logor' not in note else 'umro'} {died}."
        if given == 'Stevan':
            info += ' ' + BADZAK + '.'
        e = L.entry(f'{PREFIX}{i:06d}', p, book=book, page=49 if given != 'Stevan' else 49, offset=OFFSET, title=TITLE,
                    list_title=T1, born_in=VILLAGE, info=info, birth=born, death_year='' if alive else died,
                    death_place='Maljen' if given == 'Stevan' else '', fell=not alive, survived=alive, role=role,
                    death_type='umro' if 'logor' in note else 'poginuo')
        entries.append(e)
    for base, title, start, stop, role in ((100, T2, 'РАТНЕ ЖРТВЕ САРАДНИЦИ', 'ПОГИНУЛИ БОРЦИ', 'activist'),
                                          (200, T3, 'ПОГИНУЛИ БОРЦИ', None, None)):
        lines = numbered(book, 52, start, stop)
        if base == 100:
            lines = [f'{n}. {t}' for n, t in enumerate(lines, 1)]
        for n, t in sorted(L.items(lines, 1).items()):
            p = L.person(t.replace('Д,', 'Д.'))
            if not p:
                print('UNREAD', title, n, t)
                continue
            yy = re.findall(r'1[89]\d\d', t)
            born, died = (yy + ['', ''])[:2]
            f = f" {p['father']}." if p['father'] else ''
            entries.append(L.entry(f'{PREFIX}{base + n:06d}', p, book=book, page=52, offset=OFFSET, title=TITLE,
                                   list_title=title, born_in=VILLAGE, info=f"{title}: {p['last']}{f} {p['given']} {born}–{died}.",
                                   birth=born, death_year=died, fell=True, role=role,
                                   death_type='ubijen' if role else 'poginuo'))
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name)
    for e in entries:
        print(f"  {e['soldier_id']} {e['name']} | {e['birth_year']}-{e['death_year']} {e.get('role', '')} | {e['additional_info'][:110]}")


if __name__ == '__main__':
    main()
