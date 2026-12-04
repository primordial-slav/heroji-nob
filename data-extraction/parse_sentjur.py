"""
*Šentjur skozi borbo v svobodo* (Občinski odbor Zveze borcev Šentjur pri Celju, 1956, ur. M. Ž.; dLib.si
URN:NBN:SI:DOC-DGPTPYGN, open access; fetched 2026-12-04 with the user's yes), a book across units: "Za svobodo so
dali svoja življenja" (pp. 19-26), the 130 dead of the Šentjur area whose names the book's monument carries,
numbered, surname first, then the birth, the trade, the part in the war and the death:

    "50. Koželj Franc, roj. 16. 6. 1916 v Grazu, železničar, borec XIII. brigade Mirka Bračiča, padel 1. 12. 1944
     v Dobrovljah."

The list mixes fighters with the movement's other people and with the victims of the occupation (hostages, the
interned, those shot for listening to foreign radio), so by the rule for mixed lists the fighters go in (55: an entry
that says borec, names a duty in the army or a unit, or says he fell), the movement's helpers marked activists (41:
sodeloval z NOP or OF, podpiral, zbiral, obveščevalec, aktivist, the SKOJ, the partisans' couriers and economic
section), and one whom the entry puts with the partisans without saying how (69, caught on Boč) a participant. Left
out (33): the interned and the shot whom the entry gives no part in the movement, a sympathizer alone ("simpatiziral",
"zaradi simpatiziranja"), one only suspected ("obdolžen pisanja parol") and a military bandsman who died in the camp of
Treviso. The book's introduction names the ten men of the area who joined the Bračič brigade on 17 August 1944 and
fell (Grejan, Mastnak, Palir Jože, Pečar Jože, Obrez Franc and Ignac, Veber, both Ratajc, Zupanc Ivan): their
records get the brigade (69) as the entries naming it do.

dLib's OCR is good but for its figures: the typeface's 3 (a flat top, no stem) is read as 5 again and again, by dLib's
OCR and by Tesseract alike. Every 3 and 5 of the list was read again against the page images by matching each against
templates of the two digits cut from the entry numbers, whose digits their order gives (25 of 25 right when each was
left out); 23 dates of dLib's text were 5 where the page has 3. The list as read is kept in
data-extraction/sources/dlib/sentjur-padli.txt ("<<p. N>>" marks where page N ends). The site links the book on dLib
and keeps no scan. Birthplaces and places of death are given in the nominative (the entries print the locative).

Output: data-extraction/poreklo/sentjur-entries.json (IDs 9189 + the printed number; the poreklo folder holds the
books across units with no scan on the site).
Usage: python data-extraction/parse_sentjur.py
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

SOURCE = HERE / 'sources' / 'dlib' / 'sentjur-padli.txt'
OUT = HERE / 'poreklo' / 'sentjur-entries.json'
PREFIX = '9189'
URL = 'https://www.dlib.si/details/URN:NBN:SI:DOC-DGPTPYGN'
TITLE = 'Šentjur skozi borbo v svobodo'
LIST = 'Za svobodo so dali svoja življenja'

BRACIC, KOZJANSKI, SERCER, GUBEC, LJUBLJANSKA, BRODSKA, PROLETERSKA, PREKOMORSKA = 69, 164, 141, 62, 4, 30, 1, 144
# the fighters, with the units of the site an entry (or the introduction's list of the Bračič men) names
FIGHTERS = {
    2: [], 5: [BRACIC], 6: [KOZJANSKI], 8: [BRACIC], 9: [], 11: [], 12: [], 13: [KOZJANSKI], 14: [], 24: [BRACIC],
    28: [], 29: [BRACIC], 33: [], 34: [PROLETERSKA], 35: [], 36: [], 38: [BRACIC], 42: [], 43: [], 48: [],
    50: [BRACIC], 51: [PREKOMORSKA], 52: [], 53: [], 55: [], 56: [], 57: [], 60: [BRACIC], 61: [BRODSKA],
    64: [BRACIC], 70: [BRACIC], 71: [BRACIC], 80: [BRACIC], 82: [BRACIC], 83: [], 84: [SERCER], 85: [], 90: [],
    93: [BRACIC], 94: [BRACIC], 95: [], 97: [], 99: [], 100: [], 102: [], 104: [], 107: [LJUBLJANSKA], 108: [],
    114: [GUBEC], 115: [BRACIC], 118: [BRACIC], 119: [], 120: [BRACIC], 124: [], 128: [],
}
ACTIVISTS = {4, 10, 15, 16, 17, 18, 19, 20, 21, 23, 27, 30, 31, 37, 39, 41, 44, 47, 49, 54, 58, 59, 65, 66, 72, 73,
             75, 76, 78, 79, 92, 98, 101, 103, 105, 106, 109, 110, 111, 112, 117}
PARTICIPANTS = {69}
OUT_OF_SCOPE = {1, 3, 7, 22, 25, 26, 32, 40, 45, 46, 62, 63, 67, 68, 74, 77, 81, 86, 87, 88, 89, 91, 96, 113, 116,
                121, 122, 123, 125, 126, 127, 129, 130}

# where each was born, in the nominative
BORN_IN = {
    2: 'Podgrad', 4: 'Podgrad', 5: 'Podgrad', 6: 'Podgrad', 8: 'Šentjur', 10: 'Vrhnika', 11: 'Stopče',
    12: 'Hrušovec', 13: 'Zagorje', 15: 'Dramlje', 16: 'Globoče', 17: 'Breze', 18: 'Rifnik', 19: 'Rifnik',
    20: 'Rifnik', 21: 'Rifnik', 23: 'Rifnik', 24: 'Dobje pri Dramljah', 27: 'Podgorje', 28: 'Kameno', 29: 'Vrbno',
    30: 'Cerovec', 31: 'Pivka', 33: 'Celje', 34: 'Cerovec', 35: 'Primož', 36: 'Osredek pri Kalobju',
    37: 'Zgornja Polskava', 38: 'Botričnica', 39: 'Bezovje', 41: 'Kompole', 43: 'Šentjur', 44: 'Trnovec',
    47: 'Rifnik', 48: 'Poljčane', 49: 'Babna reka', 50: 'Graz', 51: 'Celje', 53: 'Trnovec', 54: 'Črnolica',
    55: 'Zapuže', 57: 'Deskle', 58: 'Jesenice', 59: 'Kranjče', 60: 'Repno', 61: 'Stopče', 64: 'Vrh pri Grobelnem',
    65: 'Bučač', 66: 'Bučač', 69: 'Vrbno', 70: 'Bezovje', 71: 'Loka pri Žusmu', 72: 'Bezovje', 73: 'Kranjče',
    75: 'Grobelno', 76: 'Teharje', 78: 'Bezovje', 79: 'Graz', 80: 'Črnolica', 82: 'Grobelno', 83: 'Rifnik',
    84: 'Proseniško', 85: 'Kaplja vas', 90: 'Zlateče', 92: 'Črni vrh nad Idrijo', 93: 'Stopče', 94: 'Stopče',
    95: 'Šibenik', 97: 'Loški Potok', 98: 'Grobelno', 99: 'Spodnji Gaster', 101: 'Stari trg pri Ložu',
    103: 'Nova vas', 105: 'Kranjče', 106: 'Kranjče', 107: 'Celje', 109: 'Primož', 110: 'Kranjče', 112: 'Goričica',
    114: 'Goričica', 115: 'Stopče', 117: 'Kanalski Lom', 118: 'Mors, Nemčija', 119: 'Sela', 120: 'Repno',
    124: 'Teharje', 128: 'Rifnik',
}
# where each died, in the nominative
DIED_AT = {
    2: 'Vinski vrh', 4: 'Celje', 8: 'Zgornja Savinjska dolina', 10: 'Celje', 11: 'Srem', 13: 'Frankolovo',
    15: 'Auschwitz', 17: 'Auschwitz', 18: 'Celje', 19: 'Celje', 20: 'Maribor', 21: 'Celje', 23: 'Celje', 24: 'Graz',
    27: 'Mauthausen', 28: 'Konjski vrh, Maribor', 31: 'Celje', 33: 'Cerovec', 34: 'Ljubić, Čačak', 35: 'Maribor',
    36: 'Luče', 37: 'Celje', 38: 'Resevna', 39: 'Celje', 41: 'Resevna', 42: 'Resevna', 43: 'Dalmacija', 44: 'Celje',
    47: 'Gornja Rašenica, Bosna', 49: 'Celje', 50: 'Dobrovlje', 51: 'Banova Jaruga', 54: 'Radvanje, Maribor',
    55: 'Črna', 56: 'Resevna', 57: 'Planina pri Kraševu, Bosna', 58: 'Celje', 59: 'Celje', 60: 'Žusem',
    61: 'Slavonija', 64: 'Kozje', 65: 'Maribor', 69: 'Celje', 70: 'Haloze', 71: 'Bela krajina', 72: 'Celje',
    73: 'Celje', 75: 'Jasenovac', 76: 'Jasenovac', 78: 'Auschwitz', 79: 'Celje', 80: 'Slovenska Bistrica',
    82: 'Kozje', 83: 'Srbija', 85: 'Srbija', 90: 'Zgornja Polskava', 92: 'Maribor', 93: 'Maribor', 94: 'Borje',
    95: 'Turn, Dolenjska', 97: 'Bosna', 99: 'Ravne pod Resevno', 100: 'Ravne pod Resevno', 101: 'Celje',
    102: 'Sela-Šumberk', 103: 'Celje', 106: 'Auschwitz', 107: 'Ilova gora', 109: 'Celje', 110: 'Celje',
    111: 'Celje', 112: 'Cerovec', 114: 'Šentjanž, Dolenjska', 115: 'Kozje', 117: 'Ravensbrück',
    118: 'Paka pri Vitanju', 119: 'Vukovar', 120: 'Borovlje', 124: 'Donava',
}
# the death's verb, first match wins
HOW = [(r'\b(?:padel|padla)\b', 'poginuo'), (r'\bobešen\b', 'ubijen'), (r'\bubit\b', 'ubijen'),
       (r'\b(?:ustreljen|ustreljena|ustrelili)\b', 'streljan'),
       (r'\b(?:izginil|izginila|izgubila)\b', 'nestao'),
       (r'\b(?:umrl|umrla|podlegel|podlegla|utonil|storil prostovoljno smrt)\b', 'umro')]
MONTHS = {'februarja': 2, 'marca': 3, 'aprila': 4, 'oktobra': 10, 'novembra': 11, 'decembra': 12}
ENTRY = re.compile(r'^(\d{1,3})\. (.*)$')
TITLE_WORD = re.compile(r'^(?:Dr\.|Ing\.) ')
BORN = re.compile(r'\broj(?:\.|ena) (?:(\d{1,2})\. (\d{1,2})\. )?(1[89]\d\d)')
DATE = re.compile(r'(\d{1,2})\. (\d{1,2})\. (19[34]\d)')


def name_parts(text: str):
    """last, first, nick, also from the entry's head (to its first comma)"""
    head = TITLE_WORD.sub('', text.split(',', 1)[0]).strip()
    if ' — ' in head:                                   # "Junis — Arabec": a given name and what he was
        return '', head.split(' — ')[0], '', []
    last, first = head.split(' ', 1)
    nick = ''
    if '-' in first:                                    # "Leopold-Gajst", "Jože-Žitko", "Helena-Ukrajinka"
        first, nick = first.split('-', 1)
    also = last.split('-') if '-' in last else []       # "Zabukovšek-Stelzer"
    return last, first, nick, also


def death(no: int, text: str):
    how = next(((pat, t) for pat, t in HOW if re.search(pat, text, re.I)), None)
    if not how:
        return '', '', ''
    tail = text[re.search(how[0], text, re.I).start():]
    if no == 2:                                         # "10. ali 11. 1. 1945"
        return how[1], '1945', '1945-01'
    if no == 24:                                        # "kjer je od 25. 4. 1945 izginila za njim vsaka sled"
        return how[1], '1945', '1945-04-25'
    if no == 113:
        return how[1], '1941', '1941-12-01'
    d = DATE.search(tail)
    if d:
        return how[1], d.group(3), f'{d.group(3)}-{int(d.group(2)):02d}-{int(d.group(1)):02d}'
    mo = re.search(r'\b(' + '|'.join(MONTHS) + r') (19[34]\d)', tail)
    if mo:
        return how[1], mo.group(2), f'{mo.group(2)}-{MONTHS[mo.group(1)]:02d}'
    y = re.search(r'\b(19[34]\d)\b', tail)
    return how[1], (y.group(1) if y else ''), (y.group(1) if y else '')


def main():
    text = SOURCE.read_text(encoding='utf-8')
    page_of, rows, pending = {}, [], []
    for line in text.splitlines():
        m = re.match(r'<<p\. (\d+)>>', line)
        if m:
            for no in pending:
                page_of[no] = int(m.group(1))
            pending = []
            continue
        e = ENTRY.match(line)
        if e:
            rows.append((int(e.group(1)), e.group(2)))
            pending.append(int(e.group(1)))
    assert [no for no, _ in rows] == list(range(1, 131)), 'the list runs 1-130'
    kept = set(FIGHTERS) | ACTIVISTS | PARTICIPANTS
    assert not kept & OUT_OF_SCOPE and kept | OUT_OF_SCOPE == set(range(1, 131)), 'every entry classified once'
    assert not set(FIGHTERS) & ACTIVISTS
    entries = []
    for no, body in rows:
        if no not in kept:
            continue
        last, first, nick, also = name_parts(body)
        b = BORN.search(body)
        birth_year = b.group(3) if b else ''
        birth_date = f'{b.group(3)}-{int(b.group(2)):02d}-{int(b.group(1)):02d}' if b and b.group(1) else ''
        how, death_year, death_date = death(no, body)
        e = {
            'soldier_id': f'{PREFIX}{no:06d}',
            'name': f'{last} {first}'.strip(),
            'last_name': last,
            'also': also,
            'first_name': first,
            'nick': nick,
            'fathers_name': '',
            'birth_year': birth_year,
            **({'birth_date': birth_date} if birth_date else {}),
            'born_in': BORN_IN.get(no, ''),
            'death_year': death_year,
            'death_date': death_date,
            'death_place': DIED_AT.get(no, ''),
            'death_type': how,
            'survived': False,
            'units': FIGHTERS.get(no, []),
            'no': no,
            'additional_info': f'{LIST}: {no}. {body}',
            'list': LIST,
            'book_title': TITLE,
            'source_url': URL,
            'source_page': page_of[no],
        }
        if no in ACTIVISTS:
            e['role'] = 'activist'
        elif no in PARTICIPANTS:
            e['role'] = 'participant'
        entries.append(e)
    write_text(OUT, json.dumps(entries, ensure_ascii=False, indent=1) + '\n')
    print(len(entries), 'entries ->', OUT.name,
          f'({len(FIGHTERS)} fighters, {len(ACTIVISTS)} activists, {len(PARTICIPANTS)} participant;'
          f' {len(OUT_OF_SCOPE)} left out)')


if __name__ == '__main__':
    main()
