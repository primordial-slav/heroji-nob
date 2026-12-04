"""
Franc Vidmar, "Nosilci »Partizanskega znaka 1941« v škofjeloški občini", *Loški razgledi* 21 (Škofja Loka 1974),
pp. 165-172 (dLib.si URN:NBN:SI:DOC-KUBC4DEE, open access; fetched 2026-12-04 with the user's yes), a book across
units: the living holders of the Partizanska spomenica 1941 born in the municipality of Škofja Loka or living there in
1974, a short biography each (29 printed; the French summary says 30) under the surname in capitals and the given name:

    "AMBROŽIČ Mirko se je rodil 9. 10. 1914 v Dražgošah. ... Ima čin kapetana JLA v rezervi."

dLib's OCR text is good but for the carons of the capitals and a few slips; the list, read against the page images,
is kept in data-extraction/sources/dlib/skofja-loka-spomenica-1941.txt (the photo captions dropped, a word broken over
two lines joined again, "<<p. N>>" marking where page N ends). The site links the article on dLib and keeps no scan.
A holder of the spomenica lived through the war, so every entry is `survived`. The birthplaces are given in the
nominative where the bio names the village (the bios print them in the locative); the list's title names the
spomenica, so the records show the medal.

Output: data-extraction/poreklo/skofja-loka-spomenica-1941-entries.json (IDs 9190xxxxxx, in the list's order;
the poreklo folder holds the books across units with no scan on the site).
Usage: python data-extraction/parse_skofja_loka_spomenica.py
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

SOURCE = HERE / 'sources' / 'dlib' / 'skofja-loka-spomenica-1941.txt'
OUT = HERE / 'poreklo' / 'skofja-loka-spomenica-1941-entries.json'
PREFIX = '9190'
URL = 'https://www.dlib.si/details/URN:NBN:SI:DOC-KUBC4DEE'
TITLE = 'Nosilci »Partizanskega znaka 1941« v škofjeloški občini'
LIST = 'Nosilci »Partizanskega znaka 1941« (Partizanske spomenice 1941) v škofjeloški občini'

# the birthplace each bio names, in the nominative (none where the bio names none, or the village's form is unsure:
# Gerbec's "v Bitinjah pri Ilirski Bistrici", Mihevc's "v Sebršah")
BORN_IN = {
    'Ambrožič Mirko': 'Dražgoše', 'Bernik Stane': 'Škofja Loka', 'Biček Franc': 'Praprotno Brdo',
    'Čenčič Rado': 'Selca', 'Demšar Miha': 'Poljane', 'Galičič Jože': 'Hotovlja', 'Galičič Viktor': 'Hotovlja',
    'Hren Valentin': 'Zadobje', 'Kalan Maks': 'Hotovlja', 'Kavčič France': 'Škofja Loka',
    'Kavčič Jože': 'Nova vas, Žiri', 'Kavčič Niko': 'Škofja Loka', 'Kavčič Pavle': 'Škofja Loka',
    'Kokalj Alojz': 'Hotovlja', 'Konstantin Stane': 'Škofja Loka', 'Krmelj Maks': 'Hotovlja',
    'Kukić Djuro': 'Kordunski Leskovac', 'Lušina Janez': 'Dražgoše', 'Nardoni Julij': 'Podobeno',
    'Osredkar Viko': 'Gorenja vas', 'Peternelj Anton': 'Delnice', 'Rihtaršič Pavel': 'Poljane',
    'Šubic Ive': 'Hotovlja', 'Verbič Jože': 'Log, Vrhnika', 'Vraničar Drago': 'Škofja Loka',
    'Zagorc Ignac': 'Javorovica', 'Žakelj Milan': 'Stara vas, Žiri',
}
HEAD = re.compile(r'^([A-ZČŠŽĆ]{3,}) ([A-ZČŠŽ][a-zčšžćđ]+) ', re.M)
BORN = re.compile(r'(?:rodil|rojen|rodila|rojena)\b[^.]*?(?:(\d{1,2})\. (\d{1,2})\. )?(1[89]\d\d)'
                  r'|se je (\d{1,2})\. (\d{1,2})\. (1[89]\d\d) rodil', re.I)     # Čenčič: "se je 5. 3. 1921 rodil"


def main():
    text = SOURCE.read_text(encoding='utf-8')
    heads = list(HEAD.finditer(text))
    entries = []
    for i, m in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        chunk = text[m.start():end]
        page = re.search(r'<<p\. (\d+)>>', text[m.start():])          # the page it starts on ends at the next mark
        bio = re.sub(r'\s*<<p\. \d+>>\s*', ' ', chunk)
        bio = re.sub(r'\s+', ' ', bio).strip()
        last, first = m.group(1).capitalize(), m.group(2)
        last = last[0] + last[1:].lower()
        name = f'{last} {first}'
        b = BORN.search(bio)
        day, month, birth_year = ((b.groups()[:3] if b.group(3) else b.groups()[3:]) if b else (None, None, ''))
        birth_date = f'{birth_year}-{int(month):02d}-{int(day):02d}' if day else ''
        entries.append({
            'soldier_id': f'{PREFIX}{i + 1:06d}',
            'name': name,
            'last_name': last,
            'also': [],
            'first_name': first,
            'nick': '',
            'fathers_name': '',
            'birth_year': birth_year,
            **({'birth_date': birth_date} if birth_date else {}),
            'born_in': BORN_IN.get(name, ''),
            'death_year': '',
            'death_place': '',
            'survived': True,
            'units': [],
            'additional_info': f'{LIST}: {bio}',
            'list': LIST,
            'book_title': TITLE,
            'source_url': URL,
            'source_page': int(page.group(1)) if page else 172,
        })
    assert len(entries) == 29, len(entries)
    assert set(BORN_IN) <= {e['name'] for e in entries}, set(BORN_IN) - {e['name'] for e in entries}
    write_text(OUT, json.dumps(entries, ensure_ascii=False, indent=1) + '\n')
    print(len(entries), 'entries ->', OUT.name)


if __name__ == '__main__':
    main()
