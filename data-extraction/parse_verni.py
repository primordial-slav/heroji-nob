"""
*Верни отаџбини и позиву: Активне старешине Југословенске војске у Народноослободилачком рату* (Иван Матовић;
Poreklo library, doc 00010144), a book across units. Its fifth part, "Погинули на ратним задацима" (scan pp. 179-201,
book pp. 177-199): 135 officers and NCOs of the prewar army who died in the war, the names in capitals, a short bio
each: "БЕГОВИЋ МИЛОШ Новак (1910), наредник ЈВ. Са групом антифашиста избегао из окупираног Београда, па ратовао на
југу Србије у саставу Расинског, Топличког и Јабланичког одреда. Погинуо у Црној Трави 1944, на дужности команданта
Војног курса." Then the author's supplement: the prewar officers and NCOs of today's Podgorica municipality who fell
in the NOVJ, a name and a year each: "БОГОЈЕВИЋ М. НИКОЛА (1909)".

The OCR reads Ћ as Б, Љ as Њ, Л as П and Е or Р as В in the capitals (read as the site's names know them best).
Who never fought in the liberation war is not taken (the mixed lists' rule): the pilots and officers killed in the
April war of 1941 and the men who died in the prisoner-of-war camps; two prisoners the bio names the movement's men in
the camps (one chose the NOB and was tortured for it, one was among the organizers of the resistance and joined the
JA in 1945) are activists.

Output: data-extraction/poreklo/verni-entries.json (IDs 9148xxxxxx: the bios from 1, the nine split off a bio before
them (GLUED) from 87, the supplement from 501).
Usage: python data-extraction/parse_verni.py [--sample N]
"""
from __future__ import annotations

import json
import random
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

BOOK = 'verni.json'
OUT = HERE / 'poreklo' / 'verni-entries.json'
PREFIX = '9148'
OFFSET = 2
TITLE = 'Verni otadžbini i pozivu: Aktivne starešine Jugoslovenske vojske u Narodnooslobodilačkom ratu'
LIST = 'Poginuli na ratnim zadacima'
SUPP = 'Starešine JV rodom sa teritorije današnje opštine Podgorica poginule na ratnim dužnostima'
CU, CL = 'А-ЯЂЈЉЊЋЏ', 'а-яђјљњћџ'
CAPS = rf'[{CU}][{CU} ]*[{CU}]'
START = re.compile(rf'^>?\s*[{CU}]{{3,}}(?:[–-][{CU}]{{3,}})?\s+(?:[{CU}{CL}]\.\s*)?[{CU}]{{2,}}\b(?![а-я])')
SKIP = re.compile(r'Иван МА ?ТОВИ|ПОГИНУЛИ НА РАТНИМ|ВЕРНИ ОТАЏБИНИ|^Део Пети')
PERSON = re.compile(rf'^>?\s*(?P<last>[{CU}]{{3,}}(?:[–-][{CU}]{{3,}})?)\s+(?:(?P<init>[{CU}{CL}])\.\s*)?'
                    rf'(?P<given>[{CU}]{{2,}}(?:\s+[{CU}]{{2,}})?)(?:\s+(?P<father>[{CU}][{CL}]+))?\s*'
                    rf'(?:\((?P<born>\d{{4}})\))?\s*,?\s*(?P<rest>.*)$')
APRIL_ONLY = re.compile(r'[Аа]прилском рату|априла 1941|logor|логор|заробљени|заробљен|^РАДОВИБ ДУШАН')
# (Radović Dušan "погинуо 11. априла" at Topola against the German tanks: the April war, its year unprinted)
# prisoners of war the bio names the movement's men in the camps (chose the NOB; among the resistance's organizers)
CAMP_ACTIVISTS = ('МИЛОВИБ МИЛИБ', 'МИЛОШЕВИБ МОМЧИПО')
# (whole words: not the "НОВ" of ИВАНОВИЋ, the "бригадни генерал" or the prewar army's divisions and staffs, "Зетске
# дивизије", "Штабу Друге групе армија": Bećir Jovo, killed in Jasenovac; Ivanović V. Radomir, fallen at Skadar in April 1941)
FOUGHT = re.compile(r'\bНО[РВП]\b|\bНОВЈ\b|партизан|одред|бригад(?!н)|устан|Устан|батаљон|корпус|илегал')
# bios that begin inside the one before, their capitals set by the OCR in Latin letters and apostrophes, so that no
# line starts with them (2026-11-27: read off the page): each one is split off and numbered after the last bio
GLUED = (('BEBI/IP JOBO (1870)', 'БЕЋИР ЈОВО (1870)'), ('HOBI/IT) МИЛАН (1911)', 'НОВИЋ МИЛАН (1911)'),
         ('БУЛАЈИБ Ј ОШАН (1894)', 'БУЛАЈИЋ ЈОШАН (1894)'), ('ИВАНОВИТт B. РАДОМИР (1919)', 'ИВАНОВИЋ В. РАДОМИР (1919)'),
         ("ПЕРОВИ'В РИСГ О (1880)", 'ПЕРОВИЋ РИСТО (1880)'), ("РАДУНОВИ'Б МИЛО (1903)", 'РАДУНОВИЋ МИЛО (1903)'),
         ('РАИЧЕВИБ Ј ОВАН (1885)', 'РАИЧЕВИЋ ЈОВАН (1885)'), ('РАОСАВЊЕВИБ "HYPO (1886)', 'РАОСАВЉЕВИЋ ЂУРО (1886)'),
         ("ТОМОВИ'Б МИЛИВОЈЕ (1911)", 'ТОМОВИЋ МИЛИВОЈЕ (1911)'))


def variant(w: str, part: str) -> str:
    """the reading of a word the OCR set with В for Е and П for Л that the site's names know best ("ПВТРОВИЋ")"""
    import itertools
    import parse_trebinjci_pali as T
    spots = [i for i, c in enumerate(w) if c in 'ВП']
    if not spots or len(spots) > 6:
        return w
    table = T._names if part == 'last' else T._given
    best = (table[latin(w.upper())], 1, w)
    for combo in itertools.product((0, 1, 2), repeat=len(spots)):
        v = list(w)
        for i, on in zip(spots, combo):
            if on:
                v[i] = ('Е' if on == 1 else 'Р') if w[i] == 'В' else 'Л'
        v = ''.join(v)
        best = max(best, (table[latin(v.upper())], 0, v))
    return best[2]


def given(w: str) -> tuple[str, str]:
    w = w.replace('БОРБИЈ Е', 'ЂОРЂИЈЕ').replace('БОРБЕ', 'ЂОРЂЕ').replace('БУРО', 'ЂУРО').replace('ПАЗАР', 'ЛАЗАР')
    parts = [variant(x, 'first') for x in w.split()]
    return V.given_word(parts[0].capitalize()), (V.given_word(parts[1].capitalize()) if len(parts) > 1 else '')


def main():
    V.corpus()
    book = load(BOOK)
    bios = B.paragraphs(book, range(180, 203), START, end='Ево тог', skip=SKIP, any_line=True)
    glued = []
    for r in bios:
        for raw, name in GLUED:
            at = r['text'].find(raw)
            if at > 0:
                glued.append({'page': r['page'], 'text': name + r['text'][at + len(raw):]})
                r['text'] = r['text'][:at].rstrip()
    if len(glued) != len(GLUED):
        sys.exit(f'GLUED: found {len(glued)} of {len(GLUED)}')
    bios += glued
    supp = []
    on = False
    for p in range(202, 204):                       # the supplement: one name a line, the OCR's case at random
        for ln in page_lines(book, p)[0]:
            t = ln.text.strip()
            if 'Ево тог' in t:
                on = True
                continue
            if 'Накнадно сам' in t:
                on = False
            m = re.match(r'^(\S{4,})\s+(?:(\S)\.\s*)?(\S+(?:\s\S{1,2}\b)?)\s*\((\d{4})\)\.?$', t)
            if on and m:
                supp.append({'page': p, 'text': f'{m.group(1).upper()} {(m.group(2) or "").upper()}{"." if m.group(2) else ""} '
                                                 f'{m.group(3).upper().replace(" ", "")} ({m.group(4)})'.replace('  ', ' ')})
    entries, counts = [], Counter()
    for lst, items, first in ((LIST, bios, 1), (SUPP, supp, 501)):
        for i, r in enumerate(items, first):
            text = r['text'].lstrip('> ').replace('БОРБИЈ Е', 'ЂОРЂИЈЕ').replace('АРКАДИЈ Е', 'АРКАДИЈЕ').replace('МИЛИЈ А', 'МИЛИЈА')
            m = PERSON.match(text)
            if not m:
                print('UNREAD', r['page'], text[:80])
                continue
            g, nick = given(re.sub(r'(?<=[А-Я])В(?=[А-Я])', 'В', m.group('given')))
            last = V.name_word(variant(re.sub(r'(?:ВИ|И)[БВН]$', lambda x: x.group(0)[:-1] + 'Ћ', m.group('last')), 'last').capitalize())
            p = {'last': last, 'father': latin(m.group('init') or m.group('father') or '').capitalize(),
                 'given': g, 'nick': nick, 'born': m.group('born') or ''}
            rest = m.group('rest')
            role = None
            if lst == LIST and text.startswith(CAMP_ACTIVISTS):
                role = 'activist'
            elif lst == LIST:
                if APRIL_ONLY.search(text) and not FOUGHT.search(rest):
                    counts['out'] += 1
                    continue
                role = B.kind(rest)
                if role == 'out' and FOUGHT.search(rest):
                    role = 'participant'
                if role == 'out':
                    counts['out'] += 1
                    continue
            d = V.death(latin(rest))
            death = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': d.get('place', '') or B.died_at(rest),
                     'type': 'umro' if re.search(r'\bУмро|\bумро', rest) else 'poginuo'}
            if lst == SUPP:
                death = {'type': 'poginuo'}
            name = f"{p['last'].upper()} {p['father'] + '. ' if p['father'] else ''}{p['given'].upper()}"
            info = f'{lst}: {latin(text)}'
            e = B.record(f'{PREFIX}{i:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE, list_title=lst,
                         info=info, death=death, role=role)
            if lst == SUPP:
                e['born_in'] = 'Podgorica'
            entries.append(e)
            counts[(lst[:8], role or 'fighter')] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    if '--sample' in sys.argv:
        random.seed(5)
        for e in random.sample(entries, min(int(sys.argv[sys.argv.index('--sample') + 1]), len(entries))):
            print(f"  {e['name']} {e['birth_year']} {e.get('role', '')} † {e['death_year']} {e.get('death_place', '')!r} "
                  f"{e['units']} | {e['additional_info'][28:140]}")


if __name__ == '__main__':
    main()
