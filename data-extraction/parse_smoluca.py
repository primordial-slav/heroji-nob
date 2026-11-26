"""
*Smoluća i njeni ljudi* (Poreklo library, doc 00002705), a book across units, on Smoluća and Gornje Lukavce by Lukavac
(Tuzla). Its list "Smolućani i Gornjelukavčani učesnici NOB-e, poginuli:" (scan pp. 31-32, book pp. 31-32), Latin, the
father's genitive before the given name, a nickname after a dash: "Mitrović Pere Savo — Peran, rođen 1917.god, poginuo
1944. god." (born, the year of death).

Output: data-extraction/poreklo/smoluca-entries.json (IDs 9167xxxxxx, in the list's order).
Usage: python data-extraction/parse_smoluca.py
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
import _karlovac_lists as kl  # noqa: E402
import _poreklo_bios as B  # noqa: E402
import parse_ofanziva_1942 as ofz  # noqa: E402
from poreklo_text import load, page_lines  # noqa: E402

BOOK = 'smoluca.json'
OUT = HERE / 'poreklo' / 'smoluca-entries.json'
PREFIX = '9167'
OFFSET = 0
TITLE = 'Smoluća i njeni ljudi'
LIST = 'Smolućani i Gornjelukavčani učesnici NOB-e, poginuli'
VILLAGE = 'Smoluća, Lukavac'
ROW = re.compile(r'^(?P<last>[A-ZČĆŽŠĐ][a-zčćžšđ]+) (?P<fat>[A-ZČĆŽŠĐ][a-zčćžšđ]+) (?P<given>[A-ZČĆŽŠĐ][a-zčćžšđ]+)'
                 r'(?:\s*—\s*(?P<nick>[A-ZČĆŽŠĐ][a-zčćžšđ]+)|,? zvani (?P<nick2>[A-ZČĆŽŠĐ][a-zčćžšđ]+))?,?\s*rođen,?\s*(?P<born>\S{4})'
                 r'\.?\s*g\S*(?:,\s*(?P<how>poginuo|obolio i umro kao borac|umro od tifusa|umro teško ranjen)\s*(?P<died>[1l]9\d\d))?')
FIX = [('Виго', 'Đuro'), ('Dorđ', 'Đorđ'), ('Dorđe', 'Đorđe'), ('[926', '1926'), ('l9l', '191'), ('l92', '192'), ('lO', '10'),
       ('g0d', 'god'), ('Narka', 'Marka')]


def main():
    ofz.corpus()
    book = load(BOOK)
    entries, counts, on = [], Counter(), False
    for p in (31, 32):
        for ln in page_lines(book, p)[0]:
            t = ln.text.strip()
            for a, b in FIX:
                t = t.replace(a, b)
            if 'učesnici NOB-e, poginuli' in t:
                on = True
                continue
            if not on:
                continue
            if t.startswith('Na lukavačkom'):
                on = False
                break
            m = ROW.match(t)
            if not m:
                if not re.fullmatch(r'\d{2}', t):
                    print('UNREAD', p, t[:80])
                continue
            nick = m.group('nick') or m.group('nick2') or ''
            rec = {'last': kl.spelled(m.group('last'), 'last'), 'father': m.group('fat'),
                   'given': kl.spelled(m.group('given'), 'first'), 'nick': nick,
                   'born': m.group('born') if m.group('born').isdigit() else ''}
            entries.append(B.record(f'{PREFIX}{len(entries) + 1:06d}', rec, book=book, page=p, offset=OFFSET, title=TITLE,
                                    list_title=LIST, info=f'{LIST}: {t}', born_in=VILLAGE,
                                    death={'year': (m.group('died') or '').replace('l', '1'),
                                           'type': 'umro' if (m.group('how') or '').startswith(('umro', 'obolio')) else 'poginuo'}))
            counts['fell'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))


if __name__ == '__main__':
    main()
