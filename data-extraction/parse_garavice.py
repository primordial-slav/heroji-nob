"""
*Први округли сто "Гаравице 1941."* (Зборник саопштења, свједочења и докумената; Poreklo library, doc 00003605), a book
across units. From its paper on the Jews of Bihać (scan pp. 224-230, book pp. 223-229): the Jews of Bihać who joined
the National Liberation Movement ("Tom pokretu su pristupili:"), Latin, a short bio each, its first line indented:
"Abinun Avrama Morić, inženjer agronomije iz Bihaća, rođen je 1910. ... odakle 1942. stupa u partizane kao intendant
u pozadinskim jedinicama. Poginuo je veoma rano, u žestokim borbama kod Ključa 1943."

By the mixed lists' rule (_poreklo_bios.kind) one who never fought (a member of the party or the SKOJ, a merchant
who gave his shop's goods to the partisans) is an activist. The
five Jews of Bihać who were prisoners of war in Germany, and the list of the Jews of Bihać killed in the Holocaust
after them, are out.

Output: data-extraction/poreklo/garavice-entries.json (IDs 9154xxxxxx, in the paper's order).
Usage: python data-extraction/parse_garavice.py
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
import parse_ofanziva_1942 as ofz  # noqa: E402
from poreklo_text import load, page_lines  # noqa: E402

BOOK = 'garavice.json'
OUT = HERE / 'poreklo' / 'garavice-entries.json'
PREFIX = '9154'
OFFSET = 1
TITLE = 'Prvi okrugli sto „Garavice 1941.”: zbornik saopštenja, svjedočenja i dokumenata'
LIST = 'Jevreji Bihaća u Narodnooslobodilačkom pokretu'
U, L = 'A-ZČĆŽŠĐ', 'a-zčćžšđ'
START = re.compile(rf'^(?:Dr\s+)?[{U}][{L}]+\s+(?:[{U}][{L}]+\s+)?[{U}][{L}]+(?:\s*[—–-]\s*[{U}][{L}]+)?(?:\s+\([^)]*\))?(?:\s+udat\w*\s+\w+)?\s*,')


def main():
    ofz.corpus()
    book = load(BOOK)
    items, on = [], False
    for p in range(224, 231):
        for ln in page_lines(book, p)[0]:
            t = re.sub(r'\bJ ev', 'Jev', ln.text.strip())
            if 'Tom pokretu su pristupili' in t:
                on = True
                continue
            if 'Prema navodima Morica Levija' in t:
                on = False
                break
            if not on or re.fullmatch(r'\d{3}|Зборник саопштења.*', t):
                continue
            if ln.x0 > 700 and START.match(t):
                items.append({'page': p, 'text': t})
            elif items:
                items[-1]['text'] = B.mend(items[-1]['text'], t)
    entries, counts = [], Counter()
    for no, r in enumerate(items, 1):
        text = re.sub(r'\s+', ' ', r['text']).replace('pij aci', 'pijaci').replace('neprijatelj ske', 'neprijateljske')
        m = re.match(rf'^(?:Dr\s+)?(?P<last>[{U}][{L}]+)\s+(?:(?P<gen>[{U}][{L}]+)\s+(?=[{U}][{L}]+(?:\s*[—–-]|\s*\(|\s+udat|\s*,)))?'
                     rf'(?P<given>[{U}][{L}]+)(?:\s*[—–-]\s*(?P<nick>[{U}][{L}]+))?(?P<rest>.*)$', text)
        if not m:
            print('UNREAD', r['page'], text[:80])
            continue
        rest = m.group('rest').strip(' ,').replace('11 NOV', 'u NOV')
        role = B.kind(rest)
        if role == 'out':                                 # the paper names them all among those who joined the NOP
            role = 'activist'
        born = re.search(r'rođen\w*\s+(?:je\s+)?(?:\w+\s+){0,3}?(1[89]\d\d)', rest)
        p = {'last': m.group('last'), 'father': m.group('gen') or '', 'given': m.group('given'),
             'nick': m.group('nick') or '', 'born': born.group(1) if born else ''}
        fell = bool(re.search(r'\bPoginu|\bpoginu|strijeljan|streljan|stradao|stradala|ubijen', rest))
        d = V.death(rest) if fell else {}
        death = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': d.get('place', '') or B.died_at(rest),
                 'type': 'poginuo' if re.search(r'oginu', rest) else 'ubijen'} if fell else None
        entries.append(B.record(f'{PREFIX}{no:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                list_title=LIST, info=f'{LIST}: {text}', born_in='Bihać' if 'Bihać' in rest[:60] else '',
                                death=death, survived=not fell, role=role))
        counts[('fell' if fell else 'lived', role or 'fighter')] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries[::5]:
        print(f"  {e['name']} {e['birth_year']} {e.get('role', '')} † {e['death_year']} {e.get('death_place', '')!r} | "
              f"{e['additional_info'][40:130]}")


if __name__ == '__main__':
    main()
