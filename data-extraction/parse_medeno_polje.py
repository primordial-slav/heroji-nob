"""
*Medeno Polje: Naše selo u petrovačkom kraju* (Poreklo library, doc 00008964), a book across units, on Medeno Polje by
Bosanski Petrovac. Of its appendix of the village's people by category ("Prilog 1 – Medeno Polje, statistika kroz
ratove i prošla vremena"), the list "Osobe koje su bile učesnici partizanskog pokreta kao borci u toku II svjetskog
rata" (scan pp. 637-639), numbered, Latin, the father's name before the given name, the years of birth and death:
"1. Basta Steve Radomir-Rade (1923-1944), poginuo u Ličkim Osredcima [ŽR*]".

The appendix's other lists (the civilians the Germans, Italians, Ustaše, Chetniks or partisans killed, the war's
dead of typhus, the prisoners, the Chetniks) are out; a man the book has in both the partisans' and the civilians'
lists is taken from the partisans'. Miščević Laze Dane, who went from the partisans to the Chetniks and back and was
killed by the partisans when he tried to flee again, gets no record (the deserters' rule).

Output: data-extraction/poreklo/medeno-polje-entries.json (IDs 9175xxxxxx, by the list's number).
Usage: python data-extraction/parse_medeno_polje.py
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
import _village_books as V  # noqa: E402
import parse_ofanziva_1942 as ofz  # noqa: E402
from poreklo_text import load, page_lines  # noqa: E402

BOOK = 'medeno-polje.json'
OUT = HERE / 'poreklo' / 'medeno-polje-entries.json'
PREFIX = '9175'
OFFSET = 0
TITLE = 'Medeno Polje: Naše selo u petrovačkom kraju'
LIST = 'Osobe koje su bile učesnici partizanskog pokreta kao borci u toku II svjetskog rata'
VILLAGE = 'Medeno Polje, Bosanski Petrovac'
U, L = 'A-ZČĆŽŠĐ', 'a-zčćžšđ'
ROW = re.compile(rf'^\S*?\s?(?:(?P<no>\d{{1,3}})\.?\s+)?(?P<last>[{U}][{L}]+(?:\s?-\s?[{U}][{L}]+)?)\s+(?P<fat>[{U}][{L}]+)\s+'
                 rf'(?P<given>[{U}][{L}]+(?:\s?-\s?[{U}][{L}]+)?)\s*\((?P<b>[\d?]{{4}})\s*-\s*(?P<d>[\d?]{{3,4}})\)\s*,?\s*(?P<note>.*)$')


def main():
    ofz.corpus()
    book = load(BOOK)
    rows, on = [], False
    for p in range(636, 641):
        for ln in page_lines(book, p)[0]:
            t = re.sub(r'\s+', ' ', ln.text.strip()).replace('Durđ', 'Đurđ').replace('Dronj ak', 'Dronjak').replace('strijelj ali', 'strijeljali')
            if 'učesnici partizanskog pokreta kao borci' in t:
                on = True
                continue
            if not on:
                continue
            if re.match(r'^(?:Osobe|Civili|Napomene)', t) and 'partizansk' not in t:
                on = False
                break
            if re.match(r'^Prilog', t):
                continue
            m = ROW.match(t)
            if m:
                rows.append({'page': p, 'm': m, 'note': m.group('note')})
            elif rows:
                rows[-1]['note'] = (rows[-1]['note'] + ' ' + t).strip()
        if rows and not on:
            break
    entries, counts = [], Counter()
    for r in rows:
        m = r['m']
        if 'pokušao bj' in r['note'] or 'pokušao bjekstvo' in r['note']:
            counts['deserter'] += 1                       # Miščević Laze Dane: killed fleeing the partisans a second time
            continue
        note = re.sub(r'\s*\[[^\]]*\]', '', r['note']).strip(' ,.')
        given = re.split(r'\s?-\s?', m.group('given'))
        died = m.group('d')
        fell = bool(re.search(r'poginu|strijelj|ubi|umr\w* .*194[1-5]|nestao', note)) and died.isdigit() and '1941' <= died <= '1945'
        p = {'last': '-'.join(kl.spelled(x, 'last') for x in re.split(r'\s?-\s?', m.group('last'))), 'father': m.group('fat'),
             'given': kl.spelled(given[0], 'first'), 'nick': given[1] if len(given) > 1 else '',
             'born': m.group('b') if m.group('b').isdigit() else ''}
        death = {'year': died, 'place': B.died_at(note) if note else '', 'type': 'ubijen' if re.search(r'strijelj|ubi', note) else
                 'umro' if 'umr' in note else 'poginuo'} if fell else None
        body = f"{m.group('last')} {m.group('fat')} {m.group('given')} ({m.group('b')}-{died})" + (f", {note}" if note else '')
        entries.append(B.record(f'{PREFIX}{len(entries) + 1:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                list_title=LIST, info=f'{LIST}: {body}.', born_in=VILLAGE, death=death, survived=not fell))
        entries[-1].pop('source_page')
        counts['fell' if fell else 'lived'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries[::8]:
        print(f"  {e['name']} {e['birth_year']} † {e['death_year']} {e.get('death_place', '')!r} | {e['additional_info'][85:180]}")


if __name__ == '__main__':
    main()
