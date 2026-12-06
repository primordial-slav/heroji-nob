"""
*Zbornik žrtev 2. svetovne vojne v občini Kamnik* (ur. Milan Šuštar, Občina Kamnik 2004, 2nd revised edition;
dLib.si URN:NBN:SI:DOC-QOV8O1ZW, open access), a book across units: "Žrtve po župnijah in krajih" (pp. 10-57), every
dead of the war from the Kamnik municipality by parish and village, a table of columns: the number within the village,
the surname, the given name and the house's name, the house number, the birth, the death, where, how and by whom, the
victim's part in the war ("aktivnost žrtve") and his trade:

    "4. PODBEVŠEK, Anton, LEŠARJEV | 21 | 13. 01. 1914 | 08. 12. 1944 | Muljava | v boju | domobranci | partizan |
     kmet/sin"

The list holds 1,135 dead, and its fixes pages a few more: civilians, men mobilized into the German army, domobranci
and the partisans. By the rule for mixed lists only the fighters go in (those the book calls partizan or partizanka,
partiz. bolničar or prekomorec; Cerar Franc of Breg pri Komendi, whose row prints "partizan" a column early, is
one), and, marked activists, the courier, the OF activist and the "ilegalka". Out: the four "partizan, ubežnik"
(deserters: two killed by the partisans, one by the UDBA, one dead in a postwar prison), a volunteer of the JLA who
died in September 1945, and the rows whose activity is any other (civilist, nemški mobiliziranec, domobranec,
gestapovec, a soldier of the Yugoslav army of April 1941, ...). Held (HELD_IN): the 25 partisans and the OF
activist whom the book says the partisans killed ("likvidacija | partizani"), giving no cause; by the rule for a
shooting by one's own side with no stated cause they wait for the user's word.

The book's fixes pages ("Popravki in dodatki po župnijah in krajih", pp. 144-149) are applied: they make four men of
the list partisans whom it calls civilians (Rak Milan, Rebernik Zorko, Zavasnik Janez of 1927, Poljanšek Janez) and add
three (Kožlakar Anton, Lukan Anton, Baloh Anton, numbered 51 in their village).

The PDF's text layer (dLib's OCR) was read by the words' positions into the table's columns, and every row taken was
read again against the scan; the list as mended is kept in data-extraction/sources/dlib/kamnik-zbornik.txt, which
names the fixes page of each row a fix touched. A row's ID is the parish's place among the book's 15 parishes, the
village's place in its parish and the row's printed number (two merged rows of the text layer, at Komendska Dobrava
and Moste, and Županje Njive's numbers 11, 13, 12 were set by the scan). The site links the book on dLib and keeps no
scan. The village is the victim's home; it is given as his birthplace, as for the other village lists.

Output: data-extraction/poreklo/kamnik-zbornik-entries.json (IDs 9193 + PPVVNN; the poreklo folder holds the books
across units with no scan on the site).
Usage: python data-extraction/parse_kamnik_zbornik.py
"""
from __future__ import annotations

import datetime
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'scripts'))
from safe_write import write_text  # noqa: E402

SOURCE = HERE / 'sources' / 'dlib' / 'kamnik-zbornik.txt'
OUT = HERE / 'poreklo' / 'kamnik-zbornik-entries.json'
PREFIX = '9193'
URL = 'https://www.dlib.si/details/URN:NBN:SI:DOC-QOV8O1ZW'
TITLE = 'Zbornik žrtev 2. svetovne vojne v občini Kamnik'
LIST = 'Žrtve po župnijah in krajih'
FIXES = 'Popravki in dodatki po župnijah in krajih'
# the partisans the book says the partisans killed, with no cause: in only on the user's word
HELD_IN = False

ACTIVISTS = ('kurir', 'aktivist', 'ilegal')
# the places of death the book abbreviates or gives in a case
PLACE = {'K. Dobrava': 'Komendska Dobrava', 'Vel. planina': 'Velika planina', 'Vel. Hrib': 'Veliki Hrib',
         'Vel. Lašna': 'Velika Lašna', 'Vel. Bloke': 'Velike Bloke', 'Zg. Tuhinj': 'Zgornji Tuhinj',
         'Zg. Stranje': 'Zgornje Stranje', 'Zg. Loke': 'Zgornje Loke', 'Sp. Slivna': 'Spodnja Slivna',
         'Kal pri N. mestu': 'Kal pri Novem mestu', 'Srem. Mitrovica': 'Sremska Mitrovica',
         'Štefanja g.': 'Štefanja Gora', 'Žeje pri Kom.': 'Žeje pri Komendi',
         'Vodice nad Kamnik.': 'Vodice nad Kamnikom', 'Zalog pri Cerk.': 'Zalog pri Cerkljah',
         'Črna pri Preval.': 'Črna na Koroškem', 'Sidraž v Tuh. dol.': 'Sidraž', 'bolnica Celje': 'Celje',
         'pri Litiji': 'Litija', 'blizu Krškega': 'Krško', 'pod Krvavcem': 'Krvavec', 'na Tunjiškem': 'Tunjice',
         'Čatež - Trebnje': 'Čatež', 'Čatež -Trebnje': 'Čatež', 'Čačak, Srbija': 'Čačak',
         'Dolenjska, Zaplaz': 'Zaplaz', 'med Komendo in Potokom': ''}
# how they died, by "okoliščine smrti" (and "povzročitelj smrti" where the first is empty), as the site's types
HOW = [(r'pogrešan', 'nestao'), (r'^(?:talec|ustreljen)', 'streljan'),
       (r'likvidacija|obešen|^ubit|ujet-ubit', 'ubijen'),
       (r'^v boju|zased|zgorel|nesreča|utonil|samomor', 'poginuo'),
       (r'umrl|bolnic|^ranjen|gangrena|taborišče|kap', 'umro')]
BY = {'posledice vojne': 'umro', 'strela': 'poginuo'}


def iso(cell: str, whole: bool = False) -> str:
    """"08. 03. 1914" -> 1914-03-08, "08. 1943" -> 1943-08, "1944" -> 1944 (only a whole, real date if whole)"""
    parts = re.findall(r'\d+', cell)
    if not parts or len(parts[-1]) != 4:
        return ''
    if len(parts) == 3:
        try:
            return datetime.date(int(parts[2]), int(parts[1]), int(parts[0])).isoformat()
        except ValueError:          # "31. 09. 1921"
            return '' if whole else parts[2]
    if whole:
        return ''
    return f'{parts[1]}-{int(parts[0]):02d}' if len(parts) == 2 else parts[0]


def death_type(how: str, by: str) -> str:
    if not how:
        return BY.get(by, '')
    return next((t for pat, t in HOW if re.search(pat, how)), '')


def main():
    entries, held, out = [], [], []
    for line in SOURCE.read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or not line.strip():
            continue
        rid, page, parish, village, no, name, hst, born, died, place, how, by, act, status, fix = line.split(' | ')
        if 'ubežnik' in act:
            out.append(name)
            continue
        if by == 'partizani' and not HELD_IN:
            held.append(f'{rid} {name}')
            continue
        last, first, *house = [x.strip() for x in name.split(', ', 2)]
        last = '-'.join(w.capitalize() for w in last.split('-'))
        cells = [f'h. št. {hst}' if hst else '', born, died, place, how, by, act, status]
        text = f'{name}, ' + ', '.join(c for c in cells if c)
        heading = FIXES if fix.endswith('*') else LIST
        e = {
            'soldier_id': f'{PREFIX}{rid}',
            'name': f'{last} {first}',
            'last_name': last,
            'also': [],
            'first_name': first,
            'nick': '',
            'fathers_name': '',
            'birth_year': iso(born)[:4],
            **({'birth_date': iso(born, True)} if iso(born, True) else {}),
            'born_in': f'{"Kamnik" if village == "Kamnik - mesto" else village}, Kamnik',
            'death_year': iso(died)[:4],
            'death_date': iso(died),
            'death_place': PLACE.get(place, place),
            'death_type': death_type(how, by),
            'survived': False,
            'units': [],
            'no': int(no.rstrip('.')),
            'additional_info': f'{heading}, {village} (župnija {parish}): {no} {text}'
                               + (f' (popravek, p. {fix})' if fix and not fix.endswith('*') else ''),
            'list': heading,
            'book_title': TITLE,
            'source_url': URL,
            'source_page': int(fix.rstrip('*')) if fix.endswith('*') else int(page),
        }
        if any(a in act for a in ACTIVISTS):
            e['role'] = 'activist'
        entries.append(e)
    write_text(OUT, json.dumps(entries, ensure_ascii=False, indent=1) + '\n')
    print(len(entries), 'entries ->', OUT.name, f'({sum(not e.get("role") for e in entries)} fighters);',
          len(out), 'deserters out;', len(held), 'killed by the partisans held')


if __name__ == '__main__':
    main()
