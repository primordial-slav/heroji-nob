"""
*Овсиште до 2000.* (Вера Грујић-Сотировић; Алтернативна хроника - монографија 268; Poreklo library, doc 00000437), a
book across units: in its chapter "Овсиштани у рату од 1941-1945" (scan pp. 372-382, book pp. 354-364) the village's
men by the army they served in, the father's given name or initial and the year of birth:

    "Добровољно отишли у партизане почетком рата и нису мењали војску" (7), "Привремено били у партизанима на почетку
    рата" (6), "Мобилисани у партизане 1942 — 1944" (29), "Мобилисани и у четнике и партизане у различито време" (52),
    "Овсиштани у II крајишкој бригади", from Gončin's book (9, a bio each), "Отишли у партизане на крају рата" (3),

and "Овсиштани борци и цивили који су погинули или нестали 1941-1945" by hamlet (Јошаница, Долина, Црквенац), which
says how each died ("погинуо у партизанима", "нестао у четницима", "страдао као цивил"). A man in several lists is one
entry, his fate from the list of the dead. The lists of the army of the Kingdom, the Serbian State Guard and the
Chetniks are not taken, nor a man who died on the other side ("погинуо у четницима") or went over to it (Grujić Jovana
Mihailo "Šiša", who joined Pećanac's men). Those mobilized into both armies are fighters: they served in the NOV.

Output: data-extraction/poreklo/ovsiste-entries.json (IDs 9130xxxxxx in the lists' order).
Usage: python data-extraction/parse_ovsiste.py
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
import _poreklo_lists as L  # noqa: E402
import _village_books as V  # noqa: E402
from poreklo_text import load, page_lines  # noqa: E402

BOOK = 'ovsiste.json'
OUT = HERE / 'poreklo' / 'ovsiste-entries.json'
PREFIX = '9130'
OFFSET = 18
TITLE = 'Ovsište do 2000.'
VILLAGE = 'Ovsište, Topola'
LISTS = [   # (heading's start, the list's title on the site, how a man of it served)
    ('Добровољно отишли у партизане', 'Dobrovoljno otišli u partizane početkom rata i nisu menjali vojsku', 'p'),
    ('Привремено били', 'Privremeno bili u partizanima na početku rata', 'p'),
    ('Мобилисани у четнике у периоду', None, 'c'),
    ('Пред сам крај рата', None, 'c'),
    ('Мобилисани у партизане', 'Mobilisani u partizane 1942 – 1944', 'p'),
    ('Мобилисани и у четнике и партизане', 'Mobilisani i u četnike i partizane u različito vreme', 'p'),
    ('Овсиштани y II Крајишкој', 'Ovsištani u II krajiškoj brigadi (iz knjige Gončin Milorada)', 'p'),
    ('Отишли у партизане на крају', 'Otišli u partizane na kraju rata', 'p'),
    ('Овсиштани борци и цивили', 'Ovsištani borci i civili koji su poginuli ili nestali 1941-1945', 'd'),
    ('Инвалиди овог рата', None, 'x'),
]
# the list of the dead names three men otherwise than the lists they served in (same year, both partisans):
# "Николић Н. Мијодраг" is "Николић Алимпија Мијодраг", "Јовичић М. Братислав" "Јовичић Милутина Братољуб",
# "Петровић-Перкић С. Мијодраг" "Петровић Светозара Мијодраг"
SAME = {('Nikolić', 'Mijodrag'): ('Nikolić', 'Mijodrag', 'A'), ('Jovičić', 'Bratislav'): ('Jovičić', 'Bratoljub', 'M'),
        ('Petrović-Perkić', 'Mijodrag'): ('Petrović', 'Mijodrag', 'S'), ('Petrović-Perkić', 'Milan', 'M'): ('Petrović', 'Milan', 'M'),
        ('Petrović-Perkić', 'Milan', 'R'): ('Petrović', 'Milan', 'R')}
HAMLETS = {'Јошаница', 'олина', 'Долина', 'Црквенац'}


def blocks(book):
    """Each list's lines, by its heading, over the chapter's pages"""
    out, cur = {}, None
    for page in range(374, 383):
        for l in page_lines(book, page)[0]:
            t = l.text.strip()
            head = next((h for h in LISTS if t.startswith(h[0]) or (h[0] in t and len(t) < 80)), None)
            if head:
                cur = head
                out.setdefault(cur, [])
                continue
            if cur is None or re.fullmatch(r'\d{1,3}', t) or t.startswith('Фотографија'):
                continue
            if re.match(r'^1\s?4\s?[1-4]\s', t) or re.match(r'^14[1-4]\s', t):
                continue                                         # the page's footnotes
            if t.startswith('4. Милутиновић Тихомира 1910'):
                t = t.replace('Тихомира 1910', 'Тихомира Обрен 1910')    # (his given name wrapped to the next line)
            t = re.sub(r'^обрен (?=октобра 1944)', '', t)
            if t.startswith('Јанковић Милосава Спасенија'):
                t = '2. ' + t                                    # (its number lost)
            out[cur].append((page, t))
    return out


def parse(text):
    """'Јовановић Њубисава Душан 1910 погинуо' or 'Милутиновић Т. Обрен 1910'"""
    t = L.fix(text)
    t = re.sub(r'(\d)\s+(\d)', r'\1\2', t)
    p = L.person(t)
    if not p:
        return None
    m = re.search(r'\b(1[89]\d\d|19__)', p['rest'])
    p['year'] = m.group(1) if m and '_' not in m.group(1) else ''
    p['fate'] = L.read(p['rest'][m.end():]).strip(' .') if m else L.read(p['rest']).strip(' .')
    return p


def key(p):
    return (p['last'], p['given'])


def fits(a, b):
    """one man: no other year of birth (a year apart is a slip: "1920" and "1921"), no other father"""
    if a['year'] and b['year'] and abs(int(a['year']) - int(b['year'])) > 1:
        return False
    fa, fb = a['father'], b['father']
    return not fa or not fb or fa[0] == fb[0] or {fa[:2], fb[:2]} <= {'Lj', 'Nj'}


def main():
    V.corpus()
    book = load(BOOK)
    got = blocks(book)
    people, order = {}, []          # key -> {'p', 'lists': [(title, page, line)], 'fate', 'bio'}
    dead = {}
    for head, lines in got.items():
        _, title, kind = head
        if kind in ('c', 'x'):
            continue
        its = L.items([t for _, t in lines], 1) if kind != 'd' else None
        if kind == 'd':
            for page, t in lines:
                if t.strip() in HAMLETS:
                    continue
                for n, item in L.items([t], 1).items():
                    p = parse(item)
                    if p:
                        alias = SAME.get((p['last'], p['given'], p['father'][:1])) or SAME.get((p['last'], p['given']))
                        if alias:
                            p['last'], p['given'], p['father'] = alias
                        dead.setdefault(key(p), []).append((page, p))
            continue
        pages = {}
        for page, t in lines:
            for n in L.items([t], 1):
                pages.setdefault(n, page)
        for n, item in its.items():
            p = parse(item)
            if not p:
                print('UNREAD', title[:30], n, item)
                continue
            k = next((x for x in order if key(people[x]['p']) == key(p) and fits(people[x]['p'], p)), None)
            if k is None:
                k = (p['last'], p['given'], len(order))
                people[k] = {'p': p, 'lists': []}
                order.append(k)
            r = people[k]
            if not r['p']['year'] and p['year']:
                r['p']['year'] = p['year']
            if not r['p']['father'] or len(p['father']) > len(r['p']['father']):
                r['p']['father'] = p['father'] or r['p']['father']
            r['lists'].append((title, pages.get(n, 374), p))
    entries, counts = [], Counter()
    for k in order:
        r = people[k]
        p = r['p']
        if (p['last'], p['given']) == ('Grujić', 'Mihailo') or (p['last'], p['given']) == ('Grujić', 'Mihajlo') and p['year'] == '1913':
            counts['out: went over to Pećanac'] += 1
            continue
        fates = [x['fate'] for _, _, x in r['lists'] if x['fate']]
        d = [x for _, x in dead.get(key(p), ()) if fits(p, x)]
        dfate = d[0]['fate'] if d else ''
        allf = ' '.join(fates + [dfate]).lower()
        if re.search(r'у четницима|u četnicima|nedićev', allf) and not re.search(r'partizan', allf):
            counts['out: died on the other side'] += 1
            continue
        fell = bool(re.search(r'poginu|umr|utopi|strelj', allf)) and 'preživ' not in allf
        kind = 'umro' if re.search(r'umro u logoru|umr', allf) and 'poginu' not in allf else 'poginuo'
        lines = []
        for title, page, x in r['lists']:
            f = f" {x['father']}" + ('.' if len(x['father']) <= 2 else '') if x['father'] else ''
            tail = f", {x['fate']}" if x['fate'] else ''
            lines.append(f"{title}: {x['last']}{f} {x['given']}{', ' + x['year'] if x['year'] else ''}{tail}.")
        if d and dfate:
            lines.append(f"{LISTS[8][1]}: {d[0]['last']} {d[0]['given']}, {dfate}.")
        bio = ' '.join(f for f in fates if len(f) > 25)
        dd = V.death(bio) if bio else {}
        page = r['lists'][0][1]
        e = L.entry(f'{PREFIX}{len(entries) + 1:06d}', p, book=book, page=page, offset=OFFSET, title=TITLE,
                    list_title=r['lists'][0][0], born_in=VILLAGE, info=' '.join(lines), birth=p['year'],
                    death_year=dd.get('year', ''), death_place=dd.get('place', ''), fell=fell,
                    survived='preživ' in allf, death_type=kind, units=V.units_of(' '.join(lines)))
        if len(p['father']) > 2:
            e['fathers_name'] = V.father(p['father']) if hasattr(V, 'father') else p['father']
            e['name'] = f"{e['last_name']} {e['fathers_name']} {e['first_name']}"
        entries.append(e)
        counts['fell' if fell else 'fighter'] += 1
    # the dead "u partizanima" the lists above don't name
    for k, ds in dead.items():
        if any(key(people[x]['p']) == k and fits(people[x]['p'], ds[0][1]) for x in order):
            continue
        page, x = ds[0]
        if not re.search(r'partizan', x['fate'].lower()):
            continue
        line = f"{LISTS[8][1]}: {x['last']} {x['given']}{', ' + x['year'] if x['year'] else ''}, {x['fate']}."
        entries.append(L.entry(f'{PREFIX}{len(entries) + 1:06d}', x, book=book, page=page, offset=OFFSET, title=TITLE,
                               list_title=LISTS[8][1], born_in=VILLAGE, info=line, birth=x['year'], fell=True,
                               death_type='umro' if 'umr' in x['fate'] else 'poginuo'))
        counts['only among the dead'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries:
        print(f"  {e['soldier_id']} {e['name']} | {e['birth_year']} {'fell ' + e['death_year'] if not e['survived'] and e.get('death_type') else ('survived' if e['survived'] else '')} | {e['additional_info'][:150]}")


if __name__ == '__main__':
    main()
