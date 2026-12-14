"""
Biographies of the people shot in Dotršćina, the wood by Maksimir where the Ustaša and German courts of Zagreb had people shot
from 1941 to 1945 (znaci.org 00003/683.pdf, a typescript of 757 pages, after 1980: it cites works of that year). The scan has
no title page and names no author; "Streljani u Dotršćini 1941–1945. Životopisi" is our title. One person a page (a long
life runs on to the next), by the alphabet from Adžija to Žužak: the name, the father in the genitive, birth, trade, what he
did, the arrest, the court, the day he was shot, then the archive sources.

The book gives everyone shot there: the communists and the partisans, and hostages, Jews and people of whom it says only that
they were shot. In, 339 people (read from the page images, 2026-12-13):
  fighter   partisans caught or captured and shot, and the fighter of Spain who led a platoon of the odred „Matija Gubec“;
  activist  members of the KPJ and the SKOJ, the strike groups, the couriers, those the court shot for helping the partisans or
            the Narodna pomoć, the domobrans caught going over to the partisans.
Not in: the hostages and the Jews of whom the book says nothing more, and Žitnjak Mato, shot for no reason the book knows.

The typescript is too faint for its OCR to be shown (one word in three is wrong), so each entry is a short account in the
book's words, typed with the page open, and the scan stands beside it. Where the typist contradicts the text, the two are
told: Zdelar Tomo's own page says 16 October and another's 16 December.

data-extraction/znaci/dotrscina-strijeljani-people.json holds the typed facts, the boxes and `same_as` (a person's entries in
other books, read by hand). The site's PDF (website/public/pdfs/dotrscina-strijeljani.pdf) holds the 428 pages of those people.

Output: data-extraction/znaci/dotrscina-strijeljani-entries.json (IDs 9209 + the scan's page, six digits).
Usage: python data-extraction/parse_dotrscina.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
BOOK = 'dotrscina-strijeljani'
PEOPLE = HERE / 'znaci' / f'{BOOK}-people.json'
OUT = HERE / 'znaci' / f'{BOOK}-entries.json'
PREFIX = '9209'

# the fathers, printed in the genitive, whose nominative is not the form without its -a
FATHERS = {'Alekse': 'Aleksa', 'Alojzija': 'Alojzije', 'Andrije': 'Andrija', 'Ante': 'Ante', 'Bele': 'Bela', 'Dane': 'Dane',
           'Dmitra': 'Dmitar', 'Franje': 'Franjo', 'Hilme': 'Hilmo', 'Ilije': 'Ilija', 'Imbre': 'Imbro', 'Janka': 'Janko',
           'Jurja': 'Juraj', 'Karla': 'Karlo', 'Lea': 'Leo', 'Lovre': 'Lovro', 'Luke': 'Luka', 'Marka': 'Marko', 'Mate': 'Mate',
           'Matije': 'Matija', 'Mihajla': 'Mihajlo', 'Mije': 'Mijo', 'Mile': 'Mile', 'Mirka': 'Mirko', 'Nike': 'Niko',
           'Nikole': 'Nikola', 'Pavla': 'Pavao', 'Pere': 'Pero', 'Petra': 'Petar', 'Rade': 'Rade', 'Rampe': 'Rampo',
           'Silvestra': 'Silvestar', 'Sime': 'Šime', 'Slavka': 'Slavko', 'Spasoja': 'Spasoje', 'Srećka': 'Srećko',
           'Stanka': 'Stanko', 'Tome': 'Tomo', 'Vicka': 'Vicko', 'Vinka': 'Vinko', 'Vlade': 'Vlado', 'Đorđa': 'Đorđe',
           'Đure': 'Đuro'}
# given names in -a that are men's
MEN = {'Aca', 'Andrija', 'Ilija', 'Ivica', 'Kosta', 'Luka', 'Nikola', 'Sidkija'}
# how and where, when not shot in Dotršćina
ELSEWHERE = {25: ('ubijen', 'Zagreb'), 135: ('ubijen', 'Dotrščina, Zagreb'), 406: ('ubijen', 'Markuševec, Zagreb'), 472: ('ubijen', 'Zagreb'),
             500: ('streljan', 'Kustošija, Zagreb')}
# the court's sentence is all the book knows of him, and another book has him alive after it: his entry makes no record
UNSTATED = {87}


def day(text: str) -> tuple[str, str, str]:
    """'12.6.1942' -> the ISO day, the year, '12. 6. 1942.'"""
    m = re.fullmatch(r'(?:(\d{1,2})\.(\d{1,2})\.)?(\d{4})', text)
    assert m, text
    if not m[1]:
        return '', m[3], f'{m[3]}.'
    return f'{m[3]}-{int(m[2]):02d}-{int(m[1]):02d}', m[3], f'{int(m[1])}. {int(m[2])}. {m[3]}.'


def father(genitive: str) -> str:
    if not genitive:
        return ''
    if genitive in FATHERS:
        return FATHERS[genitive]
    assert genitive.endswith('a'), genitive
    return genitive[:-1]


def main() -> None:
    entries, women = [], []
    for p in json.loads(PEOPLE.read_text(encoding='utf-8')):
        last, first = p['name'].rsplit(' ', 1)
        a = 'a' if first.endswith('a') and first not in MEN else ''
        if a:
            women.append(p['name'])
        born, died = day(p['born']) if p['born'] else ('', '', ''), day(p['shot'])
        life = p['life']
        own = re.search(r'\b(?:strijeljana?|ubijena?|obješen)\b', life)           # the note tells the death itself: a month, "between"
        birth = f'rođen{a} {born[2].rstrip(".")}' + (f', {p["born_in"]}' if p['born_in'] else '') if born[1] else \
            f'iz mjesta {p["born_in"]}' if p['born_in'] else ''
        said = [x.rstrip('.') for x in (birth, p['work'], life) if x]
        text = '. '.join(x[0].upper() + x[1:] for x in said) + '.'
        if own:
            if 'Dotršćini' not in life and p['page'] != 406:
                text = re.sub(r'\b(strijeljana?|ubijena?)\b', r'\1 u Dotršćini', text, count=1)
        else:
            text += f' Strijeljan{a} u Dotršćini {died[2]}'
        kind, place = ELSEWHERE.get(p['page']) or ('streljan', 'Dotrščina, Zagreb')
        e = {'soldier_id': f'{PREFIX}{p["page"]:06d}', 'name': p['name'] + (f' „{p["nick"]}“' if p['nick'] else '')
             + (f', {p["father"]}' if p['father'] else ''),
             'last_name': last, 'also': [], 'first_name': first, 'nick': p['nick'], 'fathers_name': father(p['father']),
             'birth_year': born[1], 'birth_date': born[0], 'born_in': p['born_in'], 'death_year': died[1], 'death_date': died[0],
             'death_place': place, 'death_type': kind, 'units': []}
        if p['kind'] == 'activist':
            e['role'] = 'activist'
        if p['page'] in UNSTATED:
            e['reference_only'] = 'unstated'
        if p.get('same_as'):
            e['same_as'] = p['same_as'] if len(p['same_as']) > 1 else p['same_as'][0]
        x0, y0, x1, y1 = p['box']
        e.update(list='strijeljani u Dotršćini 1941–1945.', additional_info=text, pdf_file=f'{BOOK}.pdf', pdf_page=p['pdf_page'],
                 pdf_x=x0, pdf_y=y0, pdf_x_end=x1, pdf_y_end=y1)
        entries.append(e)
    assert len({e['soldier_id'] for e in entries}) == len(entries)
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(len(entries), 'people;', Counter(e.get('role', 'fighter') for e in entries),
          sum('same_as' in e for e in entries), 'in another book')
    print('women:', ', '.join(women))


if __name__ == '__main__':
    main()
