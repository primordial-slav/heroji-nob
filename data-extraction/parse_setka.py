"""
*Село Шетка код Ражња* (Станимир Николић и сарадници, Библиотека "Хроника села" 121, 2004; Poreklo library, doc
00000201), a book across units, on Šetka by Ražanj. Its chapter 17 (scan pp. 207-211, book pp. 201-205) gives, after the
village's soldiers of the First World War (not taken), three lists of the Second:

1. "Састав Ражањске групе партизана из Озренског одреда" (scan 207-208): the Ozren detachment's Ražanj group of 1942
   in its four compositions, with nicknames, trades and home places ("Сава Живковић - Вељко, земљорадник из
   Брадарца"); typed below from the page, whose numbers the scan spoils. Two of them are known by a nickname alone
   ("Мичурин", "Тоша", a miner of the Senje mine) and one by his given name alone ("Илија, из параћинског одреда"):
   no record. Of the group fell Mitar Vujić - Radin (wounded, captured and shot in the attack on Ražanj, 24 March
   1942) and Draža Petković (on Kamenički vis, the first day he came, 1942), as the page says under the list.
2. "Састав јединица у које су се сврстали Шеткарци у Другом светском рату (после превођења из Озренског одреда)"
   (scan 208-210): Šetka's men by unit, the brigades in Roman numerals (the Serbian brigades of the 23. and 45.
   divisions: VII, IX, XIII, XIV, XVI, XX, XXIII, XXIV), the artillery brigade, the 45. division's signal brigade and
   four local commands (Gornji Krupac, Mozgovo, Ražanj, Ćuprija); read from the scan's lines.
3. "Жртве рата, у земљи" (scan 211): 21 dead with the date and place. The book's own account (pp. 130-161) counts
   Šetka's fallen partisans one by one, and four of the 21 are not among them: Gligorije (Gliša) Tomić, the Chetniks'
   commander of the village, shot in Ražanj at the liberation; Toplica Stojković and Sreten Mojsilović, a 1941
   partisan and a man the Chetniks held by force, who died in their ranks; they get no record. Stanimir Golubović, a
   teacher in Ćićevac whom the Chetniks killed in 1943 for calling men to the partisans by megaphone, is an activist.
   The teacher Ljubisav Radosavljević, killed by the Chetniks in Šetka in 1942, was "formally a member of the Ozren
   partisan detachment, on political work" and the book counts him as its second fallen: a fighter.

A man the lists name twice is one record: in two units with the same initial (or none in both), the Ražanj group's
Radomir Jovičić - Bucko as the commander of the local command of Ćuprija (as p. 158 says), and a fallen man whose
name only one unit's list gives.

Output: data-extraction/poreklo/setka-entries.json (IDs 9141xxxxxx in the lists' order).
Usage: python data-extraction/parse_setka.py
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

BOOK = 'setka.json'
OUT = HERE / 'poreklo' / 'setka-entries.json'
PREFIX = '9141'
OFFSET = 6
TITLE = 'Selo Šetka kod Ražnja'
VILLAGE = 'Šetka, Ražanj'
LIST_GROUP = 'Sastav Ražanjske grupe partizana iz Ozrenskog odreda'
LIST_UNITS = 'Sastav jedinica u koje su se svrstali Šetkarci u Drugom svetskom ratu'
LIST_DEAD = 'Žrtve rata, u zemlji'
CU, CL = L.CU, L.CL

# the Ražanj group, as printed: (composition, given, last, nickname, the rest of the line, born in, fell: (year, place))
GROUP = [
    ('I sastav (1942. god.)', 'Dobrivoje', 'Jović', '', 'bravar iz Bradarca, komandir', 'Bradarac, Ražanj', None),
    ('I sastav (1942. god.)', 'Mitar', 'Vujić', 'Radin', 'inženjer iz Beograda', 'Beograd', ('1942', 'Ražanj')),
    ('I sastav (1942. god.)', 'Stojan', 'Živković', '', 'student iz Trnjana', '', None),
    ('I sastav (1942. god.)', 'Sava', 'Živković', 'Veljko', 'zemljoradnik iz Bradarca', 'Bradarac, Ražanj', None),
    ('I sastav (1942. god.)', 'Radomir', 'Jovičić', 'Bucko', 'zemljoradnik iz Šetke', VILLAGE, None),
    ('I sastav (1942. god.)', 'Dragomir', 'Kostić', 'Koljka', 'učitelj iz Donjeg Lubeša', 'Donji Ljubeš, Ražanj', None),
    ('I sastav (1942. god.)', 'Antonije', 'Tošić', 'Glumac', 'pozorišni glumac iz Zaječara', 'Zaječar', None),
    ('II Pridošli u toku 1942. godine', 'Milan', 'Jevtović', 'Rajić', 'rezervni oficir JV', '', None),
    ('II Pridošli u toku 1942. godine', 'Voja', 'Marković', 'Bracan', 'rezervni oficir JV', '', None),
    ('II Pridošli u toku 1942. godine', 'Svetislav', 'Smiljković', 'Dragoš', 'rezervni oficir JV', '', None),
    ('II Pridošli u toku 1942. godine', 'Miroljub', 'Toroman', '', 'rezervni oficir JV', '', None),
    ('II Pridošli u toku 1942. godine', 'Milan', 'Jeremić', 'Ciganče', 'partizan, izbeglica iz logora C. krst', '',
     None),
    ('II Pridošli u toku 1942. godine', 'Bora', 'Vasić', 'Baron', 'selo Bunar iz Belice kod Jagodine, partizan, '
     'izbeglica iz logora Niš', 'Bunar, Jagodina', None),
    ('II Pridošli u toku 1942. godine', 'Draža', 'Petković', '', 'Lipovac, krojač, priključio se iz sela',
     'Lipovac, Ražanj', ('1942', 'Kamenički vis')),
    ('III Drugi sastav (iz 1942. godine): Dopuna', 'Ratomir', 'Vojinović', 'Nahod', 'iz Cerove, komandir', '',
     None),
    ('III Drugi sastav (iz 1942. godine): Dopuna', 'Miodrag', 'Novaković', 'Huha', 'iz paraćinskog odreda', '', None),
    ('III Drugi sastav (iz 1942. godine): Dopuna', 'Vitomir', 'Ivković', 'Šukrija', 'politički delegat', '', None),
    ('III Drugi sastav (iz 1942. godine): Dopuna', 'Dragomir', 'Stojanović', 'Vojkan', '', '', None),
    ('III Drugi sastav (iz 1942. godine): Dopuna', 'Sreten', 'Milovanović', 'Zoran', '', '', None),
    ('III Drugi sastav (iz 1942. godine): Dopuna', 'Bora', 'Dadasović', 'Ćurica', '', '', None),
    ('IV Treći sastav - Dopuna', 'Danilo', 'Šljivić', '', '', '', None),
    ('IV Treći sastav - Dopuna', 'Nikola', 'Artem', '', '', '', None),
    ('IV Treći sastav - Dopuna', 'Živorad', 'Kostić', 'Moravac', '', '', None),
    ('IV Treći sastav - Dopuna', 'Franjo', 'Kornel', 'Žarko', '', '', None),
    ('IV Treći sastav - Dopuna', 'Ćira', 'Orlić', 'Nikola', '', '', None),
    ('IV Treći sastav - Dopuna', 'Pavle', 'Vaš', '', 'Bosanac', '', None),
    ('IV Treći sastav - Dopuna', 'Milorad', 'Petrović', 'Janko', '', '', None),
    ('IV Treći sastav - Dopuna', 'Momčilo', 'Popović', 'Ozren', 'selo Busilovac (Paraćin)', 'Busilovac, Paraćin',
     None),
]
GROUP_NOTE = {('Mitar', 'Vujić'): 'u povlačenju pri napadu Ozrenskog odreda na Ražanj ranjen, zarobljen i streljan',
              ('Draža', 'Petković'): 'poginuo prvoga dana kada je došao na slobodnu teritoriju, na Kameničkom visu'}

# the war's dead: (number, given, last, nickname, father, the line's rest as printed, death year, place, role, type)
DEAD = [
    (1, 'Hristivoje', 'Savić', '', '', '26. novembra 1941. na Jošanici', '1941', 'Jošanica', None, 'poginuo'),
    (2, 'Ljubisav', 'Radosavljević', '', '', '27. septembra 1942. godine u Šetki', '1942', 'Šetka', None, 'ubijen'),
    (4, 'Stanimir', 'Golubović', '', '', '1943. godine u Ćićevcu', '1943', 'Ćićevac', 'activist', 'ubijen'),
    (7, 'Milovan', 'Nikolić', '', '', '5. septembra kod Sokobanje, 1944. godine', '1944', 'Sokobanja', None, 'poginuo'),
    (8, 'Radoje', 'Ilić', '', '', '6. septembra 1944. godine kod Vratarnice (Zaječar)', '1944', 'Vratarnica, Zaječar',
     None, 'poginuo'),
    (9, 'Ognjen', 'Nikolić', '', '', 'oktobra 1944. godine kod Lukova (Krivi vir)', '1944', 'Lukovo, Krivi Vir', None,
     'poginuo'),
    (10, 'Radan', 'Nikolić', '', '', 'oktobra 1944. godine kod Lukovca (Krivi vir)', '1944', 'Lukovac, Krivi Vir', None,
     'poginuo'),
    (11, 'Radomir', 'Stojković', '', '', 'oktobra 1944. godine u Skorici', '1944', 'Skorica', None, 'poginuo'),
    (12, 'Hranislav', 'Radosavljević', '', '', '1944. godine na Deli Jovanu', '1944', 'Deli Jovan', None, 'poginuo'),
    (13, 'Dušan', 'Milojković', '', '', '1944. godine u Kragujevcu', '1944', 'Kragujevac', None, 'poginuo'),
    (14, 'Stojan', 'Milosavljević', '', '', '19. novembra na Ježevici kod Požege', '1944', 'Ježevica, Požega', None,
     'poginuo'),
    (15, 'Radosav', 'Milojković', '', '', '19. novembra na Ježevici kod Požege', '1944', 'Ježevica, Požega', None,
     'poginuo'),
    (16, 'Milosav', 'Tomić', '', 'Č', 'decembra 1944. godine kod Čengića', '1944', 'Čengić', None, 'poginuo'),
    (17, 'Stanimir', 'Pešić', 'Stanko', '', 'januara 1945. godine kod Kreke', '1945', 'Kreka', None, 'poginuo'),
    (18, 'Stojan', 'Pešić', '', '', 'januara 1945. godine kod Tuzle', '1945', 'Tuzla', None, 'poginuo'),
    (19, 'Bogomir', 'Tomić', '', 'R', 'januara 1945. godine na Majevici', '1945', 'Majevica', None, 'poginuo'),
    (20, 'Stojan', 'Nikolić', '', '', '1945. godine kod Naupara (Jastrebac)', '1945', 'Naupara, Jastrebac', None,
     'poginuo'),
    (21, 'Dragutin', 'Šapić', '', '', 'aprila 1945. godine u Vrbovcu kod Zagreba', '1945', 'Vrbovec', None, 'poginuo'),
]
# the unit lists' headings as the scan reads them -> (the heading as printed, the unit for the site)
HEADINGS = [
    (r'^УП\s*бригада', 'VII brigada', '7. srpske brigade'),
    (r'^\[?Х\s*бригада', 'IX brigada', '9. srpske brigade'),
    (r'^ХП!\s*бригада', 'XIII brigada', '13. srpske brigade'),
    (r'^Х1\s*У\s*бригада', 'XIV brigada', '14. srpske brigade'),
    (r'^ХУ!\s*бригада', 'XVI brigada', '16. srpske brigade'),
    (r'^ХХ\s*бригада', 'XX brigada', '20. srpske brigade'),
    (r'^ХХП!\s*бригада', 'XXIII brigada', '23. srpske brigade'),
    (r'^ШУ\s*бригада', 'XXIV brigada', '24. srpske brigade'),
    (r'^АРТИЊЕРИЈСКА', 'Artiljerijska brigada', ''),
    (r'^БРИГАДА ВЕЗЕ', 'Brigada veze 45. divizije', ''),
    (r'^Г\s*ОРЊИ КРУПАЦ', 'Komande mesta: Gornji Krupac', ''),
    (r'^МОЗГ\s*ОВО', 'Komande mesta: Mozgovo', ''),
    (r'^РАЖАЊ:', 'Komande mesta: Ražanj', ''),
    (r'^ћ\s*УПРИЈА', 'Komande mesta: Ćuprija', ''),
]
# names the scan spoils: as read -> as printed
READ = {'Нераџић': 'Неранџић', 'милојковић': 'Милојковић'}
# a line's name: "12. Михајло – Мида Милојковић", "Душан Св. Томић", "Живадиновић Д. Драгомир" (the surname first)
NAME = re.compile(rf"([{CU}][{CL}]+)(?:\s*[–-]\s*([{CU}][{CL}]+))?\s+(?:([{CU}](?:[{CL}])?|РМ|Т\))\.?\s+)?"
                  rf"([{CU}][{CL}]+)\.?$")


def unit_lists(book):
    """[(heading, number or 0, given, nick, father initial, last, page)] from scan pp. 208-210"""
    out, unit = [], None
    for page in (208, 209, 210):
        cols = page_lines(book, page, 2)
        for col in cols:
            on = page != 208
            for l in col:
                t = l.text.strip().strip('"\'„“')
                head = next((h for h in HEADINGS if re.match(h[0], t)), None)
                if head:
                    unit, on = head, True
                    continue
                if 'КОМАНДЕ МЕСТА' in t:
                    continue
                if not on or unit is None or re.fullmatch(r'[\d\W]*', t) or t.startswith('Шетка'):
                    continue
                for a, b in READ.items():
                    t = t.replace(a, b)
                t = re.sub(r'(?:(?<=[\s."])|^)"?([ћљ])', lambda m: {'ћ': 'Ђ', 'љ': 'Љ'}[m.group(1)], t)   # "ћорђе", "љубомир"
                m = NAME.search(t)
                if not m:
                    print('UNREAD', page, t)
                    continue
                given, nick, init, last = m.groups()
                if given in ('Живадиновић',):                    # "Живадиновић Д. Драгомир"
                    given, last = last, given
                init = {'РМ': '', 'Т)': 'Ђ'}.get(init, init) if init else ''          # ("РМ": not read)
                num = re.match(r'^(\d{1,3})\.', t)
                out.append((unit, int(num.group(1)) if num else 0, given, nick or '', init, last, page))
    return out


def latin_init(init: str) -> str:
    return L.latin(init) if init else ''


def main():
    V.corpus()
    book = load(BOOK)
    men = []        # one per man: {p, texts: [(page, list, text)], units: [], fell, ...}

    for comp, given, last, nick, rest, born, fell in GROUP:
        n = f'{given} {last}' + (f' - {nick}' if nick else '')
        text = f'{LIST_GROUP}, {comp}: {n}' + (f', {rest}' if rest else '') + '.'
        if (given, last) in GROUP_NOTE:
            text += f' ({GROUP_NOTE[given, last]}.)'
        men.append({'p': {'last': last, 'father': '', 'given': given, 'nick': nick}, 'texts': [(207, text)],
                    'units': [], 'born': born, 'fell': fell, 'role': None, 'type': 'poginuo' if fell else '',
                    'group': True})

    rows = unit_lists(book)
    for (head, label, unit), num, given, nick, init, last, page in rows:
        p = {'last': V.name_word(last), 'father': latin_init(init), 'given': V.given_word(given),
             'nick': L.latin(nick) if nick else ''}             # (as printed: read_cyr's decoder reads "Мида" as Mila)
        shown = f"{p['given']}" + (f" - {p['nick']}" if p['nick'] else '') + (f" {p['father']}." if p['father'] else '') \
            + f" {p['last']}"
        text = f'{LIST_UNITS}: {label}: ' + (f'{num}. ' if num else '') + f'{shown}.'
        units = V.units_of(f'borac {unit}') if unit else []
        twin = next((m for m in men if not m.get('group') and m['p']['given'] == p['given']
                     and m['p']['last'] == p['last'] and m['p']['father'] == p['father']), None)
        if p['given'] == 'Radomir' and p['last'] == 'Jovičić':
            twin = next(m for m in men if m.get('group') and m['p']['last'] == 'Jovičić')
        if twin:
            twin['texts'].append((page, text))
            twin['units'] += [u for u in units if u not in twin['units']]
            print('  one man in two lists:', p['given'], p['father'], p['last'], '|', label)
            continue
        men.append({'p': p, 'texts': [(page, text)], 'units': list(units), 'born': VILLAGE, 'fell': None,
                    'role': None, 'type': ''})

    for num, given, last, nick, init, rest, year, place, role, typ in DEAD:
        shown = f'{given}' + (f' - {nick}' if nick else '') + (f' {init}.' if init else '') + f' {last}'
        text = f'{LIST_DEAD}: {num}. {shown}, {rest}.'
        names = {given, nick} - {''}
        cands = [m for m in men if not m.get('group') and m['p']['last'] == last and m['p']['given'] in names
                 and (not init or m['p']['father'] in ('', init))]
        if len(cands) > 1 and init:
            cands = [m for m in cands if m['p']['father'] == init] or cands
        if len(cands) > 1:
            print('  TWO CANDIDATES for', shown, [m['p'] for m in cands])
            cands = []
        if cands:
            m = cands[0]
            m['texts'].append((211, text))
            print('  fallen, also in a unit list:', shown, '|', m['texts'][0][1][len(LIST_UNITS) + 2:])
        else:
            m = {'p': {'last': last, 'father': init, 'given': given, 'nick': nick}, 'texts': [(211, text)],
                 'units': [], 'born': VILLAGE, 'fell': None, 'role': role, 'type': ''}
            men.append(m)
        m['fell'], m['type'], m['role'] = (year, place), typ, role

    entries = []
    for i, m in enumerate(men, 1):
        page = m['texts'][0][0]
        info = ' '.join(t for _, t in m['texts'])
        fell = m['fell']
        entries.append(L.entry(f'{PREFIX}{i:06d}', m['p'], book=book, page=page, offset=OFFSET, title=TITLE,
                               list_title=m['texts'][0][1].split(':')[0], born_in=m['born'], info=info,
                               death_year=fell[0] if fell else '', death_place=fell[1] if fell else '',
                               fell=bool(fell), role=m['role'], units=m['units'], death_type=m['type']))
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name)
    for e in entries:
        print(f"  {e['soldier_id']} {e['name']}{' (' + e['nick'] + ')' if e['nick'] else ''} {e['units']} "
              f"{e.get('death_year', '')} {e.get('death_place', '')} {e.get('role', '')}| {e['additional_info'][:110]}")


if __name__ == '__main__':
    main()
