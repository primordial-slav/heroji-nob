"""
*Selo i župa Viduševac* (Poreklo library, doc 00003027), a book across units, on the parish of Viduševac by Glina. Its
list of the parish's dead of the Second World War (scan pp. 494-537), numbered, Latin, the given name and the surname
in capitals, the parents, the house, then what the registers, the courts and the census of 1964 say of his death:
"23. MARKO KIRIN, »Marketa«, rođ. 18. 6. 1905. roditelji Ivan i Kata rođ. Mihalić; ... – bio doma kad su došli
partizani morao je ići s njima; poginuo u NOB, Bosna 7. 11. 1944. kao pripadnik NOV; ..."

Most of the dead were soldiers of the NDH's units, and the author's closing phrase "pripadnik postrojbi NDH, poginuo u
razdoblju od 1941. – 1945." stands under most entries, the NOB's dead too: so only an entry whose records name him a
fighter of the NOB or the NOV (or the census of 1964 a fallen fighter) is taken, and the phrase is left out of what the
site shows of him. The NDH's soldiers, those the partisans killed, the civilian victims and those missing with no word
of their side are out.

Output: data-extraction/poreklo/vidusevac-entries.json (IDs 9176xxxxxx, by the list's number).
Usage: python data-extraction/parse_vidusevac.py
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
from poreklo_text import load  # noqa: E402

BOOK = 'vidusevac.json'
OUT = HERE / 'poreklo' / 'vidusevac-entries.json'
PREFIX = '9176'
OFFSET = 10
TITLE = 'Selo i župa Viduševac'
LIST = 'Žrtve Drugog svjetskog rata iz župe Viduševac'
U = 'A-ZČĆŽŠĐ'
START = re.compile(rf'^[\]Ј]?\d{{0,3}}\.?\s*[\]Ј{U}][{U}\]Ј0-9]+\s+[{U}][{U}-]+')
NAME = re.compile(rf'^(?:(?P<no>[\]Ј\dlI]{{1,3}})\.?\s*)?(?P<given>[\]Ј{U}][{U}\]Ј0-9]+)\s+(?P<last>[{U}][{U}-]+(?:\s[{U}]{{3,}})?)\s*[,.]?\s*(?:Od\s+)?(?P<rest>(?:[»"(]|rođ|год|rod|\d).*)$')
FOUGHT = re.compile(r'u NOB|NOB-u|NOB—u|pripadnik\w* NOV|kao borac|borac NOB|borci NOB|partizansk\w* (?:jedinic|odred|brigad)|'
                    r'u partizanima|otišao u partizane|odred;|brigad|kao poginuli borac|popisu .{0,80}kao borac')
NOT = re.compile(r'civiln\w* žrtv|ubili partizani|partizani ubili|ubili su ga partizani|zaslužena kazna|ubijen od partizana')
NDH = re.compile(r';?\s*pripadnik postrojbi NDH,?\s*(?:poginuo u razdoblju od 1941\.\s*[—–-]+\s*1945\.?;?)?')


def main():
    ofz.corpus()
    book = load(BOOK)
    items = B.paragraphs(book, range(494, 538), START, any_line=True, skip=re.compile(r'^\d{3}$|^8\. Bune|^\d{2,3} SFRJ|^fašističkog terora'))
    entries, counts = [], Counter()
    for r in items:
        t = re.sub(r'\s+', ' ', r['text']).replace(' год. ', ' rođ. ').replace('год.', 'rođ.')
        m = NAME.match(t)
        if not m:
            continue
        rest = m.group('rest')
        if not FOUGHT.search(rest) or NOT.search(rest):
            counts['out'] += 1
            continue
        given = m.group('given').replace(']', 'J').replace('Ј', 'J').replace('0', 'O')
        nick = re.search(r'[»"]([^«"]+)[«"]', rest)
        born = re.search(r'rođ\.\s*(?:\d{1,2}\.\s*\d{1,2}\.\s*)?(1[89]\d\d)', rest)
        father = re.search(r'roditelji\s+([A-ZČĆŽŠĐ][a-zčćžšđ]+)', rest)
        house = re.search(r'Viduševac\s+\d+', rest)
        shown = NDH.sub('', rest).strip(' ;')
        d = V.death(shown)
        when = re.search(r'(?:poginuo|ubijen|umro)\D{0,40}?(194[1-5])', shown)
        p = {'last': kl.spelled(m.group('last').title(), 'last'), 'father': father.group(1) if father else '',
             'given': kl.spelled(given.title(), 'first'), 'nick': nick.group(1).strip() if nick else '',
             'born': born.group(1) if born else ''}
        death = {'year': d.get('year') or (when.group(1) if when else ''), 'date': d.get('date', ''),
                 'place': d.get('place', '') or B.died_at(shown), 'type': 'poginuo'}
        info = f"{LIST}: {m.group('given').replace(']', 'J')} {m.group('last')}, {shown}"
        entries.append(B.record(f'{PREFIX}{len(entries) + 1:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                list_title=LIST, info=info, born_in='Viduševac, Glina' if house else '', death=death))
        counts['fell'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries:
        print(f"  {e['name']} {e['birth_year']} † {e['death_year']} {e.get('death_place', '')!r} | {e['additional_info'][44:170]}")


if __name__ == '__main__':
    main()
