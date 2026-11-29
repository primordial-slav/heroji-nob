"""
*Naselja uz stari grad Srebrenik* (Poreklo library, doc 00002274), a book across units, on Čojluk, Donji and Gornji
Srebrenik. Its "Spisak stradalih" of the war (scan pp. 175-179, book pp. 182-186) is taken from the registers as the
imam wrote them and, the book says, mixes the partisans' dead with those of the other armies and with civilians
without saying who was who ("poginuo u borbi", "pogubljen"): of it only the one man it names a partisan is taken,
"35. Mujčinović (Jusuf) Nuraga, partizan poginuo N. Šeher". Of the imams' bios before it (scan p. 171-172), Hafiz
Mustafa ef. Kavgić, "Učestvovao je u NOR-u kao borac od 1943. godine", is a fighter.

Output: data-extraction/poreklo/srebrenik-entries.json (IDs 9173xxxxxx).
Usage: python data-extraction/parse_srebrenik.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _poreklo_bios as B  # noqa: E402
from poreklo_text import load, page_lines  # noqa: E402

BOOK = 'srebrenik.json'
OUT = HERE / 'poreklo' / 'srebrenik-entries.json'
PREFIX = '9173'
OFFSET = -7
TITLE = 'Naselja uz stari grad Srebrenik'


def main():
    book = load(BOOK)
    text177 = ' '.join(ln.text for ln in page_lines(book, 177)[0])
    assert 'partizan poginuo N.Šeher' in text177
    text171 = ' '.join(ln.text for ln in page_lines(book, 171)[0]) + ' ' + ' '.join(ln.text for ln in page_lines(book, 172)[0])
    assert 'kao borac od 1943' in text171
    entries = [
        B.record(f'{PREFIX}000001', {'last': 'Mujčinović', 'father': 'Jusuf', 'given': 'Nuraga', 'nick': '', 'born': ''},
                 book=book, page=177, offset=OFFSET, title=TITLE, list_title='Spisak stradalih (Čojluk, Donji i Gornji Srebrenik)',
                 info='Spisak stradalih (Čojluk, Donji i Gornji Srebrenik), 1945.: Mujčinović (Jusuf) Nuraga, partizan poginuo N. Šeher.',
                 born_in='Srebrenik', death={'year': '1945', 'place': 'Novi Šeher', 'type': 'poginuo'}),
        B.record(f'{PREFIX}000002', {'last': 'Kavgić', 'father': '', 'given': 'Mustafa', 'nick': '', 'born': '1922'},
                 book=book, page=172, offset=OFFSET, title=TITLE, list_title='Imami iz Srebrenika',
                 info='Imami iz Srebrenika: Hafiz Mustafa ef. Kavgić rođen je 1922. god. u G. Srebreniku. Medresu je završio u '
                      'Gradačcu. Radio je kao imam, hatib i muallim u Šejh-Sinanovoj džamiji u G. Srebreniku. Učestvovao je u '
                      'NOR-u kao borac od 1943. godine. Na Ahiret je preselio 1996. godine.',
                 born_in='Gornji Srebrenik, Srebrenik', survived=True)]
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name)


if __name__ == '__main__':
    main()
