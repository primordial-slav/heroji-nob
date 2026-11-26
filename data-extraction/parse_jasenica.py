"""
*Одликовања и одликовани у Доњој Јасеници* (Никола Владисављевић; Poreklo library, doc 00000500), a lexicon of the
decorated men and women of Donja Jasenica (Smederevska Palanka, Velika Plana), a book across units. Two of its lists
are of the war of 1941-1945:

1. "Носиоци Ордена народног хероја из бившег Среза јасеничког" (scan pp. 45-46, book pp. 41-42): three people's
   heroes, each a short biography under the name in capitals: "ЂОРЂЕВИЋ М. ДРАГОСЛАВ (1918-1949) Рођен у Баничини...".
2. "Носиоци Партизанске споменице 1941. из Доње Јасенице, односно бившег Среза јасеничког" ("незванични и необавезни
   подаци"; scan pp. 49-65, book pp. 45-61), alphabetical, the same way: "БАЈКИЋ П. БОРИВОЈЕ (1922-1941), рођен у
   Азањи. Кројачки радник. Борац Азањске чете ...". A holder whose biography tells no fighting is the movement's
   activist ("Сарадник Народноослободилачког покрета ..., илегални радник"), or a participant where nothing tells.
   Šišković Radmila, a people's hero, is in both lists: one record.

The book's other lists are of the wars before 1918 and of the decorations of socialist Yugoslavia (scan p. 69 on,
"Носиоци осталих одликовања у СФРЈ": orders of labour and the like beside the war's medals; not taken here).

The pages are in two columns, the biographies run around photographs, and the running heads, captions and the
photographs' noise are set in other sizes than the text (10-12 points): only lines of that size are read.

Output: data-extraction/poreklo/jasenica-entries.json (IDs 9143xxxxxx in the book's order).
Usage: python data-extraction/parse_jasenica.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _poreklo_lists as L  # noqa: E402
import _village_books as V  # noqa: E402
from poreklo_text import load, page_lines, viewer_url  # noqa: E402

BOOK = 'jasenica.json'
OUT = HERE / 'poreklo' / 'jasenica-entries.json'
PREFIX = '9143'
OFFSET = 4
TITLE = 'Odlikovanja i odlikovani u Donjoj Jasenici'
LIST_HERO = 'Nosioci Ordena narodnog heroja iz bivšeg Sreza jaseničkog'
LIST_SPOM = 'Nosioci Partizanske spomenice 1941. iz Donje Jasenice, odnosno bivšeg Sreza jaseničkog'
# (pages, the list, where each column's list starts: a line holding this text ends the introduction)
SECTIONS = [((45, 46), LIST_HERO, ('Носиоци Ордена', 'јасеничког су')),
            (tuple(range(49, 66)), LIST_SPOM, ('необавезни', 'јасеничког су'))]
UP = 'А-ЯЂЈЉЊЋЏ'
HEAD = re.compile(rf"(?P<last>[{UP}ћ][{UP}'ћ1т]{{2,}}(?:\s?[–-]\s?[{UP}ћ][{UP}'ћ1т]{{2,}})?)\.?\s+"
                  rf"(?:(?P<init>[{UP}]|T\)|Т\)|Њ)\.\s+)?(?P<given>[{UP}ћ][{UP}'ћ]+)(?:\s+(?P<nick>[{UP}][а-яђјљњћџ]+))?\s*"
                  rf"\((?P<born>1[89]\d\d)(?:\s*[–—-]?\s*[^\d()]{{0,5}}?(?P<died>1[89]\d\d|20\d\d)|\s*[–—-]?\s*\??)"
                  rf"\s*\)?[.,]?\s*\)?,?")          # "(1902- ' ' 1941)", "(1923- V 1994)", "(19001955)": the scan's smudges
MEND = {'Baničnni': 'Baničini', 'UžiCa': 'Užica', 'oslobolilač': 'oslobodilač', 'beogralsk': 'beogradsk',
        'Poljoprivrelnog': 'Poljoprivrednog'}           # the scan's letters
LETTERS = r'[A-Za-zА-Яа-яЂЈЉЊЋЏђјљњћџČĆŽŠĐčćžšđ]+'
# the area's places a biography names, for their municipality (the book's own places: born_in reads "u Palanci")
AREA = {loc: 'Smederevska Palanka' for loc in (
    'Palanci', 'Azanji', 'Baničini', 'Bačincu', 'Selevcu', 'Glibovcu', 'Goloboku', 'Ratarima', 'Maloj Plani', 'Kusatku',
    'Vlaškom Dolu', 'Bašinu', 'Dolanima', 'Mramorcu', 'Pridvoricama', 'Vodicama', 'Cerovcu', 'Stojačku', 'Grčcu',
    'Rabrovcu', 'Mramorcu')}
AREA.update({'Krnjevu': 'Velika Plana', 'Velikom Orašju': 'Velika Plana', 'Lozoviku': 'Velika Plana',
             'Lapovu': 'Lapovo'})


def read(cyr: str) -> str:
    """V.read_cyr, but a word the text begins with a capital keeps it (the decoder writes "Rođen u Banićini. bravarski
    radnik. ... borac" for "Браварски", "Борац")"""
    cyr = re.sub(r'(?<![\w])Њуб', 'Љуб', re.sub(r'(?<![\w])њуб', 'љуб', cyr))
    orig = V.unhyphen(cyr)
    dec = V.T.decode_text(orig)
    runs = re.findall(LETTERS, orig)
    if len(runs) == len(re.findall(LETTERS, dec)):
        it = iter(runs)

        def case(m):
            o, d = next(it), m.group(0)
            return d[0].upper() + d[1:] if o[0].isupper() and d[0].islower() else d
        dec = re.sub(LETTERS, case, dec)
    out = re.sub(r'\bu(?=[A-ZČĆŽŠĐ])', 'u ', V.latin(dec))
    for x, y in MEND.items():
        out = out.replace(x, y)
    return out


def caps_word(w: str) -> str:
    """a word of a heading as printed, the scan's letters mended: "ТЈОРТЈЕВИ'ћ" -> ЂОРЂЕВИЋ, "БАЈЧИТ1", "ЈЕЛИСАВЧИБ"
    -> -ИЋ, "МИЛОСАВЊЕВИЋ" -> -ЉЕВИЋ"""
    w = w.replace("'", '').replace('ТЈ', 'Ђ').replace('Т1', 'Ћ').replace('Тт', 'Ћ').replace('ћОРћ', 'ЂОРЂ')
    return re.sub(r'ИБ$', 'ИЋ', w.replace('ћ', 'Ћ'))


def stream(book) -> list[tuple[str, int, str]]:
    """(list, page, line) of the text, in reading order"""
    out = []
    for pages, title, (start0, start1) in SECTIONS:
        for page in pages:
            for c, col in enumerate(page_lines(book, page, 2)):
                on = page != pages[0]
                for l in col:
                    t = l.text.strip()
                    size = Counter(w.size for w in l.words).most_common(1)[0][0]
                    if not on:
                        on = (start0 if c == 0 else start1) in t
                        continue
                    if size not in (10, 11, 12) or re.fullmatch(r'[\d\W]*', t) or 'ОДЛИКОВА' in t \
                            or re.search(r'ВЛАДИ|НИК ?ОЛА В', t) or 'Носиоци Партизанске' in t:
                        continue
                    t = re.sub(r'^[^\w(„]+(?=[а-яђјљњћџ])', '', t)            # a line's smudge: "“ ланци", "—* рац"
                    out.append((title, page, t))
    return out


def join(lines: list[str]) -> str:
    out = ''
    for t in lines:
        if out.endswith(('-', '–', '—')) and t[:1].islower():
            out = out[:-1] + t
        else:
            out += (' ' if out else '') + t
    return out


def main():
    V.corpus()
    book = load(BOOK)
    lines = stream(book)
    # the biographies: split the text of each list at its headings
    bios = []
    for title in (LIST_HERO, LIST_SPOM):
        part = [(p, t) for ti, p, t in lines if ti == title]
        text, pages = '', []
        for p, t in part:
            pages.append((len(text), p))
            text = join([text, t]) if text else t
        heads = list(HEAD.finditer(text))
        for k, m in enumerate(heads):
            end = heads[k + 1].start() if k + 1 < len(heads) else len(text)
            page = max((p for at, p in pages if at <= m.start()), default=pages[0][1])
            bios.append((title, page, m, text[m.end():end].strip(' ,.')))
    entries, seen = [], {}
    for title, page, m, rest in bios:
        last = '-'.join(V.name_word(caps_word(x)) for x in re.split(r'\s?[–-]\s?', m.group('last')))
        given = V.given_word(caps_word(m.group('given')))
        init = m.group('init') or ''
        init = {'T)': 'Đ', 'Т)': 'Đ', 'Њ': 'Lj'}.get(init) or (L.latin(init) if init else '')
        born, died = m.group('born'), m.group('died') or ''
        info_rest = re.sub(r'\brođen(a?)je u\b', r'rođen\1 je u', read(rest).replace(' jeu ', ' je u '))
        head = ' '.join(x for x in (last.upper(), f'{init.upper()}.' if init else '', given.upper(),
                                    V.latin(m.group('nick') or '')) if x) \
            + f" ({born}–{died})"
        info = f'{title}: {head}, {info_rest}'
        key = (last, given)
        if key in seen:                                         # (Šišković Radmila: a hero and a holder)
            e = seen[key]
            e['additional_info'] += ' ' + info
            print('  in both lists:', last, given)
            continue
        fell = bool(died and died <= '1945') and 'Vidi odrednicu' not in info_rest[:40]   # (a holder who died in
        # the war died of it; Cokić Milosav's "Vidi odrednicu: Nosioci Ordena Karađorđeve zvezde" tells nothing)
        d = V.death(info_rest) if fell else {}
        if d.get('year') and d['year'] != died:
            d = {}
        kind = ('nestao' if re.search(r'izgubio mu se trag|\bnesta', info_rest) else
                'ubijen' if re.search(r'[Ss]trelj|[Zz]aklal|[Uu]bi[jo]|[Oo]bes|[Ll]ikvid', info_rest)
                and not re.search(r'[Pp]ogin|[Pp]ogib|podlegao', info_rest) else
                'umro' if re.search(r'\b[Uu]mr[loea]|nije vratio', info_rest)
                and not re.search(r'[Pp]ogin|[Pp]ogib|podlegao|[Ss]mrtno ranjen', info_rest) else 'poginuo') if fell else ''
        role = V.role(info_rest)
        role = None if role is None else 'activist' if role == 'activist' else 'participant'
        place = re.search(r"\b[Rr]ođen[a]?\s*(?:je\s*)?'?u\s+(?:selu\s+|mestu\s+)?"
                          r"((?:[A-ZČĆŽŠĐ][a-zčćžšđ]+\s+)?[A-ZČĆŽŠĐ][a-zčćžšđ]+)", info_rest)
        born_in = place.group(1) if place else ''
        if born_in in AREA:
            born_in += ', ' + AREA[born_in]
        nick = V.latin(m.group('nick')) if m.group('nick') else ''
        p = {'last': last, 'father': init, 'given': given, 'nick': nick}
        e = L.entry(f'{PREFIX}{len(entries) + 1:06d}', p, book=book, page=page, offset=OFFSET, title=TITLE,
                    list_title=title, born_in=born_in, info=info, birth=born, death_year=d.get('year') or died,
                    death_place=d.get('place', ''), fell=fell, survived=not died or died > '1945', role=role,
                    units=V.units_of(info_rest), death_type=kind)
        if d.get('date'):
            e['death_date'] = d['date']
        entries.append(e)
        seen[key] = e
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, Counter(e.get('role') or 'fighter' for e in entries),
          sum(1 for e in entries if e['death_year']), 'fell')
    for e in entries:
        print(f"  {e['soldier_id'][-3:]} {e['name']} {e['birth_year']}-{e['death_year']} [{e['born_in']}] "
              f"{e.get('role') or ''} {e['units']} {e.get('death_place', '')} | {e['additional_info'][len(e['list']) + 2:][:90]}")


if __name__ == '__main__':
    main()
