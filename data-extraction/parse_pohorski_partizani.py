"""
Mirko Fajdiga, *Pohorski partizani 1943* (Založba Obzorja, Maribor 1985; dLib.si URN:NBN:SI:DOC-PP6NT9BC, open
access; fetched 2026-12-04 with the user's yes), a book across units: "Seznam borcev pohorskih enot od 5. aprila 1943 do
8. januarja 1944" (pp. 442-453), the 336 fighters of the Pohorje units between the Pohorski bataljon's end and the
Zidanšek brigade's forming, unnumbered, in alphabetical order, surname and given name with the war name after a hyphen,
then the birth, the home and what became of each:

    "Arhar Tone-Notranjc, 1912-1944, Cerknica"
    "Antoličič Jože, 1923, Pobrežje, umrl 1982 v Miklavžu pri Mariboru"

Two years joined are the birth and the year of death in the war; an entry says how only now and then (padel,
ustreljen, pogrešan). One who lived says so by "živi", "sedaj", "po vojni", a rank in the JLA or a death after the war
(survived); an entry with a birth and a home alone states no fate. The roster names fighters, and all go in but the 15
whom it calls deserters or traitors (the rule: no record): dezerter, izdajalec, raztrganec (the Gestapo's men in
partisan clothes), one who deserted, one sent to Vienna who would not come back. Two more stay by the user's word of
2026-12-04, as Peternelj Jože did: Valenčak Ivan-Lord, who after his capture "izdajal" and was killed in a camp, and
Kožuh Stanko, "ustreljen v Šlandrovi brigadi 1944", shot by his own with no reason given. Those of the roster known by
a war name alone (»Bill«, Hari, Maro, Miha, Samo, Štefan, »Tarzan«, ...) have it as their name, as Šentjur's Krim.

dLib's OCR of the roster is good but for the letters with a mark: the Serbian and Croatian surnames, which the book
prints with ć (Marković, Živanović, Šimić; "Petrovic" without a mark, as printed), came out with č, and capitals
with a háček lost it (Čad, Škraba, Žalar). Every name was read again against the page images; the roster as read is
kept in data-extraction/sources/dlib/pohorski-partizani-1943.txt ("<<p. N>>" marks where page N ends). The site links
the book on dLib and keeps no scan. Units stay empty: the Pohorje units of 1943 (the bataljon, the odred) have no record
of their own on the site, and the Zidanšek brigade (65) was formed on the day the roster ends.

Output: data-extraction/poreklo/pohorski-partizani-1943-entries.json (IDs 9192 + the entry's place in the roster,
excluded entries counted, so the numbers stay put; the poreklo folder holds the books across units with no scan on
the site).
Usage: python data-extraction/parse_pohorski_partizani.py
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

SOURCE = HERE / 'sources' / 'dlib' / 'pohorski-partizani-1943.txt'
OUT = HERE / 'poreklo' / 'pohorski-partizani-1943-entries.json'
PREFIX = '9192'
URL = 'https://www.dlib.si/details/URN:NBN:SI:DOC-PP6NT9BC'
TITLE = 'Pohorski partizani 1943'
LIST = 'Seznam borcev pohorskih enot od 5. aprila 1943 do 8. januarja 1944'

# deserters and traitors (the start of their entry): no record
LEFT_OUT = ('Asnik Venca', 'Bohak Alojz', 'Kokotovič Andrija', 'Koudela Kamil', 'Kranjc Ivan, Šentilj', 'Malec Jože',
            'Marovšek Adolf', 'Memišević Reša', 'Mithans Rajko', 'Nataša,', 'Prevolšek Norbert', 'Pupis Anica',
            'Šiker Rudolf', 'Štifter Franc-Andrej', 'Vukovič Vinko')
# Valenčak Ivan-Lord ("prijet, izdajal, ubit v nacističnem koncentracijskem taborišču") and Kožuh Stanko ("ustreljen v
# Šlandrovi brigadi 1944") stay: the user's decision of 2026-12-04, an exception to the rule (docs/claude/corrections.md)
# homes the reading below can't take: a locative ("1914 v Hambornu"), "iz X" in the name, two cities where the second
# is where he lived (Čepič, Danko), a nationality before the place (Hari, "Nemec, Wroclaw"; »Bill«, "Zagrebčan")
HOME = {'Babšek Franc': 'Hamborn', 'Ertl Miloš': 'Ljubljana', 'Čepič Maks': 'Ljubljana', 'Danko Jože': 'Zagreb',
        'Cekić Borko': 'Leskovac', 'Đoković Dragan': 'Čačak', 'Đoković Milan': 'Čačak', 'Knežević Marija': 'Osijek',
        'Petrovic Božidar': 'Beograd', 'Petrovic Vojin': 'Leskovac', 'Stanković Borisav': 'Mitroševac',
        'Stojanović Bora': 'Vlasotince', 'Stojanović Kosta': 'Vlasotince', 'Bulla': 'Gradec, Avstrija',
        'Hari': 'Wroclaw', 'Bill': ''}
# where each died, in the nominative
DIED_AT = {'Babšek Franc': 'Dachau', 'Miha': 'Luže, Peca', 'Jeza Janez': 'Pesek', 'Majer Črtomir': 'Pesek',
           'Vraber Franjo': 'Pesek', 'Horvat Ivan': 'Pohorje', 'Štrajher Milan': 'Pohorje'}
# a year the reading below would take wrongly: Liplin, missing, "razglašen za mrtvega 1947"; Šel "še isto leto padel"
DEATH_YEAR = {'Liplin Maks': '', 'Šel Đuro': '1943', 'Tarzan': ''}
HOW = [(r'\bpadel\b', 'poginuo'), (r'\bustreljen\b', 'streljan'), (r'\bpogrešan\b', 'nestao'), (r'\bumrl\b', 'umro'),
       (r'\bubit\b', 'ubijen')]
MONTHS = {m: i for i, m in enumerate(('januarja', 'februarja', 'marca', 'aprila', 'maja', 'junija', 'julija',
                                      'avgusta', 'septembra', 'oktobra', 'novembra', 'decembra'), 1)}
ALIVE = re.compile(r'\b(?:živi|sedaj|JLA|podpolkovnik)\b|[Pp]o vojni')
# clauses that come between the name and the home
ASIDE = re.compile(r'^(?:narodni heroj|tudi \w+|por\. \w+|sedaj \w+ć)$')
NOT_HOME = re.compile(r'^(?:[a-zčšž]|\d|»)')


def name_parts(head: str):
    """(key, last, first, nick, also) of the name before the entry's first comma"""
    also = []
    head = re.split(r' iz | s Hrvaškega|(?<!\bSv)\. ', head)[0].strip()
    if '(' in head and ')' not in head:              # Savič (pohvaljen od cone, ...)
        head = head.split(' (')[0]
    paren = re.search(r' \(([^)]*)\)', head)
    head = re.sub(r' \([^)]*\)', '', head).strip()
    alias = paren.group(1) if paren and re.fullmatch(r'\w+', paren.group(1)) else ''
    q = re.match(r'» ?(\w+)«', head)
    if q:
        return q.group(1), '', q.group(1), '', also
    if head == 'Ertl Miloš ali Milan Kert-Rigo':
        return 'Ertl Miloš', 'Ertl', 'Miloš', 'Rigo', ['Kert']
    words = head.split()
    if len(words) == 1:
        return (words[0], words[0], '', '', also) if words[0] == 'Savič' else (words[0], '', words[0], '', also)
    last, rest = words[0], ' '.join(words[1:])
    first, _, nick = rest.partition('-')
    if nick.endswith(' in Jernej'):                  # Gašparič Maks-Šandor in Jernej
        nick = nick[:-len(' in Jernej')]
    return f'{last} {first}', last, first, nick or alias, also


def home(key: str, body: str) -> str:
    if key in HOME:
        return HOME[key]
    parts = []
    for tok in [t.strip() for t in body.split(',')[1:]]:
        if ASIDE.match(tok) and not parts:
            continue
        tok = re.split(r'(?<!\bSv)(?<!\bŠt)(?<!\bSp)(?<!\bZg)(?<!\bSl)\. ', tok)[0]
        tok = re.sub(r'^1[89]\d\d\s+', '', tok)          # "1919 Trbonje"
        if re.fullmatch(r'1[89]\d\d(?:-19\d\d)?', tok) and not parts:
            continue                                    # the years before the home ("1912-1944, Cerknica")
        tok = re.sub(r'\s+1[89]\d\d-19\d\d$', '', tok)   # "Litija 1925-1945"
        if NOT_HOME.match(tok) or not tok:
            break
        if ';' in tok:                                  # "Strmec, Celje; sedaj Parižlje"
            parts.append(tok.split(';')[0])
            break
        parts.append(tok)
    return ', '.join(parts)


def death(key: str, body: str, alive: bool):
    """(how, year, date) of a death in the war"""
    span = re.search(r'\b1[89]\d\d-(19[34]\d)\b', body)
    how, tail = '', ''
    for pat, t in HOW:
        m = re.search(pat, body)
        if m and not (t == 'umro' and alive):
            how, tail = t, body[m.end():]
            break
    if not how and not span:
        return '', '', ''
    d = re.search(r'(\d{1,2})\. (' + '|'.join(MONTHS) + r') (19\d\d)', tail)
    mo = re.search(r'(' + '|'.join(MONTHS) + r') (19\d\d)', tail)
    y = re.search(r'\b(194[1-5])\b(?!/)', tail)
    year = span.group(1) if span else d.group(3) if d else mo.group(2) if mo else y.group(1) if y else ''
    year = DEATH_YEAR.get(key, year)
    date = (f'{d.group(3)}-{MONTHS[d.group(2)]:02d}-{int(d.group(1)):02d}' if d else
            f'{mo.group(2)}-{MONTHS[mo.group(1)]:02d}' if mo else year)
    return how, year, date


def main():
    rows, pending, page_of = [], [], {}
    for line in SOURCE.read_text(encoding='utf-8').splitlines():
        m = re.match(r'<<p\. (\d+)>>', line)
        if m:
            for i in pending:
                page_of[i] = int(m.group(1))
            pending = []
        elif line.strip():
            rows.append(line.strip())
            pending.append(len(rows))
    assert len(rows) == 336 and len(page_of) == 336, len(rows)
    left = [r for r in rows if r.startswith(LEFT_OUT)]
    assert len(left) == len(LEFT_OUT), [p for p in LEFT_OUT if not any(r.startswith(p) for r in rows)]
    entries = []
    for place, body in enumerate(rows, 1):
        if body.startswith(LEFT_OUT):
            continue
        key, last, first, nick, also = name_parts(body.split(',')[0])
        also += re.findall(r'\bpor\. (\w+)', body) + re.findall(r'\bsedaj (\w+ić)\b', body)
        years = [int(y) for y in re.findall(r'\b(1[89]\d\d)\b', body)]
        birth = next((str(y) for y in years if y <= 1932), '')
        alive = bool(ALIVE.search(body)) or (any(y >= 1946 for y in years) and 'pogrešan' not in body)
        how, year, date = death(key, body, alive)
        assert not (alive and year), body
        e = {
            'soldier_id': f'{PREFIX}{place:06d}',
            'name': f'{last} {first}'.strip(),
            'last_name': last,
            'also': also,
            'first_name': first,
            'nick': nick,
            'fathers_name': '',
            'birth_year': birth,
            'born_in': home(key, body),
            'death_year': year,
            'death_date': date,
            'death_place': DIED_AT.get(key, ''),
            'death_type': how,
            'survived': alive,
            'units': [],
            'additional_info': f'{LIST}: {body}',
            'list': LIST,
            'book_title': TITLE,
            'source_url': URL,
            'source_page': page_of[place],
        }
        entries.append(e)
    write_text(OUT, json.dumps(entries, ensure_ascii=False, indent=1) + '\n')
    print(len(entries), 'entries ->', OUT.name, f'({len(LEFT_OUT)} left out;',
          sum(bool(e['death_year'] or e['death_type']) for e in entries), 'dead,',
          sum(e['survived'] for e in entries), 'lived)')


if __name__ == '__main__':
    main()
