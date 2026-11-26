"""
*Вучетићи кроз вјекове* (Poreklo library, doc 00002591), a brotherhood's genealogy, a book across units: in
"Вучетића из Вилуса погинули у ратовима у двадесетом вијеку" (scan p. 131) the Vučetići of Vilusi who fell in the
Second World War, the given name and the father's possessive, "Сви наведени погинули су у Другом свјетском рату као
борци НОР-а": Veliša Jovanov, Miljko Jovanov, Kostadin Jovanov (Mrdović), Mato Ilijin, Milorad Dušanov, Nikola
Gavrilov, Novak Gavrilov and Mijodrag Petrov (who fell in 1944). The one who fell with the Chetniks and two missing
are not taken. Typed from the page.

Output: data-extraction/poreklo/vucetici-entries.json (IDs 9138xxxxxx in the page's order).
Usage: python data-extraction/parse_vucetici.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _poreklo_lists as L  # noqa: E402
from poreklo_text import load  # noqa: E402

BOOK = 'vucetici.json'
OUT = HERE / 'poreklo' / 'vucetici-entries.json'
PREFIX = '9138'
TITLE = 'Vučetići kroz vjekove'
LIST = 'Vučetića iz Vilusa poginuli u ratovima u dvadesetom vijeku: u Drugom svjetskom ratu, kao borci NOR-a'
NAMES = [('Veliša', 'Jovanov', '', ''), ('Miljko', 'Jovanov', '', ''), ('Kostadin', 'Jovanov', 'Mrdović', ''),
         ('Mato', 'Ilijin', '', ''), ('Milorad', 'Dušanov', '', ''), ('Nikola', 'Gavrilov', '', ''),
         ('Novak', 'Gavrilov', '', ''), ('Mijodrag', 'Petrov', '', '1944')]


def main():
    book = load(BOOK)
    entries = []
    for i, (given, father, other, year) in enumerate(NAMES, 1):
        p = {'last': 'Vučetić', 'father': father, 'given': given, 'nick': ''}
        info = f"{LIST}: {given} {father}" + (f" ({other})" if other else '') + (f", poginuo u NOR-u {year}. godine" if year else '') + '.'
        e = L.entry(f'{PREFIX}{i:06d}', p, book=book, page=131, offset=0, title=TITLE, list_title=LIST,
                    born_in='Vilusi, Nikšić', info=info, death_year=year, fell=True, death_type='poginuo')
        if other:
            e['also'] = [other]                 # (the Mrdovići, a branch of the Vučetići)
        entries.append(e)
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name)


if __name__ == '__main__':
    main()
