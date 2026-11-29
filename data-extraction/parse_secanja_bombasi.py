"""
*Sećanja na ljude i događaje* (Poreklo library, doc 00008359), a memoir by an officer of the 2nd Proletarian
Division's staff, a book across units: in its chapter "Legenda o bombašima Druge proleterske brigade i pogibija Boška
Buhe" (scan p. 228, book p. 205) the 2. proleterska brigada's young bombers and couriers, "više od 15 do 17 godina",
44 names run on in two columns, the given name first and a nickname after: "Boško Buha, Savo Jovanović Sirogojno,
Dragoslav Milovanović Pitić, ...". "Ovi mladi borci, njih 44, bili su bombaši i kuriri, a većina su junački poginuli u
toku NOR-a"; which of them fell the page doesn't say, but the last two, Miško Erčević and Marko Vasiljević, lived to
see the liberation. The names are typed from the page (the OCR reads them well; the columns' run-on lines are hyphenated).

Output: data-extraction/poreklo/secanja-bombasi-entries.json (IDs 9136xxxxxx in the page's order).
Usage: python data-extraction/parse_secanja_bombasi.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _poreklo_lists as L  # noqa: E402
import _village_books as V  # noqa: E402
from poreklo_text import load  # noqa: E402

BOOK = 'secanja-ljudi.json'
OUT = HERE / 'poreklo' / 'secanja-bombasi-entries.json'
PREFIX = '9136'
OFFSET = 23
TITLE = 'Sećanja na ljude i događaje'
LIST = 'Bombaši i kuriri 2. proleterske brigade'
# (given, last, nickname) as printed, in order
NAMES = [
    ('Boško', 'Buha', ''), ('Savo', 'Jovanović', 'Sirogojno'), ('Dragoslav', 'Milovanović', 'Pitić'),
    ('Dragutin', 'Milošević', 'Cikalo'), ('Dragoljub', 'Petrović', 'Puja'), ('Olga', 'Grbić', ''),
    ('Milan', 'Drinčić', ''), ('Borivoje', 'Jeremić', ''), ('Gojko', 'Kovačević', 'Zera'), ('Boško', 'Matić', ''),
    ('Radivoje', 'Nikolić', 'Butko'), ('Milan', 'Huncig', ''), ('Prvoslav', 'Baćković', 'Baćko'),
    ('Dragoljub', 'Vasić', 'Fasa'), ('Mićo', 'Nedović', 'Korčagin'), ('Lav', 'Popov', 'Lovo'),
    ('Živorad', 'Bakočević', ''), ('Nada', 'Matić', ''), ('Perica', 'Milosavljević', ''),
    ('Desanka', 'Petronijević', ''), ('Boško', 'Leković', ''), ('Ljubiša', 'Katanić', ''),
    ('Bogoljub', 'Lazarević', 'Cavo'), ('Predrag', 'Stojković', 'Badžo'), ('Aleksandar', 'Baranjin', ''),
    ('Vidoje', 'Borović', ''), ('Stojka', 'Pantelić', 'Cola'), ('Dušan', 'Tucović', ''), ('Dragan', 'Drobnjaković', ''),
    ('Miodrag', 'Mutavdžić', ''), ('Ilija', 'Smiljanić', ''), ('Milan', 'Danilović', 'Kalabaster'),
    ('Dragan', 'Vasiljević', ''), ('Miroslav', 'Jelić', ''), ('Vlastimir', 'Katanić', ''),
    ('Aleksandar', 'Zatežić', ''), ('Cvetin', 'Ostojić', ''), ('Branko', 'Dražević', ''), ('Dobrica', 'Lazić', ''),
    ('Banjanin', 'Mandil', ''), ('Bogdan', 'Matović', ''), ('Petar', 'Višnjić', ''), ('Miško', 'Erčević', ''),
    ('Marko', 'Vasiljević', ''),
]
ALIVE = {('Miško', 'Erčević'): 'Miško Erčević, rodom iz Vrnjačke Banje, s jedinicama 2. proleterske od 1941. godine, '
                                'kada je imao 12 godina; doživeo oslobođenje, razboleo se i umro.',
         ('Marko', 'Vasiljević'): 'Marko Vasiljević, s proleterima od Kladnja 1943; doživeo oslobođenje, ima porodicu u Kladnju.'}


def main():
    V.corpus()
    book = load(BOOK)
    units = V.units_of('borac 2. proleterske brigade')
    entries = []
    for i, (given, last, nick) in enumerate(NAMES, 1):
        p = {'last': last, 'father': '', 'given': given, 'nick': nick}
        note = ALIVE.get((given, last), '')
        info = (f"{LIST} (\"više od 15 do 17 godina\"; \"većina su junački poginuli u toku NOR-a\"): {given} {last}"
                + (f" {nick}" if nick else '') + '.' + (f' {note}' if note else ''))
        if (given, last) == ('Boško', 'Buha'):
            info += ' Poginuo na Jabuci kod Prijepolja u četničkoj zasedi, posle oslobođenja Prijepolja 25. septembra 1943.'
        e = L.entry(f'{PREFIX}{i:06d}', p, book=book, page=228, offset=OFFSET, title=TITLE, list_title=LIST,
                    born_in='Vrnjačka Banja' if given == 'Miško' else '', info=info, survived=bool(note), units=units,
                    fell=(given, last) == ('Boško', 'Buha'), death_year='1943', death_place='Jabuka', death_type='poginuo')
        entries.append(e)
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, 'units', units)


if __name__ == '__main__':
    main()
