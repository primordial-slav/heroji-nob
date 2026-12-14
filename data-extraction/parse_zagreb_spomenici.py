"""
*Spomenici i spomen-obilježja radničkog pokreta i narodne revolucije u Zagrebu* (Regionalni zavod za zaštitu spomenika
kulture u Zagrebu, ed. prof. Branko Lučić, March 1981; znaci.org 00003/679.pdf, a typescript inventory of 537 PDF pages): a
card for each plaque, bust and monument of the city, with the text of each and, after it, its photograph. The site's PDF
(website/public/pdfs/zagreb-spomenici-revolucije.pdf) holds the two title pages and the 130 pages that name people.

In, the names on 110 memorials: the fallen of the factories, schools, faculties, sports clubs and villages of the city, the
illegal workers on the plaques where they lived, worked or were killed, the printers, journalists and teachers. The names,
typed from the page images (the typescript's own text layer and the OCR only helped to place them), stand with their boxes
in data-extraction/znaci/zagreb-spomenici-revolucije-names.json: `memorials` (number, title, and the names page by page: as
typed, what the memorial or its card says of the man, the person's name where this memorial spells it another way, the boxes) and
`same_as` (the person -> his entries in other books, read by hand where no unit's record holds them, 2026-12-13).

One person is one entry, at the first memorial that names him ("Kranjčec Farael" of Ciglenica's plaque is Kranjčec Rafael of
two others), with what every memorial says of him. Each list is one of four kinds:
  f  fallen fighters;
  a  people of the movement (the party's and the SKOJ's, the illegal presses): role 'activist';
  p  people who gave their lives for freedom, the memorial not telling how: role 'participant';
  r  fighters and victims of terror together, or hostages: a reference only (`reference_only`, the user's decision of
     2026-11-27 for Trajkovski's memorials): no record of their own unless another memorial or book tells who they were.
A person of several memorials is what the most telling one says, in that order.

Output: data-extraction/znaci/zagreb-spomenici-revolucije-entries.json (IDs 9208MMMNNN: the memorial and the name's place).
Usage: python data-extraction/parse_zagreb_spomenici.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
BOOK = 'zagreb-spomenici-revolucije'
NAMES = HERE / 'znaci' / f'{BOOK}-names.json'
OUT = HERE / 'znaci' / f'{BOOK}-entries.json'
PREFIX = '9208'

WITH_FATHERS = {69, 70, 78, 79}                              # the schools' plaques: "Starešina Petra Zvonko"
MONTHS = 'I II III IV V VI VII VIII IX X XI XII'.split()
# what a whole memorial says of its people's death: kind, day or year, place
DEATHS = {11: ('streljan', '1943-12-07', 'Lukšić Selo, Zagreb'), 12: ('ubijen', '1944-10-28', 'Čulinec, Zagreb'),
          18: ('ubijen', '1945-01-31', 'Žitnjak, Zagreb'), 19: ('ubijen', '1945', 'Radnička cesta, Zagreb'),
          44: ('ubijen', '', ''), 45: ('ubijen', '', ''), 46: ('ubijen', '', ''), 63: ('ubijen', '', ''), 80: ('streljan', '', 'Zagreb'), 86: ('ubijen', '', ''), 92: ('ubijen', '1945-02-10', 'Remetinec, Zagreb'),
          109: ('ubijen', '', '')}
# the places of death the memorials' words name, in the nominative
PLACES = {'u Žumberku': 'Žumberak', 'u Maksimiru': 'Maksimir, Zagreb', 'u Dotršćini': 'Dotrščina, Zagreb', 'u Oborovu': 'Oborovo',
          'na Kalniku': 'Kalnik', 'u logoru Jasenovac': 'Jasenovac', 'u Jasenovcu': 'Jasenovac', 'u Međimurju': 'Međimurje',
          'na Papuku': 'Papuk', 'kod Zagreba': 'kod Zagreba', 'u logoru Lepoglava': 'Lepoglava', 'u Staroj Gradiški': 'Stara Gradiška',
          'na Petrovoj gori': 'Petrova gora', 'u Zagrebu 28. X 1944': 'Zagreb'}
# the places of birth, printed in the locative
BORN = {'Koprivnici': 'Koprivnica', 'Ratkovcu': 'Ratkovac', 'Đakovu': 'Đakovo', 'Gospiću': 'Gospić', 'Odri': 'Odra', 'Sisku': 'Sisak',
        'Ostrovici': 'Ostrovica', 'Srbu': 'Srb', 'Sjeničaku': 'Sjeničak', 'Stazi': 'Staza', 'Vrbovcu': 'Vrbovec'}
KILLED = [(r'strijeljana?\b', 'streljan'), (r'obješena?\b|na vješalima|ubijena?\b|zvjerski ubijen', 'ubijen'), (r'umro\b', 'umro'),
          (r'poginu(?:o|la)\b|\bpao\b|dao svoj život', 'poginuo')]
DAY = r'(?:(\d{1,2})\. ?([IVX]+) ?)?(\d{4})'
# whose words the rules above would misread
DIED = {'Markovac Josip': ('streljan', '', ''), 'Gredelj Janko': ('ubijen', '1941', 'Zagreb'),
        'Hvala Jaroslav': ('streljan', '', 'Maksimir, Zagreb'), 'Kroflin Rudolf': ('umro', '1941', 'Zagreb'),
        'Jeđut Vinko': ('poginuo', '1944', 'Kalnik'), 'Badel Marijan': ('poginuo', '1944', ''),
        'Golub Zorislav': ('umro', '1945', ''), 'Prišlin Vlado': ('poginuo', '1944', 'Oborovo'),
        'Baković Rajka': ('ubijen', '1941', 'Zagreb'), 'Baković Zdenka': ('ubijen', '1941', 'Zagreb'),
        'Letinčić Mirko': ('poginuo', '', 'Vrapče, Zagreb'), 'Rukavina Leo': ('poginuo', '1941', 'Žumberak')}
# the plaque of the first radio station names the three brothers in whose flat it stood, two of them also on the plaques of
# the dead; of Đuro it says nothing more
FATE_UNSTATED = {'Engel Đuro'}
# surname, father, given name, where a name of three words is neither the schools' form nor surname and given name
PARTS = {'Klein Schönauer Felice': ('Klein Schönauer', '', 'Felice'), 'Pavić Jošt Marica': ('Pavić Jošt', '', 'Marica'),
         'Tatalović Tomić Mitar': ('Tatalović Tomić', '', 'Mitar'), 'Cerjan Uroić Ljubica': ('Cerjan Uroić', '', 'Ljubica'),
         'Geršić Silva Marija': ('Geršić', '', 'Silva Marija'), 'Martinović Mile Ninkov': ('Martinović', 'Ninko', 'Mile'),
         'Šakić Jovanka Mićuna': ('Šakić', 'Mićun', 'Jovanka'), 'Morić Katan Levy': ('Katan Levy', '', 'Morić'),
         'Samuel Jakob Gaon': ('Gaon', '', 'Samuel Jakob')}
# not of the movement, though the memorial names him with its fallen: Mihovil Pavlek Miškina, the peasant writer, killed in
# Jasenovac in 1942
PARTICIPANT = {'Pavlek Miškina'}


def iso(d: str | None, m: str | None, y: str) -> str:
    return f'{y}-{MONTHS.index(m) + 1:02d}-{int(d):02d}' if d else y


def parts(who: str, memorial: int) -> tuple[str, str, str]:
    """surname, father, given name"""
    w = who.split()
    if who in PARTS:
        return PARTS[who]
    if len(w) == 3:
        assert memorial in WITH_FATHERS, (memorial, who)
        return w[0], w[1], w[2]
    assert len(w) == 2, who
    return w[0], '', w[1]


def facts(who: str, more: str) -> dict:
    """What the memorial's words give for the fields: birth and death"""
    out = {}
    m = re.fullmatch(r'(\d+)\. ([IVX]+) (\d{4})\. – (\d+)\. ([IVX]+) (\d{4})\.', more)       # Mala Mlaka's plaque
    if m:
        return {'birth_year': m[3], 'birth_date': iso(*m.groups()[:3]), 'death_type': 'poginuo', 'death_date': iso(*m.groups()[3:])}
    m = re.fullmatch(r'(\d{4})–(\d{4})\., iz (\S+)', more)
    if m:
        return {'birth_year': m[1], 'death_date': m[2], 'born_in': 'Praputnjak'}
    m = re.search(rf'\bro(?:đen|đena|đ\.) {DAY}\.?,?(?: (?:u )?([A-ZČĆŽŠĐ]\w+))?', more)
    if m:
        out['birth_year'] = m[3]
        if m[1]:
            out['birth_date'] = iso(m[1], m[2], m[3])
        if m[4]:
            out['born_in'] = BORN.get(m[4], m[4])
    if who in DIED:
        kind, day, place = DIED[who]
        return dict(out, **{k: v for k, v in (('death_type', kind), ('death_date', day), ('death_place', place)) if v})
    for pattern, kind in KILLED:
        k = re.search(pattern, more)
        if k:
            out['death_type'] = kind
            # (the year nearest the word, never one that says since when: "član KPJ od 1928., strijeljan u Dotršćini")
            days = [x for x in re.finditer(DAY, more) if not re.search(r'(?:\bod|rođen|rođena|rođ\.) $', more[:x.start()])
                    and not (m and x.start() < m.end())]
            day = min(days, key=lambda x: abs(x.start() - k.start()), default=None)
            if day:
                out['death_date'] = iso(*day.groups())
            place = next((v for p, v in PLACES.items() if p in more), '')
            if place:
                out['death_place'] = place
            break
    return out


def main() -> None:
    book = json.loads(NAMES.read_text(encoding='utf-8'))
    people: dict[str, dict] = {}
    for m in book['memorials']:
        k = 0
        for lst in m['lists']:
            for printed, more, who, boxes in lst['names']:
                k += 1
                nick = re.search(r' „(.+?)“', printed)
                name = re.sub(r' „.+?“', '', printed)
                who = who or name
                # the village's memorials name a father: "Starešina Petra Zvonko"
                last, father, given = parts(who, m['no'])
                e = people.get(who)
                if e is None:
                    e = people[who] = {
                        'soldier_id': f"{PREFIX}{m['no']:03d}{k:03d}", 'name': who, 'last_name': last, 'also': [], 'first_name': given,
                        'nick': '', 'fathers_name': father, 'birth_year': '', 'born_in': '', 'death_year': '', 'death_type': '',
                        'units': [], 'additional_info': '', 'list': m['title'], 'pdf_file': f'{BOOK}.pdf', 'pdf_page': lst['page'],
                        'pdf_x': boxes[0][0], 'pdf_y': boxes[0][1], 'pdf_x_end': max(b[2] for b in boxes), 'pdf_y_end': boxes[-1][3],
                        '_kinds': []}
                    if len(boxes) > 1:
                        e['pdf_x'] = min(b[0] for b in boxes)
                        e['pdf_rects'] = boxes
                other = name.split()[0]                  # (a surname this memorial spells another way)
                if who != name and other != last and not last.startswith(other) and other not in e['also']:
                    e['also'].append(other)              # "Stöger" of Šteger, "Cerovac" of Gerovac
                e['nick'] = e['nick'] or (nick[1] if nick else '')
                e['_kinds'].append(lst['kind'])
                told = facts(who, more)
                if not told.get('death_type') and m['no'] in DEATHS:
                    told.update({a: b for a, b in zip(('death_type', 'death_date', 'death_place'), DEATHS[m['no']]) if b})
                for a, b in told.items():
                    e[a] = e.get(a) or b
                line, where = printed + (', ' + more if more else ''), f"Zagreb, {m['title']}"
                # the man before the memorial where it gives the day he was born (extract_life_events.born_phrase reads
                # the first words of an entry only)
                text = f"{line.rstrip('.')}. {where}." if told.get('birth_date') else f"{where}: {line}"
                e['additional_info'] += (' ' if e['additional_info'] else '') + text + ('' if text.endswith('.') else '.')
    entries = list(people.values())
    for e in entries:
        kinds = set(e.pop('_kinds'))
        e['death_year'] = (e.get('death_date') or '')[:4]
        if re.fullmatch(r'\d{4}', e.get('death_date') or ''):
            e.pop('death_date')                          # the year alone
        if e['name'] in PARTICIPANT:
            e['role'] = 'participant'
        elif 'f' not in kinds:
            if 'a' in kinds:
                e['role'] = 'activist'
            elif 'p' in kinds:
                e['role'] = 'participant'
            else:
                e['reference_only'] = 'mixed'
        if e['name'] in FATE_UNSTATED:
            e['fate_unstated'] = True
        if e['name'] in book['same_as']:
            same = book['same_as'][e['name']]
            e['same_as'] = same[0] if len(same) == 1 else same
    ids = Counter(e['soldier_id'] for e in entries)
    assert max(ids.values()) == 1 and set(book['same_as']) <= set(people)
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'people of', len(book['memorials']), 'memorials;', Counter(e.get('role') or e.get('reference_only') or 'fighter' for e in entries),
          sum(1 for e in entries if e.get('same_as')), 'in another book')


if __name__ == '__main__':
    main()
