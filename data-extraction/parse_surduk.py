"""
*Hronika Surduka* (Poreklo library, doc 00008376), a book across units, on Surduk by Stara Pazova. Its list "Spisak
poginulih boraca u Surduku (1941.-1945.)" (scan pp. 249-254, book pp. 245-250), numbered (the OCR lost most numbers),
Latin, the father's genitive between surname and given name: "Anđelković Steve Jovan, 1919. u Surduku, obućar, 2.
vojvođanska brigada, poručnik, komesar, poginuo 6. V 1945. Čađavica."

The list's title names them all fighters, so all are taken, the missing and the few killed in the village too. The
list after it, the victims of fascist terror (book p. 251 on), is out.

Output: data-extraction/poreklo/surduk-entries.json (IDs 9153xxxxxx, in the list's order).
Usage: python data-extraction/parse_surduk.py [--sample N]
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
import _karlovac_lists as kl  # noqa: E402
import _poreklo_bios as B  # noqa: E402
import _village_books as V  # noqa: E402
import parse_ofanziva_1942 as ofz  # noqa: E402
from poreklo_text import load  # noqa: E402

BOOK = 'surduk.json'
OUT = HERE / 'poreklo' / 'surduk-entries.json'
PREFIX = '9153'
OFFSET = 4
TITLE = 'Hronika Surduka'
LIST = 'Spisak poginulih boraca u Surduku (1941.-1945.)'
VILLAGE = 'Surduk, Stara Pazova'
START = re.compile(r'^(?!\d{1,2}\.\s*[IVX]+\s+19)(?:\d{1,3}[.,]?|\.{1,2})\s*[·.]?\s*[A-ZČĆŽŠĐćč]')   # not "6. V 1944."
NOISE = [('·', ''), ('_', ''), ('–·', ' '), ('ćosić', 'Ćosić'), ('Cosić', 'Ćosić'), ('pogimuo', 'poginuo'),
         ('].', '1.'), ('bosarnska', 'bosanska'), ('vojvođansfka', 'vojvođanska'), ('B jelovara', 'Bjelovara'),
         ("'", ''), ('’', ''), ('“', ''), ('”', ''), ('Dobrojev-ić', 'Dobrojević'), ('Pe-trOvićDušan', 'Petrović Dušan'),
         ('VaSa', 'Vasa'), (' и Bosni', ' u Bosni')]


def main():
    ofz.corpus()
    book = load(BOOK)
    items = B.paragraphs(book, range(249, 255), START, begin='SPISAK POGINULIH', end='SPISAK ŽRTAVA', any_line=True,
                         skip=re.compile(r'^\(1941'))
    entries, counts = [], Counter()
    for no, r in enumerate(items, 1):
        text = r['text']
        for a, b in NOISE:
            text = text.replace(a, b)
        text = re.sub(r'^(?:\d{1,3}[.,]?|\.{1,2})\s*\.?\s*', '', text)
        text = re.sub(r'\s+', ' ', re.sub(r'([a-zčćžšđ])[-—]\s+(?=[a-zčćžšđ])', r'\1', text)).strip()
        m = re.match(r'^(?P<last>[A-ZČĆŽŠĐ][a-zčćžšđ]+)\s+(?:(?P<gen>[A-ZČĆŽŠĐ][a-zčćžšđ]+)\s+(?=[A-ZČĆŽŠĐ][a-zčćžšđ]+[,\s(]))?'
                     r'(?P<given>[A-ZČĆŽŠĐ][a-zčćžšđ]+)\s*(?:\((?P<nick>[^)]*)\))?[,.]?\s*(?P<rest>.*)$', text)
        if not m:
            print('UNREAD', r['page'], text[:90])
            continue
        rest = m.group('rest')
        role = None                                      # the list's title names them all fighters
        born = re.match(r'^(1[89]\d\d)', rest)
        p = {'last': kl.spelled(m.group('last'), 'last'), 'father': m.group('gen') or '',
             'given': kl.spelled(m.group('given'), 'first'), 'nick': (m.group('nick') or '').strip('- '),
             'born': born.group(1) if born else ''}
        d = V.death(rest)
        death = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': d.get('place', '') or B.died_at(rest),
                 'type': 'ubijen' if re.search(r'ubijen|streljan', rest) else 'poginuo'}
        entries.append(B.record(f'{PREFIX}{no:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                list_title=LIST, info=f'{LIST}: {text}', born_in=VILLAGE if 'u Surduku' in rest[:20] else '',
                                death=death))
        counts[role or 'fighter'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    if '--sample' in sys.argv:
        random.seed(5)
        for e in random.sample(entries, min(int(sys.argv[sys.argv.index('--sample') + 1]), len(entries))):
            print(f"  {e['name']} {e['birth_year']} † {e.get('death_date', e['death_year'])} {e.get('death_place', '')!r} "
                  f"{e['units']} | {e['additional_info'][48:150]}")


if __name__ == '__main__':
    main()
