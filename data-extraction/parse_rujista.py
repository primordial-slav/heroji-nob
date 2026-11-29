"""
*Рујишта код Зрмање* (Poreklo library, doc 00003307), a book across units, on Rujišta by Gračac. Its lists of the
village's people in the war (scan pp. 104-118, book pp. 103-117), Cyrillic, the surname, a comma, the given name and the
father's possessive ("Јарић, Богдан Тривунов"), most lists in two columns:

    the young of the SKOJ and the pioneers, by the year they were born, 1925-1930 (53; p. 103), and ten of them the
        enemy arrested (p. 105) - activists, unless another list names them fighters;
    "Борци са Рујишта": the 69 the village gave the NOV and the partisan detachments, each with the unit he served in
        longest ("Вук, Обрад Петров – 12. славонски корпус;", pp. 105-107);
    "Деловали су у народној власти", about forty activists of the people's government (p. 107);
    the twelve holders of the spomenica 1941, the eleven fighters of 1941 who fell or died with no spomenica, and five
        rear workers of 1941 with no spomenica (p. 108-109);
    "Погинули у ратним окршајима (23)" (pp. 116-117).

A person in several lists is one record, his entries joined. The households that gave the army food and shelter, the
lone Chetnik of the village, the victims of fascist terror and those who died of typhus or of the war's want are out.

Output: data-extraction/poreklo/rujista-entries.json (IDs 9168xxxxxx, by first appearance).
Usage: python data-extraction/parse_rujista.py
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
import _poreklo_bios as B  # noqa: E402
import _village_books as V  # noqa: E402
from _parser_scaffold import cyrillic_to_latin as latin  # noqa: E402
from poreklo_text import load, page_lines  # noqa: E402

BOOK = 'rujista.json'
OUT = HERE / 'poreklo' / 'rujista-entries.json'
PREFIX = '9168'
OFFSET = 1
TITLE = 'Rujišta kod Zrmanje'
VILLAGE = 'Rujišta, Gračac'
CU, CL = 'А-ЯЂЈЉЊЋЏ', 'а-яђјљњћџ'
W = rf'[{CU}][{CL}]+(?:[–-][{CU}][{CL}]+)?'
POSS = rf'[{CU}][{CL}]+(?:ов|ев|ин|ова|ева|ина|ијев|ијева|ијин|ијина)'
ITEM = re.compile(rf'({W}),?\s+({W})(?:\s+({POSS}))?(?=\s|$|[.;,–-])')
# (title, role, first page, the text that opens it, the text that closes it, one person a line with a note)
LISTS = [
    ('Mladi Rujišćani, članovi SKOJ-a i pionirske organizacije, po godištima', 'activist', 104, 'дајемо по годинама рођења', 'Од ових укупно', False),
    ('Mladi aktivisti koje su četnici, Italijani i Nemci hapsili', 'activist', 106, 'торице таквих активиста', 'Један број их није', False),
    ('Borci sa Rujišta (s jedinicom u kojoj su najduže ratovali)', None, 106, 'уписана је јединица у чијем', 'Деловали су у народној', True),
    ('Delovali su u narodnoj vlasti', 'activist', 108, 'народне власти (10,5%', 'Активно је учествовало', False),
    ('Učesnici rata od 1941. koji su dobili Spomenicu', None, 109, 'Спомен', 'Првоборци без', True),
    ('Prvoborci bez Spomenice, poginuli ili umrli u toku rata', None, 109, 'није додељена', 'Позадинци без', False),
    ('Pozadinci bez Spomenice (radili za NOP od 1941.)', 'activist', 110, 'То су:', 'Истакнутији борци', False),
    ('Poginuli u ratnim okršajima', None, 117, 'гинули су:', 'Жртве фашистичког', True),
]
FIX = [('Тој ага', 'Тојага'), ("'Бука ", 'Ђука '), ("'Буро", 'Ђуро'), ("'Бурђ", 'Ђурђ'), ('Вуро', 'Ђуро'), ('Еуро', 'Ђуро'), ('"Глук–Скела', 'Вук–Скела'),
       ('Каиуша', 'Капуша'), ('Кануша', 'Капуша'), ('Њубица', 'Љубица'), ('J осин', 'Јосин'), ('Ј оса', 'Јоса'), ('Милетииа', 'Милетина'),
       ('Трувунова', 'Тривунова'), ('Јарић Тривуна Бранко', 'Јарић, Бранко Тривунов'), ('Илијии', 'Илијин'), ('Маиин', 'Манин'),
       ("Мрђа, 'Бука", 'Мрђа, Ђука'), ('Тојага Јово', 'Тојага, Јово'), ('Вук–Бакула', 'Вук-Бакула'), ('Вук—Бакула', 'Вук-Бакула')]
VUK = re.compile(r"(?:(?<=\s)|^)['\"]?(?:Бук|ћук|Тлук|Т1ук|Тдук|Глук)(?=[\s,–-])")


def fixed(t: str) -> str:
    for a, b in FIX:
        t = t.replace(a, b)
    t = VUK.sub('Вук', t)
    return re.sub(r'\s+', ' ', t).strip()


def main():
    V.corpus()
    book = load(BOOK)
    people: dict[tuple, dict] = {}
    order = []
    for title, role, first, begin, end, one_a_line in LISTS:
        on = False
        rows: list[list] = []
        for p in range(first, first + 3):
            if str(p) not in book['pages']:
                continue
            for ln in page_lines(book, p)[0]:
                t = fixed(ln.text)
                if not on:
                    if begin in t:
                        on = True
                    continue
                if end in t:
                    on = None
                    break
                if re.fullmatch(r'\d{3}.*TWK|РУЈИШТА \d{3}|\d{4}\. г\S*|192 7\. \S+', t) or re.match(r'^РУЈИШТА', t):
                    continue
                if one_a_line:
                    if ln.x0 < 700 and ITEM.match(t):
                        rows.append([p, t])
                    elif rows:
                        rows[-1][1] = B.mend(rows[-1][1], t)
                else:
                    for m in ITEM.finditer(t):
                        rows.append([p, m.group(0)])
            if on is None:
                break
        for p, t in rows:
            m = ITEM.match(t)
            if not m:
                continue
            last, given, fat = m.group(1), m.group(2), m.group(3) or ''
            note = t[m.end():].strip(' ;.–-·—')
            key = (last, given, fat[:4])
            alt = next((k for k in people if k[0] == last and k[1] == given and (not fat or not k[2] or k[2] == fat[:4])), None)
            key = alt or key
            person = people.get(key)
            if not person:
                person = people[key] = {'page': p, 'parts': [], 'role': role, 'fell': False, 'father': fat, 'units': []}
                order.append(key)
            person['father'] = person['father'] or fat
            person['parts'].append(f"{title}: {latin(last)}, {latin(given)}" + (f" {latin(fat)}" if fat else '') +
                                   (f" – {latin(note)}" if note else ''))
            if role is None:
                person['role'] = None
            if title.startswith(('Prvoborci', 'Poginuli')):
                person['fell'] = True
                person['death_note'] = note
    entries, counts = [], Counter()
    for no, key in enumerate(order, 1):
        person = people[key]
        last, given, _ = key
        rec = {'last': '-'.join(V.name_word(x) for x in re.split('[–-]', last)), 'father': latin(person['father']),
               'given': V.given_word(given), 'nick': '', 'born': ''}
        note = person.get('death_note', '')
        y = re.search(r'(19\d\d)', note)
        death = {'year': y.group(1) if y else '', 'place': B.died_at('погинуо ' + note) if note else '',
                 'type': 'poginuo'} if person['fell'] else None
        info = '. '.join(person['parts']) + '.'
        entries.append(B.record(f'{PREFIX}{no:06d}', rec, book=book, page=person['page'], offset=OFFSET, title=TITLE,
                                list_title=person['parts'][0].split(':')[0], info=info, born_in=VILLAGE, death=death,
                                role=person['role']))
        counts[('fell' if death else 'lived', person['role'] or 'fighter')] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries[::15]:
        print(f"  {e['name']} {e.get('role', '')} † {e['death_year']} {e['units']} | {e['additional_info'][:150]}")


if __name__ == '__main__':
    main()
