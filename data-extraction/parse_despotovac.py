"""
*Банатски Деспотовац* (Poreklo library, doc 00004775), a book across units, on Banatski Despotovac by Zrenjanin, the
village the colonists of 1945/46 from Kupres, Jajce, Donji Vakuf, Livno and the rest of western Bosnia settled. Its list
"Списак: породица са члановима који су колонизирани у Банатски Деспотовац" (scan pp. 395-442), by the municipality and
village each family came from ("КУПРЕС – Благај"), a household a paragraph, Cyrillic: the head with his year of birth,
then his family with their ages, the movement's people marked: "3. Вулета Јово (1907). Жена Грозда (35), син Борис (5),
кћери: ... Син Анђелко, учесник НОР-а од 1943. погинуо 1943. код Купреса."

Every person the list marks a participant of the NOR (with the year he joined) or a holder of the spomenica 1941 is a
record, the household's surname his (a daughter-in-law's own surname the list doesn't give), his birthplace the village
the family came from; an age in brackets is his age at the colonization and gives no year of birth. One marked a victim
of fascist terror is out.

Output: data-extraction/poreklo/despotovac-entries.json (IDs 9169xxxxxx, in the list's order).
Usage: python data-extraction/parse_despotovac.py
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

BOOK = 'despotovac.json'
OUT = HERE / 'poreklo' / 'despotovac-entries.json'
PREFIX = '9169'
OFFSET = 0
TITLE = 'Banatski Despotovac'
LIST = 'Spisak porodica s članovima koje su kolonizovane u Banatski Despotovac'
CU, CL = 'А-ЯЂЈЉЊЋЏ', 'а-яђјљњћџ'
HEAD = re.compile(rf"^(?:[\d(][\dDО)]*[.,]?\s*)?['\"]?(?P<last>[{CU}][{CL}]+(?:[–-][{CU}][{CL}]+)?)\s+(?P<given>['\"]?[{CU}][{CL}]+)\s*\((?P<born>1[89]\d\d)\)")
KIN = re.compile(r'^(?:[Жж]ена|mena|[Сс]ин|СИНОВ|СНПОВ|[Кк]ћ|[Бб]рат|[Сс]естр|[Сс]на|[Уу]ну|[Оо]тац|[Мм]ајка|[Сс]вeк|[Дд]евер|[Зз]ет|[Бб]ратић|[Бб]ратан)')
MARK = (r'(?:учесни\w*\s+НО[РБВ]\S*\s+(?:[Оо]д\s+)?(?P<year>1\d{3})\.?|(?P<spom>[Нн]осилац\s+[„"]?\S*\s*[Пп]артизанске\s+[Сс]по\S*\s*'
        r'(?:[Сс]поменице\s+)?1941\S*))')
PERSON = re.compile(rf"(?P<name>['\"]?[{CU}][{CL}]+(?:\s*[–-]\s*[{CU}][{CL}]+)?)\s*(?:\((?P<age>[^)]{{1,5}})\))?\s*,?\s*{MARK}")
FIX = [('Еиуро', 'Ђуро'), ("'Бур", 'Ђур'), ("'Бор", 'Ђор'), ('"Бур', 'Ђур'), ('"Бор', 'Ђор'), ("'Бука", 'Ђука'), ('СНПОВИ', 'СИНОВИ'), ('КћерИ', 'кћери'),
       ('Ж. ', 'Ж'), ('НОР–а', 'НОР-а'), ('НОР—а', 'НОР-а'), ('НОБ–а', 'НОБ-а'), ('Од 19', 'од 19'), ('–', '-')]


# the origin headings the OCR garbled, read as the villages of these municipalities ('' where the village can't be told)
ORIGIN_FIX = {'Eornji Malovan': 'Gornji Malovan', 'Dubravv': 'Dubrave', 'Glamon': 'Glamoč', 'Grbavicv': 'Grbavica',
              'Kovačvvci': 'Kovačevci', 'Otkovci': 'Hotkovci', 'Prijavi': 'Prijani', 'Reljipo Selo': 'Reljino Selo',
              'Šumnjadi': 'Šumnjaci', 'Aljc': '', 'Buličapp': '', 'Cridbrlj': '', 'Hasvpb Egovci': '', 'No': '', 'Polo': '',
              'Karlovac': ''}


def fixed(t: str) -> str:
    for a, b in FIX:
        t = t.replace(a, b)
    return re.sub(r'\s+', ' ', t).strip()


def origin_of(t: str) -> tuple[str, str] | None:
    """the origin heading over a group of families: "КУПРЕС – Благај" -> (Kupres, Blagaj)"""
    m = re.match(r'^([А-ЯЂЈЉЊЋЏдД][А-ЯЂЈЉЊЋЏ ]{2,}?)\s*[–—-]+[·\s—-]*\s*(.+)$', t)
    if not m:
        return None
    muni = ' '.join(w.capitalize() for w in m.group(1).split())
    village = re.sub(r'[^А-Яа-яЂЈЉЊЋЏђјљњћџ ]', '', m.group(2)).strip()
    village = ' '.join(w.capitalize() for w in village.split() if len(w) > 1)
    muni, village = latin(muni.replace('дОЊИ', 'Доњи').replace('Дојњи', 'Доњи')), latin(village)
    return ORIGIN_FIX.get(muni, muni), ORIGIN_FIX.get(village, village)


def households(book: dict, pages) -> list[dict]:
    out, origin = [], ('', '')
    for p in pages:
        if str(p) not in book['pages']:
            continue
        for ln in page_lines(book, p)[0]:
            t = fixed(ln.text)
            if not t or re.fullmatch(r'\d{3}|СПИСАК|.*КОЛОНИЗИРАНИ У|БАНАТСКИ дЕСПОТОВАЦ', t):
                continue
            if ln.x0 > 7000:
                o = origin_of(t)
                if o:
                    origin = o
                continue
            h = HEAD.match(t)
            if h and not KIN.match(t):
                out.append({'page': p, 'origin': origin, 'last': h.group('last'), 'text': t})
            elif out:
                out[-1]['text'] = B.mend(out[-1]['text'], t)
    return out


def main():
    V.corpus()
    book = load(BOOK)
    entries, counts = [], Counter()
    for hh in households(book, range(395, 443)):
        text = hh['text']
        muni, village = hh['origin']
        last = hh['last'].strip('"\'')
        for m in PERSON.finditer(text):
            name = m.group('name').strip('"\'')
            if KIN.match(name) or name in ('НОР', 'НОБ') or not re.match(rf'^[{CU}]', name):
                continue
            after = text[m.end():m.end() + 120]
            nxt = PERSON.search(after)
            own = after[:nxt.start()] if nxt else after
            dm = re.search(r'(?:погину|умр)\w*[^,;]*?1\d{3}\.?(?:[^,;.]*)?', own)
            tail_at = dm.end() if dm else 0
            stop = re.search(r'\s\d{1,3}\.\s|[,;.]\s*(?:и\s+)?(?:[А-Яа-яЂЈЉЊЋЏђјљњћџ]+:?\s+)?(?:"|\x27)?[А-Яа-яЂЈЉЊЋЏђјљњћџ]+\s*\(|\s(?:[Жж]ена|[Сс]наха|[Сс]наја|[Кк]ћер|[Сс]инов)', own[tail_at:])
            own = own[:tail_at + stop.start()] if stop else own
            if re.search(r'жртва фашистичког', own):
                counts['out'] += 1
                continue
            given = re.split(r'\s*[–-]\s*', name)[0]
            nick = re.split(r'\s*[–-]\s*', name)[1] if re.search(r'[–-]', name) else ''
            is_head = text.startswith(m.group(0)) or HEAD.match(text) and HEAD.match(text).group('given').strip('"\'') == given \
                and text.find(m.group(0)) < 40
            born = HEAD.match(text).group('born') if is_head else (m.group('age') if (m.group('age') or '').isdigit() and len(m.group('age')) == 4 else '')
            fell = re.search(r'погину\w*\s+(?:(?:\d{1,2}\.\s*){0,2}(1\d{3})\.?\s*)?(?:године\s+)?((?:код|у|на)\s+[А-ЯЂЈЉЊЋЏ][^,.;]*)?', own)
            died = re.search(r'умр\w*\s+(?:од\s+\S+\s+)?(?:\S+\s+)?(1\d{3})', own) if not fell else None
            death = None
            if fell or died:
                d = fell or died
                death = {'year': d.group(1) or '', 'place': latin(re.sub(r'^(?:код|у|на)\s+', '', fell.group(2) or '')).strip(' -–')
                         if fell and fell.group(2) else '', 'type': 'poginuo' if fell else 'umro'}
                if death['year'] and not ('1941' <= death['year'] <= '1945'):
                    death = None
            p = {'last': '-'.join(V.name_word(x) for x in re.split('[–-]', last)), 'father': '', 'given': V.given_word(given),
                 'nick': V.given_word(nick) if nick else '', 'born': born}
            clause = re.sub(r'(?:\s+и|,)$', '', (m.group(0) + own).strip(' ,;')).strip(' ,;')
            info = (f"{LIST}, iz mesta {village}" + (f" ({muni})" if muni else '') +
                    f": porodica {latin(hh['last'].strip(chr(34) + chr(39)))} – {latin(clause)}")
            entries.append(B.record(f'{PREFIX}{len(entries) + 1:06d}', p, book=book, page=hh['page'], offset=OFFSET,
                                    title=TITLE, list_title=LIST, info=info,
                                    born_in=f'{village}, {muni}' if village and muni else village or muni, death=death,
                                    survived=not death))
            entries[-1].pop('source_page')
            counts['fell' if death else 'spomenica' if m.group('spom') else 'participant'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries[::60]:
        print(f"  {e['name']} {e['birth_year']} [{e['born_in']}] † {e['death_year']} {e.get('death_place', '')!r} | {e['additional_info'][71:170]}")


if __name__ == '__main__':
    main()
