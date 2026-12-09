"""
*Češko Selo nekad i sad* (Poreklo library, doc 00004952), a book across units: the village of Czechs by Bela Crkva
(Fabijan until 1922), in Czech and Serbian. Its chronicle of the war (scans 73-74, book pp. 69-70; book page = scan
page minus 4) gives, in Serbian Latin:

    the villagers who joined the NOVJ after the liberation of 2 October 1944, a table of name, birth year, trade,
    schooling and the day each joined ("1 Jovan J. Bleha 1918. trgov. pom. 6 raz. oš. 27.11.1944."): 21;
    those who "u temelje nove države svoje živote položili su, kao borci NOVJ, odnosno internirci u nacističkim
    logorima smrti": Zlatibor Gojkov, "zamenik komandanta, poginuo 1944.", who had come to the village in June 1941
    and founded its SKOJ, and four villagers, three of them of the table (Emil J., Franja J. Mokraček and Vencel J.
    Bleha, fallen at Čađavica in 1945) and Karlo Zaluski;
    and František Červenka, before the war a communist, who led the village's party cell through the war and became
    the first president of its committee of liberation, as an activist.

Out: Matija Mokraček, who died interned in a German camp (the list's internee; arrested in 1942 with Červenka, his two
sons and Mokraček's brother as "napredno orijentisani meštani", whom the book does not count in the movement), and the
list of the participants and the plaque of the fallen on scan 75, photographs the OCR cannot read.

Output: data-extraction/poreklo/cesko-selo-entries.json (IDs 9200000001-9200000021 by the table's numbers, the others
from 9200000101).
Usage: python data-extraction/parse_cesko_selo.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from poreklo_text import load, viewer_url  # noqa: E402

BOOK = 'cesko-selo.json'
OUT = HERE / 'poreklo' / 'cesko-selo-entries.json'
PREFIX = '9200'
OFFSET = 4
TITLE = 'Češko Selo nekad i sad'
VILLAGE = 'Češko Selo, Bela Crkva'
TABLE = 'Za konačno oslobođenje zemlje svoje učešće uzeli su sledeći meštani'
FALLEN = 'U temelje nove države svoje živote položili su, kao borci NOVJ, sledeći meštani'
CELL = 'Mesna partijska ćelija za vreme Drugog svetskog rata'

# no.|given|father's initial|surname|born|trade|schooling|joined the NOVJ (as printed; "– II –" is the line above's)
ROWS = """\
1|Jovan|J|Bleha|1918|trgov. pom.|6 raz. oš.|27.11.1944.
2|Josip|K|Bužek|1923|zemljorad.|6 raz. oš.|24.10.1944.
3|Vencl|J|Bleha|1923|zemljorad.|6 raz. oš.|24.10.1944.
4|Anton|J|Bleha|1925|stolar|6 raz. oš.|24.10.1944.
5|Jovan|J|Vojta|1920|zemljorad.|6 raz. oš.|23.10.1944.
6|Anton|F|Zapivovarski|1921|zemljorad.|6 raz. oš.|24.10.1944.
7|Karlo|F|Zapivovarski|1924|zemljorad.|4 raz. oš.|24.10.1944.
8|Franja|V|Zaluski|1925|zemljorad.|6 raz. oš.|24.10.1944.
9|Karlo|V|Irović|1922|trgov. pom.|6 raz. oš.|24.10.1944.
10|Josip|P|Kuželka|1924|zemljorad.|3 raz. oš.|24.10.1944.
11|Josip|F|Leksa|1917|zemljorad.|6 raz. oš.|22.10.1944.
12|Franja|J|Mokraček|1923|zemljorad.|6 raz. oš.|24.10.1944.
13|Emil|J|Mokraček|1927|trgov. pom.|6 raz. oš.|29.01.1945.
14|Franja|F|Strouhal|1912|zemljorad.||15.12.1944.
15|Josip|F|Rafač|1921|zemljorad.|6 raz. oš.|23.10.1944.
16|Franja|A|Tesar|1919|zemljorad.|6 raz. oš.|23.10.1944.
17|Anton|A|Tesar|1921|zemljorad.|6 raz. oš.|23.10.1944.
18|Franja|J|Hoc|1924|zemljorad.|6 raz. oš.|24.10.1944.
19|Anton|F|Hubert|1926|zemljorad.|6 raz. oš.|24.10.1944.
20|Jozef|F|Šistek|1914|bravar|6 raz. oš.|22.10.1944.
21|Franja|F|Šistek|1925|mehaničar|6 raz. oš.|24.10.1944.
"""
# the table's men who fell, as the list of the fallen prints them
FELL = {13: ('Emil J. Mokraček, poginuo 12.04.1945. kod sela Čađavica (Hrvatska).', '1945-04-12'),
        12: ('Franja J. Mokraček, poginuo 14.01.1945. kod sela Čađavica (Hrvatska).', '1945-01-14'),
        3: ('Vencel J. Bleha, poginuo 12.04.1945. kod sela Čađavica (Hrvatska).', '1945-04-12')}
ALSO = {3: ['Vencel']}
OTHERS = [  # no., given, surname, born in, list, text (as printed: the Czech, then the Serbian), death, role
    (101, 'Zlatibor', 'Gojkov', '', FALLEN, 'Zlatibor Gojkov, zamenik komandanta, poginuo 1944. godine. (Po příchodu '
     'Zlatibora Gojkova do vsi v červnu 1941 byla založena organizace Svazu komunistické mládeže Jugoslávie.)',
     {'year': '1944'}, None),
    (102, 'Karlo', 'Zaluski', VILLAGE, FALLEN, 'Karlo Zaluski, poginuo 1945.', {'year': '1945'}, None),
    (103, 'František', 'Červenka', VILLAGE, CELL, 'Během druhé světové války (1941—1944) ve Fabianu fungovala jedna '
     'stranická organizace (buňka), v jejímž čele byl předválečný komunista František Červenka. Uhapšeni su '
     '20.08.1942. František Červenka, njegova dva sina František mlađi i Jozef, Matija Mokraček, te njegov mlađi brat '
     'František. Odmah po oslobođenju formiran je petnaestočlani „Mesni Narodno-oslobodilački odbor“, za čijeg je '
     'prvog predsednika izabran František Červenka.', None, 'activist'),
]


def entry(book, sid, *, last, father, given, born, born_in, list_title, info, death=None, role=None, also=()):
    e = {'soldier_id': f'{PREFIX}{sid:06d}', 'name': ' '.join(x for x in (last, father, given) if x),
         'last_name': last, 'also': list(also), 'first_name': given, 'nick': '', 'fathers_name': father,
         'birth_year': born, 'born_in': born_in, 'death_year': (death or {}).get('year', ''), 'survived': False,
         'units': [], 'additional_info': info, 'list': list_title, 'book_title': TITLE,
         'source_url': viewer_url(book, 74), 'source_page': 74 - OFFSET}
    if death:
        e['death_type'] = 'poginuo'
        if death.get('date'):
            e['death_date'] = death['date']
        if death.get('place'):
            e['death_place'] = death['place']
    if role:
        e['role'] = role
    return e


def main():
    book = load(BOOK)
    entries = []
    for row in ROWS.strip().split('\n'):
        no, given, father, last, born, trade, school, joined = row.split('|')
        no = int(no)
        info = f'{TABLE}: {no} {given} {father}. {last} {born}. {trade} {school} {joined}'.replace('  ', ' ')
        death = None
        if no in FELL:
            text, date = FELL[no]
            info += f' {FALLEN}: {text}'
            death = {'year': date[:4], 'date': date, 'place': 'Čađavica'}
        entries.append(entry(book, no, last=last, father=father, given=given, born=born, born_in=VILLAGE,
                             list_title=TABLE, info=info, death=death, also=ALSO.get(no, ())))
    for no, given, last, born_in, title, text, death, role in OTHERS:
        entries.append(entry(book, no, last=last, father='', given=given, born='', born_in=born_in,
                             list_title=title, info=f'{title}: {text}', death=death, role=role))
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name)


if __name__ == '__main__':
    main()
