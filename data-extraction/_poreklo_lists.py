"""
What the village books of the Poreklo library's seventh fetch share (2026-11-26: Velika Moštanica, Ovsište, Bočar,
Dučina, Rakova, Žarkovac, Bajkove Kruševice and the others whose lists are short): numbered lists of names, often in
two columns, "17. Бранковић М. Момчило 1924. 1945.", the surname first, a father's initial or genitive, a year or two.

  fix(text)          the OCR's glued and misread Cyrillic put right before reading ("ћ4" М, ")К" Ж, "1П" Ш, "ЈБ" Љ)
  items(lines)       a page's lines split into its numbered items, two columns read left first ("1. A 37. B")
  person(text)       {last, father, given, nick, years, rest} of an item: "Шарчевић С. Љубисав 1902. 1944."
  entry(...)         an entries-file record in the books across units' shape
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parent / 'scripts'))
import _village_books as V  # noqa: E402
from _parser_scaffold import cyrillic_to_latin as latin  # noqa: E402
from poreklo_text import viewer_url  # noqa: E402

CU, CL = 'А-ЯЂЈЉЊЋЏ', 'а-яђјљњћџ'
GLUED = [('ћ4', 'М'), ('ћд', 'М'), ('ћл.', 'М.'), (')К', 'Ж'), ('НК', 'Ж'), ('1П', 'Ш'), ('ЈБ', 'Љ'), ('Ј Б', 'Љ'),
         ('T)', 'Ђ'), ('"F)', 'Ђ'), ('"hypo', 'Ђуро'), ("'hypo", 'Ђуро'), ('”hypo', 'Ђуро'), ('"ћуро', 'Ђуро'),
         ("'ћуро", 'Ђуро'), ("'Буро", 'Ђуро'), ("'Борђе", 'Ђорђе'), ("'Борђевић", 'Ђорђевић'), ('"Бурђевић', 'Ђурђевић'),
         ('Бурђевић', 'Ђурђевић'), ('Борђевић', 'Ђорђевић'), ('Бура ', 'Ђура '), ('Буро', 'Ђуро'), ('Добреивоје', 'Добривоје'), ('Т)', 'Ђ'), ('Cnace', 'Спасе'), ('"В', 'Ђ'), ("'ћ", 'Ћ'), ('Њепоја', 'Љепоја'),
         ('љепоја', 'Љепоја')]


LATIN_INITIAL = str.maketrans('KBOTMAHPCEXY', 'КВОТМАНРСЕХУ')


def fix(text: str) -> str:
    for a, b in GLUED:
        text = text.replace(a, b)
    text = re.sub(r'(?<![A-Za-z])([KBOTMAHPCEXY])\.', lambda m: m.group(1).translate(LATIN_INITIAL) + '.', text)
    text = re.sub(rf'([{CL}]{{2,}}) ћ\b(?!\.)', r'\1ћ', text)          # "Луки ћ" (not the initial "Милан ћ.")
    text = re.sub(r'(\d)\s+(\d)(?=\s*\.)', r'\1\2', text)              # "1 1." is 11.
    text = re.sub(r'\b19\.\.', '19__', text)                           # a year the book doesn't know
    text = re.sub(rf'([{CL}]ј) ([{CL}])', r'\1\2', text)                # "Миј аило", "Андреј а"
    text = re.sub(rf'(?<![{CU}{CL}])([{CU}]) ([{CL}]{{2,}})', r'\1\2', text)   # "Г аковић"
    text = text.replace('Ј овитшћ', 'Јовичић')
    text = re.sub(rf'(?:(?<=\d\. )|^)([ћђљњ])(?=[{CL}]+)', lambda m: m.group(1).upper(), text)   # "ћирић"
    text = re.sub(r'(?<=[а-я])·(?=[а-я])', 'о', text)                    # "Марк·вић"
    text = re.sub(rf'(\d)\s*[.,]\s*(?=[{CU}])', r'\1. ', text)         # "6.Шарчевић", "16,Јаковљевић"
    text = re.sub(rf'([{CL}]{{3}})([{CU}][{CL}])', r'\1 \2', text)    # "ШарчевићЉубисав" (not "прИдружила")
    text = re.sub(rf'([{CL}]{{3}})([{CU}]\.)', r'\1 \2', text)    # "ТабаковићМ.Живко"
    text = re.sub(rf'\b([{CU}])\.(?=[{CU}])', r'\1. ', text)           # "М.Милутин"
    text = re.sub(rf'(?<=[{CU}]\. )([{CL}])', lambda m: m.group(1).upper(), text)   # "Ж. душан"
    return re.sub(r'\s+', ' ', text).strip()


NUM = re.compile(r"""(?:(?<=\s)|^)(\d{1,3})\s?[.,]\s*(?=[А-ЯЂЈЉЊЋЏA-Zћђљњ"'„])""")   # a name follows: not "10.10.1944", "21. октобра"


def items(lines: list[str], first: int = 1) -> dict[int, str]:
    """The numbered items of a list's lines: {number: text}. A line may hold two items (two columns); a line with no
    number continues the item before it. The numbers must run on from first in each column, so a year or a page
    number is no item"""
    out: dict[int, str] = {}
    last = None
    for line in lines:
        t = fix(line)
        marks = [m for m in NUM.finditer(t) if not re.match(r'(19|18)\d\d', t[m.start():])]
        good = []
        for m in marks:
            n = int(m.group(1))
            if n in out or n < first or (good and n <= good[-1][0]):
                continue
            if out and n > max(out) + 60:
                continue
            good.append((n, m))
        if not good:
            if last is not None:
                out[last] += ' ' + t
            continue
        if t[:good[0][1].start()].strip() and last is not None:
            out[last] += ' ' + t[:good[0][1].start()].strip()
        for i, (n, m) in enumerate(good):
            end = good[i + 1][1].start() if i + 1 < len(good) else len(t)
            out[n] = t[m.end():end].strip()
            last = n
    return out


INITIAL = rf'[{CU}](?:[љњЉЊ])?\.?'
PERSON = re.compile(rf"^(?P<last>[{CU}][{CL}]+(?:[–-][{CU}][{CL}]+)?)\s*,?\s+"
                    rf"(?:(?P<init>{INITIAL})\s+|\((?P<paren>[{CU}{CL}][{CL}]+)\)\s+|(?P<gen>[{CU}][{CL}]+(?:а|е|и|ја))\s+(?=[{CU}][{CL}]+))?"
                    rf"(?P<given>[{CU}][{CL}]+)(?P<rest>.*)$")


def person(text: str, genitive_father: bool = True) -> dict | None:
    t = fix(text).strip(' .,;')
    m = PERSON.match(t)
    if not m:
        return None
    rest = m.group('rest').strip()
    nick = ''
    nm = re.match(rf'^\s*[–—-]\s*([{CU}][{CL}]+)', rest)
    if nm:
        nick, rest = nm.group(1), rest[nm.end():].strip()
    years = re.findall(r'\b(1[89]\d\d)\b', rest)
    father = m.group('init') or m.group('paren') or (m.group('gen') if genitive_father else '') or ''
    keep = {'Увалин': 'Uvalin'}                                         # a surname of the Banat the site doesn't know
    return {'last': keep.get(m.group('last')) or V.name_word(m.group('last')) if '–' not in m.group('last') and '-' not in m.group('last')
            else '-'.join(V.name_word(x) for x in re.split('[–-]', m.group('last'))),
            'father': (latin(father.rstrip('.')) if len(father.rstrip('.')) <= 2 else read(father)[:1].upper() + read(father)[1:]) if father else '',
            'given': V.given_word(m.group('given')),
            'nick': V.given_word(nick) if nick else '', 'years': years, 'rest': rest, 'cyr': t}


def entry(sid: str, p: dict, *, book, page: int, offset: int, title: str, list_title: str, born_in: str,
          info: str, birth: str = '', death_year: str = '', death_place: str = '', fell: bool = False,
          survived: bool = False, role: str | None = None, units=(), death_type: str = '', father_genitive: str = ''):
    """A record of the entries file. p: person(); info: the entry's text as the site shows it"""
    father = father_genitive or p['father']
    name = ' '.join(x for x in (p['last'], father, p['given']) if x)
    e = {'soldier_id': sid, 'name': name, 'last_name': p['last'], 'also': [], 'first_name': p['given'],
         'nick': p.get('nick', ''), 'fathers_name': father, 'birth_year': birth, 'born_in': born_in,
         'death_year': death_year if fell else '', 'survived': survived and not fell, 'units': list(units),
         'additional_info': info, 'list': list_title, 'book_title': title, 'source_url': viewer_url(book, page),
         'source_page': page - offset}
    if fell and death_place:
        e['death_place'] = death_place
    if fell and death_type:
        e['death_type'] = death_type
    if role:
        e['role'] = role
    return e


def same(a: str, b: str) -> bool:
    """two spellings of one name ("Negoslav" and "Negosav", "Damjanović" and "Damnjanović")"""
    from record_sources import fold, same_word
    a, b = fold(a), fold(b)
    return a == b or (a[:1] == b[:1] and same_word(a, b))


def read(text: str) -> str:
    """Cyrillic prose as the site writes it (not fix(): its rules are for a list's names)"""
    return V.read_cyr(text)
