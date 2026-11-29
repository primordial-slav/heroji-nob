"""
*Bolman je bio Bolman* (Jovan M. Nešić; Poreklo library, doc 00003058), a book across units, on Bolman and Majške Međe
in Baranja. From its chapters on the war and the monuments (scan pp. 219-224), Latin:

    the monument's list "Pali borci u narodnooslobodilačkom ratu naroda Jugoslavije iz Bolmana i Majških Međa", the
        names alone in two columns, "Bjelica Jakov  Kuveždanin Dušan" (p. 219);
    after Nada Lazić's Baranja 1941-1945, the fighters born in Bolman killed or missing in the last operations, by
        division: "Kupinić Vojin (Bolman, 1916. — poginuo u Josipovcu 12. IV. 1945, sahranjen u Josipovcu)" (p. 222);
    after Marinko Petrov's Pakao na Dravi, the men of Bolman of the 7th Vojvodina brigade killed or missing at Belišće
        and Bistrinci in December 1944 (p. 223);
    "Bolmanski borci": the fallen, the captured and the other fighters by the veterans' own account, and the members
        of the Bolman veterans' association living in 1986, "Savo Balinović, Jovan Bijelić, ..." (pp. 223-224).

A man in several lists is one record, his entries joined (the book's notes: Balog Mirko and Marko are likely one man,
Boko Bogdanović is Đorđe Bogdanović missing at Bistrinci; Toša and Toma Đurđević, born 1907 and missing at
Bistrinci on 11/12 December 1944, are one man). Two names of the 1986 list the OCR garbled beside a photo
wait for the scan; "Marko (prezime nepoznato) – Prgaljito" has no surname and gets no record. The victims of fascist
terror (the monument's second list and Nada Lazić's) are out.

Output: data-extraction/poreklo/bolman-entries.json (IDs 9155xxxxxx, by first appearance).
Usage: python data-extraction/parse_bolman.py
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
sys.path.insert(0, str(HERE.parent / 'scripts'))
import _karlovac_lists as kl  # noqa: E402
import _poreklo_bios as B  # noqa: E402
import _village_books as V  # noqa: E402
import parse_ofanziva_1942 as ofz  # noqa: E402
from poreklo_text import load, page_lines  # noqa: E402

BOOK = 'bolman.json'
OUT = HERE / 'poreklo' / 'bolman-entries.json'
PREFIX = '9155'
TITLE = 'Bolman je bio Bolman'
VILLAGE = 'Bolman, Darda'
MONUMENT = 'Pali borci u narodnooslobodilačkom ratu naroda Jugoslavije iz Bolmana i Majških Međa'
LAZIC = 'Poginuli i nestali borci rođeni u Bolmanu, u završnim operacijama za oslobođenje zemlje (po knjizi Nade Lazić)'
PETROV = 'Bolmanci, borci VII vojvođanske udarne brigade poginuli ili nestali u Belišću i Bistrincima, decembra 1944. (po knjizi Marinka Petrova)'
VETS = 'Bolmanski borci, po podacima samih boraca NOR-a'
LIVING = 'Borci NOR-a, članovi bolmanskog Udruženja boraca NOR-a 1986. godine'
U, L = 'A-ZČĆŽŠĐ', 'a-zčćžšđ'
# the prose of "Bolmanski borci" (p. 223), as printed: (given, surname, nickname, what it says)
PROSE = [('Marko', 'Balog', '', 'poginuo (Rom)'), ('Stevo', 'Dobrokes', 'Nacin', 'poginuo'), ('Veljko', 'Kupinić', '', 'poginuo'),
         ('Vojin', 'Kupinić', '', 'poginuo'), ('Dušan', 'Kuveždanin', '', 'poginuo'), ('Milorad', 'Nedić', '', 'poginuo'),
         ('Čedo', 'Nikolić', '', 'poginuo (Rom)'), ('Milan', 'Popović', 'Mađarčin', 'poginuo'),
         ('Boko', 'Bogdanović', '', 'zarobljen i nestao'), ('Desanka', 'Janković', '', 'zarobljena i nestala'),
         ('Stanoje', 'Balog', '', 'borac NOR-a (Rom)'), ('Vladimir', 'Todorović', 'Mišica', 'borac NOR-a'),
         ('Nikola', 'Veselovac', '', 'borac NOR-a')]
# the 1986 list (p. 224), set beside a photo: the names the OCR read whole
LIVING_NAMES = ('Savo Balinović, Jovan Bijelić, Olga Bijelić, Milorad Bojanin, Vojin Bojanin, Boko Bolmanac, Stojan Branković, '
                'Svetozar Dadić, Draga Daljević, Vlade Dorić, Božo Đekić, Čedo Jeličić, Milka Jeličić, Mirko Jeličić, Obrad Jeličić, '
                'Zorka Jeličić, Vidoja Kovačević, Bogoljub Krčmar, Uroš Krčmar, Branko Lazić, Boško Mijatović, Žika Mrđa, '
                'Milan Paunović, Vojislav Popović, Branko Radišić, Stanko Radišić, Dušan Slavinac, Vlade Stajević, Pavle Stajić, '
                'Pane Stojanović, Radovan Stojanović, Božo Šimunović, Vladimir Todorović, Joco Tomašev, Nikola Veselovac')
SAME = {('Balog', 'Mirko'): ('Balog', 'Marko'), ('Bogdanović', 'Boko'): ('Bogdanović', 'Đorđe'),
        ('Đurđević', 'Toša'): ('Đurđević', 'Toma'),
        ('Gligorić', 'Durolml'): ('Gligorić', 'Đorđe'), ('Nikolić', 'Ceda'): ('Nikolić', 'Čedo'),
        ('Nikolić', 'Stevo'): ('Nikolić', 'Stevan')}
FIX = [('Dorđe', 'Đorđe'), ('Ceda', 'Čedo'), ('Durdević', 'Đurđević'), ('Bistrincimalzgm', 'Bistrincima'),
       ("Bistrincima'm'", 'Bistrincima'), ('Gligorić1295]', 'Gligorić'), ('Nedićmm', 'Nedić'), (' ll.', ' 11.'),
       ('1944l29“', '1944'), ('1944) 129“', '1944)'), ('Lila pusti', 'Lila pusti')]


def fixed(t: str) -> str:
    for a, b in FIX:
        t = t.replace(a, b)
    return t


def main():
    ofz.corpus()
    book = load(BOOK)
    people: dict[tuple, dict] = {}

    def add(last, given, part, page, fell=None, father='', born='', nick=''):
        key = SAME.get((last, given), (last, given))
        p = people.setdefault(key, {'page': page, 'parts': [], 'fell': None, 'father': '', 'born': '', 'nick': '',
                                    'death': {}})
        p['parts'].append(part)
        p['father'] = p['father'] or father
        p['born'] = p['born'] or born
        p['nick'] = p['nick'] or nick
        if fell is not None:
            p['fell'] = p['fell'] or fell
        return p

    # 1. the monument's list, two columns of "Surname Given"
    on = False
    for ln in page_lines(book, 219)[0]:
        t = ln.text.strip()
        if 'Pali borci u narodnooslobodilačkom' in t:
            on = True
            continue
        if not on or 'iz Bolmana' in t:
            continue
        if 'Žrtve fašističkog' in t:
            break
        for last, given in re.findall(rf'([{U}][{L}]+) ([{U}][{L}]+)', fixed(t)):
            given = 'Đuro' if given == 'Durolml' else given
            add(last, given, f'{MONUMENT}: {last} {given}', 219, fell=True)
    # 2. and 3. Nada Lazić's and Marinko Petrov's lists
    for page, title, begin, end in ((222, LAZIC, '• 16. divizija', None), (223, LAZIC, None, 'U knjizi Marinka'),
                                    (223, PETROV, 'su bili i neki Bolmanci', '• Bolmanski borci')):
        on, div, rows = begin is None, '', []
        for ln in page_lines(book, page)[0]:
            t = fixed(ln.text.strip())
            if begin and begin in t:
                on = True
            if end and end in t:
                break
            if not on or t.startswith('['):
                if t.startswith('['):
                    on = False if title == LAZIC and page == 222 else on
                continue
            dm = re.match(r'^•\s*(\d{2})\. divizija', t)
            if dm:
                div = f'{dm.group(1)}. divizija'
                continue
            if re.match(rf'^[{U}][{L}]+(?:\s+\([{U}][{L}]+\))?\s+[{U}][{L}]+\s*\(', t):
                rows.append([t, div])
            elif rows and page == 223 and title == LAZIC and not rows[0][0].startswith('Todor') and ln.x0 < 1300:
                rows[-1][0] += ' ' + t
            elif rows:
                rows[-1][0] += ' ' + t
        if page == 223 and title == LAZIC:                 # the page opens with the end of the row before
            rows = [r for r in rows if not r[0].startswith('III.')]
        for t, div in rows:
            m = re.match(rf'^(?P<last>[{U}][{L}]+)(?:\s+\((?P<father>[{U}][{L}]+)\))?\s+(?P<given>[{U}][{L}]+)\s*\((?P<rest>.*?)\)?\s*(?:—\s*и knjizi.*)?$', t)
            if not m:
                print('UNREAD', page, t[:80])
                continue
            rest = m.group('rest')
            born = re.search(r'(1[89]\d\d)', rest.split('—')[0])
            body = f"{m.group('last')}" + (f" ({m.group('father')})" if m.group('father') else '') + f" {m.group('given')} ({rest.strip(' )')})"
            part = f"{title}{', ' + div if div and title == LAZIC else ''}: {body}"
            p = add(m.group('last'), m.group('given'), part, page, fell=True, father=m.group('father') or '',
                    born=born.group(1) if born else '')
            after = rest.split('—', 1)[-1]
            d = V.death(after)
            if not p['death'] and (d.get('year') or d.get('date')):
                p['death'] = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': B.died_at(after),
                              'type': 'nestao' if 'nesta' in after else 'umro' if 'umro' in after else 'poginuo'}
    # 4. the veterans' own account, and 5. the 1986 association
    for given, last, nick, what in PROSE:
        add(last, given, f'{VETS}: {given} {last}' + (f' — „{nick}”' if nick else '') + f', {what}', 223,
            fell=what.startswith(('poginu', 'zarobljen')), nick=nick)
    for name in LIVING_NAMES.split(', '):
        given, last = name.split(' ', 1)
        add(last, given, f'{LIVING}: {name}', 224, fell=False)
    entries, counts = [], Counter()
    for no, ((last, given), p) in enumerate(people.items(), 1):
        rec = {'last': kl.spelled(last, 'last'), 'father': p['father'], 'given': kl.spelled(given, 'first'),
               'nick': p['nick'], 'born': p['born']}
        death = p['death'] or ({'type': 'poginuo'} if p['fell'] else None)
        living = any(x.startswith(LIVING) for x in p['parts'])
        entries.append(B.record(f'{PREFIX}{no:06d}', rec, book=book, page=p['page'], offset=4, title=TITLE,
                                list_title=p['parts'][0].split(':')[0], info='. '.join(p['parts']) + '.',
                                born_in=VILLAGE, death=death if p['fell'] and not living else None, survived=living))
        counts['fell' if p['fell'] and not living else 'lived'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries:
        if len(e['additional_info']) > 120 or e['death_year']:
            print(f"  {e['name']} {e['birth_year']} † {e.get('death_date', e['death_year'])} {e.get('death_place', '')!r} | "
                  f"{e['additional_info'][:150]}")


if __name__ == '__main__':
    main()
