"""
*Жарковац (Солнок)* (Poreklo library, doc 00007269), a book across units: Žarkovac by Ruma, settled in the 1930s by
families from Kordun and Banija, whose Serbs were driven out in 1941 and went to Mačva and the Srem villages. In its
chapter on the war (scan pp. 311-313, book pp. 307-309) three lists, the given name first:

    "Борци НОР-а из Жарковца од 1941—1943. године" (20) and "Борци Народноослободилачког рата из Жарковца од
    1944-1945. године" (41), names in three columns, and "Погинули борци НОР-а из Жарковца" (19), a bio each:
    "Мића С. Вишњић, рођен 1919. године у селу Маљевац, општина Слуњ, земљорадник, борац у војвођанској бригади од
    новембра 1943. године y Босни, погинуо новембра 1944. године."

A fallen fighter named in a list is one entry; the victims of terror after them are not taken.

Output: data-extraction/poreklo/zarkovac-entries.json (IDs 9134xxxxxx: the list of 1941-1943 from 1, of 1944-1945
from 101, the fallen not in them from 201).
Usage: python data-extraction/parse_zarkovac.py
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

BOOK = 'zarkovac.json'
OUT = HERE / 'poreklo' / 'zarkovac-entries.json'
PREFIX = '9134'
OFFSET = 4
TITLE = 'Žarkovac (Solnok)'
EARLY = 'Borci NOR-a iz Žarkovca od 1941—1943. godine'
LATE = 'Borci Narodnooslobodilačkog rata iz Žarkovca od 1944-1945. godine'
FALLEN = 'Poginuli borci NOR-a iz Žarkovca'
NICKS = {('Joca', 'Jovan')}                     # the list's "Јоца Јелић" is the fallen Jovan Jelić
CU, CL = L.CU, L.CL
NAME = re.compile(rf"^([{CU}][{CL}]+)(?:\s+([{CU}ћ])\.|\s+([{CU}][{CL}]+)(?=\s+[{CU}][{CL}]+))?\s+([{CU}][{CL}]+)\s*(\(син\)|-1945\.)?\s*\d*$")


def names(lines):
    """the names of a three-column list's lines, a wrapped surname joined ("Александар" / "Страживук")"""
    out = []
    for t in lines:
        t = L.fix(t).replace('"Бура', 'Ђура').replace('Буришић', 'Ђуришић').lstrip('"' + "'")
        t = re.sub(r'(?<=[{CL}])\d+$'.replace('{CL}', CL), '', t)       # a footnote's number ("Катић363")
        m = NAME.match(t)
        if m:
            out.append({'given': m.group(1), 'init': m.group(2) or '', 'nick': m.group(3) or '', 'last': m.group(4)})
        elif re.fullmatch(rf'[{CU}][{CL}]+', t):
            if out and not out[-1]['last']:
                out[-1]['last'] = t
            else:
                out.append({'given': t, 'init': '', 'nick': '', 'last': ''})
        elif t:
            print('UNREAD name', t)
    return out


def main():
    V.corpus()
    book = load(BOOK)
    cols = page_lines(book, 311, 3)
    early, late, cur = [], [], None
    for c in cols:
        for l in c:
            t = l.text.strip()
            if 'og 1941' in t or 'од 1941' in t:
                cur = early
                continue
            if 'Hapognoom' in t or 'Народноослобод' in t or '944-1' in t or ' 94 5' in t:
                cur = late
                continue
            if 'Погинули борци' in t:
                cur = None
                continue
            if cur is not None:
                cur.append(t)
    # (the three columns, each a list's names top to bottom; the headings span the page, so read row by row)
    rows = page_lines(book, 311, 1)[0]
    early, late, cur = [], [], None
    for l in rows:
        t = l.text.strip()
        if 'Борци' in t and '1941' in t:
            cur = early
            continue
        if 'Борци' in t:
            cur = late
            continue
        if '944-1' in t.replace(' ', '') or t.startswith(']'):
            continue
        if 'Погинули' in t:
            break
        if cur is not None:
            words = l.words
            xs = [w.x0 for w in words]
            # split the row at the two widest gaps
            med = sorted(xs[j + 1] - words[j].x1 for j in range(len(words) - 1))[(len(words) - 1) // 2] if len(words) > 1 else 0
            gaps = [(xs[j + 1] - words[j].x1, j) for j in range(len(words) - 1) if xs[j + 1] - words[j].x1 > max(4 * med, 150)]
            cuts = sorted(i for _, i in gaps)
            parts, last = [], 0
            for i in cuts:
                parts.append(' '.join(w.text for w in words[last:i + 1]))
                last = i + 1
            parts.append(' '.join(w.text for w in words[last:]))
            cur.append(parts)
    def by_column(rows):
        width = max(len(r) for r in rows)
        return [r[c] for c in range(width) for r in rows if c < len(r) and r[c].strip()]
    lists = [(EARLY, names(by_column(early)), 0), (LATE, names(by_column(late)), 100)]
    # the fallen, a bio each
    fallen, on = [], False
    for page in (311, 312, 313):
        for l in page_lines(book, page)[0]:
            t = l.text.strip()
            if 'Погинули борци' in t:
                on = True
                continue
            if 'Жртве фашистичког' in t:
                on = False
            if not on or re.fullmatch(r'\d{1,3}', t) or re.match(r'^36[1-4]\s', t) or t.startswith(('учињено', 'пребегао', 'завршним')):
                continue
            u = L.fix(t).replace('"Бока', 'Ђока').replace('"Бура', 'Ђура').replace("Дане ('.", 'Дане С.')
            u = re.sub(r"""^["']?ћ""", 'Ђ', u)
            m = re.match(rf"""^["']?([{CU}][{CL}]+)\s+(?:\(?([{CU}ћ])[.,]?'?\)?\.?\s+)?([{CU}][{CL}]+)\s*,\s*(рођен.*)$""", u)
            if m:
                fallen.append({'page': page, 'given': m.group(1), 'init': (m.group(2) or '').replace('ћ', 'Ћ'), 'last': m.group(3), 'text': [m.group(4)]})
            elif fallen:
                fallen[-1]['text'].append(t)
    entries = []
    for title, people, base in lists:
        seen = set()
        for i, n in enumerate(people, 1):
            if (n['given'], n['init'], n['last']) in seen:
                continue          # ("Мићо С. Вишњић" twice)
            seen.add((n['given'], n['init'], n['last']))
            p = {'last': V.name_word(n['last']), 'father': L.latin(n['init'].replace('ћ', 'Ћ')) if n['init'] else '',
                 'given': V.given_word(n['given']), 'nick': V.given_word(n['nick']) if n['nick'] else ''}
            f = f" {p['father']}." if p['father'] else ''
            nick = f" {p['nick']}" if p['nick'] else ''
            entries.append(L.entry(f'{PREFIX}{base + i:06d}', p, book=book, page=311, offset=OFFSET, title=TITLE,
                                   list_title=title, born_in='', info=f"{title}: {p['given']}{nick}{f} {p['last']}."))
    extra = 200
    for r in fallen:
        info = L.read(V.unhyphen(' '.join(r['text'])))
        p = {'last': V.name_word(r['last']), 'father': L.latin(r['init']), 'given': V.given_word(r['given']), 'nick': ''}
        born = re.search(r'rođena?\s+(?:\d{1,2}\.\s?\S+\s+)?(1[89]\d\d)', info)
        where = re.search(r'godine\s+u\s+(?:selu\s+)?([A-ZČĆŽŠĐ][\w ]+?)(?:,|\s+\()', info)
        d = V.death(info)
        f = f" {p['father']}." if p['father'] else ''
        line = f"{FALLEN}: {p['given']}{f} {p['last']}, {info}"
        e = next((x for x in entries if x['last_name'] == p['last'] and (x['first_name'][:-1] == p['given'][:-1] or (x['first_name'], p['given']) in NICKS)
                  and (not x['fathers_name'] or x['fathers_name'] == p['father'])), None)
        fields = dict(birth_year=born.group(1) if born else '', born_in=where.group(1) if where else '',
                      death_year=d.get('year', ''), death_place=d.get('place', ''))
        if e:
            e['additional_info'] += ' ' + line
            e.update({k: v for k, v in fields.items() if v})
            e['fathers_name'] = e['fathers_name'] or p['father']
            e['name'] = f"{e['last_name']} {e['fathers_name']} {e['first_name']}".replace('  ', ' ')
            e['death_type'] = 'poginuo'
            e['source_url'] = L.viewer_url(book, r['page'])
            e['source_page'] = r['page'] - OFFSET
            continue
        extra += 1
        entries.append(L.entry(f'{PREFIX}{extra:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                               list_title=FALLEN, info=line, fell=True, death_type='poginuo',
                               birth=fields['birth_year'], born_in=fields['born_in'], death_year=fields['death_year'],
                               death_place=fields['death_place']))
    for e in entries:
        if e.get('death_type') and e['death_year']:
            e['survived'] = False
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name)
    for e in entries:
        print(f"  {e['soldier_id']} {e['name']} | {e['birth_year']} {e['born_in']} | {e['death_year']} {e.get('death_place', '')} | {e['additional_info'][:90]}")


if __name__ == '__main__':
    main()
