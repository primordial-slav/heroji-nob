"""
Miloš Ivančič, *Ko so v Gabrovici zorele češnje* (samozaložba, Koper 2023; dLib.si URN:NBN:SI:DOC-SFFO3BY5, open
access; fetched 2026-12-04 with the user's yes), a book across units: "Seznam žrtev iz Gabrovice" (pp. 108-113), the
dead of the village of Gabrovica by Črni Kal, numbered, each the given name, the father in the nominative in brackets
and the surname in capitals, then the village, the birth, the trade, the part in the movement and the death:

    "2. EMIL (ANTON) CAH, Gabrovica, rojen 18. 4. 1902, aktivist OF, ranjen 30. 9. 1943, ubit 2. 10. 1943 v Dekanih."

The list mixes fighters with the movement's other people and with civilians, so by the rule for mixed lists only the
fighters go in (those of "Padli borci in aktivisti v NOB" whom their entry puts in a brigade or odred, or says fell),
and, marked activists, those an entry names an aktivist of the OF or of the ZSM, a member of the VOS or the Narodna
zaščita, or a courier of the Snežnik tehnika. Left out: the first victim of fascism (killed in 1921), the dead of the
prisons and camps the entry gives no part in the movement, and "Žrtve fašističnega in nacističnega nasilja", the
villagers burnt or shot at home on 28 May 1944. The book's numbers run "14." twice and skip 25, so the IDs go by the
entry's place among all 38 (`no` keeps the printed number).

The book was born digital, so the text is dLib's as it stands; the site links the book on dLib and keeps no scan.

Output: data-extraction/poreklo/gabrovica-entries.json (IDs 9191xxxxxx; the poreklo folder holds the books across
units with no scan on the site).
Usage: python data-extraction/parse_gabrovica.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'scripts'))
from safe_write import write_text  # noqa: E402

OUT = HERE / 'poreklo' / 'gabrovica-entries.json'
PREFIX = '9191'
URL = 'https://www.dlib.si/details/URN:NBN:SI:DOC-SFFO3BY5'
TITLE = 'Ko so v Gabrovici zorele češnje'
FALLEN = 'Padli borci in aktivisti v NOB'
CAMPS = 'Žrtve fašističnih ječ in koncentracijskih taborišč'
VILLAGE = 'Gabrovica, Koper'

# (place among the list's 38, printed number, page, heading, the entry as printed, role ('' a fighter), units)
ENTRIES = [
    (2, 2, 108, FALLEN, 'EMIL (ANTON) CAH, Gabrovica, rojen 18. 4. 1902, aktivist OF, ranjen 30. 9. 1943, ubit '
     '2. 10. 1943 v Dekanih.', 'activist', []),
    (3, 3, 109, FALLEN, 'ANGEL (JAKOB) CAH, Gabrovica, rojen 26. 9. 1925, kmet, pripadal Varnostni obveščevalni '
     'službi, ustreljen 7. 9.1944 v Dekanih.', 'activist', []),
    (4, 4, 109, FALLEN, 'ZORKO (JAKOB) CAH, Gabrovica, rojen 2. 3. 1922, kmet, kurir tehnike Snežnik, padel 7. 9. '
     '1944 v Dekanih.', 'activist', []),
    (5, 5, 109, FALLEN, 'FRANC (ANDREJ) IVANČIČ, Gabrovica, rojen 7. 9. 1906, kmet, aktivist okrožnega odbora OF za '
     'Južno Primorsko, padel 16. 12. 1944 v Šmihelu pri Hruševici.', 'activist', []),
    (6, 6, 109, FALLEN, 'IVAN (ANDREJ) IVANČIČ, Gabrovica, rojen 15. 5. 1915, kmet, pripadal 1. slovenski istrski '
     'brigadi, padel 11. 11. 1943 na Tatrah v Brkinih.', '', []),
    (7, 7, 109, FALLEN, 'JOŽEF (JOŽEF) IVANČIČ, Gabrovica, rojen 28. 2. 1899, kmet, pripadal Narodni zaščiti v '
     'Gabrovici, živ sežgan 28. 5. 1944 v Gabrovici.', 'activist', []),
    (8, 8, 109, FALLEN, 'LJUBO (JOŽE) IVANČIČ, Gabrovica, rojen 6. 2. 1924, delavec, pripadal 8. SNOUB Frana '
     'Levstika, padel 15. 8. 1944 v Ribnici.', '', []),
    (9, 9, 109, FALLEN, 'ERNEST (JOŽEF) KRAŠOVEC, Gabrovica, rojen 1928, delavec, padel neznano kje in kdaj.', '', []),
    (10, 10, 109, FALLEN, 'LAZAR (IVAN) KRIŽMANČIČ, Gabrovica, rojen 19. 4. 1887, kmet, aktivist OF, ustreljen 28. '
     '5. 1944 v Gabrovici.', 'activist', []),
    (11, 11, 110, FALLEN, 'DANILO (ANDREJ) MAVER, Gabrovica, rojen 5. 2. 1922, delavec, pripadal 3. SNOUB Jana '
     'Gradnika, padel marca 1944.', '', [64]),
    (12, 12, 110, FALLEN, 'VINKO (IVAN) PRIMOŽIČ, Gabrovica, rojen 2. 1. 1921, kmet, padel 5. 7, 1944 pri Novem '
     'mestu.', '', []),
    (13, 13, 110, FALLEN, 'KAREL (ANDREJ) PURGER, Gabrovica, rojen 16. 3. 1927, delavec, pripadal 8. SNOUB Frana '
     'Levstika, pogrešan od 10. 5. 1945.', '', []),
    (14, 14, 110, FALLEN, 'ANDREJ (ANDREJ) ŽERJUL Gabrovica, rojen 7. 7. 1908, kmet, pripadal Istrskemu odredu, '
     'padel 12. 3. 1944 na Stari Sušici pri Pivki.', '', [67]),
    (15, 14, 110, CAMPS, 'IVAN (JOŽEF) BARUT, Gabrovica, rojen 13. 4, 1895, kmet, aktivist OF, aretiran 21. 6. '
     '1944, umrl v Rižarni v Trstu.', 'activist', []),
    (19, 18, 111, CAMPS, 'LAZAR (JOŽEF) KRAŠEVEC, Gabrovica, rojen 10. 5. 1889, kmet, aktivist OF, umrl aprila 1945 '
     'v taborišču Dachau.', 'activist', []),
    (21, 20, 111, CAMPS, 'ALOJZ (IVAN) PEČAR, rojen leta 1889, delavec, aktivist OF, umrl leta 1945 v Mauthausnu.',
     'activist', []),
    (22, 21, 111, CAMPS, 'IVAN (JOŽEF) PEČAR, Gabrovica, rojen 28. 4. 1895, kmet, aktivist OF, zajet 21. 7. 1944, '
     'umrl v Mauthausnu.', 'activist', []),
    (26, 26, 111, CAMPS, 'KLARA (LAZAR) PURGER Gabrovica, rojena 6. 4. 1926, gospodinja, aktivistka ZSM, umrla 21. '
     '6. 1944 v Rižarni v Trstu.', 'activist', []),
    (27, 27, 112, CAMPS, 'LAZAR (ANTON) PURGER, Gabrovica, rojen 14, 12. 1892, kmet, aktivist OF, umrl v nemški '
     'internaciji neznano kdaj in kje.', 'activist', []),
]
MONTHS = {'marca': 3, 'aprila': 4}
# where each died, in the nominative (the entries print the locative)
DIED_AT = {2: 'Dekani', 3: 'Dekani', 4: 'Dekani', 5: 'Šmihel pri Hruševici', 6: 'Tatre, Brkini', 7: 'Gabrovica',
           8: 'Ribnica', 10: 'Gabrovica', 12: 'Novo mesto', 14: 'Stara Sušica, Pivka', 15: 'Rižarna, Trst',
           19: 'Dachau', 21: 'Mauthausen', 22: 'Mauthausen', 26: 'Rižarna, Trst'}
HOW = [(r'\bpadel\b', 'poginuo'), (r'\bustreljen\b', 'streljan'), (r'\b(?:ubit|živ sežgan)\b', 'ubijen'),
       (r'\bpogrešan\b', 'nestao'), (r'\bumrla?\b', 'umro')]
NAME = re.compile(r'^([A-ZČŠŽ]+) \(([A-ZČŠŽ]+)\) ([A-ZČŠŽ]+),? ')
DATE = r'(\d{1,2})[.,] ?(\d{1,2})[.,] ?(19\d\d)'


def cap(word: str) -> str:
    return word[0] + word[1:].lower()


def main():
    entries = []
    for place, no, page, heading, text, role, units in ENTRIES:
        m = NAME.match(text)
        first, father, last = cap(m.group(1)), cap(m.group(2)), cap(m.group(3))
        born = re.search(r'rojena? (?:leta )?(?:(\d{1,2})[.,] ?(\d{1,2})[.,] ?(1[89]\d\d)|(1[89]\d\d))', text)
        birth_year = (born.group(3) or born.group(4)) if born else ''
        birth_date = f'{born.group(3)}-{int(born.group(2)):02d}-{int(born.group(1)):02d}' if born and born.group(1) else ''
        how = next((t for pat, t in HOW if re.search(pat, text)), '')
        tail = text[re.search(HOW[[t for _, t in HOW].index(how)][0], text).start():] if how else ''
        d = re.search(DATE, tail)
        mo = re.search(r'(marca|aprila) (19\d\d)', tail)
        y = re.search(r'\b(19[34]\d)\b', tail)
        death_year = d.group(3) if d else (mo.group(2) if mo else (y.group(1) if y else ''))
        death_date = (f'{d.group(3)}-{int(d.group(2)):02d}-{int(d.group(1)):02d}' if d else
                      f'{mo.group(2)}-{MONTHS[mo.group(1)]:02d}' if mo else death_year)
        e = {
            'soldier_id': f'{PREFIX}{place:06d}',
            'name': f'{last} {father} {first}',
            'last_name': last,
            'also': [],
            'first_name': first,
            'nick': '',
            'fathers_name': father,
            'birth_year': birth_year,
            **({'birth_date': birth_date} if birth_date else {}),
            'born_in': VILLAGE if 'Gabrovica' in text.split('rojen')[0] else '',
            'death_year': death_year,
            'death_date': death_date,
            'death_place': DIED_AT.get(place, ''),
            'death_type': how,
            'survived': False,
            'units': units,
            'no': no,
            'additional_info': f'{heading}: {no}. {text}',
            'list': heading,
            'book_title': TITLE,
            'source_url': URL,
            'source_page': page,
        }
        if role:
            e['role'] = role
        entries.append(e)
    write_text(OUT, json.dumps(entries, ensure_ascii=False, indent=1) + '\n')
    print(len(entries), 'entries ->', OUT.name, f'({sum(not e.get("role") for e in entries)} fighters)')


if __name__ == '__main__':
    main()
