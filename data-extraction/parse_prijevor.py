"""
Jovo N. Vlahović, *Prijevor kod Herceg-Novog (1427-1997): 570 godina pominjanja* (Beograd 1997, Biblioteka "Hronike
sela" 70; doc 00000127 of the Poreklo library), a book across units: Prilog br. 2, "Poginuli i stradali u Drugom
svjetskom ratu 1941-1945. i u poslednjem ratu 1991-1995. godine", its part a) "Pali borci NOR-a 1941-1945. godine"
(scan pp. 399-405, book pp. 397-403): the village's thirteen fallen fighters, each a photo over its caption, which is
the whole entry:

    "Сл. 58. Беко Крста Јанко (1912-1944)"           surname, the father in the genitive, the given name, the years

The book takes them from *Pali za slobodu 1941-1945*, the memorial book of the fallen of Kotor, Tivat and Herceg-Novi
(1991, pp. 223-291), and says where it spells a man otherwise (Vlahović Radovan, there "Vlaović"). The OCR missed or
garbled the captions of five photos, so all thirteen are typed here from the page images (fetched 2026-12-04,
`E:/Projects/poreklo-crawl/images/prijevor/`), checked against the OCR where it has them. Parts b) the victims of
fascist terror, c) the fallen of 1991-1995 and d) the facsimile of a family's spomenica stay out.

Output: data-extraction/poreklo/prijevor-entries.json (IDs 9186xxxxxx, by the photos' numbers).
Usage: python data-extraction/parse_prijevor.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'scripts'))
from safe_write import write_text  # noqa: E402

OUT = HERE / 'poreklo' / 'prijevor-entries.json'
PREFIX = '9186'
DOC = '0fa57049-5775-4da5-a8e6-fb3d1a4ecdad/00000001/00000001/00000127'
OFFSET = 2                                   # scan page minus the book's page (scan 399 is p. 397)
TITLE = 'Prijevor kod Herceg-Novog (1427-1997)'
LIST = 'Pali borci NOR-a 1941-1945. godine'
PLACE = 'Prijevor, Herceg Novi'

# photo number, scan page, surname, father (genitive, as printed), given name, born, died, also (the memorial book's
# spelling, where the book gives it)
CAPTIONS = [
    (58, 399, 'Beko', 'Krsta', 'Janko', '1912', '1944', ''),
    (59, 400, 'Beko', 'Mitra', 'Milan', '1922', '1942', ''),
    (60, 400, 'Vlahović', 'Špira', 'Radovan', '1911', '1943', 'Vlaović Špira Radovan'),
    (61, 401, 'Gugolj', 'Nikole', 'Jovan', '1925', '1945', ''),
    (62, 401, 'Konjević', 'Krsta', 'Danilo', '1900', '1942', ''),
    (63, 402, 'Konjević', 'Novaka', 'Krsto', '1900', '1942', ''),
    (64, 402, 'Konjević', 'Krsta', 'Marko', '1921', '1941', ''),
    (65, 403, 'Konjević', 'Pera', 'Novak', '1924', '1944', ''),
    (66, 403, 'Konjević', 'Rada', 'Peko', '1904', '1944', ''),
    (67, 404, 'Konjević', 'Pera', 'Ranko', '1910', '1944', ''),
    (68, 404, 'Malavrazić', 'Špira', 'Gojko', '1918', '1944', ''),
    (69, 405, 'Malavrazić', 'Nikole', 'Milorad', '1923', '1944', ''),
    (70, 405, 'Radanović', 'Nikole', 'Božo', '1907', '1944', ''),
]


def viewer_url(scan: int) -> str:
    return f'https://biblioteka.poreklo.rs/ResCarta/jsp/RcWebImageViewer.jsp?doc_id={DOC}&pg_seq={scan}'


def main():
    entries = []
    for i, (num, scan, last, father, first, born, died, also) in enumerate(CAPTIONS, 1):
        name = f'{last} {father} {first}'
        note = (f' (U pomenutoj Spomen knjizi, vodi se kao {also}.)' if also else '')     # the book's footnote
        entries.append({
            'soldier_id': f'{PREFIX}{i:06d}',
            'name': name,
            'last_name': last,
            'also': [also] if also else [],
            'first_name': first,
            'nick': '',
            'fathers_name': father,
            'birth_year': born,
            'born_in': PLACE,
            'death_year': died,
            'death_place': '',
            'survived': False,
            'units': [],
            'additional_info': f'{LIST}: Sl. {num}. {name} ({born}-{died}){note}',
            'list': LIST,
            'book_title': TITLE,
            'source_url': viewer_url(scan),
            'source_page': scan - OFFSET,
        })
    write_text(OUT, json.dumps(entries, ensure_ascii=False, indent=1) + '\n')
    print(len(entries), 'entries ->', OUT.name)


if __name__ == '__main__':
    main()
