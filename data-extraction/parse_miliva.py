"""
*Милива* (Библиотека "Хроника села" 355; Poreklo library, doc 00000544), a book across units, on Miliva by Despotovac.
From its chapter on the war (scan p. 218, book p. 214): the fallen of Miliva, mobilized by the partisans at the end of
1944, after the city archive of Niš, Cyrillic: "1. Радомир Антонијевић, од оца Арсенија, рођен 1922. године, погинуо
је 1. марта 1945. године у селу Ореовица у Босни у борби против СС дивизије „Принц Еуген“;" (six), and the same six
on the plaque of 1953 by the school (its "Блажа Антонијевић" is Radomir, the one Antonijević the archive names).

The archive's list goes on with a man the Germans shot in a raid, one the partisans shot and a Chetnik collaborator:
they are out, and so are the three Chetniks of the camp list after it.

Output: data-extraction/poreklo/miliva-entries.json (IDs 9164xxxxxx, by the archive's number).
Usage: python data-extraction/parse_miliva.py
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
from poreklo_text import load  # noqa: E402

BOOK = 'miliva.json'
OUT = HERE / 'poreklo' / 'miliva-entries.json'
PREFIX = '9164'
OFFSET = 4
TITLE = 'Miliva'
LIST = 'Poginuli Milivci u toku Drugog svetskog rata (po arhivu grada Niša)'
VILLAGE = 'Miliva, Despotovac'
ENTRY = re.compile(r'^(\d)\.\s*(?P<given>\S+)\s+(?P<last>\S+),\s*од оца\s+(?P<father>\S+),\s*рођен\s+(?P<born>\d{4})\.\s*године,\s*(?P<rest>.*)$')


def main():
    V.corpus()
    book = load(BOOK)
    items = B.paragraphs(book, (218, 219), re.compile(r'^\d\.\s*\S+ \S+, од оца'), begin='приказују у детаљима', any_line=True,
                         end='7. Драгомир')
    entries, counts = [], Counter()
    for r in items:
        t = re.sub(r'\s+', ' ', r['text']).replace('попгинуо', 'погинуо').replace('Њубовиј', 'Љубовиј').strip(' ;:')
        m = ENTRY.match(t)
        if not m:
            print('UNREAD', t[:80])
            continue
        rest = m.group('rest')
        p = {'last': V.name_word(m.group('last')), 'father': latin(m.group('father')), 'given': V.given_word(m.group('given')),
             'nick': 'Blaža' if m.group('last') == 'Антонијевић' else '', 'born': m.group('born')}
        d = V.death(latin(rest))
        death = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': B.died_at(rest), 'type': 'poginuo'}
        info = f"{LIST}: {latin(t[3:])}" + ('. Na spomen-ploči kod škole upisan kao Blaža Antonijević' if p['nick'] else '') + '.'
        entries.append(B.record(f'{PREFIX}{int(m.group(1)):06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                list_title=LIST, info=info, born_in=VILLAGE, death=death))
        counts['fell'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries:
        print(f"  {e['name']} {e['birth_year']} † {e.get('death_date', e['death_year'])} {e.get('death_place', '')!r}")


if __name__ == '__main__':
    main()
