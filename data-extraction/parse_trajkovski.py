"""
Ѓорги Трајковски, *Преглед на спомениците и спомен-обележјата во СР Македонија* (Скопје 1986; archive.org
1986_20240821, CC BY-NC-ND 4.0), a book across units. Its second part, "Список на паднати борци во НОВ и револуција
напишани на спомен-обележјата" (PDF pp. 134-180, book pp. 135-181), gives the names on 114 memorials, region by
region, each memorial headed by its numbers in the first part ("13/133. с. Кукуречани.") and a line on what the
names are ("Имиња на паднати борци во НОВ, напишани на споменикот во с. Кукуречани:"). The page is set in two columns.

The names come in every form the memorials have: a village's names in a run ("Коле Канински, Пандил Николовски ...
и Глигур Пелтевски."), a town's surname, father's initial and name with the village under it ("Ацевски В. Трајан" /
"село Радобор"), the given name first ("Трајан К. Белески"), Prilep's surname, father's name in the possessive and
given name with the years under it ("Аврамоски Лазаров Петре" / "1914---1944"), the years on the name's line
("Наумов В. Стеван-Стив 1920--1942"), a place after a dash ("Деков Илија -- Конско"), a bio of two lines ("роден во
Битола 1922 г. -- борец"), and Kičevo's fighters from other places with the place under the name.

Who is taken (the mixed lists' rule): the fallen fighters; the activists the memorial names as such (Gradište's and
Bogomila's shot activists, the youths of Vataša shot in 1943) marked 'activist'. Not taken: the victims of terror
(a memorial or a section of one that names only them: Kičevo's columns 5 and 6, the "ЖФТ" of Mavrovo), the shot
villagers of a memorial to them and the survivors of a shooting, the dead of the earlier wars, Kumanovo's airmen of the
April war, and the family members in the Partisan graves of Gostivar ("мајка на Чеде"). References only, by the user's
decision of 2026-11-27 (`reference_only`, no record of their own: build_ostali_borci.py): the names of the memorials
that list fallen fighters and victims of terror together without telling them apart ('mixed'), and the dead after the
war, mostly veterans and their families buried later in the Partisan graves ('postwar').

Output: data-extraction/znaci/trajkovski-1986-entries.json (IDs 9184 + the memorial's place among the headings
(3 digits) + the entry's number on it (3 digits), the references only from 901). The words of the PDF are cached in
data-extraction/.cache/trajkovski-1986-words.json (read one page at a time; the PDF is downloaded data, out of git).
Usage: python -I data-extraction/parse_trajkovski.py [--pdf PATH] [--sample N] [--memorials] [--held]
"""
from __future__ import annotations

import gc
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from _parser_scaffold import cyrillic_to_latin  # noqa: E402

BOOK = 'trajkovski-1986'
PDF = HERE / '.cache' / 'downloads' / 'trajkovski-1986' / 'trajkovski-1986.pdf'
WORDS = HERE / '.cache' / 'trajkovski-1986-words.json'
OUT = HERE / 'znaci' / 'trajkovski-1986-entries.json'
PREFIX = '9184'
PAGES = range(134, 181)
BOOK_PAGE = 1                       # the printed page is the PDF's page + 1
URL = 'https://archive.org/details/1986_20240821/page/n{}/mode/1up'
TITLE = 'Pregled na spomenicite i spomen-obeležjata vo SR Makedonija'
CU, CL = 'А-ЯЃЌЅЉЊЏЈ', 'а-яѓќѕљњџј'
MK = str.maketrans({'Ѓ': 'Đ', 'ѓ': 'đ', 'Ќ': 'Ć', 'ќ': 'ć', 'Ѕ': 'Dz', 'ѕ': 'dz'})


def latin(text: str) -> str:
    """Macedonian Cyrillic in the site's Latin letters, as the census's Macedonian volume writes it (Đorđi, Ćamili)"""
    return cyrillic_to_latin(text.translate(MK))


# ── the PDF's lines, column by column ────────────────────────────────────────

def page_words(pdf_path: Path) -> dict:
    """{page: {'w', 'h', 'words': [[text, x0, x1, top, bottom], ...]}} in viewer coordinates, cached"""
    cache = json.loads(WORDS.read_text(encoding='utf-8')) if WORDS.exists() else {}
    missing = [n for n in PAGES if str(n) not in cache]
    if missing:
        import pdfplumber
        from pdf_coords import viewer_words
        with pdfplumber.open(str(pdf_path)) as pdf:
            for n in missing:
                p = pdf.pages[n - 1]
                cache[str(n)] = {'w': round(float(p.width), 1), 'h': round(float(p.height), 1), 'words': [
                    [w['text'], round(w['x0'], 1), round(w['x1'], 1), round(w['top'], 1), round(w['bottom'], 1)]
                    for w in viewer_words(p, keep_blank_chars=False)]}
                p.close()
                gc.collect()
        WORDS.write_text(json.dumps(cache, ensure_ascii=False), encoding='utf-8')
    return cache


def gutter(words: list, width: float) -> int:
    """the x of the emptiest vertical strip between 35% and 65% of the page's width"""
    cover = [0] * int(width + 1)
    for _t, x0, x1, _top, _bot in words:
        for x in range(max(0, int(x0)), min(len(cover), int(x1) + 1)):
            cover[x] += 1
    lo, hi = int(width * 0.35), int(width * 0.65)
    return min(range(lo, hi), key=lambda x: (sum(cover[x - 3:x + 4]), abs(x - width / 2)))


def page_lines(n: int, page: dict) -> list[dict]:
    g = gutter(page['words'], page['w'])
    out = []
    for col in (0, 1):
        ws = sorted((w for w in page['words'] if ((w[1] + w[2]) / 2 >= g) == bool(col)), key=lambda w: (w[3], w[1]))
        cur: list = []
        for w in ws + [None]:
            if cur and (w is None or abs(w[3] - cur[-1][3]) > max(4.0, (cur[-1][4] - cur[-1][3]) * 0.55)):
                cur.sort(key=lambda v: v[1])
                out.append({'page': n, 'col': col, 'x': cur[0][1], 'y': min(v[3] for v in cur),
                            'text': ' '.join(v[0] for v in cur).strip()})
                cur = []
            if w is not None:
                cur.append(w)
    return out


# ── reading a name ───────────────────────────────────────────────────────────

REGION = re.compile(rf'^([\dЗ]{{1,2}})\s*\.?\s+((?:[{CU}]\.\s*)?[{CU}]{{4,}}[{CU}{CL} ]*|[{CL}]+\s+и\s+[{CL}]+)$')
# "13/133. с. Кукуречани.", "52 187. с. Гавато." (the slash lost), "45/595. . Ресен.", "105/462 Т. Велес.", and Radožda's
# "91. с. Радожда." with one number
MEMORIAL = re.compile(rf'^(\d{{1,3}})\s*[/ ]\s*(\d{{1,3}})(?:\s+\d{{1,3}})?[.\s]+((?:[{CU}]|[смТ]\.|с\s).*)$'
                      rf'|^(\d{{1,3}})()\.\s+(с\.\s*[{CU}][{CL}]+\.?)$')
COUNTRY = re.compile(r'^(?:СССР|Италија|Словенија|Црна Гора|Србија|Хрватска|Босна|Бугарија|Албанија|Грција|Русија)\.?$')
PAGE_REF = re.compile(r'^\d{1,3}\s*/\s*\d{1,3}\.?$|^[ЈJ]?\d{1,3}$|^[“"*„”]+$')
END = re.compile(r'ПЕРИОДОТ НА МАКЕДОНСКАТА|ДЕЛ ТРЕТИ')
YEARS = re.compile(r'(?:(?<!\d)(1[89]\d{2})\d?\s*)?(?:[-—–]{1,4}\s*|(?<=\d)\s+)(19[4-9]\d)(?!\d)|(?<![\d-])(19[34]\d)(?:\s*г\.?)?(?![\d-])')
PLACE_LINE = re.compile(rf'^(?:село|Село|с\.|од)\s*(?:с\.\s*)?([{CU}][^,]*?)\.?(?:,?\s*(?:за|по)гинал[а]?\s+(19[34]\d)\s*г?\.?)?$')
PLACE_YEAR = re.compile(rf'^(?:(професор|ученик|ученичка|н\.\s*херој)\s*[-—–]+\s*)?((?:[{CU}]\.\s*)?[{CU}][{CL}]+(?:\s[{CU}][{CL}]+)?)'
                        rf'\s+(1[89]\d{{2}})\s*г\.?$')
BORN = re.compile(rf'^род[ес]н[а]?\s+во\s+(?:с\.\s*)?([{CU}][{CL}]+(?:\s[{CU}][{CL}]+)?)\s+(1[89]\d{{2}})\d?\s*г?\.?\s*(?:[-—–]+\s*(.*))?$')
SURNAME = re.compile(rf'(?:ски|ска|цки|цка|шки|шка|ов|ев|ова|ева|иќ|ик|ич|ин|ина|ли|ај|ај|ије|ски\*)$')
INITIAL = re.compile(rf'^(?:(?:[{CU}][{CL}]{{0,2}}|Др)\.|[{CU}])$')
FAMILY = re.compile(r'\((?:мајка|татко|сопруга|сестра|брат|син|ќерка|баба|дедо)\b')
HERO = re.compile(r'народ\w*\s+херој', re.I)
ROLE = re.compile(r'(?:ученик|ученичка|професор|проф\.|проф$|учител|борец|курир|раб\.|работник|студент|народен|командант|комесар)', re.I)
RANK = re.compile(r'(?:^|\s)(?:[ПП]\.\s*)?(?:пуковник|потпуковник|мајор|капетан|поручник|потпоручник|наредник|водник|десетар|командант|комесар|д-р|др)(?=\s|$)', re.I)
ABBREV = {'ЖФТ', 'НОВ', 'НОБ', 'СФРЈ', 'ЈНА', 'СКОЈ', 'СССР', 'ПРЕЖИВЕАНИ'}
LOOKALIKE = str.maketrans('ABCEHKMOPTXaceopxy', 'АВСЕНКМОРТХасеорху')
GLUE = ('Хаџи', 'Поп')                  # Ацо Хаџи Илов, Ристо Поп Ристов: one surname
OCR = (('ЈБ', 'Љ'), ("'", ''), ('’', ''), ('3.', 'З.'))


def mend(text: str) -> str:
    for a, b in OCR:
        text = text.replace(a, b)
    text = re.sub(r'(?<![\w.])0\.', 'О.', text)                    # "Уно 0. Исмаил"
    text = re.sub(rf'(?<![\w.])1(?=[{CL}]{{2,}})', 'Г', text)       # "Друловиќ 1ојко" (Gojko, as the census has him), "Петре Ј. 1одев"
    words = []
    for w in text.split():
        if re.search(rf'[{CU}{CL}]', w) or re.fullmatch(r'[ABCEHKMOPTX]\.', w):
            w = w.translate(LOOKALIKE)                           # "X." for Х., Latin letters in a Cyrillic word
        w = re.sub(rf'(?<=[{CU}{CL}])[—–](?=[{CU}{CL}])', '-', w)   # "Филиповски—Даме"
        if len(w) > 2 and re.fullmatch(rf'[{CU}]+[-{CU}]*[.,]?', w) and w.strip('.,:()') not in ABBREV:
            w = '-'.join(x.capitalize() for x in w.split('-'))  # "ГЕОРГИЕВСКИ М. ПЕРО"
        words.append(w)
    text = ' '.join(words)
    text = re.sub(r'\.,\s*', '. ', text)                          # "Величковски Г., Трајан"
    return re.sub(r'\s+', ' ', text).strip()


def years(text: str) -> tuple[str, str, str]:
    """(born, died, the text without them) for "1920--1942", "---1944", "1944", "1922--1945 Кратово" """
    m = None
    for m in YEARS.finditer(text):
        pass
    if not m:
        nums = list(re.finditer(r'(?<!\d)(1[89]\d{2})(?!\d)\s*[-—–]*\s*', text))   # "1925—1914": the birth year alone
        if not nums:
            return '', '', text
        rest = re.sub(r'(?<!\d)1[89]\d{2}(?!\d)\s*[-—–]*\s*', ' ', text)
        return nums[0].group(1), '', rest.strip(' ,')
    born, died = (m.group(1) or '', m.group(2)) if m.group(2) else ('', m.group(3))
    return born, died, (text[:m.start()] + ' ' + text[m.end():]).strip(' ,')


def cap(s: str) -> str:
    """each part of a name with a capital: "Hadži-Ordanov", "Pop-Georgiev\""""
    return '-'.join(x[:1].upper() + x[1:].lower() for x in s.split('-')) if s else ''


STRONG = re.compile(r'(?:ски|ска|цки|цка|шки|шка|иќ)$')
CENSUS = HERE / 'zrtve-rata' / 'zrtve-rata-1964-mak-entries.json'
_census: dict = {}


def census_names() -> tuple[Counter, Counter]:
    """how often the 1964 census's Macedonian volume has each word as a given name and as a surname (folded)"""
    if 'g' not in _census:
        g, s = Counter(), Counter()
        if CENSUS.exists():
            for e in json.loads(CENSUS.read_text(encoding='utf-8')):
                g[fold(e.get('first_name') or '')] += 1
                s[fold(e.get('last_name') or '')] += 1
        _census.update(g=g, s=s)
    return _census['g'], _census['s']


def census_place(w: str) -> bool:
    """a place the census's Macedonian volume names as a birthplace or a place of death ("Конско", "Негорци")"""
    if 'places' not in _census:
        places = set()
        if CENSUS.exists():
            for e in json.loads(CENSUS.read_text(encoding='utf-8')):
                for f in ('born_in', 'death_place'):
                    places.add(fold((e.get(f) or '').split(',')[0].strip()))
        _census['places'] = places
    return fold(latin(w)) in _census['places']


def fold(w: str) -> str:
    return w.lower().translate(str.maketrans('čćžšđ', 'cczsd'))


def given_score(w: str, given: Counter) -> float:
    """how likely the word is a given name: the census's given names against its surnames, a surname's ending, the
    book's own given names ("Шакири Реџеп", "Елпида Караманди", "Пупло Петар")"""
    g, s = census_names()
    key = fold(latin(w.split('-')[0]))
    gi, su = g[key] + (5 if given[w.split('-')[0]] else 0), s[key]
    if STRONG.search(w.split('-')[0]):
        su += 100
    elif SURNAME.search(w.split('-')[0]):
        su += 3
    return (gi + 0.5) / (gi + su + 1)


def person(text: str, order: str, given: Counter) -> dict | None:
    """surname, father (an initial or the possessive), given name and nickname of one name as the memorial prints it"""
    p = {'last': '', 'father': '', 'given': '', 'nick': '', 'born': '', 'died': '', 'place': '', 'hero': False}
    t = mend(text)
    if FAMILY.search(t):
        return {'family': True}
    if HERO.search(t):
        p['hero'] = True
        t = HERO.sub(' ', t)
    t = re.sub(r'^\d{1,2}\.\s+', '', t)                            # "1. Матак Ѓорѓи Манчу од Крушево"
    if re.search(r'[„"]\s*$', t) and not re.search(r'[„"][^„"]+[„"“”]\s*$', t):
        p['ditto'] = True                                        # "Зејни Амедов „": the place of the name above
        t = re.sub(r'\s*[„"]\s*$', '', t)
    nick = re.search(r'[„"«]([^“”"»„]+)[“”"»]', t)                 # "Тонко Димов — „Пужаљка"", "Јордан Маркоски „Оско""
    if nick:
        p['nick'] = nick.group(1).strip()
        t = (t[:nick.start()] + t[nick.end():]).rstrip(' —–-')
    t = re.sub(rf'\b([{CU}]),\s', r'\1. ', t)                    # "Елмаз Р, Јусуфов"
    born = re.search(r',?\s*род\.\s*(1[89]\d{2})\s*(?:год\.?)?', t)  # "Јаниќ Д. Владо род. 1922 год."
    if born:
        p['born'] = born.group(1)
        t = t[:born.start()] + t[born.end():]
    t = re.sub(r',?\s*(?:за|по)гинал[а]?\s+(?:на\s+)?', ' ', t)     # "загинал 1944", "погинал 1944"
    t = RANK.sub(' ', re.sub(r'\s*полит\.\s*', ' ', t))
    t = re.sub(r'\s+и$', '', re.sub(r'[-—–]\s*\d{1,3}$', '', t.strip()))   # "1928—194", "Димче Еребица и"
    b, p['died'], t = years(t)
    p['born'] = p['born'] or b
    dash = re.search(r'\s[-—–]{1,4}\s*(.*)$', t)                 # "Деков Илија -- Конско", "Ефнуш Иванов — Јаргулица"
    if dash:
        rest = dash.group(1).strip(' .')
        if rest and ROLE.match(rest):
            p['role_text'] = rest                                # "— ученик", "— професор", "-- борец"
        elif len(rest.split()) == 2 and SURNAME.search(rest.split()[1]) and len(rest.split()[1]) > 4:
            p['also'] = rest                                     # "Тодоровски Никола — Коле Канински": his other name
        elif len(rest.split()) == 1 and not census_place(rest) and census_names()[0][fold(latin(rest))]:
            p['nick'] = p['nick'] or rest                        # "Наумов Стеван — Стив", "Естреја А. Овадија -- Мара"
        elif rest:
            p['place'] = re.sub(r'^(?:раб\.\s*)?од\s+(?:с\.\s*)?', '', rest)
        t = t[:dash.start()]
    at = re.search(rf'(?:,\s*|\s)(?:од\.?\s+)?(?:(?:с|гр)\.\s*|село\s+|од\.?\s+)([{CU}{CL}][{CL}]+(?:\s+[{CU}{CL}][{CL}]+)?)\.?\s*$', t)
    if at and len(t[:at.start()].split()) >= 2:                  # "Јордан Андреевски од с. Покрвеник", "с. Босилово"
        p['place'] = p['place'] or ' '.join(w[0].upper() + w[1:] for w in at.group(1).split())   # "с. долнени"
        t = t[:at.start()]
    comma = re.search(rf'\s*,\s*([{CU}][{CL}]+(?:\s+[{CU}][{CL}]+)?)\s*$', t)
    if comma and len(t[:comma.start()].split()) >= 1:            # "Јозеф Подгорник 1944, Словенија"
        p['place'] = p['place'] or comma.group(1)
        t = t[:comma.start()]
    paren = re.search(r'\(([^)]*)\)?', t)                        # "(Лале)", "(Сандански)", "(Г. Благој)"
    if paren:
        t = t[:paren.start()] + t[paren.end():]
    t = re.sub(r'\s*[-—–]{2,}\s*', '-', t)                       # "Филиповски--Даме"
    t = re.sub(r'[*.,;:?]+$', '', t.strip())
    words = [w for w in t.split() if w]
    words = [w.capitalize() if re.fullmatch(rf'[{CL}]{{3,}}', w) and len(words) > 1 else w for w in words]  # "И. теодос"
    for i in range(len(words) - 1):
        if words[i] in GLUE:
            words[i:i + 2] = [words[i] + '-' + words[i + 1]]
            break
    inits = [w for w in words if INITIAL.match(w)]
    names = [w for w in words if not INITIAL.match(w)]
    if not names or len(names) > 4 or any(not re.match(rf'^[{CU}][{CL}]', w) for w in names):
        return None

    def split_nick(w: str) -> str:
        head, _, tail = w.partition('-')
        if tail and head not in [g + '' for g in GLUE] and not p['nick']:
            p['nick'] = tail
        return head if tail and head not in GLUE else w
    if len(names) == 1 and re.match(rf'^[{CU}][{CL}]+-(?:{"|".join(GLUE)})-', names[0]):   # "Васил-Хаџи-Орданов"
        p['given'], p['last'] = names[0].split('-', 1)
    elif len(names) == 1:
        w = split_nick(names[0])
        p['last' if given_score(w, given) < 0.5 else 'given'] = w
    else:
        a, b = names[0], names[-1]
        ga, gb = given_score(a, given), given_score(b, given)
        first = 'given' if ga > gb + 0.25 else 'last' if gb > ga + 0.25 else order
        if len(names) == 3 and first == 'last':           # Prilep: surname, father's possessive, given name
            p['father'] = names[1]
        elif len(names) == 3 and first == 'given':
            if SURNAME.search(names[1]) and not SURNAME.search(b):   # "Трпе Блажевски Трифко": the last word his nickname
                p['nick'], b = b, names[1]
            else:
                p['father'] = names[1]
        if first == 'last':
            p['last'], p['given'] = a, split_nick(b)
        else:
            p['given'], p['last'] = split_nick(a), b
        if '-' in p['last'] and p['last'].split('-')[0] not in GLUE:
            p['last'], tail = p['last'].split('-', 1)
            p['nick'] = p['nick'] or tail
    if inits and not p['father']:
        p['father'] = inits[0].rstrip('.')
    return p


# ── the memorials ────────────────────────────────────────────────────────────

def mode_of(intro: str) -> str:
    t = intro.lower()
    if 'априлската војна' in t:            # Kumanovo's airmen killed in the April war of 1941 (54/44)
        return 'out'
    if re.search(r'борци[^.]*\sи\s+(?:жфт|жртви|жители|жи-?\s*тели)', t) or re.search(r'\bи\s+жфт', t):
        return 'mixed'
    if 'жители' in t or (re.search(r'жртв\w+\s+на\s+фашис', t) and 'борци' not in t):
        return 'out'
    if 'активисти' in t or 'младинци' in t:
        return 'activist'
    return 'fighter'


SUB_FIGHTERS = re.compile(r'^\(?\s*(?:паднати\s+)?борц[иим](?:\s+во\s+НОВ)?\s*[:)]?\s*$|паднати борци од|^НОВ$|^1941\s*[-—–]+\s*1945$', re.I)
# the dead of the Ilinden uprising, the Balkan wars and the First World War that three memorials name before the NOV's
# (Velgošta, Staro Selo; Kukliš gives them their age at death, "загинал на 20 г.", the NOV's fallen their years)
OTHER_WAR = re.compile(r'^(?:Илинден|1-?ва светска војна|Прва светска|Балкан)', re.I)
YEARS_ONLY = {'65/753'}
# Vrbjani's memorial gives the surname's initial and the given name ("К. Мирче, Г. Аспарух")
INITIAL_SURNAME = {'60/249'}
SUB_OUT = re.compile(r'ЖФТ|жртви')
SUB_SKIP = re.compile(r'^\(.*(?:парцела|колона|плоча).*\)?$|^\(?(?:\d|[IVXП])\s*[-—–]+\s*(?:парцела|плоча)')
# Kičevo's columns 7 to 9 are one run of fighters from other places in alphabetical order (А to Ј, Ј to П, П to Ф),
# the author's label of the eighth "ЖФТ" all the same; its fifth and sixth columns are the victims of terror
KEEP_LABELS = ('(Сп. кост. Кичево ЖФТ)',)
# the memorial's line on when and where its fighters fell (keyed by its numbers in the first part)
DEATHS = {
    '30/179': {'date': '1942-05-03', 'year': '1942', 'place': 'Oreovo'},
    '53/902': {'date': '1944-08-25', 'year': '1944', 'place': 'Kajmakčalan'},
    '78/714': {'date': '1944-08-03', 'year': '1944', 'place': 'Dolani', 'type': 'streljan'},
    '229/572': {'date': '1942-10-14', 'year': '1942', 'place': 'Mukos'},
    '237/585': {'date': '1944-05-24', 'year': '1944', 'place': 'Vitolište'},
}
# Rasteš's fountain gives the place where each one fell after his years ("1912—1944 г. с. Мидинци")
DEATH_PLACE_COLUMN = {'10/335'}
# the list's title where the memorial's text runs long or a note breaks into it (Kumanovo's footnote, Prilep's
# description of the Mound): its own words, shortened
TITLES = {
    '32/32': 'Spisok na padnatite borci, napišani na mermerni ploči vo 17 koloni na spomen-kosturnicata vo Kumanovo',
    '36/66': 'Mogilata na nepobedenite vo Prilep: na 35 ploči, vo vnatrešniot del, se napišani iminja na 464 borci, '
             'među koi i iminjata na 12 narodni heroi',
    '55/884': 'Spomenik vo mesnosta „Menkova Koliba": na 11 Oktomvri 1941 godina od ova mesto kon Karadag trgnala grupa '
              'partizani vo sostav (Karadački partizanski odred)',
    '65/753': 'Spomen-kosturnica vo s. Kukliš: za padnatite borci vo NOV se napišani godinata na rađanjeto i zaginuvanjeto',
    '10/335': 'Spomen-češma vo s. Rasteš, posvetena na padnati borci vo NOV od seloto: iminjata, godinite na rađanjeto '
              'i mestoto na zaginuvanjeto',
    '271/592': 'Iminja na padnati borci vo NOV, napišani na spomen-ploča vo s. Ljubojno',
    '78/192': 'Poedinečni grobovi na padnati borci vo NOV od Bitola i Bitolsko, vo tri parceli vo aleata na '
              'Partizanskite grobišta',
}
# a memorial to one unit's fallen that is on the site: Rankovci's ossuary of the 6. južnomoravska brigade (the 8. srpska,
# 87); the 5. and 7. makedonska (Zdunje, Kajmakčalan) and the 1. kumanovski odred have no unit of their own here yet
UNITS = {'29/878': [87]}
# a memorial whose word after a dash is a nickname, not a place
NICK_DASH = {'78/192'}
# a memorial whose names are in a sentence (Velebrdo): its men as the sentence gives them
PROSE = {
    '27/298': [({'last': 'Aleksovski', 'given': 'Sande'}, {'date': '1944-11-13', 'year': '1944', 'place': 'Skopje'},
                'Алексовски Санде, загинал на 13. 11. 1944 г. за ослободување на Скопје'),
               ({'last': 'Simonovski', 'given': 'Jorde'}, {'date': '1947-02-05', 'year': '1947', 'type': 'umro'},
                'Симоновски Јорде, умрел на 5. 2. 1947 г. од последиците на здобиените рани на Сремскиот фронт во 1945 година')],
    # Ljubojno: the first man in the line on the plaque, then two names (Fari, surname first as in Bitola's graves)
    '271/592': [({'last': 'Čulakovski', 'given': 'Kičo', 'place': 'Ljubojno'}, {},
                 'Кичо Чулаковски, роден во Љубојно, а живеел во с. Бистрица — Битолско'),
                ({'last': 'Gorševski', 'given': 'Riste', 'father': 'T', 'place': 'Kanino'}, {},
                 'Ристе Т. Горшевски од с. Канино — Битолско'),
                ({'last': 'Fari', 'given': 'Ibraim', 'father': 'K', 'place': 'Nižepole'}, {},
                 'Фари К. Ибраим од Нижеполе — Битолско')],
    # Veles, Pusta Kula: the plaque's sentence, shot by the Bulgarian occupiers on 14 September 1942
    '102/445': [({'last': last, 'given': given}, {'date': '1942-09-14', 'year': '1942', 'type': 'streljan'},
                 f'{cyr}: „Во разгорот на борбата за слобода паднавте на 14 септември 1942 год. злосторнички стрелани '
                 f'од бугарските фашистички окупатори ..."')
                for last, given, cyr in (('Burčevski', 'Panze', 'Бурчевски Панзе'), ('Grkov', 'Pero', 'Грков Перо'),
                                         ('Dimov', 'Atanas', 'Димов Атанас'), ('Lojka', 'Amet', 'Лојка Амет'),
                                         ('Basarovski', 'Andrea', 'Басаровски Андреа'), ('Grkov', 'Mirko', 'Грков Мирко'),
                                         ('Dimitrovski', 'Dušan', 'Димитровски Душан'), ('Tocinova', 'Kamka', 'Тоцинова Камка'))],
    # Veles, Kamila near Stepanci: three named among nine fallen of 1943
    '103/460': [({'last': 'Popovski', 'given': 'Aleksandar'}, {'year': '1943'}, 'Александар Поповски'),
                ({'last': 'Popovski', 'given': 'Ljube', 'place': 'Topolčani'}, {'year': '1943'}, 'Љубе Поповски од с. Тополчани'),
                ({'last': 'Mrđevski', 'given': 'Stojan', 'place': 'Prilep'}, {'year': '1943'}, 'Стојан Мрѓевски од Прилеп')],
}
LOWER = re.compile(rf'(?<![{CU}{CL}])[{CL}]{{2,}}')
HELD: list = []                         # (memorial, entry) of the names held for the user's decision


def nameish(text: str) -> bool:
    """a line of one name: capitalized words, an initial, years, a village after од, с. or село"""
    t = re.sub(r'(?<![А-Яа-яЃЌЅЉЊЏЈѓќѕљњџј])(?:од|село|с|гр|род|год)\b\.?', ' ', text)
    t = re.sub(rf'[{CU}][{CL}]*', ' ', t)
    return bool(re.match(rf'^\s*[{CU}][{CL}]+[\s,.-]', text)) and not LOWER.search(t) and ':' not in text


def prose(text: str) -> bool:
    text = re.sub(rf'(?<![{CU}{CL}])(?:род|год|гр|од|село|с|г)\.?(?![{CU}{CL}])', ' ', text)    # "род. 1920 год.", "од с."
    words = LOWER.findall(HERO.sub(' ', re.sub(r'\([^)]*\)?', ' ', text)))
    return len(words) >= 3 or (len(words) >= 2 and len(text) > 30)


def memorials(lines: list[dict]) -> list[dict]:
    mems, region, done = [], '', False
    for ln in lines:
        t = ln['text']
        if done or END.search(t):
            done = True
            continue
        if REGION.match(t) and not MEMORIAL.match(t):
            region = REGION.match(t).group(2).strip()
            continue
        m = MEMORIAL.match(t)
        if m:
            g = m.groups()
            num, page, place = (g[0], g[1], g[2]) if g[0] else (g[3], g[4], g[5])
            mems.append({'key': f'{num}/{page}' if page else num, 'place': place.strip(' .“'), 'region': region,
                         'page': ln['page'], 'intro': [], 'body': [], 'open': True})
            continue
        if not mems or PAGE_REF.match(t.strip()):
            continue
        mem = mems[-1]
        if mem['open'] and nameish(t) and len(t.split()) >= 2:   # no line ending in a colon: the names begin ("и тоа;")
            mem['open'] = False
        if mem['open']:
            mem['intro'].append(ln)
            if ':' in t:
                mem['open'] = False
        else:
            mem['body'].append(ln)
    return mems


def given_names(mems: list[dict]) -> Counter:
    """the book's own given names: the word beside a surname in names of two words"""
    given = Counter()
    for mem in mems:
        for ln in mem['body']:
            words = [w for w in re.sub(r'[\d—–\-,.()„“"]+', ' ', mend(ln['text'])).split() if not INITIAL.match(w + '.')]
            if len(words) == 2 and SURNAME.search(words[0]) and not SURNAME.search(words[1]):
                given[words[1]] += 1
            elif len(words) == 2 and SURNAME.search(words[1]) and not SURNAME.search(words[0]):
                given[words[0]] += 1
    return Counter({w: c for w, c in given.items() if c >= 2})


def read_memorial(mem: dict, given: Counter) -> tuple[list[dict], Counter]:
    """the memorial's people: [{'p', 'lines', 'role', 'page', 'col', 'x', 'y'}], and what was left out"""
    intro = re.sub(r'-\s+', '', ' '.join(ln['text'] for ln in mem['intro']))
    mode = mode_of(intro)
    out, skipped = [], Counter()
    body = mem['body']
    # a run of names with commas (a village's memorial): the paragraph whole, split at the commas and the last "и"
    if body and ',' in body[0]['text'] and not YEARS.search(body[0]['text']) and 'загинал' not in body[0]['text']:
        run = []
        for ln in body:
            if prose(ln['text']) and run and run[-1]['text'].rstrip().endswith('.'):
                break
            run.append(ln)
        text = re.sub(r'-\s*\n\s*', '', '\n'.join(ln['text'] for ln in run)).replace('\n', ' ')
        for part in re.split(r',\s*|\s+и\s+', text.strip(' .')):
            out.append({'text': part.strip(' .'), 'cont': [], 'mode': mode, 'ln': run[0]})
        body = body[len(run):]
    order_votes = Counter()
    cur = None
    state = mode
    if mem['intro'] and SUB_FIGHTERS.search(mend(mem['intro'][-1]['text'])):
        state = 'fighter'                           # Argulica's "Паднати борци:" ends the intro
    after_born = False
    for ln in body:
        t = mend(ln['text'])
        if ln['text'].strip() in KEEP_LABELS:
            continue
        if re.match(r'^ПРЕЖИВЕАНИ', ln['text'].strip()):
            state = 'out'                           # the survivors of a village's shooting (Besvica, Prždevo)
            cur = None
            continue
        if cur and COUNTRY.match(t):
            cur['cont'].append(t)                   # Prilep's "СССР", "Италија" under a foreign fighter's years
            continue
        if cur and re.fullmatch(rf'\(([{CU}][{CL}]+(?:\s+[{CU}][{CL}]+)?)\)', t):
            cur['also'] = t.strip('()')             # Radoviš's "(Худаверлија)": his other name
            continue
        if SUB_SKIP.search(t) or re.match(r'^(?:\d{1,2}\.\s*)?[Нн]епознат', t) or re.match(r'^[(*]', t) and (prose(t) or 'страна' in t):
            continue                                # an unknown fighter, a note in brackets ("(Западна страна — ...)")
        t = t.lstrip('. ')                          # "........Дуро (Презимето не се чита)"
        if OTHER_WAR.search(t):
            state = 'other war'
            cur, after_born = None, False
            continue
        if SUB_FIGHTERS.search(t) and len(t) < 60:
            state = 'fighter' if mode in ('mixed', 'fighter', 'out') else mode
            cur, after_born = None, False
            continue
        if (re.match(r'^\(?[^a-zа-я]*ЖФТ|^\(?\s*(?:ЖФТ|[Жж]ртви)', t) or (SUB_OUT.search(t) and len(t) < 40 and t.startswith('('))
                or re.match(r'^[Жж]ртви на фашис', t)):     # "Жртви на фашистичкиот терор:" (Prždevo, Argulica)
            state = 'out'
            cur, after_born = None, False
            continue
        if t in ('Борци',):
            state = 'fighter'
            continue
        if HERO.fullmatch(t.rstrip(':')):
            mem.setdefault('_hero_next', True)
            continue
        if cur and HERO.fullmatch(t.strip('() ')):
            cur['hero'] = True                      # Prilep's "(народен херој)" under the name
            continue
        if cur and (PLACE_LINE.match(t) or BORN.match(t) or PLACE_YEAR.match(t) or re.fullmatch(r'[\d\s—–\-.г()/?]+(?:(?:с\.|село|од)?\s*[{0}][{1}]+\.?(?:\s+[{0}][{1}]+)?)?\.?'.format(CU, CL), t)):
            cur['cont'].append(t)
            after_born = bool(BORN.match(t))
            continue
        if cur and after_born and (prose(t) or re.match(rf'^[{CL}]', t)):
            cur['cont'].append(t)                   # "сар на баталјон -- народен херој на СФРЈ"
            continue
        if re.fullmatch(r'[\d\s—–\-.г()/?]+', t) or t.endswith(':') or re.match(rf'^[{CL}]', t):
            continue                                # the years of a name left out, a heading's tail, a sentence's end
        if prose(t):
            cur, after_born = None, False
            continue
        if (cur and (ln['page'], ln['col']) == (cur['ln']['page'], cur['ln']['col']) and 8 < ln['x'] - cur['ln']['x'] < 40
                and len(t.split()) <= 3 and not YEARS.search(t)
                and not (len(t.split()) >= 2 and any(SURNAME.search(w) and len(w) > 4 for w in t.split()))):
            cur['cont'].append(t)                   # Kičevo's place under the name, "с. Б. Поњана"
            continue
        caps = mem['key'] == '32/32' and bool(re.fullmatch(rf'[{CU}]+\s+[{CU}]\.\s+[{CU}]+', ln['text'].strip()))
        cur = {'text': t, 'cont': [], 'mode': state, 'ln': ln, 'hero': mem.pop('_hero_next', False) or caps}   # Kumanovo's six heroes in capitals
        out.append(cur)
        after_born = False
    people = []
    for it in out:
        if it['mode'] == 'out':
            skipped['victims of terror'] += 1
            continue
        if it['mode'] == 'mixed':
            skipped['mixed (references only)'] += 1
            HELD.append((mem['key'], ' / '.join([it['text']] + it['cont'])))
            it['ref_only'] = 'mixed'
        if it['mode'] == 'other war' or (mem['key'] in YEARS_ONLY and not re.search(r'1[89]\d\d\s*[-—–]+\s*194\d', it['text'])):
            skipped['other wars'] += 1
            continue
        words = [w for w in re.sub(r'[\d—–\-,.()„“"*]+', ' ', it['text']).split()]
        if len(words) >= 2:
            a, b = words[0], words[-1]
            if SURNAME.search(a) and not SURNAME.search(b):
                order_votes['last'] += 1
            elif SURNAME.search(b) and not SURNAME.search(a):
                order_votes['given'] += 1
        people.append(it)
    order = 'last' if order_votes['last'] >= order_votes['given'] else 'given'
    res, above = [], ''
    for it in people:
        p = person(it['text'], order, given)
        if p and mem['key'] in INITIAL_SURNAME and p.get('father') and not p['last']:
            p['last'], p['father'] = p['father'] + '.', ''
        if p is None:
            skipped['unread'] += 1
            print('UNREAD', mem['key'], it['text'][:80])
            continue
        if p.get('family'):
            skipped['family'] += 1
            continue
        p['hero'] = p['hero'] or it.get('hero', False)
        if it.get('also') and p['place']:
            p['place'] = it['also']                 # Radoviš: the village's name in brackets under its misprint
        elif it.get('also') and not p.get('also'):
            p['also'] = it['also']
        if mem['key'] in NICK_DASH and p['place'] and not p['nick'] and len(p['place'].split()) == 1:
            p['nick'], p['place'] = p['place'], ''  # Bitola's graves: "Наумов Стеван — Стив народен херој"
        for c in it['cont']:
            b = BORN.match(c)
            if b:
                if p['place'] and not p['nick']:  # "Естреја А. Овадија -- Мара" / "родена во Битола 1922 г.": a nickname
                    p['nick'] = p['place']
                p['place'], p['born'] = b.group(1), b.group(2)
                p['role_text'] = b.group(3) or ''
            elif PLACE_LINE.match(c):
                m = PLACE_LINE.match(c)
                p['place'] = m.group(1).strip(' ,.')
                p['died'] = m.group(2) or p['died']
            elif PLACE_YEAR.match(c):                   # "Слатино 1923 г.", "професор — Охрид 1909 г.": born there then
                m = PLACE_YEAR.match(c)
                p['place'], p['born'] = m.group(2), m.group(3)
                if m.group(1):
                    p['role_text'] = m.group(1)
            elif YEARS.search(c):
                born, died, rest = years(c)
                p['born'], p['died'] = born or p['born'], died or p['died']
                rest = re.sub(r'^(?:г\.?\s*)?(?:с\.\s*|село\s+|од\s+)?', '', rest.strip())   # "1912—1944 г. с. Мидинци"
                if re.match(rf'^[{CU}][{CL}]+', rest):
                    p['place'] = rest.strip(' .')
            elif re.match(rf'^[{CU}]', c) and not prose(c):
                p['place'] = c.strip(' .')
            if HERO.search(c) or re.search(r'\bн\.\s*херој', c):
                p['hero'] = True
        if p['born'] and int(p['born']) < 1850:
            p['born'] = str(int(p['born']) + 100)  # "1821—1945": the OCR's 8 for 9
        if p['died'] and int(p['died']) > 1945 and not it.get('ref_only'):
            # a death after the war: the veterans and their families buried later in the Partisan graves (Bitola's third
            # plot, Tetovo, Gostivar), or a year misread; references only, as the mixed lists' names
            skipped['died after the war (references only)'] += 1
            HELD.append((mem['key'], it['text']))
            it['ref_only'] = 'postwar'
        if p.pop('ditto', False):
            p['place'] = p['place'] or above
        above = p['place']
        res.append({'p': p, 'text': ' / '.join([it['text']] + it['cont']), 'role': 'activist' if it['mode'] == 'activist' else None,
                    'page': it['ln']['page'], 'ref_only': it.get('ref_only')})
    return res, skipped, intro, mode


def main():
    pdf = Path(sys.argv[sys.argv.index('--pdf') + 1]) if '--pdf' in sys.argv else PDF
    words = page_words(pdf)
    lines = [ln for n in PAGES for ln in page_lines(n, words[str(n)])]
    mems = memorials(lines)
    given = given_names(mems)
    entries, counts, seen = [], Counter(), set()
    for k, mem in enumerate(mems, 1):
        if mem['key'] in PROSE:
            people = [{'p': {**{'father': '', 'nick': '', 'born': '', 'died': d.get('year', ''), 'place': '', 'hero': False}, **p},
                       'text': txt, 'role': None, 'page': mem['page'], 'death': d, 'latin_done': True}
                      for p, d, txt in PROSE[mem['key']]]
            skipped, intro, mode = Counter(), ' '.join(ln['text'] for ln in mem['intro']), 'fighter'
        else:
            people, skipped, intro, mode = read_memorial(mem, given)
        counts.update(skipped)
        list_title = TITLES.get(mem['key']) or latin(re.sub(r'-\s+', '', intro)).rstrip(' :;')
        if len(list_title) > 160:                   # the first sentence of a long text
            cut = re.search(r'(?<=[a-zčćžšđ]{4})\.\s+(?=[A-ZČĆŽŠĐ])', list_title)
            list_title = list_title[:cut.start()] if cut else list_title
        place = latin(re.sub(r'^[мс]\.\s*', '', mem['place']))
        if '--memorials' in sys.argv:
            print(f"{k:3} {mem['key']:8} {place:22} {mode:8} {len(people):4} {dict(skipped)} | {list_title[:90]}")
        numbers = iter(range(1, 900))
        held = iter(range(901, 1000))   # the names taken as references only, after the memorial's others: their IDs stay
        for it in people:
            i = next(held if it.get('ref_only') else numbers)
            p = it['p']
            conv = (lambda s: s) if it.get('latin_done') else latin
            last, given_name = cap(conv(p['last'])), cap(conv(p['given']))
            father = conv(p['father'])
            sid = f'{PREFIX}{k:03d}{i:03d}'
            assert sid not in seen
            seen.add(sid)
            name = ' '.join(x for x in (last, (father + '.') if len(father) <= 2 and father else father, given_name) if x)
            death = dict(it.get('death') or DEATHS.get(mem['key']) or {})
            if p['died'] and not death.get('year'):
                death['year'] = p['died']
            if death.get('year'):
                death.setdefault('type', 'streljan' if 'стрелан' in intro else 'poginuo')
            info = f"{list_title}: {it['text'] if it.get('latin_done') else latin(it['text'])}"
            born_in = conv(p['place']) if p['place'] else ''
            if mem['key'] in DEATH_PLACE_COLUMN and born_in:
                death['place'], born_in = born_in, ''
            e = {'soldier_id': sid, 'name': name, 'last_name': last, 'also': [], 'first_name': given_name,
                 'nick': cap(conv(p['nick'])), 'fathers_name': father,
                 'birth_year': p['born'], 'born_in': born_in,
                 'death_year': death.get('year', ''), 'survived': False, 'units': UNITS.get(mem['key'], []), 'additional_info': info,
                 'list': list_title, 'memorial': f"{mem['key']} {place}",
                 'region': re.sub(r'\bI\b', 'i', latin(mem['region']).title()),
                 'book_title': TITLE, 'source_url': URL.format(it['page'] - 1), 'source_page': it['page'] + BOOK_PAGE}
            for key, field in (('date', 'death_date'), ('place', 'death_place'), ('type', 'death_type')):
                if death.get(key):
                    e[field] = death[key]
            if p.get('also'):
                e['also'] = [latin(p['also'])]
            if p['hero']:
                e['hero'] = True
            if it['role']:
                e['role'] = it['role']
            if e['death_year'] > '1945':
                e['death_type'] = 'umro'
            if it.get('ref_only'):
                # the user's decision of 2026-11-27: a name of a memorial that lists fighters and victims of terror together
                # ('mixed') or of one who died after the war ('postwar') is a reference to a record already on the site,
                # never a record of its own (build_ostali_borci.py)
                e['reference_only'] = it['ref_only']
            entries.append(e)
            counts['reference only' if it.get('ref_only') else 'activist' if it['role'] else 'fighter'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, 'from', len(mems), 'memorials', dict(counts))
    if '--held' in sys.argv:
        for key, text in HELD:
            print('HELD', key, text)
    if '--sample' in sys.argv:
        random.seed(7)
        for e in random.sample(entries, min(int(sys.argv[sys.argv.index('--sample') + 1]), len(entries))):
            print(f"  {e['name']!r} b.{e['birth_year']} {e['born_in']!r} † {e['death_year']} {e.get('role', '')} "
                  f"| {e['additional_info'][-90:]}")


if __name__ == '__main__':
    main()
