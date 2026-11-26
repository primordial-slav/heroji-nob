"""
*Бочар кроз сеобе* (Poreklo library, doc 00008203), a book across units: the Banat village Bočar, settled in 1945-1946
by families from the Bosanska Krupa area. Two of its appendices:

    Прилог 8. "Списак првобораца НОР-а носилаца „Партизанске споменице 1941.“" (scan pp. 294-298), a bio each:
    "ДРОБАЦ Раде МИЛАН, рођен 19. септембра 1919. године у селу Бањани, Србин, радник. Члан КПЈ од 1942. год. Био је
    борац 8. бригаде, Седме банијске ударне дивизије. ... Умро је у Бочару, 1996. године."

    Прилог 9. "Списак погинулих бораца у Другом светском рату, 1941-1945. године" (scan pp. 299-300), names in two
    columns with the father's initial, "а) из колонизованих породица" (130) and "б) из Бочара" (9).

The holders survived the war (their bios end with the year they died); one, Kličković Jove Đukan, was a political
worker of 1941-1945, an activist. The fallen are fighters.

Output: data-extraction/poreklo/bocar-entries.json (IDs 9131xxxxxx: the holders 1-99, the fallen of the settlers'
families from 101, of Bočar from 301).
Usage: python data-extraction/parse_bocar.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _poreklo_lists as L  # noqa: E402
import _village_books as V  # noqa: E402
from poreklo_text import load, page_lines  # noqa: E402

BOOK = 'bocar.json'
OUT = HERE / 'poreklo' / 'bocar-entries.json'
PREFIX = '9131'
OFFSET = 0
TITLE = 'Bočar kroz seobe'
HOLDERS = 'Spisak prvoboraca NOR-a nosilaca „Partizanske spomenice 1941.“'
FALLEN = 'Spisak poginulih boraca u Drugom svetskom ratu, 1941-1945. godine'
CU, CL = L.CU, L.CL
CAPS = str.maketrans('ABCEHJKMOPTXY', 'АВСЕНЈКМОРТХУ')
HEAD = re.compile(rf"^([{CU}][{CU}ћ'’]+(?:[–-][{CU}]+)?)\s+([{CU}][{CL}]+)\s+([{CU}][{CU}ћ'’ ]*[{CU}](?:\s?[–-]\s?[{CU}]+)?)\s*,\s*(.*)$")


def holders(book):
    raw = []
    for page in range(294, 299):
        for l in page_lines(book, page)[0]:
            t = re.sub(r'\s+', ' ', l.text.replace('ГОЈ КО', 'ГОЈКО')).strip()
            # a heading's capitals the scan set in Latin ("JOBO", "TOMO") or as a small ћ for Ђ ("'ћУКАН", "ћУРО")
            t = re.sub(r"\b[A-Z][A-Z]+\b", lambda m: m.group(0).translate(CAPS), t)
            t = re.sub(r"(?:(?<=\s)|^)['’]?ћ(?=[А-ЯЂЈЉЊЋЏ]{2})", 'Ђ', t).replace('—', '-')
            if re.fullmatch(r'\d{1,3}', t) or t in ('Прилог 8.', 'Списак') or 'првобораца' in t or 'споменице 1941' in t[:30]:
                continue
            m = HEAD.match(t)
            if m:
                raw.append({'page': page, 'last': m.group(1), 'father': m.group(2), 'given': m.group(3), 'text': [m.group(4)]})
            elif raw:
                raw[-1]['text'].append(t)
    out = []
    for i, r in enumerate(raw, 1):
        cyr = V.unhyphen(' '.join(r['text']))
        info = L.read(cyr).strip()
        given, nick = (re.split(r'\s?[–-]\s?', r['given']) + [''])[:2]
        p = {'last': V.name_word(r['last'].replace('ћ', 'Ћ').title().replace("'", '')), 'father': L.read(r['father']),
             'given': V.given_word(given.replace('ћ', 'Ћ').replace(' ', '').title()), 'nick': V.given_word(nick.title()) if nick else ''}
        born = re.search(r'rođen\s+(?:\d{1,2}\.\s+\w+\s+)?[_\s]*(1[89]\d\d)', info)
        village = re.search(r'u selu ([A-ZČĆŽŠĐ][\w ]+?),', info)
        nick_t = f"-{p['nick']}" if p['nick'] else ''
        e = L.entry(f'{PREFIX}{i:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE, list_title=HOLDERS,
                    born_in=f"{village.group(1)}, Bosanska Krupa" if village else '', survived=True,
                    info=f"{HOLDERS}: {p['last']} {p['father']} {p['given']}{nick_t}, {info}",
                    birth=born.group(1) if born else '', units=V.units_of(info),
                    role=None if re.search(r'borac|bataljon|brigad', info) else 'activist')
        out.append(e)
    return out


def fallen(book):
    out, group = [], None
    lines = {}
    for page in (299, 300):
        for l in page_lines(book, page)[0]:
            t = l.text.strip()
            if 'из колонизованих' in t:
                group = 'a'
                continue
            if 'из Бочара' in t:
                group = 'b'
                continue
            if group and not re.fullmatch(r'\d{1,3}', t):
                # the scan's dots for the first numbers of the column ("..1.", ". . Адамовић")
                lines.setdefault(group, []).append((page, re.sub(r'^[.\s]+(?=\d)', '', t)))
    for group, start, label in (('a', 100, 'a) iz kolonizovanih porodica'), ('b', 300, 'b) iz Bočara')):
        rows = lines.get(group, [])
        got = L.items([t for _, t in rows], 1)
        if group == 'a':
            # the first column's numbers 4-9 are lost to the scan's dots: put them back by the alphabetical order
            fixed = []
            n = 1
            for page, t in rows:
                parts = re.split(r'\s(?=\d{2,3}\.\s)', t, maxsplit=1)
                left = re.sub(r'^[.\s:;a-zа-я]*?(?=[А-ЯЂЈЉЊЋЏ"\'])', '', parts[0]) if not re.match(r'\d', parts[0]) else parts[0]
                if not re.match(r'\d', left):
                    left = f'{n}. ' + left
                n = int(re.match(r'(\d+)', left).group(1)) + 1
                fixed.append(left + (' ' + parts[1] if len(parts) > 1 else ''))
            got = L.items(fixed, 1)
        page_of = {}
        for page, t in rows:
            for k in L.items([t], 1):
                page_of.setdefault(k, page)
        for k in sorted(got):
            p = L.person(got[k])
            if not p:
                print('UNREAD', group, k, got[k])
                continue
            f = f" {p['father']}." if p['father'] else ''
            out.append(L.entry(f'{PREFIX}{start + k:06d}', p, book=book, page=page_of.get(k, 299 if k < 73 else 300),
                               offset=OFFSET, title=TITLE, list_title=FALLEN, born_in='' if group == 'a' else 'Bočar, Novi Bečej',
                               info=f"{FALLEN}, {label}: {p['last']}{f} {p['given']}.", fell=True, death_type='poginuo'))
    return out


def main():
    V.corpus()
    book = load(BOOK)
    entries = holders(book) + fallen(book)
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name)
    for e in entries:
        print(f"  {e['soldier_id']} {e['name']} | {e['birth_year']} {e['born_in']} {e.get('role', '')} | {e['additional_info'][:120]}")


if __name__ == '__main__':
    main()
