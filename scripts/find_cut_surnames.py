"""
Surnames the scan cut in the lists of Borci Sutjeske (borci-sutjeske-*.pdf): on many pages the scan's left edge runs through
the left column, so the first line of every entry in it lost its first letter or letters ("ELAS Grge JOZO" is Lelas, "ULAT"
Bulat, "ABRIĆ" Gabrić), and the parser read what is left. The lists are alphabetical, so such a surname stands out of the
order: between the last entry of the page before and the first of the right column, which are whole.

Prints each entry that stands out of the order, with the surnames around it and what it may have been: a surname the site
has that ends in what is left of it and belongs between the two, the likeliest first. "=" marks one whose bearer has the
same given name, father and birth year (the same man in another list), "~" one whose bearer is of the same place.
Nothing is written: a surname is mended by an `edit` correction after the entry is read.

Usage: python scripts/find_cut_surnames.py [unit code ...]
"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from name_utils import BRIGADE_CONFIGS  # noqa: E402

ABC = {a: i for i, a in enumerate('a b c č ć d dž đ e f g h i j k l lj m n nj o p q r s š t u v w x y z ž'.split())}
MARGIN = 16                     # a left column that starts nearer the page's edge than this (pt) may be cut


def key(name: str) -> list[int]:
    """The name's place in the alphabet (dž, lj and nj are letters)"""
    return [ABC[w] for w in re.findall(r'dž|lj|nj|[a-zčćžšđ]', name.lower()) if w in ABC]


def entries_of(records) -> dict:
    """{list: its entries in the printed order}, those merged into another record too"""
    out = defaultdict(dict)
    for s in records:
        mine = [(s, s['last_name'])] + [(o, (o.get('name') or ' ').split()[0]) for o in s.get('other_sources', ())
                                        if not o.get('unit_file') and not o.get('ref_book')]
        for o, last in mine:
            if (o.get('pdf_file') or '').startswith('borci-sutjeske') and o.get('pdf_page'):
                out[o['pdf_file']][o['soldier_id']] = {
                    'id': o['soldier_id'], 'last': last, 'page': o['pdf_page'], 'x': o['pdf_x'], 'y': o['pdf_y'],
                    'record': s, 'info': o.get('additional_info') or ''}
    for f, found in out.items():
        left = defaultdict(lambda: 999)
        for e in found.values():
            left[e['page']] = min(left[e['page']], e['x'])
        for e in found.values():
            e['col'] = 0 if e['x'] < left[e['page']] + 60 and e['x'] < 200 else 1
        out[f] = sorted(found.values(), key=lambda e: (e['page'], e['col'], e['y']))
    return out


def out_of_order(row: list[dict]):
    """The entries of the cut columns that don't belong between the whole ones around them: (entry, before, after)"""
    whole = [i for i, e in enumerate(row) if e['col'] or e['x'] >= MARGIN]
    for i, e in enumerate(row):
        if e['col'] or e['x'] >= MARGIN:
            continue
        before = next((row[j] for j in reversed(whole) if j < i), None)
        after = next((row[j] for j in whole if j > i), None)
        k = key(e['last'])
        a, b = (key(x['last']) if x else None for x in (before, after))
        if not k or (a and b and a > b):            # the alphabet starts again between them
            continue
        if (a and k[0] < a[0]) or (b and k[0] > b[0]):
            yield e, before, after


def person(s: dict):
    return s.get('first_name', '')[:4].lower(), (s.get('fathers_name') or '')[:3].lower(), s.get('birth_year') or ''


def main() -> None:
    only = {int(a) for a in sys.argv[1:]}
    records = {}
    for code, config in BRIGADE_CONFIGS.items():
        path = ROOT / 'website' / 'public' / config['json_file']
        if path.exists():
            records[code] = json.loads(path.read_text(encoding='utf-8'))
    known, people, places = defaultdict(int), defaultdict(set), defaultdict(set)
    for soldiers in records.values():
        for s in soldiers:
            known[s['last_name']] += 1
            people[person(s)].add(s['last_name'])
            places[s['last_name']] |= set(re.findall(r'\w{4,}', (s.get('birth_place') or '').lower()))
    count = 0
    for code, soldiers in records.items():
        if only and code not in only:
            continue
        for f, row in sorted(entries_of(soldiers).items()):
            for e, before, after in out_of_order(row):
                a, b = key(before['last'])[:2] if before else [], key(after['last'])[:2] if after else [99]
                home = set(re.findall(r'\w{4,}', (e['record'].get('birth_place') or '').lower()))
                same = people[person(e['record'])] if all(person(e['record'])) else set()
                maybe = []
                for cut in (0, 1, 2):               # what is left may begin with a letter read from a half of one
                    rest = e['last'][cut:].lower()
                    if len(rest) < 3:
                        continue
                    for n in known:
                        if (n.lower().endswith(rest) and n != e['last'] and len(n) - len(rest) <= 3
                                and a <= key(n)[:2] <= b):
                            mark = ('=' if n in same else '') + ('~' if home & places[n] else '')
                            maybe.append((cut, '=' not in mark, '~' not in mark, -known[n], mark + n))
                maybe.sort()
                kept = '' if e['id'] == e['record']['soldier_id'] else f" in {e['record']['soldier_id']} {e['record']['full_name']}"
                names = list(dict.fromkeys(m[-1] for m in maybe))[:6]
                print(f"{e['id']}{kept} p.{e['page']} {e['record']['full_name'] if not kept else e['last']} | "
                      f"{before['last'] if before else ''} … {after['last'] if after else ''} | "
                      f"{e['record'].get('birth_place') or ''} | {', '.join(names)}")
                count += 1
    print(count, 'surnames out of the order')


if __name__ == '__main__':
    main()
