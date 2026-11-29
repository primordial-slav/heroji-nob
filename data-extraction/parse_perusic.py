"""
*Геноцид над српским народом среза Перушић (Лика) 1941-1945. и 1991.-?* (Дане Ластавица; Poreklo library, doc
00000467), a book across units. Its register of the Serbs of the Kosinj općina killed in the war is mostly civilians;
taken here are its fighters:

    "б) Погинули као припадници Народноослободилачког покрета (партизани) 1941–1945." (scan pp. 576-594, book pp.
    572-590), by village (Дубоки, Студенци, Крш-Градина, Млаква, Доцина Драга, Липово Поље), a bio each:
    "1. БОРЧИЋ Николе МИЛАН, р. 15.1.1902. у Дубоком. Србин. земљорадник. Ступио у НОВ 1942. године. Погинуо 1943.
    као борац Прве бригаде 6. дивизије у борби против четника у Широкој Кули.";
    "VIII. Погинули борци НОВ и ПОЈ у Косињу 1941–1945. рођени ван Косиња" (scan pp. 614-616), fighters of other
    places killed in Kosinj, in the same shape.

The register's surnames are set in capitals, which the OCR often garbles ("БОРЧИТт", "SOBI/1171" for БОБИЋ,
"REMI/IT!" for ЛЕМИЋ): `surname` reads the -ИЋ the scan spoils, and a surname it can't read is taken from the
village's surnames by the list's alphabetical order (the neighbours in the list) and by the letters' look. The
victims of the register, the Royal army's soldiers and the Chetniks are not taken. Each page's footnotes are cut off.

Output: data-extraction/poreklo/perusic-entries.json (IDs 9139xxxxxx in the book's order).
Usage: python data-extraction/parse_perusic.py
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
from poreklo_text import load, page_lines  # noqa: E402

BOOK = 'perusic.json'
OUT = HERE / 'poreklo' / 'perusic-entries.json'
PREFIX = '9139'
OFFSET = 4
TITLE = 'Genocid nad srpskim narodom sreza Perušić (Lika) 1941-1945. i 1991.-?'
PARTISANS = 'Poginuli kao pripadnici Narodnooslobodilačkog pokreta (partizani) 1941–1945.'
ELSEWHERE = 'Poginuli borci NOV i POJ u Kosinju 1941–1945. rođeni van Kosinja'
CU, CL = L.CU, L.CL
ENDING = re.compile(r"(?:ИТт|ИТ1|ИТ:|ИТ\]|ИТ\}|ИТ!|ИТЈ|ИТЗ|И'ћ|И'Б|И'Н|ИТл|ИБ|ИН|ИЋ|Иђ|ИT\)|ИТ\)|И“|ИТ|Ић|И'Ћ|ИТ\]\]|И'|ИЂ)$")
LOOK = str.maketrans({'A': 'А', 'B': 'В', 'C': 'С', 'E': 'Е', 'H': 'Н', 'I': 'И', 'J': 'Ј', 'K': 'К', 'M': 'М', 'O': 'О',
                      'P': 'Р', 'T': 'Т', 'X': 'Х', 'Y': 'У', 'S': 'Б', 'F': 'Г', 'R': 'Л', 'N': 'И', 'U': 'Ш', 'L': 'Л'})
HEAD = re.compile(rf"^(?:[.ш]?\s*\d{{1,3}}\s*\.\s*|[.ш]\s+)?(\S+(?:\s\([^)]*\))?)\s+(?:([{CU}'\"][{CL}·]+|[A-Z][a-z]+)\s+)?"
                  rf"([{CU}'\"„.][{CU}'\"„.ћ]+(?:\s?[–—_·-]+\s?[{CU}ћ'.]+)?)[.,\"“'\s\d]*?\s?(?:р\.|p\.|рођена?)\s*(.*)$")
# the capitals the scan spoiled past the rules, read by the village's families and the list's order (Bobić Trifuna
# Milan's sister and brother in Studenci, the Bobići of Mlakva; Brujić between Borčić and Glumičić; Lemić of Krš; Radović
# among the Radovići; Rastović between Rapajić and Stanković, born in Gornji Srb)
READ = {'SOBI/1171': 'Bobić', 'вовит←лвви': 'Bobić', 'BPS/MTI': 'Brujić', 'BPS/MT]': 'Brujić', 'FJIYMWII/IT)': 'Glumičić',
        "FJ'IEIU/IT]": 'Glumičić', '“NMI/1111411': 'Glumičić', 'PAILOBI/m': 'Radović', 'пвшновив': 'Pejinović',
        "РАС'ГОВИБ": 'Rastović', 'REMI/IT!': 'Lemić', 'REMI/[TI': 'Lemić', 'REMI/1171': 'Lemić', 'REMI/IT]': 'Lemić',
        "ПАвловита": 'Pavlović', "БУРСА'ћ": 'Bursać', 'BAH/[HAK': 'Varićak'}
KEEP = {'ЧУДИТ]': 'Čudić'}                 # a Lika surname the site's names would read as Čulić
UNREAD = {'MERI/11:1'}                       # (section VIII, one man a surname: no neighbours to read it by)
FOOT = re.compile(r"^(?:[“\"'`‘’]?\s?\d{1,3}\s|[“\"']\d|[–—·←]\s|' За|Књига|Зборник|— |– )")


def surname(token):
    """the register's capitals as the site writes the surname, or '' where the scan spoiled them past reading"""
    t = token.replace('ћ', 'Ћ').strip(".,'\"“ ")
    t = re.sub(r'\s*\(.*\)$', '', t)
    if token in KEEP:
        return KEEP[token]
    if token in READ:
        return READ[token]
    if t in KEEP:
        return KEEP[t]
    t = t.replace('ТЈ', 'Ћ').replace('ТЗ', 'Ћ')
    t2 = ENDING.sub('ИЋ', t)
    if re.fullmatch(rf'[{CU}]+', t2):
        return V.name_word(t2)
    return ''


def look(token):
    return re.sub(r'[^А-ЯЂЈЉЊЋЏ]', '', token.upper().translate(LOOK).replace('Ћ', 'Ћ'))


def guess(token, before, after, pool):
    """a spoiled surname: the village's surname that sits between its neighbours in the list's order and looks most
    like the scan's letters"""
    import difflib
    from record_sources import fold
    lo, hi = fold(before or 'a'), fold(after or 'zzzz')
    cands = [s for s in pool if lo <= fold(s) <= hi] or list(pool)
    if before and after and before == after:
        return before
    shape = look(token)
    return max(cands, key=lambda s: difflib.SequenceMatcher(None, shape, look(V.name_word(s).upper()) if False else
                                                            re.sub(r'[^А-Я]', '', s.upper().translate(str.maketrans('ČĆŽŠĐ', 'ЧЋЖШЂ')))).ratio()) if cands else ''


def lines_of(book, pages):
    """each page's text lines down to its footnotes, with the page"""
    out = []
    for p in pages:
        ls = page_lines(book, p)[0]
        if not ls:
            continue
        for l in ls:
            t = l.text.strip()
            if re.fullmatch(r'\d{1,3}', t) or t.startswith(('Снимак', 'Слика')):
                continue
            if FOOT.match(t) and not re.search(r'\bр\.\s*\d', t[:60]):
                break
            out.append((p, t))
    return out


def read_section(book, pages, start, stop, title):
    raw, village, on = [], '', start is None
    for p, t in lines_of(book, pages):
        if start and start in t:
            on = True
            continue
        if stop and stop in t:
            break
        if not on:
            continue
        vm = re.match(r'^\d\.\s*Село\s+(.+)$', t) or re.match(r'^\d\.\s*Села?\s+(.+)$', t)
        if vm:
            village = re.sub(r'\s*[–-]\s*', '–', vm.group(1).strip()).replace('ПОЊЕ', 'ПОЉЕ')
            continue
        m = HEAD.match(t)
        if m and re.search(r'\d', m.group(4)[:12] or ''):
            raw.append({'page': p, 'village': village, 'token': m.group(1), 'father': m.group(2) or '',
                        'given': re.sub(r'\.\S+$', '', m.group(3)), 'text': ['р. ' + m.group(4)], 'title': title})
        elif raw:
            raw[-1]['text'].append(t)
    return raw


def main():
    V.corpus()
    book = load(BOOK)
    raw = read_section(book, range(576, 595), None, 'в) ПОГИНУЛИ', PARTISANS) + \
        read_section(book, range(614, 617), 'VIII.', 'ПОГИНУЛИ У КОСИЊУ КАО ЧЕТНИЦИ', ELSEWHERE)
    # the surnames the register prints readably, per village, for the spoiled ones
    raw = [r for r in raw if r['token'] not in UNREAD]
    for r in raw:
        r['last'] = surname(r['token'])
    pool = Counter(r['last'] for r in raw if r['last'])
    for i, r in enumerate(raw):
        if r['last']:
            continue
        before = next((x['last'] for x in reversed(raw[:i]) if x['last'] and x['village'] == r['village']), '')
        after = next((x['last'] for x in raw[i + 1:] if x['last'] and x['village'] == r['village']), '')
        village_pool = {x['last'] for x in raw if x['last'] and x['village'] == r['village']} or set(pool)
        r['last'] = guess(r['token'], before, after, village_pool)
        r['guessed'] = True
    entries, counts = [], Counter()
    for r in raw:
        given, _, nick = re.sub(r'[\"„“\']', '', r['given'].split('.')[0] if re.search(r'\.[^ ]', r['given']) else r['given']).partition('–') if '–' in r['given'] else \
            (re.sub(r'[\"„“\'.]', '', r['given']), '', '')
        given = re.split(r'\s?[—_·-]+\s?', given)[0].split('.')[0]
        nick = nick or (re.split(r'\s?[—_·-]+\s?', re.sub(r'[\"„“\'.]', '', r['given'])) + [''])[1]
        father = L.read(r['father']).strip("'\"") if r['father'] else ''
        p = {'last': r['last'], 'father': father[:1].upper() + father[1:],
             'given': V.given_word(given.replace('ћ', 'Ћ').strip().title()), 'nick': V.given_word(nick.strip().title()) if nick.strip() else ''}
        info = L.read(V.unhyphen(re.sub(r'\b(1[89]\d) (\d)\b', r'\1\2', ' '.join(r['text']))))
        info = re.sub(r'^r\.\s*', 'r. ', info)
        born = re.search(r'\b(1[89]\d\d)\b', info[:40])
        where = re.search(r'(?:\d{4}\.?\s*(?:g\.\s*)?(?:u|na|y)\s+)([A-ZČĆŽŠĐ][\w–-]+(?:\s[A-ZČĆŽŠĐ][\w–-]+)?)', info[:80])
        d = V.death(info)
        fell = not re.search(r'preživ|umro 19[5-9]', info)
        kind = 'umro' if re.search(r'\b(?:umro|umrla)\b', info) and not re.search(r'poginu', info) else 'poginuo'
        nick_t = f" – {p['nick']}" if p['nick'] else ''
        line = f"{r['title']}{', ' + L.read(r['village'].title()) if r['village'] else ''}: {p['last']} {p['father']} {p['given']}{nick_t}, {info}"
        if re.fullmatch(r'[IVX]+', d.get('place', '')):
            d['place'] = ''
        twin = next((x for x in entries if (x['last_name'], x['first_name'], x['birth_year']) == (p['last'], p['given'], born.group(1) if born else '')), None)
        if twin:                          # (a photo's caption repeats her entry: Radović Steve Sofija)
            twin['fathers_name'] = twin['fathers_name'] or p['father']
            continue
        e = L.entry(f'{PREFIX}{len(entries) + 1:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                    list_title=r['title'], born_in=(where.group(1) if where else ''), info=line,
                    birth=born.group(1) if born else '', death_year=d.get('year', ''), death_place=d.get('place', ''),
                    fell=fell, death_type=kind, units=V.units_of(info))
        if d.get('date'):
            e['death_date'] = d['date']
        entries.append(e)
        counts['guessed surname' if r.get('guessed') else 'read'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e, r in zip(entries, raw):
        flag = '?' if r.get('guessed') else ' '
        print(f"  {e['soldier_id']} {flag} {e['name']} [{r['token'][:14]}] | {e['birth_year']} {e['born_in']} | {e['death_year']} {e.get('death_place', '')} | {e['units']}")


if __name__ == '__main__':
    main()
