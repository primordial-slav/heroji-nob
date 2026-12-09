"""
*Чуруг кроз историју* (Skupština Mesne zajednice Čurug and Prometej, Novi Sad; Poreklo library, doc 00001552), a book
across units: its chapter on the first partisan unit of Čurug (scans 126-128, book pp. 128-130; book page = scan page
plus 2) tells, in Cyrillic prose, how ten party members who had escaped the arrests of November 1941 formed in early
December the Čurug company, which joined the 1. šajkaški NOP odred in the Žabalj marsh, where the odred was destroyed
on 4 January 1942, and then names "У саставу Првог шајкашког партизанског одреда из Чуруга били су следећи борци":
12 with their fates, Miša Šterk of the 1. proleterska brigada among them.

All in, as fighters: the 12 of the list; the company's founders the list leaves out (Milenko Ćesarov, Stevan Popov and
Vlada Provči of Bečej); and the odred's staff (Stevan Divin, Đura Molnar, Branko Stojkov, Stevan Grbić), whom the book
does not say are of Čurug.

The OCR's slips mended: 'ћ, "ћ for Ђ and Ћ ("ћурчин", "ћупа Молнар" Đura), "Чуруп" Čurug, "Миленко Аце Чупића – Чупе"
(Чупић – Чупа, as on the page before).

Output: data-extraction/poreklo/curug-entries.json (IDs 9201000001-9201000012 in the list's order, the others from
9201000101).
Usage: python data-extraction/parse_curug.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from poreklo_text import load, viewer_url  # noqa: E402

BOOK = 'curug.json'
OUT = HERE / 'poreklo' / 'curug-entries.json'
PREFIX = '9201'
OFFSET = -2
TITLE = 'Čurug kroz istoriju'
VILLAGE = 'Čurug, Žabalj'
LIST = 'U sastavu Prvog šajkaškog partizanskog odreda iz Čuruga bili su sledeći borci'
FOUNDERS = 'Prva partizanska jedinica u Čurugu'
STAFF = 'Štab Prvog šajkaškog narodnooslobodilačkog odreda'

# no., surname, father (genitive), given, nick, born in, list, the book's words, death, survived, units, scan
FELL = 'Žarko, Žara Čelović, Nova Đoke Ćurčin i Zdravko Laze Dolovac – Bača sve troje su poginuli.'
SURVIVED = ('Danilo Petra Kekić – Daka, Milenko Ace Čupić – Čupa, Slavko Jaše Ninkov – Balzak i Milorad Ise Ćurčin – '
            'Filip preživeli su borbu Odreda u Žabaljskom ritu kao i Drugi svetski rat i umrli kao penzioneri u Novom '
            'Sadu')
ROWS = [
    (1, 'Čelović', '', 'Žarko', '', VILLAGE, LIST, FELL, {'type': 'poginuo'}, False, [], 127),
    (2, 'Ćurčin', 'Đoke', 'Nova', '', VILLAGE, LIST, FELL, {'type': 'poginuo'}, False, [], 127),
    (3, 'Dolovac', 'Laze', 'Zdravko', 'Bača', VILLAGE, LIST, FELL, {'type': 'poginuo'}, False, [], 127),
    (4, 'Čelović', '', 'Kata', '', VILLAGE, LIST, 'Kata Čelović, bolničarka Odreda, ranjena u borbi izvukla se iz '
     'obruča i prebacila u Čurug gde je otkrivena, zarobljena i u božićnoj raciji streljana.',
     {'type': 'streljan', 'year': '1942', 'place': 'Čurugu'}, False, [], 127),
    (5, 'Smiljanski', 'Rade', 'Miloš', 'Bajko', VILLAGE, LIST, 'Miloš Rade Smiljanski – Bajko, probio se iz obruča i '
     'prebacio u Đurđevo gde je izdajom otkriven i streljan januara 1942. godine.',
     {'type': 'streljan', 'year': '1942'}, False, [], 127),
    (6, 'Marjanov', 'Gavre', 'Ilija', 'Crnja', VILLAGE, LIST, 'Ilija Gavre Marjanov – Crnja, probio se iz Žabaljskog '
     'rita i prebacio u bazu u Čurugu i kao sekretar MK KPJ organizovao obnavljanje partijske organizacije i NOP-a. '
     'Pri uspostavljanju veze sa Sremom opkoljen je na salašu kod Gospođinaca i u sukobu sa okupatorom poginuo 23. '
     'februara 1944. godine.', {'type': 'poginuo', 'date': '1944-02-23', 'place': 'Gospođinaca'}, False, [], 127),
    (7, 'Kekić', 'Petra', 'Danilo', 'Daka', VILLAGE, LIST, SURVIVED + '.', None, True, [], 127),
    (8, 'Čupić', 'Ace', 'Milenko', 'Čupa', VILLAGE, LIST, SURVIVED + '.', None, True, [], 127),
    (9, 'Ninkov', 'Jaše', 'Slavko', 'Balzak', VILLAGE, LIST, SURVIVED + '. (Izabran za komandira čuruške čete.)',
     None, True, [], 127),
    (10, 'Ćurčin', 'Ise', 'Milorad', 'Filip', VILLAGE, LIST, SURVIVED + '.', None, True, [], 127),
    (11, 'Ratkov', 'Stanka', 'Stojko', 'Vava', VILLAGE, LIST, 'Stojko Stanka Ratkov – Vava umro kao penzioner u '
     'Čurugu. (Intendant odreda.)', None, True, [], 128),
    (12, 'Šterk', '', 'Miša', '', VILLAGE, LIST, 'Ne sme se iz ove grupe čuruških prvoboraca ispustiti ime Miše Šterka '
     'koji je u zimu 1941. godine poginuo u sastavu Prve proleterske brigade kao vodni delegat Beogradskog bataljona. '
     'Miša je rođen 1913. godine u uglednoj porodici poznatog trgovca čika Adolfa Šterka.',
     {'type': 'poginuo', 'year': '1941'}, False, [1], 128),
    (101, 'Ćesarov', '', 'Milenko', '', VILLAGE, FOUNDERS, 'Početkom decembra na salašu Stanka Ratkova okupili su se '
     'iz te grupe: Milenko Čupić, Danilo Kekić, Slavko Ninkov, Ilija Marjanov, Milenko Ćesarov, Stevan Popov i Milorad '
     'Ćurčin i zajedno sa Stojkom Ratkovim, Provči Vladom iz Bečeja i Milošem Smiljanskim, nešto kasnije priključenim '
     'Dolovac Zdravkom, oformili prvu partizansku jedinicu.', None, False, [], 126),
    (102, 'Popov', '', 'Stevan', '', VILLAGE, FOUNDERS, None, None, False, [], 126),
    (103, 'Provči', '', 'Vlada', '', 'Bečej', FOUNDERS, None, None, False, [], 126),
    (104, 'Divin', '', 'Stevan', 'Baba, Kartara', '', STAFF, 'Štab odreda su činili: komandant Stevan Divin – Baba, '
     'Kartara, polit. komesar Đura Molnar – Braša, zamenik komandanta odreda Branko Stojkov – Čoban, intendanti '
     'odreda Stojko Ratkov – Vava i Stevan Grbić, a bolničarka Kata Čelović.', None, False, [], 126),
    (105, 'Molnar', '', 'Đura', 'Braša', '', STAFF, None, None, False, [], 126),
    (106, 'Stojkov', '', 'Branko', 'Čoban', '', STAFF, None, None, False, [], 126),
    (107, 'Grbić', '', 'Stevan', '', '', STAFF, None, None, False, [], 127),
]
BORN = {12: '1913'}


def main():
    book = load(BOOK)
    entries, text = [], {}
    for no, last, father, given, nick, born_in, title, words, death, survived, units, scan in ROWS:
        words = text[title] = words or text[title]  # the founders and the staff share the passage that names them
        e = {'soldier_id': f'{PREFIX}{no:06d}', 'name': ' '.join(x for x in (last, father, given) if x),
             'last_name': last, 'also': [], 'first_name': given, 'nick': nick, 'fathers_name': father,
             'birth_year': BORN.get(no, ''), 'born_in': born_in, 'death_year': (death or {}).get('year', ''),
             'survived': survived, 'units': units, 'additional_info': f'{title}: {words}', 'list': title,
             'book_title': TITLE, 'source_url': viewer_url(book, scan), 'source_page': scan - OFFSET}
        if death:
            e['death_type'] = death['type']
            if death.get('date'):
                e['death_date'] = death['date']
                e['death_year'] = death['date'][:4]
            if death.get('place'):
                e['death_place'] = death['place']
        entries.append(e)
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name)


if __name__ == '__main__':
    main()
