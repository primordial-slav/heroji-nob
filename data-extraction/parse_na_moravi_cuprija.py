"""
Dimitrije Đulić, Miodrag Milačić, Hronika Ćuprije ("Na Moravi Ćuprija" on znaci.org 00003/636; Opštinski odbor SUBNOR-a,
Ćuprija 1977) -> website/public/pdfs/na-moravi-cuprija.pdf: a book across units, its fighters added to the records of
the soldiers it describes (scripts/match_references.py), the others to Borci drugih jedinica.

The site's PDF holds the book's lists, cut from the whole book (00003/636.pdf, 469 pages):
    pages 1-2   (book pp. 337-338, its pdf 395-396): the area's 27 first fighters of 1941 ("prvoborci"), one column:
                "1. Алексић Милан, земљорадник из Мијатовца;" (survivors among them)
    pages 3-7   (book pp. 379-383, pdf 437-441): "Списак палих бораца у току НОБ као и жртава фашистичког терора",
                two columns, by village of srez Ravanički (1. Batinac ... 12. Ostrikovac) and Ćuprija town; each village's
                "Погинули у НОБ" (fighters) apart from its "Жртве фашистичког терора" (victims, with who killed them:
                Немци, ДМ, СДС). The book's totals: 22 first fighters and 154 fighters fallen, 176; 160 victims.
    pages 8-23  (photo plates, pdf 442-457): "Изгинули у НОР-у и жртве фашистичког терора Ћуприје и околине", six
                portraits a page, each captioned "Мијајловић Р. Сава / Батинац, 1922—1944." (victims "ЖФТ").
    pages 24-33 (book pp. 385-395, pdf 458-467): the first KPJ cells (1944-May 1945), SKOJ organisations and the first
                NOO (October-November 1944) in the villages and the town, with their members, one column.

Read: the fighters of the list (and the three who fell freeing Ćuprija in October 1944, whom the book's total counts),
with the years their photo's caption gives; the first fighters, each added to his entry in the list of the fallen or an
entry of his own (one man, one entry); the members of the party cells, SKOJ and the NOO as role 'activist' (the
mixed-lists rule; 00's word of 2026-12-03), one entry a person and village, his offices joined. Out: the victims of
terror, the four names of Ostrikovac printed under no heading (two of them are Supska's victims), and Mijatovac's three
killed by mortar fire when the village was freed (two women; nothing says they fought).

Output: data-extraction/znaci/na-moravi-cuprija-entries.json, IDs 9185 + six digits: the fallen in the book's order
from 000001, first fighters not among the fallen from 001001, activists from 002001 (numbers found later go after the
last of their kind).

Usage: python data-extraction/parse_na_moravi_cuprija.py [--print]
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

import pdfplumber

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'scripts'))
import entry_boxes  # noqa: E402
from _parser_scaffold import cyrillic_to_latin  # noqa: E402
from pdf_coords import viewer_words  # noqa: E402
from safe_write import write_text  # noqa: E402

PDF = 'na-moravi-cuprija.pdf'
PDF_PATH = HERE.parent / 'website' / 'public' / 'pdfs' / PDF
OUT = HERE / 'znaci' / 'na-moravi-cuprija-entries.json'
PREFIX = '9185'
BOOK_TITLE = 'Hronika Ćuprije'
WHOLE = 'https://znaci.org/00003/636.pdf'
# the site's page -> the whole book's PDF page (for each entry's source_url) and the printed page
WHOLE_PAGE = {1: 395, 2: 396, **{p: 434 + p for p in range(3, 34)}}
PRINTED = {1: 337, 2: 338, 3: 379, 4: 380, 5: 381, 6: 382, 7: 383, 24: 385, 25: 386, 26: 387, 27: 388, 28: 389,
           29: 391, 30: 392, 31: 393, 32: 394, 33: 395}
TWO_COLUMNS = range(3, 24)
GUTTER_AT = {8: 200.0}      # the first photo page: its title runs across the gutter

# the text layer's slips, read on the scan; in Cyrillic, before anything else
FIX = [
    (r'\b[БЕНКВИП]уприј', 'Ћуприј'), (r'\b[БЕНКВИП]УПРИЈ', 'ЋУПРИЈ'), (r'ослобоћ', 'ослобођ'),(r'Н\\тхрије', 'Ћуприје'), (r'А>', 'Љ'), (r'\bЛз', 'Љ'), (r'Мњ\\ановић', 'Милановић'),
    (r'\bБорћевић', 'Ђорђевић'), (r'\bБорђевић', 'Ђорђевић'), (r'\bБурћевић', 'Ђурђевић'), (r'\bБорће\b', 'Ђорђе'),
    (r'Ковачевић Бура', 'Ковачевић Ђура'), (r'Ковачевић Буро', 'Ковачевић Ђуро'), (r'\bБуровић', 'Ђуровић'),
    (r'Боривоје Бурић', 'Боривоје Ђурић'), (r'Димитрије Булић', 'Димитрије Ђулић'), (r'\bБелиј', 'Ћелиј'),
    (r'Анћелковић', 'Анђелковић'), (r'Аранћел', 'Аранђел'), (r'Мнлетић', 'Милетић'), (r'Милутиковић', 'Милутиновић'),
    (r'Никодијсвић', 'Никодијевић'), (r'Траиловић 3\.', 'Траиловић З.'), (r'Кугфесу', 'Купресу'), (r'\bиог\.', 'пог.'),
    (r'\bиогинуо', 'погинуо'), (r'земљорад(?:ншс|шж|гшк|иик|ннк|шпс)', 'земљорадник'), (r'земљорадннк', 'земљорадник'),
    (r'учнтељ', 'учитељ'), (r'секрстар', 'секретар'), (r'друтови', 'другови'), (r'Мнхајловић', 'Михајловић'),
    (r'ВЛАТТТКА', 'ВЛАШКА'), (r'Новаковнћ', 'Новаковић'), (r'Хошић 11анта', 'Хошић Панта'), (r'Спаснћ', 'Спасић'),
    (r'Мартиновић Стојаи', 'Мартиновић Стојан'), (r'Милетић Милуи', 'Милетић Милун'), (r'Милоеав', 'Милосав'),
    (r'Љубнсав', 'Љубисав'), (r'смањсн', 'смањен'), (r'Преузнмање', 'Преузимање'), (r'милидиј', 'милициј'),
    (r'Батипац', 'Батинац'), (r'Аамњановић', 'Дамњановић'), (r'„Штигли-', '„Штигли'), (r'Нсмци', 'Немци'),
    (r'тсрора', 'терора'), (r'фаишстичког', 'фашистичког'), (r'Пошнули', 'Погинули'), (r'скојсвск', 'скојевск'),
    (r'земллрад', 'земљорад'), (r'ДобросавДЈевић', 'Добросављевић'), (r'\bМнл', 'Мил'), (r'Мптровић', 'Митровић'),
    (r'\s+_$', ''), (r'Ж\.\s*Ф\.\s*Т\.', 'ЖФТ'), (r'иису могли бнти', 'нису могли бити'), (r'Велњмановић', 'Велимановић'),
]
VILLAGES = {'БАТИНАЦ': 'Batinac', 'БИГРЕНИЦА': 'Bigrenica', 'ВИРИНЕ': 'Virine', 'ВЛАШКА': 'Vlaška',
            'ИВАНКОВАЦ—ПАЉАНЕ': 'Ivankovac—Paljane', 'ПАЉАНЕ—ИВАНКОВАЦ': 'Ivankovac—Paljane', 'ИСАКОВО': 'Isakovo',
            'ЈОВАЦ': 'Jovac', 'КРУШАР': 'Krušar', 'МИЈАТОВАЦ': 'Mijatovac', 'СЕЊЕ': 'Senje', 'СУПСКА': 'Supska',
            'ОСТРИКОВАЦ': 'Ostrikovac', 'ЋУПРИЈА': 'Ćuprija'}
PLACE_CYR = {'Батинац', 'Бигреница', 'Вирине', 'Влашка', 'Исаково', 'Јовац', 'Крушар', 'Мијатовац', 'Сење', 'Супска',
             'Остриковац', 'Ћуприја', 'Паљане—Иванковац', 'Иванковац—Паљане', 'Паљане'}
# the first fighters' places, as printed (genitive or locative) -> the place
FROM = {'Ћуприје': 'Ćuprija', 'Ћуприји': 'Ćuprija', 'Мијатовца': 'Mijatovac', 'Јовца': 'Jovac', 'Крушара': 'Krušar',
        'Иванковац': 'Ivankovac—Paljane'}
# a first fighter of 1941 -> his entry in the list of the fallen where the two lists spell him otherwise
# a photo's caption -> the entry in the list of the fallen, where the book spells the man otherwise under his photo (each
# read on the scan, the only man of his village whom it can be; the caption's own spelling is kept in the entry's text)
CAPTION_SAME = {('Rakić', 'Ljubiša', 'Virine'): ('Rakić', 'Ljuba'), ('Đorđević', 'Borislav', 'Jovac'): ('Đorđević', 'Borisav'),
                ('Ivković', 'Krstivoje', 'Mijatovac'): ('Ivković', 'Krsta'),
                ('Vujičić', 'Dušan', 'Ivankovac—Paljane'): ('Vučić', 'Dušan'),
                ('Pašić', 'Ilija', 'Ivankovac—Paljane'): ('Pešić', 'Ilija'), ('Malenović', 'Milisav', 'Senje'): ('Malenović', 'Milosav')}
SAME_MAN = {('Kovačević', 'Đuro'): ('Kovačević', 'Đura'), ('Simonović', 'Rade'): ('Simonović', 'Radomir')}


def fix(t: str) -> str:
    for a, b in FIX:
        t = re.sub(a, b, t)
    return t


def lat(t: str) -> str:
    return cyrillic_to_latin(t)


def fold(t: str) -> str:
    return ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if unicodedata.category(c) != 'Mn').replace('đ', 'd')


# ---------------------------------------------------------------- lines

def page_lines(pdf) -> list[dict]:
    """Every line as {page, col, x, y, x1, y1, text}: in reading order, a two-column page's left column first."""
    out = []
    for pno, page in enumerate(pdf.pages, 1):
        ws = [w for w in viewer_words(page) if w['text'].strip()]
        if pno in TWO_COLUMNS:
            g = GUTTER_AT.get(pno) or entry_boxes.find_gutter(ws, float(page.width))
            cols = [[w for w in ws if w['x0'] < g], [w for w in ws if w['x0'] >= g]]
        else:
            cols = [ws]
        for c, cw in enumerate(cols):
            rows: list[list] = []
            for w in sorted(cw, key=lambda w: (w['top'], w['x0'])):
                for r in rows:
                    if abs(r[0] - w['top']) < 3:
                        r[1].append(w)
                        break
                else:
                    rows.append([w['top'], [w]])
            for top, r in sorted(rows, key=lambda r: r[0]):
                r.sort(key=lambda w: w['x0'])
                text = fix(' '.join(w['text'] for w in r))
                # the words as fixed: the line's own where the fixes kept its words (a fix may take two: "Хошић 11анта")
                fixed = text.split() if len(text.split()) == len(r) else [fix(w['text']) for w in r]
                out.append({'page': pno, 'col': c, 'x': r[0]['x0'], 'y': min(w['top'] for w in r),
                            'x1': max(w['x1'] for w in r), 'y1': max(w['bottom'] for w in r), 'text': text,
                            'words': [{'page': pno, 'text': t, 'x0': w['x0'], 'x1': w['x1'], 'top': w['top'],
                                       'bottom': w['bottom']} for t, w in zip(fixed, r)]})
    return out


def join(a: str, b: str) -> str:
    """A line and the next: a word broken with a hyphen joined again ("првобо-" + "рац")."""
    if a.endswith('-') and not a.endswith(' -'):
        return a[:-1] + b
    return a + ' ' + b


# ---------------------------------------------------------------- names

NICK = re.compile(r'\s*[„"]([^”"]+)[”"]')


def split_name(s: str, given_first: bool = False) -> dict:
    """'Антић Ј. Сима', 'Милосављевић Илија-Тинкић', 'Симоновић Радомир „Штиглица”', given first where told."""
    s = s.strip().rstrip(',;.')
    nick = ''
    m = NICK.search(s)
    if m:
        nick, s = m.group(1), (s[:m.start()] + s[m.end():]).strip()
    s = re.sub(r'^(?:Инж\.|Др|др)\s+', '', s)
    toks = s.split()
    initial = ''
    for i, t in enumerate(toks):
        if re.fullmatch(r'[А-ЯЂЈЉЊЋЏ]\.', t) and 0 < i < len(toks) - 1:
            initial = t
            toks = toks[:i] + toks[i + 1:]
            break
    if given_first:
        toks = toks[1:] + toks[:1] if len(toks) >= 2 else toks
    last = toks[0] if toks else ''
    first = ' '.join(toks[1:])
    if '-' in first and not nick:
        first, nick = first.split('-', 1)
    if '-' in last and len(toks) >= 2 and given_first:           # "Милорад Илић-Ера"
        last, nick = last.split('-', 1)
    name = ' '.join(x for x in (last, initial, first) if x)
    return {'last_name': lat(last), 'first_name': lat(first), 'fathers_name': lat(initial), 'nick': lat(nick),
            'name': lat(name)}


def entry(num: int, who: dict, info: str, line: dict, **fields) -> dict:
    e = {'soldier_id': f'{PREFIX}{num:06d}', 'name': who['name'], 'last_name': who['last_name'], 'also': [],
         'first_name': who['first_name'], 'nick': who['nick'], 'fathers_name': who['fathers_name'],
         'birth_year': '', 'born_in': '', 'death_year': '', 'units': [], 'additional_info': info}
    e.update(fields)
    e.update(book_title=BOOK_TITLE, source_url=f"{WHOLE}#page={WHOLE_PAGE[line['page']]}",
             source_page=PRINTED.get(line['page'], ''), pdf_file=PDF, pdf_page=line['page'],
             pdf_x=round(line['x'], 1), pdf_y=round(line['y'], 1))
    return e


def born_in(village: str) -> str:
    return 'Ćuprija' if village == 'Ćuprija' else f'{village}, Ćuprija'


# ---------------------------------------------------------------- the list of the fallen (pages 3-7)

def fallen(lines: list[dict]) -> list[dict]:
    """[{village, context, num, text, line}] for each fighter of the list."""
    out, village, section, context, cur, pending = [], None, None, '', None, False
    for ln in [x for x in lines if 3 <= x['page'] <= 7]:
        t = ln['text'].strip()
        if re.fullmatch(r'\d{3}', t) or t.startswith('Свега') or re.match(r'^(?:целом срезу|у овом срезу|фаш\. терора|Укупно)', t):
            cur = None
            continue
        if re.fullmatch(r'[ЋБ]\s*У\s*П\s*Р\s*И\s*Ј\s*А', t):
            village, section, cur = 'Ćuprija', None, None
            continue
        m = re.match(r'^(\d+)\.\s+([А-ЯЂЈЉЊЋЏ][А-ЯЂЈЉЊЋЏ—\-]+)$', t)
        if m and m.group(2) in VILLAGES:
            village, section, cur = VILLAGES[m.group(2)], None, None
            continue
        if t.startswith('Погинули у НОБ'):
            section, context, cur, pending = 'fighter', 'poginuli u NOB u periodu od', None, True
            continue
        if t.startswith('ПОГИНУЛИ У НАРОДНО'):
            section, context, cur, pending = 'fighter', 'poginuli u narodnooslobodilačkoj borbi', None, False
            continue
        if t.startswith('Погинули приликом борб'):
            section = 'liberation' if village == 'Ćuprija' else 'skip'
            context, cur, pending = 'poginuli prilikom borbe za', None, True
            continue
        if t.startswith('Жртве'):
            section, cur, pending = 'victim', None, False
            continue
        if t in ('ОСЛОБОДИЛАЧКОЈ БОРБИ',) or t.startswith(('СПИСАК', 'ЖРТАВА', 'ЊЕГОВИХ', 'У ТОКУ НОБ', 'ТЕРОРА ОКУПАТОРА',
                                                             'САРАДНИКА', 'НАПОМЕНА', 'ДМ =')):
            continue
        m = re.match(r'^(\d+)\.?\s+(\S.*)$', t)
        if m and not t[0:4].isdigit():
            pending = False
            if section in ('fighter', 'liberation') and village:
                cur = {'village': village, 'context': context, 'section': section, 'num': int(m.group(1)),
                       'text': m.group(2), 'line': ln}
                out.append(cur)
            else:
                cur = None
            continue
        if pending:                                         # the heading's own second and third lines
            context = join(context, lat(t)) if context.endswith('-') else context + ' ' + lat(t)
            continue
        if cur is not None and ln['x'] > cur['line']['x'] + 4:
            cur['text'] = join(cur['text'], t)
    return out


def fallen_entry(f: dict) -> tuple[dict, dict]:
    head, _, rest = f['text'].partition(',')
    m = NICK.search(f['text'])
    if m and m.start() < len(head) + 2:                     # „Штиглица”, with a comma inside the quotes' line
        head = f['text'][:m.end()]
        rest = f['text'][m.end():].lstrip(', ')
    who = split_name(head)
    rest = rest.strip().rstrip('.')
    ctx = re.sub(r'\s+', ' ', f['context']).replace('— okto- bra', '— oktobra').replace('okto-bra', 'oktobra').strip()
    ctx = re.sub(r'\s*—\s*', ', ', ctx).rstrip('.')
    info = f"Spisak palih boraca u toku NOB, {f['village']} ({ctx}): {f['num']}. {who['name']}" + \
        (f" {('„' + who['nick'] + '”') if who['nick'] and '„' in f['text'] else ''}".rstrip() if who['nick'] else '') + \
        (f", {lat(rest)}" if rest else '')
    years = re.findall(r'\b(19[4-5]\d)\b', rest)
    death = years[-1] if years else ''
    return who, {'info': info.replace('  ', ' '), 'death_year': death, 'born_in': born_in(f['village']),
                 'village': f['village'], 'survived': False}


# ---------------------------------------------------------------- the first fighters (pages 1-2)

def first_fighters(lines: list[dict]) -> list[dict]:
    out, cur, on = [], None, False
    for ln in [x for x in lines if x['page'] <= 2]:
        t = ln['text'].strip()
        if 'броју првобораца' in t:
            on = True
            continue
        if not on:
            continue
        if t.startswith('1943. ГОДИНА') or re.fullmatch(r'(?:\d+ Хроника.*)?\d{3}', t) or 'Хроника' in t:
            if t.startswith('1943.'):
                break
            continue
        m = re.match(r'^(\d+)\.\s+(\S.*)$', t)
        if m:
            cur = {'num': int(m.group(1)), 'text': m.group(2), 'line': ln}
            out.append(cur)
        elif cur is not None:
            cur['text'] = join(cur['text'], t)
    return out


def first_fighter_parts(f: dict) -> tuple[dict, str, str]:
    text = f['text'].rstrip(';.')
    head, _, rest = text.partition(',')
    who = split_name(head)
    place = ''
    m = re.search(r'(?:из|у)\s+([А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)\s*$', rest) or re.search(r',\s*([А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)\s*$', rest)
    if m:
        place = FROM.get(m.group(1), lat(m.group(1)))
    return who, lat(rest.strip()), place


# ---------------------------------------------------------------- the photos' captions (pages 8-23)

def captions(lines: list[dict]) -> list[dict]:
    """[{who, village, born, died, zft, page, col, name line, place line}]"""
    out = []
    by_col: dict = {}
    for ln in [x for x in lines if 8 <= x['page'] <= 23]:
        by_col.setdefault((ln['page'], ln['col']), []).append(ln)
    place_re = '|'.join(sorted(PLACE_CYR, key=len, reverse=True))
    for (page, col), lns in sorted(by_col.items()):
        name = None
        for ln in lns:
            t = ln['text'].strip()
            if t.startswith(('ИЗГИНУЛИ', 'ФАШИСТИЧКОГ', 'Непознати')) or re.fullmatch(r'[,.■\'\d\s]+', t):
                continue
            one = re.match(rf'^(.+?),\s*({place_re})\b(.*)$', t)
            if re.match(rf'^({place_re})\b', t) or (one and name is None and not re.match(rf'^({place_re})', t)):
                if one and not re.match(rf'^({place_re})\b', t):
                    name, t = {'text': one.group(1), 'line': ln}, one.group(2) + one.group(3)
                if name is None:
                    continue
                m = re.match(rf'^({place_re})\b,?\s*(ЖФТ|пог\.)?\s*(?:(\d{{4}})?\s*—\s*)?(\d{{4}})?', t)
                village = VILLAGES.get(m.group(1).upper().replace('ПАЉАНЕ—ИВАНКОВАЦ', 'ИВАНКОВАЦ—ПАЉАНЕ'), lat(m.group(1)))
                if m.group(1) == 'Паљане':
                    village = 'Ivankovac—Paljane'
                out.append({'who': split_name(name['text']), 'village': village, 'zft': m.group(2) == 'ЖФТ',
                            'born': m.group(3) or '', 'died': m.group(4) or '', 'page': page, 'col': col,
                            'name_line': name['line'], 'place_line': ln, 'caption': lat(f"{name['text'].rstrip(', ')}, {t}")})
                name = None
            else:
                name = {'text': join(name['text'], t) if name and name['text'].endswith('-') else t, 'line': ln}
    return out


# ---------------------------------------------------------------- the activists (pages 24-33)

KIND_HEAD = [('ФОРМИРАЊЕ ПАРТИЈСКИХ', 'Prve partijske ćelije u selima sreza Ravaničkog i u Ćupriji 1944–1945'),
             ('ФОРМИРАЊЕ СКОЈЕВСКИХ', 'Skojevske organizacije u selima i u Ćupriji 1944–1945'),
             ('ПРВИ НАРОДНООСЛОБОДИЛАЧКИ', 'Prvi narodnooslobodilački odbori u srezu Ravaničkom i u Ćupriji, oktobar–novembar 1944')]
SURNAME_END = re.compile(r'(?:ић|ски|цки|чки)$')


GIVEN_FIRST = {'Станко Мрак'}       # neither word ends as a surname does; the station's commander, Mrak Stanko


def given_first(name: str, default: bool) -> bool:
    name = name.strip().rstrip(',;.')
    if name in GIVEN_FIRST:
        return True
    toks = [t for t in re.sub(NICK, '', name).split() if not re.fullmatch(r'[А-ЯЂЈЉЊЋЏ]\.', t)]
    if len(toks) < 2:
        return default
    a, b = SURNAME_END.search(toks[0].split('-')[0]), SURNAME_END.search(toks[-1].split('-')[0])
    if a and not b:
        return False
    if b and not a:
        return True
    return default


def _tok(s: str) -> str:
    return fold(s.strip('„”"“(),;.:'))


def name_box(words: list[dict], start: int, name: str) -> tuple[dict | None, int]:
    """The box of a name's own words among an item's words, looked for from start on (the names of a list come in
    their order): ({pdf_page, pdf_x, pdf_y, pdf_x_end, pdf_y_end[, pdf_x_left, pdf_rects]}, the index after it), or
    (None, start) where the words aren't found as printed (a name broken over two lines)."""
    toks = [t for t in (_tok(x) for x in name.split()) if t]
    if not toks:
        return None, start
    # a word broken at a line's end ("Ан-" / "тић,") is read whole, its box both pieces
    units, i = [], start
    while i < len(words):
        if words[i]['text'].endswith('-') and len(words[i]['text']) > 1 and i + 1 < len(words):
            units.append((_tok(words[i]['text'][:-1] + words[i + 1]['text']), i, i + 2))
            i += 2
        else:
            units.append((_tok(words[i]['text']), i, i + 1))
            i += 1
    for u in range(len(units)):
        k = 0
        while k < len(toks) and u + k < len(units) and units[u + k][0] == toks[k]:
            k += 1
        if k == len(toks):
            a, b = units[u][1], units[u + k - 1][2]
            ws = [w for w in words[a:b] if w['page'] == words[a]['page']]
            segs: list[list[dict]] = []
            for w in ws:
                if segs and abs(segs[-1][-1]['top'] - w['top']) < 4:
                    segs[-1].append(w)
                else:
                    segs.append([w])
            rects = [[round(min(w['x0'] for w in s), 1), round(min(w['top'] for w in s), 1),
                      round(max(w['x1'] for w in s), 1), round(max(w['bottom'] for w in s), 1)] for s in segs]
            box = {'pdf_page': ws[0]['page'], 'pdf_x': rects[0][0], 'pdf_y': rects[0][1],
                   'pdf_x_end': max(r[2] for r in rects), 'pdf_y_end': max(r[3] for r in rects)}
            if min(r[0] for r in rects) < rects[0][0]:
                box['pdf_x_left'] = min(r[0] for r in rects)
            if len(rects) > 1:
                box['pdf_rects'] = rects
            return box, b
    return None, start


def activists(lines: list[dict]) -> list[dict]:
    """[{who, village, kind, group, duty, line}]: one a printed name. The pages' lines are first joined into items (a
    numbered line, an office ("Председник: ..."), a heading, a sentence of the text, or a member's own short line, with
    the lines that carry it on), then read."""
    out = []
    member_line = re.compile(r'^[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+(?:-[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)? [А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+'
                             r'(?:-[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)?(?:,[^;]*)?[;.]$')
    office = re.compile(r'^(Председник|Потпредседни\w*|Секретар|Благајник|Повереник[^:]*|Персонални референт):\s*(.*)$')
    prose = ('Мећутим', 'После непун', 'Крајем 1944', 'Формиран је после', 'Касније је', 'Главни послови', 'Било је',
             'Одмах после', 'Активи', 'Чланови скојевских', 'Први народноослободилачки', 'НАПОМЕНА')
    items: list[list] = []
    for ln in [x for x in lines if x['page'] >= 24]:
        t = ln['text'].strip()
        if re.fullmatch(r'\d{3}', t) or 'Хроника' in t:
            continue
        new = (re.match(r'^\d{1,2}\.\s+[А-ЯЂЈЉЊЋЏ]', t) or office.match(t) or t.startswith('Чланови:') or t.isupper()
               or t.startswith(prose) or (member_line.match(t) and len(t) < 60))
        if new or not items:
            items.append([ln, t, [ln]])
        else:
            items[-1][1] = join(items[-1][1], t)
            items[-1][2].append(ln)
    kind, village, group, default, skip = None, None, '', False, False
    words, pos = [], 0

    def add(name: str, duty: str, ln: dict, gf: bool):
        nonlocal pos
        name, duty = name.strip().rstrip(',;.'), duty.strip()
        m = re.match(r'^(.*?)\s*\(([^)]*)\)$', name)
        if m:
            name, duty = m.group(1), (m.group(2) + (', ' + duty if duty else ''))
        if not name or not re.match(r'[А-ЯЂЈЉЊЋЏ]', name) or len(name.split()) < 2:
            return
        box, pos = name_box(words, pos, name)
        out.append({'who': split_name(name, gf), 'village': village, 'kind': kind, 'group': group,
                    'duty': lat(duty.rstrip(';.,')), 'line': ln, 'box': box, 'printed': name})
    for ln, t, ils in items:
        words, pos = [w for x in ils for w in x['words']], 0
        head = next((title for key, title in KIND_HEAD if t.startswith(key)), None)
        if head:
            kind, village, group, skip = head, None, '', False
            continue
        if t.startswith('СРЕСКИ НАРОДНООСЛОБОДИЛАЧКИ ОДБОР'):
            village, group, default, skip = 'Ćuprija', 'Sreski narodnooslobodilački odbor za srez Ravanički', True, False
            continue
        if re.sub(r'\s', '', t) == 'ЋУПРИЈА':
            village, group, default, skip = 'Ćuprija', 'Prvi narodnooslobodilački odbor u Ćupriji, 22. oktobra 1944', True, False
            continue
        if t.startswith(('НАПОМЕНА', 'Главни послови')):
            skip = True
            continue
        if t.isupper():
            continue
        if t.startswith('Мећутим, овај одбор био је кратког века'):
            group = 'novi NOO u Supskoj'
            continue
        if t.startswith('Крајем 1944'):
            group = 'NOO u Ćupriji izabran 31. decembra 1944'
            continue
        if t.startswith('Чланови скојевских актива'):
            group, default = 'članovi skojevskih aktiva u Ćupriji', False
            continue
        if t.startswith('Одмах после формирања партијске'):
            group, default = 'Sresko povereništvo (Sreski komitet KPJ)', False
            continue
        if t.startswith(prose) or skip:
            continue
        m = re.match(r'^(\d+)\.\s+([А-ЯЂЈЉЊЋЏ][А-ЯЂЈЉЊЋЏ—\-]+):\s*(.*)$', t)
        if m and m.group(2) in VILLAGES:
            village, group = VILLAGES[m.group(2)], lat(m.group(3))
            default = False
            pros = re.search(r'Формирали су је ([А-ЯЂЈЉЊЋЏ][^.]+?) и ([А-ЯЂЈЉЊЋЏ][^.]+?)\.', m.group(3))
            if pros:                                   # Jovac: its cell's founders, named in the sentence
                for nm in pros.groups():
                    add(nm, 'formirao partijsku organizaciju', ln, True)
            if 'Срески комитет' in m.group(3):
                group, default = 'Sreski komitet SKOJ-a', True
            continue
        if village is None:
            continue
        m = re.match(r'^(\d+)\.\s+(.*?):\s*(.*)$', t)
        if m and ('Ћелија' in m.group(2) or 'Постојале' in m.group(2) or 'Нешто касније' in m.group(2)):
            group = lat(m.group(2))
            for part in [x for x in re.split(r';\s*', m.group(3)) if x.strip()]:
                nm, _, duty = part.partition(',')
                add(nm, duty, ln, given_first(nm, False))
            continue
        m = office.match(t)
        if m:
            role = lat(m.group(1)).lower()
            for part in re.split(r'\s+и\s+(?=[А-ЯЂЈЉЊЋЏ])', m.group(2).rstrip('.')):
                nm, _, duty = part.partition(',')
                add(nm, f'{role}, {duty.strip()}' if duty.strip() else role, ln, True)
            continue
        m = re.match(r'^Чланови:\s*(.*)$', t)
        if m:
            for part in re.split(r';\s*', m.group(1).rstrip('.')):
                nm, _, duty = part.partition(',')
                add(nm, duty, ln, True)
            continue
        m = re.match(r'^\d+\.\s+(.*)$', t)
        body = m.group(1) if m else t
        nk = NICK.search(body)
        nm, _, duty = body.partition(',')
        if nk and nk.start() < len(nm) + 3:
            nm, duty = body[:nk.end()], body[nk.end():].lstrip(', ')
        if m or member_line.match(t):
            add(nm, duty, ln, given_first(nm, default))
    return out


# ---------------------------------------------------------------- main

def main():
    pdf = pdfplumber.open(PDF_PATH)
    lines = page_lines(pdf)
    caps = captions(lines)
    cap_by = {}
    for c in caps:
        if not c['zft']:
            ln_, fn_ = CAPTION_SAME.get((c['who']['last_name'], c['who']['first_name'], c['village']),
                                        (c['who']['last_name'], c['who']['first_name']))
            c['other_name'] = (ln_, fn_) != (c['who']['last_name'], c['who']['first_name'])
            cap_by.setdefault((fold(ln_), fold(fn_), c['village']), []).append(c)
    entries, by_name = [], {}
    used_caps = set()
    for i, f in enumerate(fallen(lines), 1):
        who, x = fallen_entry(f)
        key = (fold(who['last_name']), fold(who['first_name']), f['village'])
        info, by, dy = x['info'], '', x['death_year']
        cs = cap_by.get(key) or []
        if cs:
            c = cs[0]
            used_caps.add(id(c))
            info += f"; uz sliku: {c['caption'] if c['other_name'] else c['caption'].split(', ', 1)[1]}"
            by = c['born']
            dy = dy or c['died']
        e = entry(i, who, info + ('' if info.endswith('.') else '.'), f['line'], birth_year=by, born_in=x['born_in'],
                  death_year=dy, village=x['village'], survived=False,
                  list='Spisak palih boraca u toku NOB kao i žrtava fašističkog terora okupatora i njegovih saradnika')
        if f['section'] == 'liberation':
            e['death_place'] = 'Ćuprija'
        if cs:
            cs[0]['entry'] = e['soldier_id']        # the portrait's entry (scripts/extract_book_portraits.py, CUPRIJA)
        entries.append(e)
        by_name.setdefault((fold(who['last_name']), fold(who['first_name'])), []).append(e)
    # the same man in two villages' lists (Dimitrijević Danilo: Mijatovac, and the town's first fighters)
    seen = {}
    for e in list(entries):
        k = (fold(e['last_name']), fold(e['first_name']))
        if k in seen and ('1941' in e['additional_info'] and '1941' in seen[k]['additional_info']):
            keep = seen[k]
            keep['additional_info'] = keep['additional_info'].rstrip('.') + '; ' + \
                e['additional_info'].replace('Spisak palih boraca u toku NOB, ', 'isto, ')
            entries.remove(e)
            by_name[k].remove(e)
            for c in caps:
                if c.get('entry') == e['soldier_id']:
                    c['entry'] = keep['soldier_id'] if not any(x.get('entry') == keep['soldier_id'] for x in caps) else None
            print(f"  one man twice in the list of the fallen: {e['name']} ({e['village']}) into {keep['soldier_id']} ({keep['village']})")
        else:
            seen.setdefault(k, e)
    # the first fighters of 1941: each into his entry, or one of his own
    n_ff = 1000
    for f in first_fighters(lines):
        who, rest, place = first_fighter_parts(f)
        k = (fold(who['last_name']), fold(who['first_name']))
        k = tuple(fold(x) for x in SAME_MAN.get((who['last_name'], who['first_name']), (who['last_name'], who['first_name'])))
        text = f"Prvoborci kraja: {f['num']}. {who['name']}{(' ' + who['nick']) if who['nick'] and not who['nick'] in who['name'] else ''}, {rest}"
        hits = by_name.get(k, [])
        if len(hits) == 1:
            e = hits[0]
            e['additional_info'] = e['additional_info'].rstrip('.') + f'; prvoborac kraja ({rest}).'
            if who['nick'] and not e['nick']:
                e['nick'] = who['nick']
            continue
        if len(hits) > 1:
            print('  first fighter with two entries:', who['name'], [h['soldier_id'] for h in hits])
        n_ff += 1
        entries.append(entry(n_ff, who, text + '.', f['line'], born_in=born_in(place) if place else '', village=place,
                             list='Prvoborci kraja (1941)'))
    # the activists: one entry a person and village; a fighter of the same name, father's initial and place is the man
    # himself (Damnjanović Zorica, a first fighter and of the party's district committee), his offices go into his entry
    fighters = {}
    for e in entries:
        fighters.setdefault((fold(e['last_name']), fold(e['first_name']), e['village']), []).append(e)
    n_act, acts, unboxed = 2000, {}, []
    for a in activists(lines):
        k = (fold(a['who']['last_name']), fold(a['who']['first_name']), a['village'])
        piece = f"{a['group']}" + (f": {a['who']['name']}" if a['group'] else a['who']['name']) + (f", {a['duty']}" if a['duty'] else '')
        hits = [e for e in fighters.get(k, []) if not (e['fathers_name'] and a['who']['fathers_name']
                                                        and e['fathers_name'] != a['who']['fathers_name'])]
        if k not in acts and len(hits) == 1:
            acts[k] = hits[0]
            print(f"  activist who is a fighter of the book: {a['who']['name']} ({a['village']}) into {hits[0]['soldier_id']}")
        if k in acts:
            acts[k]['additional_info'] = acts[k]['additional_info'].rstrip('.') + f"; {a['kind']}, {piece}."
            continue
        n_act += 1
        e = entry(n_act, a['who'], f"{a['kind']}, {a['village'] or 'Ćuprija'}: {piece}.", a['line'],
                  born_in=born_in(a['village']) if a['village'] else 'Ćuprija', village=a['village'] or 'Ćuprija',
                  role='activist', list=a['kind'])
        if a['box']:        # the name's own words (entry_boxes.INLINE_PAGES keeps them)
            e.update(a['box'], source_url=f"{WHOLE}#page={WHOLE_PAGE[a['box']['pdf_page']]}",
                     source_page=PRINTED.get(a['box']['pdf_page'], ''))
        else:
            e.update(pdf_x_end=round(a['line']['x1'], 1), pdf_y_end=round(a['line']['y1'], 1))
            unboxed.append(f"{e['soldier_id']} {a['printed']} (p. {a['line']['page']})")
        acts[k] = e
        entries.append(e)
    entries.sort(key=lambda e: e['soldier_id'])
    ids = [e['soldier_id'] for e in entries]
    assert len(ids) == len(set(ids))
    for u in unboxed:
        print('  activist whose name the page breaks (a box of the line):', u)
    stats = entry_boxes.fill_boxes(entries)
    print('  boxes:', entry_boxes.describe(stats, stats['boxed']))
    n_f = sum(1 for e in entries if e.get('role') != 'activist')
    print(f"entries {len(entries)}: fighters {n_f} (of the fallen {sum(1 for e in entries if e['soldier_id'][4:] < '001000')}, "
          f"first fighters of their own {sum(1 for e in entries if '001000' < e['soldier_id'][4:] < '002000')}), "
          f"activists {len(entries) - n_f}; captions {len(caps)} ({sum(c['zft'] for c in caps)} victims), "
          f"captions given to an entry {len(used_caps)}")
    left = [c for c in caps if not c['zft'] and id(c) not in used_caps]
    for c in left:
        print('  caption without an entry:', c['caption'], f"(p. {c['page']})")
    if '--print' in sys.argv:
        for e in entries:
            print(e['soldier_id'], e.get('role') or 'fighter', '|', e['name'], f"[{e['nick']}]" if e['nick'] else '', '|',
                  e['birth_year'], e['death_year'], '|', e['additional_info'][:170])
    write_text(OUT, json.dumps(entries, ensure_ascii=False, indent=1) + '\n')
    (HERE / '.cache').mkdir(exist_ok=True)
    write_text(HERE / '.cache' / 'na-moravi-cuprija-captions.json',
               json.dumps([{k: v for k, v in c.items() if k not in ('who',)} | {'who': c['who']} for c in caps],
                          ensure_ascii=False, indent=1, default=str))


if __name__ == '__main__':
    main()
