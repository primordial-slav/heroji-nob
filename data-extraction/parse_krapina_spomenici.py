"""
Antun Kozina, *Uspomene NOB uklesane u kamenu* (Krapina, 1966; znaci.org 00003/667.pdf, the whole booklet of 50 pages ->
website/public/pdfs/krapina-uspomene-nob-u-kamenu.pdf): a walk along the memorials of the Krapina and Pregrada district with
the text of each, a book across units. Book page = PDF page.

In, the names carved on them: the fallen fighters of Petrovsko (pp. 20-21), the workers of the textile mill of Žutnica
(p. 24) and of the glassworks Straža (p. 32, with the father, the birth and the year of death), Putkovec (p. 30), Hum na
Sutli (p. 34), Marinci (p. 41, with the years), the pupils of the Krapina gymnasium (p. 15), the fallen on the Krapina
cemetery (pp. 16-17) and in Pregrada (p. 37), the Jutriša family of Vinagora (p. 43), and, as activists, the first NOO of
the municipality of Hum na Sutli (p. 36). Out: Petrovsko's "žrtve fašističkog terora", and of Hum na Sutli's monument,
which is also "za zasluge i žrtve u predrevolucionarnoj aktivnosti", Debeljak Josip, one of the seven secretaries of the
SKOJ, killed in Zagreb in 1931.

A man carved on two memorials is one entry (Žutnica's workers of Petrovsko, Straža's of Hum na Sutli). The names are typed
from the page images; their places on the page come from the PDF's own OCR. Most of these men are also in the list of the
fallen of Hrvatsko zagorje (9036), which tells more of each: SAME names that entry where no unit's record holds it, so that
Borci drugih jedinica keeps one record of a man (`same_as`), and takes its role ("activist"). Two Faget Konrads of Svedruža
are in that list (9036000322, -323), and the memorials don't tell which they mean: a reference only.

Output: data-extraction/znaci/krapina-uspomene-nob-u-kamenu-entries.json (IDs 9207LLNNNN: the memorial and the name's place).
Usage: python data-extraction/parse_krapina_spomenici.py
"""
from __future__ import annotations

import difflib
import json
import re
import sys
from pathlib import Path

import pdfplumber

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from pdf_coords import viewer_words  # noqa: E402

BOOK = 'krapina-uspomene-nob-u-kamenu'
PDF = HERE.parent / 'website' / 'public' / 'pdfs' / f'{BOOK}.pdf'
OUT = HERE / 'znaci' / f'{BOOK}-entries.json'
ZAGORJE = HERE / 'znaci' / 'hrvatsko-zagorje-1981-entries.json'
PREFIX = '9207'

# the memorials: number, page, what it is, whose names (a "/" ends a page's names)
LISTS = [
    (1, 15, 'Spomen-ploča u gimnaziji u Krapini: od petnaest učenika koji su 1944. otišli u NOV poginuli su u borbi za slobodu',
     'Gregurović Ivica, Samac Branko'),
    (2, 16, 'Gradsko groblje u Krapini, posmrtni ostaci palih boraca', 'Božić Ivica, Lovrec Rudolf'),
    (3, 20, 'Spomenik palim borcima u Petrovskom (1965)',
     'Antolić Eduard, Belošević Franjo, Bolfek Mirko, Dunaj Janko, Dunaj Ljudevit, Faget Dragutin, Faget Milan, Faget Ivan, '
     'Faget Konrad, Frljužec Slavko, Gajšak Ignac, Golec Dragutin, Golub Franjo, Herak Zlatko, Hršak Slavko, Jagić Janko, '
     'Kozina Eduard, Kunštek Josip, Kunštek Barica, Kunštek Cvijeta, Leljak Vladimir, Mališ August, Mališ Ignac, Makar Dragica, '
     'Mužar Ivan, Mužek Marko, Mužek Slavko, Ovčar Ivan, Ostreš Milan, Papeš Petar, Podgajski Franjo / '
     'Pondeljak Dragutin, Poslončec Janko, Poslon Janko, Požgaj Marija, Požgaj Franjo, Puh Janko, Rumbak Stjepan, Sever Josipa, '
     'Sopek Janko, Sanjug Julijus, Sanjug Mato, Skrnjug Mijo, Škrlec Dragutin, Španiček Živko, Vučilovski Janko, Zrinjšćak Franjo, '
     'Živičnjak Florijan, Živičnjak Julije, Mirt Bogdan, Podgajski Ivan'),
    (4, 24, 'Spomen-ploča palim radnicima Krapinske tekstilne industrije u Žutnici (1966)',
     'Artić Viktor, Dunaj Ljudevit, Frljužec Slavko, Habjanec Antun, Janžek August, Katalenić Ivan, Kovačec Stjepan, '
     'Kovačec Vjekoslav, Mališ Ignac, Mužar Ivan, Ovčar Ivan, Poslončec Janko, Štefanić Valent, Tušek August, Vincelj Stanko, '
     'Vincelj Stjepan'),
    (5, 30, 'Spomen-ploča prvoj grupi partizana i palim borcima na školi u Putkovcu (1961)',
     'Belošević Josip, Drenški Ignac, Družinec Drago, Družinec Alojz, Družinec Drago, Družinec Ignac, Gretić Branko, '
     'Kablar Stjepan, Klasiček Ivan, Klasić Branko, Klasić Pepica, Klasić Ferdo, Krog Milan, Krog Stjepan, Krsnik Franjo, '
     'Leljak Rudolf, Lugarić Dominik, Mužar Dominik, Mužar Ivan, Ovčariček Stjepan, Peček Rudolf, Varjačić Branko, Varjačić Milan'),
    (6, 32, 'Spomen-ploča palim borcima, radnicima Tvornice stakla Straža (1959)',
     'Bartok Franje Stanko 4. X 1918 1944, Brezinščak Josipa Ignac 5. VII 1920 1944, Barić Mirka Franjo 22. VI 1912 1945, '
     'Boršić Ljudevita Viktor 26. I 1920 1945, Ćuček Josipa Drago 10. IX 1923 1944, Ćuček Milana Milan 7. XII 1924 1944, '
     'Ćuček Franje Josip 31. X 1919 1944, Ćuček Milana Josip 30. XI 1924 1944, Debeljak Stjepana Ćiril 28. XI 1911 1944, '
     'Drašković Ignaca Alojz 27. V 1916 1944, Debeljak Ignaca August 24. VII 1917 1944, Franković Martina Josip 3. V 1922 1945, '
     'Firšt Nikole Vilim 7. VI 1919 1945, Karničar Alojza Alojz 23. III 1925 1945, Korbar Milana Franjo 29. XI 1909 1944, '
     'Kic Josipe Milan 7. II 1924 1945, Lipnjak Jure Stanko 17. X 1919 1944, Leuštek Imbre Antun 19. I 1893 1944, '
     'Očko Viktora Stanko 20. VIII 1921 1943, Šlogar Franje Maks 5. V 1912 1944, Škrabl Tereze Martin 1. X 1924 1944, '
     'Štih Florijana Ignac 15. VII 1920 1944, Tepeš Augusta Viktor 12. VII 1916 1944, Tepeš Ignaca Drago 17. X 1921 1945, '
     'Tepeš Julijusa Stanko 12. X 1921 1945, Vražić Mije Alojz 5. VII 1916 1945, Vražić Mije Edo 31. III 1925 1945, '
     'Završki Josipa Josip 6. IV 1924 1945'),
    (7, 34, 'Spomenik palim borcima u Humu na Sutli (1963)',
     'Barić Franjo, Boršić Viktor, Brezinščak Ignac, Bertok Stanko, Ćuček Milan, Ćuček Josip K., Ćuček Drago, Ćuček Josip L., '
     'Debeljak August, Debeljak Ćiril, Debeljak Josip, Drašković Alojz, Drenški Ćiro, Faget Konrad, Franković Josip, '
     'Grofelnik Juraj, Grofelnik Ćiro, Halužan Terezija, Jančin Avgust, Jus Adalbert, Kic Milan, Korbar Franjo, Krklec Josip, '
     'Krničar Alojz, Lipnjak Stanko, Majer Stjepan, Majer Mirko, Nežmah Stjepan, Orel Josip, Očko Stanko, Putanec Ivan, '
     'Skrablin Martin, Špiljak Alojzija, Šlogar Maks, Špoljar Stanko, Tepeš Viktor, Vražić Alojz, Vražić Edo, Vražić Mirko, '
     'Vuk Roman, Završki Josip, Žerjav Alojz'),
    (8, 36, 'Spomen-ploča prvom NOO-u općine Hum na Sutli, osnovanom 10. III 1943. u Druškovcu',
     'Grilec Milan „Joža Hum“ 1898, Drenški Josip „Haber“ 1907, Grofelnik Ćiril „Vasili“ 1916, Kralj Franjo „Maksim Gorki“ 1899, '
     'Lipnjak Mijo 1882'),
    (9, 37, 'Spomen-kosturnica u Pregradi (1961)',
     'Leskovar Edo: sekretar okružnog komiteta KPH za okrug Krapina, poginuo lipnja 1942, '
     'Tkalec Franjo: zamjenik komandanta bataljona Zagorskog partizanskog odreda, poginuo studenoga 1943'),
    (10, 41, 'Spomen-ploča palim borcima u Marincima (1950)',
     'Hostić Radek 1919 1945, Osrečki Radek 1925 1944, Martinko Slavko 1923 1945, Vukmanić Antun 1904 1945, '
     'Blažun Slavko 1915 1944, Martinko Drago 1910 1945, Martinko Josip 1926 1944'),
    (11, 43, 'Grobnica u Vinagori (1962)',
     'Jutriša Josip „Janko“: narodni heroj, komandant bataljona Zagorskog partizanskog odreda Hrvatske, poginuo 1944, '
     'Jutriša Mato: terenski radnik NOP, strijeljan 1944, Jutriša Mijo: terenski radnik NOP, poginuo 1946'),
]
# one man on two memorials: (list, his place in it) -> the entry that holds him, with how the second memorial prints him
ON_TWO = {(4, 2): (3, 5), (4, 3): (3, 10), (4, 9): (3, 23), (4, 10): (3, 25), (4, 11): (3, 28), (4, 12): (3, 33),
          (7, 1): (6, 3), (7, 2): (6, 4), (7, 3): (6, 2), (7, 4): (6, 1), (7, 5): (6, 6), (7, 6): (6, 7), (7, 7): (6, 5),
          (7, 8): (6, 8), (7, 9): (6, 11), (7, 10): (6, 9), (7, 12): (6, 10), (7, 15): (6, 12), (7, 21): (6, 16),
          (7, 22): (6, 15), (7, 24): (6, 14), (7, 25): (6, 17), (7, 30): (6, 19), (7, 32): (6, 21), (7, 34): (6, 20),
          (7, 36): (6, 23), (7, 37): (6, 26), (7, 38): (6, 27), (7, 41): (6, 28), (8, 3): (7, 17)}
OUT_OF_IT = {(7, 11)}                                    # Debeljak Josip, killed in 1931
UNCLEAR = {(3, 9), (7, 14)}                              # Faget Konrad
ACTIVIST = {8: None, 9: {1}, 11: {2, 3}, 2: {1}}         # None: the whole list
# his entry in the list of Hrvatsko zagorje, where no unit's record holds it (read by hand, 2026-12-13)
SAME = {(2, 1): 127, (2, 2): 937, (3, 2): 60, (3, 3): 110, (3, 17): 792, (3, 21): 892, (3, 24): 973, (3, 27): 1094,
        (3, 30): 1162, (3, 32): 1244, (3, 41): 1423, (4, 4): 458, (4, 7): 777, (4, 13): 1509, (4, 16): 1629, (5, 2): 295, (5, 4): 302,
        (5, 10): 688, (5, 21): 1185, (6, 3): 34, (6, 7): 247, (6, 9): 260, (6, 12): 359, (6, 19): 1130, (7, 13): 293,
        (7, 16): 446, (7, 17): 445, (7, 23): 839, (7, 26): 972, (7, 27): 971, (7, 28): 1099, (9, 1): 901, (10, 1): 522,
        (10, 2): 1142, (10, 5): 93, (11, 2): 654}
# where the name stands in a sentence or is spaced out: its place on the page
PLACED = {(2, 1): (49.4, 467.2, 261.0, 486.8), (2, 2): (80.4, 488.3, 108.0, 497.3), (9, 1): (49.4, 331.4, 256.0, 364.8),
          (9, 2): (49.4, 372.9, 256.0, 407.8)}
WOMEN = {'Barica', 'Cvijeta', 'Dragica', 'Marija', 'Josipa', 'Pepica', 'Terezija', 'Alojzija'}
MOTHERS = {'Tereze', 'Josipe'}                           # Škrabl's mother; "Josipe" is Josipa in the list of Zagorje
MONTHS = 'I II III IV V VI VII VIII IX X XI XII'.split()


def people():
    """(list, place, page, title, name as printed, its parts) of every name"""
    for no, page, title, text in LISTS:
        k = 0
        for part, names in enumerate(text.split(' / ')):
            # a comma parts the names, but not the words after a colon ("... krapina, poginuo lipnja 1942")
            for raw in re.split(r', (?=[A-ZČĆŽŠĐ][a-zčćžšđ]+ [A-ZČĆŽŠĐ][a-zčćžšđ]+)', names):
                k += 1
                yield no, k, page + part, title, raw.strip()


def read(raw: str) -> dict:
    name, _, more = raw.partition(': ')
    nick = re.search(r' „(.+?)“', name)
    name = re.sub(r' „.+?“', '', name)
    m = re.match(r'^(?P<n>\D+?)(?: (?:(?P<d>\d+)\. (?P<m>[IVX]+) )?(?P<b>\d{4})(?: (?P<y>\d{4}))?)?$', name)
    words = m['n'].split()
    if words[-1].endswith('.') and len(words) == 3:      # "Ćuček Josip K."
        words.pop()
    last, given, father = words[0], words[-1], words[1] if len(words) == 3 else ''
    died = m['y'] or (re.search(r'(?:poginuo|strijeljan)\b.*?(\d{4})', more) or ['', ''])[1]
    return {'last': last, 'given': given, 'father': father, 'nick': nick[1] if nick else '', 'birth': m['b'] or '', 'day': m['d'], 'month': m['m'],
            'died': died, 'more': more}


def written(raw: str, p: dict) -> str:
    """The name as the memorial has it, with the dates told"""
    w = 'a' if p['given'] in WOMEN else ''
    name = ' '.join(x for x in (p['last'], p['father'], p['given']) if x)
    name += (' ' + re.search(r' ([KL]\.)$', raw)[1] if re.search(r' [KL]\.$', raw) else '') + (f" „{p['nick']}“" if p['nick'] else '')
    if p['birth']:
        name += f", rođen{w} " + (f"{p['day']}. {MONTHS.index(p['month']) + 1}. " if p['day'] else '') + f"{p['birth']}."
    if p['more']:
        name += ', ' + p['more'] + '.'
    elif p['died']:
        name += f", poginu{'la' if w else 'o'} {p['died']}."
    return name if name.endswith('.') else name + '.'


def place(words: list[dict], p: dict, used: set):
    """The name's line on its page: the two neighbouring words of the OCR most like the surname and what follows"""
    best, at = 0, None
    for i, a in enumerate(words[:-1]):
        b = words[i + 1]
        if i in used or abs(a['top'] - b['top']) > 4 or not 0 < b['x0'] - a['x0'] < 130:
            continue
        s = (difflib.SequenceMatcher(None, a['text'].lower(), p['last'].lower()).ratio()
             + difflib.SequenceMatcher(None, b['text'].lower(), (p['father'] or p['given']).lower()).ratio())
        if s > best:
            best, at = s, i
    if best < 1.2:
        return None
    used.add(at)
    line = [w for w in words if abs(w['top'] - words[at]['top']) < 4 and words[at]['x0'] - 1 <= w['x0'] < words[at]['x0'] + (230 if p['father'] else 75)]
    return {'pdf_x': round(words[at]['x0'], 1), 'pdf_y': round(min(w['top'] for w in line), 1),
            'pdf_x_end': round(max(w['x1'] for w in line), 1), 'pdf_y_end': round(max(w['bottom'] for w in line), 1)}


def main() -> None:
    zagorje = {e['soldier_id']: e for e in json.loads(ZAGORJE.read_text(encoding='utf-8'))}
    entries, at = [], {}
    with pdfplumber.open(PDF) as pdf:
        words = {}
        used: dict[int, set] = {}
        for no, k, page, title, raw in people():
            if (no, k) in OUT_OF_IT:
                continue
            p = read(raw)
            if (no, k) in ON_TWO:
                first = at[ON_TWO[no, k]]
                first['additional_info'] += f' {title}: {written(raw, p)}'
                for a, v in (('last_name', p['last']), ('first_name', p['given'])):
                    if first[a] != v and a == 'last_name' and v not in first['also']:
                        first['also'].append(v)          # "Bertok", "Krničar", "Skrablin"
                for a, v in (('nick', p['nick']), ('birth_year', p['birth'])):
                    first[a] = first[a] or v
                continue
            if page not in words:
                words[page] = viewer_words(pdf.pages[page - 1])
                used[page] = set()
            at_hand = PLACED.get((no, k))
            box = (dict(zip(('pdf_x', 'pdf_y', 'pdf_x_end', 'pdf_y_end'), at_hand)) if at_hand
                   else place(words[page], p, used[page]))
            assert box, (no, k, raw)
            e = {'soldier_id': f'{PREFIX}{no:02d}{k:04d}', 'name': ' '.join(x for x in (p['last'], p['father'], p['given']) if x),
                 'last_name': p['last'], 'also': [], 'first_name': p['given'], 'nick': p['nick'],
                 'fathers_name': '' if p['father'] in MOTHERS else p['father'], 'birth_year': p['birth'], 'born_in': '',
                 'death_year': p['died'], 'death_type': '' if no == 8 else 'strijeljan' if 'strijeljan' in p['more'] else 'poginuo',
                 'units': [], 'additional_info': f'{title}: {written(raw, p)}', 'list': title,
                 'pdf_file': PDF.name, 'pdf_page': page, **box}
            if no in ACTIVIST and (ACTIVIST[no] is None or k in ACTIVIST[no]):
                e['role'] = 'activist'
            if (no, k) in UNCLEAR:
                e['reference_only'] = 'unstated'
            if (no, k) in SAME:
                z = zagorje[f'9036{SAME[no, k]:06d}']
                assert z['last_name'][1:4] == p['last'][1:4] or z['last_name'][:3] == p['last'][:3], (raw, z['name'])
                e['same_as'] = z['soldier_id']
                if z.get('role'):
                    e['role'] = z['role']
            at[no, k] = e
            entries.append(e)
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries;', sum(1 for e in entries if e.get('role')), 'activists;',
          sum(1 for e in entries if e.get('same_as')), 'the same man as an entry of the list of Zagorje')


if __name__ == '__main__':
    main()
