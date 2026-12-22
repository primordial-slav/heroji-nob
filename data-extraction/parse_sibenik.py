"""
Žrtvama do pobjede i slobode: zbornik poginulih boraca, žrtava fašističkog terora i žrtava rata šibenske općine od
1941-1945. godine (ed. Dane Berović, Općinski odbor SUBNOR-a Šibenik, 1978; znaci.org 00003/506.pdf, 359 pages) ->
website/public/pdfs/sibenik-zrtvama-do-pobjede-i-slobode.pdf: a book across units.

One alphabet of all the war's dead of the Šibenik municipality (4,572 by its preface: 3,023 fell fighting, 1,123 victims
of terror, 426 of the war), two columns a page, a bio each:
    "ALFIER RUBE Jerka — rođen 1911. u Zlarinu, električar, Hrvat. ... odlazi u NOB-u srpnja 1942. godine, u sastavu
    Dinarskog partizanskog odreda. Poginuo je kao borac — puškomitraljezac u borbi protiv četnika kod Bosanskog Grahova,
    kolovoza 1942. godine."
The surname, the given name (a nickname after a hyphen, "GRGO-CRNI"), the father in the genitive ("žena Šime", "ž. Ive" is
a husband, left out). Fighters, victims and the war's other dead stand in one list, so the fighters go in by the rule of
the mixed lists (parse_mosorski_odred_2: FIGHTER, an officer, a man in a unit), the movement's people its words name as
`role: 'activist'`, the rest stay out: those who died in the El Shatt refugee camp, of hunger in the blockaded villages, of
mines and bombs.

Output: data-extraction/znaci/sibenik-zrtvama-do-pobjede-i-slobode-entries.json, IDs 9206 + the entry's place in the
whole list (the victims counted too, so a number stays put if the rule changes).
Usage: python data-extraction/parse_sibenik.py [--pdf] [--raw] [--sample N] [--dropped]
"""
from __future__ import annotations

import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

import fitz
import pdfplumber

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'scripts'))
import _karlovac_lists as kl  # noqa: E402
import parse_mosorski_odred_2 as mos  # noqa: E402
import parse_ofanziva_1942 as ofz  # noqa: E402
from pdf_coords import viewer_words  # noqa: E402

BOOK = 'sibenik-zrtvama-do-pobjede-i-slobode'
SRC = HERE / '.cache' / 'znaci-dec' / '506.pdf'
PDF = HERE.parent / 'website' / 'public' / 'pdfs' / f'{BOOK}.pdf'
OUT = HERE / 'znaci' / f'{BOOK}-entries.json'
PREFIX = '9206'
TITLE = 'Žrtvama do pobjede i slobode, poginuli i stradali šibenske općine'
FIRST, LAST = 10, 358                                   # the list's pages in the whole book's PDF
U, L = 'A-ZČĆŽŠĐ', 'a-zčćžšđ'
NOT_A_NAME = {'NOV', 'NOB', 'NOVJ', 'NOO', 'NOP', 'KPJ', 'KPH', 'SKOJ', 'AFŽ', 'URS', 'URSS', 'USAOH', 'NDH', 'POJ', 'VŠ',
              'OK', 'MK', 'CK', 'PK', 'XII', 'VIII', 'VII', 'III', 'II', 'IV', 'VI', 'IX', 'XI', 'SFRJ', 'SSSR', 'JNA', 'RAF'}


# a capital the OCR read otherwise inside a name set in capitals ("PAlć", "BAT1NICA", "M<\\TE", "VULINOV1Ć", "2URA")
IN_CAPS = [('<\\', 'A'), ('/\\', 'A'), ('l', 'I'), ('1', 'I'), ('!', 'I'), ('|', 'I'), ('2', 'Ž'), ('5', 'Š'), ('ć', 'Ć'), ('š', 'Š'),
           ('č', 'Č'), ('ž', 'Ž'), ('0', 'O'), ('i', 'I')]


def upper(w: str) -> str:
    """The word as set in capitals, or '' where it isn't: at least two capitals, the rest letters the OCR slips on"""
    if sum(c.isupper() for c in w) < 2 or w.strip('»«-.,;()') in NOT_A_NAME or re.search(r'\d\.?$', w) or re.fullmatch(r'[A-ZČĆŽŠĐ]{1,4}[ai]', w):
        return ''
    for a, b in IN_CAPS:
        w = w.replace(a, b)
    letters = [c for c in w if c.isalpha()]
    return w if letters and all(c.isupper() for c in letters) else ''


def caps(w: str) -> bool:
    return bool(upper(w))


def body(page) -> list[dict]:
    """The page's words of the body: set in Arial at 7.5 (the captions and the footer are Georgia, the alphabet's letters
    large). Page 86 has the first entries of E twice over each other: the copy that stands after the heading in the
    file's order is the good one."""
    chars = page.chars
    if page.page_number == 86:
        head = next(i for i, c in enumerate(chars) if c['size'] > 15 and c['text'] == 'E')
        top, left = chars[head]['top'], chars[head]['x0'] - 12
        drop = {id(c) for c in chars[:head] if c['top'] > top and c['x0'] > left}
        page = page.filter(lambda o: o.get('object_type') != 'char' or id(o) not in drop and
                           not (o['top'] > top and o['x0'] > left and _order(chars, o) < head))
    page = page.filter(lambda o: o.get('object_type') != 'char' or
                       (o['size'] < 9 and not (o['fontname'].split('+')[-1].startswith('Georgia') and o['size'] < 7.4)
                        and not (o['fontname'].split('+')[-1].startswith('Arial-BoldItalic'))))
    return [w for w in viewer_words(page) if w['text'].strip()]


def _order(chars: list[dict], o: dict) -> int:
    key = (o['text'], o['x0'], o['top'])
    return next((i for i, c in enumerate(chars) if (c['text'], c['x0'], c['top']) == key), 10 ** 9)


def page_lines(page) -> list[list[dict]]:
    """The page's lines, column by column; the columns stand where the scan put them, each about 130 pt wide."""
    ws = body(page)
    if not ws:
        return []
    lo, hi = min(w['x0'] for w in ws), max(w['x1'] for w in ws)
    if hi - lo < 230:                                                 # one column beside a photo
        split = 10 ** 6
    else:
        best = None
        for x in range(int(lo + 120), int(hi - 100)):
            n = sum(w['x0'] < x < w['x1'] for w in ws)
            if best is None or n < best[0] or (n == best[0] and x == best[2] + 1):
                best = (n, best[1] if best and n == best[0] else x, x)
        split = (best[1] + best[2]) / 2
    cols = []
    for side in (lambda w: w['x0'] < split, lambda w: w['x0'] >= split):
        lines: list[dict] = []
        for w in sorted((w for w in ws if side(w)), key=lambda w: (w['top'], w['x0'])):
            if lines and abs(w['top'] - lines[-1]['top']) < 3.5:
                lines[-1]['words'].append(w)
            else:
                lines.append({'top': w['top'], 'words': [w]})
        for ln in lines:
            ln['words'].sort(key=lambda w: w['x0'])
            ln['text'] = ' '.join(w['text'] for w in ln['words'])
            ln['x0'] = ln['words'][0]['x0']
            ln['x1'] = max(w['x1'] for w in ln['words'])
            ln['bottom'] = max(w['bottom'] for w in ln['words'])
        cols.append(lines)
    return cols


HEAD_LINE = re.compile(r'\S*[A-ZČĆŽŠĐ]{3}\S* .{2,28}— ?ro[dđ]ena? 1[89]\d\d|(?:ČIĆIN K\. ANTE|Ml JAT ANTE|Plžlć PAŠKO) ')


def read() -> list[dict]:
    entries: list[dict] = []
    with pdfplumber.open(SRC) as pdf:
        for pno in range(FIRST, LAST + 1):
            for c, col in enumerate(page_lines(pdf.pages[pno - 1])):
                last = None
                for ln in col:
                    t = ln['text'].replace('\xad', '-').strip()
                    if re.fullmatch(r'[\d\W]{1,6}', t) or re.fullmatch(r'(?:[A-ZČĆŽŠĐ]|LJ|NJ|DŽ|Dž|Lj|Nj)', t):
                        last = ln['bottom']
                        continue                                            # a page number, the alphabet's letter
                    words = t.split()
                    start = caps(words[0]) and (len(words) == 1 or caps(words[1]) or words[1] in ('-', '—')
                                                or (last is not None and ln['top'] - last > 5))
                    if not start and entries and HEAD_LINE.match(t) and any('—' in x for x in entries[-1]['lines']):
                        start = True                                        # a head the capitals' slips hide ("Ml JAT ANTE Tome — rođen")
                    gap = round(ln['top'] - last, 1) if last is not None else None
                    last = ln['bottom']
                    box = [ln['x0'], ln['top'], ln['x1'], ln['bottom']]
                    if start:
                        entries.append({'page': pno, 'col': c, 'lines': [t], 'gaps': [gap], 'x': ln['x0'], 'y': ln['top'],
                                        'boxes': [[pno, c, *box]]})
                    elif entries:
                        e = entries[-1]
                        e['lines'].append(t)
                        e['gaps'].append(gap)
                        if e['boxes'][-1][:2] == [pno, c]:
                            b = e['boxes'][-1]
                            e['boxes'][-1] = [pno, c, min(b[2], box[0]), b[3], max(b[4], box[2]), max(b[5], box[3])]
                        else:
                            e['boxes'].append([pno, c, *box])
    return entries


def join_lines(ls: list[str]) -> str:
    text = ''
    for ln in ls:
        if re.search(rf'[{L}{U}]-$', text) and re.match(rf'[{L}]', ln):
            text = text[:-1] + ln
        else:
            text += (' ' if text else '') + ln
    return re.sub(r'\s+', ' ', text).strip()


# ── an entry's name ─────────────────────────────────────────────────────────
# the OCR's slips in the bios, read by hand from the words no other book knows (2026-12-13)
SLIPS = json.loads((HERE / 'znaci' / 'sibenik-slips.json').read_text(encoding='utf-8'))
# heads the rules below don't read: (surname, given, nickname, father, what stands between the name and the bio)
HEADS = {
    'BAL J AK BOŽO Todora': ('Baljak', 'Božo', '', 'Todora', ''),
    'BARANOVIĆ DANE Jo$e': ('Baranović', 'Dane', '', 'Jose', ''),
    'BELAMARIĆ KRSTE — KIKE-LACKOV Jose': ('Belamarić', 'Krste', 'Kike-Lackov', 'Jose', ''),
    'BEROVIĆ Josip Nike': ('Berović', 'Josip', '', 'Nike', ''),
    'BEROVIĆ JOSO FOKI — Mate': ('Berović', 'Joso', 'Foki', 'Mate', ''),
    'BILUŠIĆ MIKA Širne ž. Nike': ('Bilušić', 'Mika', '', 'Šime', 'ž. Nike'),
    'BOLANČA r. BURAZER VANA ž. Jerka': ('Bolanča', 'Vana', '', '', 'rođ. Burazer, ž. Jerka'),
    'BRATIĆ STO J AN Bože': ('Bratić', 'Stojan', '', 'Bože', ''),
    'BRUSAN Ml JAT Grge': ('Brusan', 'Mijat', '', 'Grge', ''),
    'BUJAŠ JOSO »BRUSIN« Ive': ('Bujaš', 'Joso', 'Brusin', 'Ive', ''),
    'ČIĆIN K. ANTE Vicka': ('Čićin', 'Ante', '', 'Vicka', ''),
    'Ml JAT ANTE Tome': ('Mijat', 'Ante', '', 'Tome', ''),
    'Plžlć PAŠKO Ante': ('Pižić', 'Paško', '', 'Ante', ''),
    'SKOČIĆ Ante Jose': ('Skočić', 'Ante', '', 'Jose', ''),
    'ČIČMIR — VESTIĆ JOSO Nikole': ('Čičmir-Vestić', 'Joso', '', 'Nikole', ''),
    'DUČIĆ Đ. MILIVOJ': ('Dučić', 'Milivoj', '', 'Đ.', ''),
    'ĐAKOVIĆ PA J O Mate': ('Đaković', 'Pajo', '', 'Mate', ''),
    'ERCEGOVIĆ JOSIP ŠANTOV — Svetina': ('Ercegović', 'Josip', 'Šantov', 'Svetina', ''),
    'ERCEGOVIĆ TE DA Ivana': ('Ercegović', 'Teda', '', 'Ivana', ''),
    'FUŠTIN MAKOL p. Svetina': ('Fuštin', 'Makol', '', 'Svetina', ''),
    'GARDI JAN PAVAO Petra': ('Gardijan', 'Pavao', '', 'Petra', ''),
    'GARDI J AN STEVAN Laze': ('Gardijan', 'Stevan', '', 'Laze', ''),
    'GRGAS PETRA ud. Mate (Tadije)': ('Grgas', 'Petra', '', '', 'ud. Mate (Tadije)'),
    'GROZDANIĆ FRfiNE Petra': ('Grozdanić', 'Frane', '', 'Petra', ''),
    'IVANDA MATE Marka ( Kajo)': ('Ivanda', 'Mate', 'Kajo', 'Marka', ''),
    'JURIČEV GRGIN FILIP Filipa': ('Juričev-Grgin', 'Filip', '', 'Filipa', ''),
    'JURIČEV S. KARMELO Marka': ('Juričev', 'Karmelo', '', 'Marka', ''),
    'JURIČEV IVIČIN ANĐELO Ivana': ('Juričev-Ivičin', 'Anđelo', '', 'Ivana', ''),
    'KLARIĆ NIKOLA ČALJANO Jakova': ('Klarić', 'Nikola', 'Čaljano', 'Jakova', ''),
    'KLARIĆ — ŠARIĆ MARIJA ž. Pere': ('Klarić-Šarić', 'Marija', '', '', 'ž. Pere'),
    'KUNDAJICA M ILICA Milana': ('Kundajica', 'Milica', '', 'Milana', ''),
    'LASAN-ZARABABEL Anđela': ('Lasan-Zarababel', 'Anđela', '', '', ''),
    'LASAN-ZARABABEL Ivan Stipe': ('Lasan-Zarababel', 'Ivan', '', 'Stipe', ''),
    'LASAN ZARABABEL ŠIME-PAJACO Ivana': ('Lasan-Zarababel', 'Šime', 'Pajaco', 'Ivana', ''),
    'LASAN RUža ž. Ante': ('Lasan', 'Ruža', '', '', 'ž. Ante'),
    'LATIN SRDARIĆ JERIKO Ante': ('Latin-Srdarić', 'Jeriko', '', 'Ante', ''),
    'LATIN SRDARIĆ KRSTE Vicka': ('Latin-Srdarić', 'Krste', '', 'Vicka', ''),
    'LUĆEV ANTE-Klarić Ante': ('Lučev', 'Ante', 'Klarić', 'Ante', ''),
    'MARKOV ROKO ŠUNJIĆ Ljube': ('Markov', 'Roko', 'Šunjić', 'Ljube', ''),
    'MODRINIĆ FRANE lue': ('Modrinić', 'Frane', '', '', ''),
    'MUDRONJA FRANE-BARAKIN M he': ('Mudronja', 'Frane', 'Barakin', 'Mihe', ''),
    'PA J K MIROSLAV Josipa': ('Pajk', 'Miroslav', '', 'Josipa', ''),
    'PAŠKVALIN TONA-SUNČAN A Frane': ('Paškvalin', 'Tona', 'Sunčana', 'Frane', ''),
    'PERIŠA PA J O Jose': ('Periša', 'Pajo', '', 'Jose', ''),
    'POPOVIč PA J O Milana': ('Popović', 'Pajo', '', 'Milana', ''),
    'PREBANDA rođ. ANTIĆ ZORKA Šime': ('Prebanda', 'Zorka', '', 'Šime', 'rođ. Antić'),
    'PREBANDA rođ. GOVIĆ BLAŽENKA Krste': ('Prebanda', 'Blaženka', '', 'Krste', 'rođ. Gović'),
    'PUTNIKOVIĆ BRANKO-POPI LAĆEV Konstantina': ('Putniković', 'Branko', 'Popi Laćev', 'Konstantina', ''),
    'PERAN-TOMIKA Ivan Ante': ('Peran-Tomika', 'Ivan', '', 'Ante', ''),
    'SK.ORVĆ NIKOLA, N i k o l e': ('Škorić', 'Nikola', '', 'Nikole', ''),
    'SK.OR1Ć 1V/AN Marka': ('Škorić', 'Ivan', '', 'Marka', ''),
    'ŠARIĆ don IVO': ('Šarić', 'Ivo', '', '', 'don'),
    'ŠIKIĆ IVAN MRVICA Ante': ('Šikić', 'Ivan', 'Mrvica', 'Ante', ''),
    'ŠPAN JA IVAN Šime': ('Španja', 'Ivan', '', 'Šime', ''),
    'ŠPAN JA IVANKA Petra': ('Španja', 'Ivanka', '', 'Petra', ''),
    'TURČINOV M1HO-BAN DELOV Marka': ('Turčinov', 'Miho', 'Bandelov', 'Marka', ''),
    'VLAHOV FELICIJO An»e': ('Vlahov', 'Felicijo', '', 'Ante', ''),
    'ŽARKOV r. BOLANČA ANĐA Roka': ('Žarkov', 'Anđa', '', 'Roka', 'rođ. Bolanča'),
    'ŽUPANOVIĆ MATE majke Šime': ('Županović', 'Mate', '', '', 'majke Šime'),
}
BORN_WORD = r'(?:ro\s?[-.]?\s?\.?[đd]?\s?e[nđrlt]\w*|rođ?sn|rađen|rodan|reden|rođea|rođe,)'
BORN_AT = re.compile(rf'\s*[—–•-]{{1,3}}\s*[<»•tj4]?\s*(?={BORN_WORD}|[Kk]ao\b|[Pp]oginuo\b|stradao\b)|[,.]?\s+(?={BORN_WORD}\W)')
WIFE = re.compile(r'(?<!\S)(ž|Ž|žena|ud|udova|supruga)(?:\s?\.\s*|\s+)(?=[A-ZČĆŽŠĐ])')


def head_of(text: str) -> tuple[str, str]:
    """The name and the bio: the dash before "rođen", or where the entry says only that he fell"""
    m = BORN_AT.search(text, 6)
    if not m or m.start() > 75:
        return text, ''
    return re.sub(r'\s+', ' ', text[:m.start()]).strip(' ,•<4t—–-'), text[m.end():]


def upper_all(w: str) -> str:
    w = w.strip('»«".,;:()')
    return upper(w) or w.upper()


def titled(word: str, part: str) -> str:
    return '-'.join(kl.spelled(p, part) for p in upper_all(word).split('-') if p)


# letters the OCR lost or took for others in the names (2026-12-13); a surname's "-ič" is its -ić (Petrovič, Popovič, Jurišič: nobody in this district)
NAME_SLIPS = dict(p.split('=') for p in ('Änte=Ante|/>nte=Ante|/nte=Ante|Ivg=Ive|Frone=Frane|Duš/jn=Dušan|Milf=Mile|Virgiliia=Virgilija|Feliciia=Felicija|Dure=Đure|Šoire=Špire|'
                                         'Patra=Petra|Saue=Save|Kiižana=Križana|Fsrde=Ferde|Ai.eksa=Aleksa|Čo3anov=Čobanov|Sk.orvć=Skorić|Radi=Radić|Lućev=Lučev').split('|'))
INITIAL_LOST = {'RAK ANA ž. Petra': 'ERAK ANA ž. Petra'}                                  # the E stands in the line above


def name_of(head: str) -> dict:
    h = re.sub(r'\s+', ' ', head.replace(', ', ' ')).strip()
    h = INITIAL_LOST.get(h, h)
    if h in HEADS:
        last, first, nick, father, more = HEADS[h]
        born = re.findall(r'rođ\. (\S+?)(?:,|$)', more)
        return {'last': last, 'first': first, 'nick': nick, 'father': father, 'more': more, 'born_name': born[0] if born else ''}
    more, born_name = [], ''
    m = re.search(r'\s*[—–-]?\s*\brođ\.?\s+([A-ZČĆŽŠĐa-zčćžšđ]+)', h)                    # a wife's own surname
    if m:
        born_name = titled(m.group(1), 'last')
        more.append(f'rođ. {born_name}')
        h = (h[:m.start()] + ' ' + h[m.end():]).strip()
    m = WIFE.search(h)
    if m:                                                                                  # her husband, not her father
        more.append(('ud. ' if m.group(1).startswith('ud') else 'ž. ') + h[m.end():].strip())
        h = h[:m.start()].strip()
    h = re.sub(r'\s*[—–]\s*|\s+-\s*|\s*-\s+', ' — ', h)
    ws = h.split()
    k = 0
    while k < len(ws) and (caps(ws[k]) or ws[k] == '—'):
        k += 1
    up, rest = ws[:k], ws[k:]
    while up and up[-1] == '—':
        up.pop()
    nick, father = '', ''
    if '—' in up:                                                                          # "VINKO — SALE"
        i = up.index('—')
        nick, up = ' '.join(w for w in up[i + 1:] if w != '—'), up[:i]
    if len(up) == 3 and not rest:                                                          # the father in capitals too
        father, up = titled(up[2], 'first'), up[:2]
    elif rest and '—' in rest:                                                             # "Ivana — Cotovi", the family's by-name
        i = rest.index('—')
        father = ' '.join(rest[:i]).strip(' ,.')
        more.append(' '.join(rest[i + 1:]))
    elif rest:
        father = ' '.join(rest).strip(' ,.')
        m = re.match(r"^([^-(]+?)\s*(?:-|\()\s*([^)]+)\)?$", father)                         # "Srećka-Nata", "Krste-Krstana"
        if m:
            father = m.group(1)
            more.append(m.group(2))
    last = titled(up[0], 'last') if up else ''
    given = upper_all(' '.join(up[1:]))
    if '-' in given:                                                                       # "GRGO-CRNI", "IVICA-MEJADA"
        given, by = given.split('-', 1)
        nick = nick or by
    first = kl.spelled(given, 'first') if given else ''
    nick = ' '.join('-'.join(kl.title(p) for p in upper_all(w).split('-') if p) for w in nick.split())
    father = SLIPS.get(father, father)
    last, first, father = (NAME_SLIPS.get(x, x) for x in (last, first, father))
    last = re.sub(r'ič\b', 'ić', last)
    return {'last': last, 'first': first, 'nick': nick, 'father': father[:1].upper() + father[1:], 'more': ', '.join(more), 'born_name': born_name}


# ── where he was born ───────────────────────────────────────────────────────
# the locative the book prints -> the village in the nominative; a larger place after a dash, "kod" or "općina" follows it
PLACE = dict(p.split('=') for p in '''
Šibeniku=Šibenik|Vodicama=Vodice|Zatonu=Zaton|Bilicama=Bilice|Betini=Betina|Murteru=Murter|Raslini=Raslina|Tribunju=Tribunj|Dubravi=Dubrava
Tijesnu=Tijesno|Primoštenu=Primošten|Pirovcu=Pirovac|Prvić-Šepurini=Prvić Šepurine|Prvić-Luci=Prvić Luka|Konjevratima=Konjevrate|Gradini=Gradina
Zlarinu=Zlarin|Dubravicama=Dubravice|Lozovcu=Lozovac|Dvornicama=Dvornice|Vrpolju=Vrpolje|Rakovu Selu=Rakovo Selo|Rogoznici=Rogoznica
Gaćelezima=Gaćelezi|Jezerima=Jezera|Krapnju=Krapanj|Čistoj Maloj=Čista Mala|Čistoj Velikoj=Čista Velika|Srimi=Srima|Bičinama=Bičine
Grebaštici=Grebaštica|Zablaću=Zablaće|Žirju=Žirje|Danilu Gornjem=Danilo Gornje|Gornjem Danilu=Danilo Gornje|Danilu Birnju=Danilo Biranj
Danilu Kraljicama=Danilo Kraljice|Sonkoviću=Sonković|Bratiškovcima=Bratiškovci|Kapriju=Kaprije|Skradinu=Skradin|Bribiru=Bribir|Širokama=Široke
Podorljaku=Podorljak|Mravnici=Mravnica|Mravnicama=Mravnice|Gorišu=Goriš|Kašiću=Kašić|Rupama=Rupe|Slivnu=Slivno|Podglavicama=Podglavica
Gračacu=Gračac|Boraji=Boraja|Lepenici=Lepenica|Kalina=Kalina|Kalini=Kalina|Sapinu Docu=Sapina Doca|Draga=Draga|Dragi=Draga|Drage=Draga
Piramatovcima=Piramatovci|Krkoviću=Krković|Plastovu=Plastovo|Međarama=Međare|Čvrljevu=Čvrljevo|Črvljevu=Čvrljevo|Velikoj Glavi=Velika Glava
Žažviću=Žažvić|Dazlini=Dazlina|Goricama=Gorice|Donjem Polju=Donje Polje|Danjem Polju=Donje Polje|Skradinskom Polju=Skradinsko Polje
Zečevu=Zečevo|Malom Zečevu=Malo Zečevo|Podinama=Podine|Padinama=Podine|Vescu=Vezac|Veza'c=Vezac|Zadru=Zadar|Sitnu Gornjem=Sitno Gornje
Sitnu Donjem=Sitno Donje|Jarebinjaku=Jarebinjak|Vaćanima=Vaćani|Dragišićima=Dragišić|Dragišičima=Dragišić|Grabovcima=Grabovci
Putićanima=Putičanje|Putičanima=Putičanje|Vrsnu=Vrsno|Jadrtovcu=Jadrtovac|Sirkovini=Sirkovina|Vadlju=Vadalj|Stupinu=Stupin
Ložnici Gornjoj=Ložnica Gornja|Ložnici=Ložnica|Ložnicama Gornjim=Ložnica Gornja|Ložnici Donjoj=Ložnica Donja|Ložnicama Donjim=Ložnica Donja
Splitu=Split|Prhovo=Prhovo|Prhovu=Prhovo|Lađevcima=Lađevci|Supljak=Supljak|Supljaku=Supljak|Podgreben=Podgreben|Podgrebenu=Podgreben
Perkoviću=Perković|Kopači=Kopača|Ždrapnju=Ždrapanj|Gašperovi=Gašperovi|Trogiru=Trogir|Kruševu=Kruševo|Cicvarama=Cicvare|Modriča=Modriča
Oglavcima=Oglavci|Rupići Gornji=Rupići Gornji|Rupićima Gornjim=Rupići Gornji|Mandolini=Mandalina|Mandolina=Mandalina|Žaboriću=Žaborić
Stavoru=Stavor|Tribešić=Tribešić|Tribešiću=Tribešić|Tribeši=Tribešić|Smokvici=Smokvica|Pokrovniku=Pokrovnik|Bilini=Bilini|Ivinj=Ivinj
Ražnju=Ražanj|Ražanj=Ražanj|Kljukač=Kljukač|Sušaku=Sušak|Krč Dolac=Krč Dolac|Krč=Krč|Krš=Krš|Vrgadi=Vrgada|Đevrskama=Đevrske
Kukuljanovu=Kukuljanovo|Novigradu=Novigrad|Prukljanu=Prukljan|Mali Drvenik=Mali Drvenik|Veliki Drvenik=Veliki Drvenik|Trstu=Trst
Mocirama=Mocire|Ljubostiniama=Ljubostinje|Vinovo=Vinovo|Baien Dragi=Bačen Draga|Laškovici=Laškovica|Supetru=Supetar|Pagu=Pag
Lišćiću=Lišćić|Sloveniji=Slovenija|Krugljica=Krugljica|Turnju=Turanj|Novalji=Novalja|Galovcima=Galovci|Hvaru=Hvar
Hrvatskom zagorju=Hrvatsko zagorje|Otočcu=Otočac|Oklaju=Oklaj|Unešiću=Unešić|Perastu=Perast|Omišu=Omiš|Ičevu=Ićevo|Mravincima=Mravince
Mravnica=Mravnica|Crnoj Gori=Crna Gora|Perkovića=Perković|Labinu Dalmatinskom=Labin Dalmatinski|Krčulju=Krčulj|Gracini=Gracini
San Frančišku=San Francisco|Vrgorcu=Vrgorac|Dugoj Resi=Duga Resa|Drinovcima=Drinovci|Miljevcima=Miljevci|Jurasi=Jurasi|Silbi=Silba
Taraševi=Taraševi|Oštrogašici=Oštrogašica|OŠtrogašici=Oštrogašica|Biovičinu Selu=Biovičino Selo|Sesvetama=Sesvete|Vrlici=Vrlika|Brnjici=Brnjica
Modrinu Selu=Modrino Selo|Kistanjama=Kistanje|Čikarini=Čikarina|Janjčevici=Janjčevica|New Yorku=New York|Vukšiću=Vukšić|Crljeniku=Crljenik
Mučićima=Mučići|Lišanima=Lišani|Vještić gora=Vještić Gora|Bariju=Bari|Pakoštanima=Pakoštane|Lepurama=Lepuri|Blizni=Blizna|Bocama=Boce
Pakovu Selu=Pakovo Selo|Pakovu selu=Pakovo Selo|Imotskom=Imotski|Planjanima=Planjane|Biočiću=Biočić|Hrvačima=Hrvace|Blatu=Blato|Divoviću=Divović
Suvom Docu=Suvi Dolac|Suvom Dccu=Suvi Dolac|Kninu=Knin|Dicmu=Dicmo|Mratovu=Mratovo|Pelješu=Pelješ|Pelešu=Pelješ|Cerknici=Cerknica|Pašmanu=Pašman
Širitovcima=Širitovci|Čitluku=Čitluk|Podgaju=Podgaj|El Šatu=El Shatt|Donora Pa=Donora|Šibenik=Šibenik|Molatu u logoru=Molat
Mali' Drvenik=Mali Drvenik|Dubrava=Dubrava|Krivcu=Krivac
'''.replace('\n', '|').strip('|').split('|') if p)
# the larger place as the book writes it: "J. Primošten" and "Burnji Primošten" are the hamlets south of Primošten and up
# in its hills, Krčulj one of them
LARGER = {'J. Primošten': 'Primošten', 'J Primošten': 'Primošten', 'Burnji Primošten': 'Primošten', 'Burnjil Primošten': 'Primošten',
          'Burnji-Primošten': 'Primošten', 'Krčulj': 'Primošten', 'Burnji': 'Primošten', 'Zagora': '', 'Pag': 'Pag', 'Tijesna': 'Tijesno',
          'Šibenika': 'Šibenik', 'Jablanca': 'Jablanac', 'Zagreba': 'Zagreb', 'Supljaka': 'Supljak', 'Sovlja': 'Tribunj', 'Donje Polje': 'Donje Polje',
          'Braču': 'Brač', 'Korčuli': 'Korčula', 'Italiji': 'Italija', 'Biograd': 'Biograd na Moru'}
# born outside the Šibenik municipality of 1978: the book names no municipality, and neither does the record
ELSEWHERE = set('''Zadar|Split|Trogir|Sušak|Novigrad|Trst|Supetar|Pag|Slovenija|Turanj|Novalja|Galovci|Hvar|Hrvatsko zagorje|Otočac|Oklaj|Unešić|Perast
Omiš|Mravince|Crna Gora|Labin Dalmatinski|San Francisco|Vrgorac|Duga Resa|Drinovci|Miljevci|Silba|Biovičino Selo|Sesvete|Vrlika|New York|Bari|Pakoštane
Lepuri|Blizna|Pakovo Selo|Imotski|Planjane|Biočić|Hrvace|Blato|Knin|Dicmo|Mratovo|Cerknica|Pašman|Širitovci|Čitluk|El Shatt|Donora|Kukuljanovo
Bačen Draga|Lišani|Kistanje|Divović|Vještić Gora|Molat|Brnjica|Laškovica|Vinovo'''.replace('\n', '|').split('|'))
# where they fell: the case the book prints -> the place (the project's case table, data-extraction/places/case_forms.json,
# and PLACE stand in for the rest; a place in none of them stays out of the field, in the entry's text)
DIED_AT = dict(p.split('=') for p in '''
Zelengori=Zelengora|Livna=Livno|Livnu=Livno|Lici=Lika|Like=Lika|Bosni=Bosna|Bosne=Bosna|Vrlike=Vrlika|Vrlika=Vrlika|Katarini=Katarina|Katarine=Katarina|Sinja=Sinj|Tjentištu=Tjentište|Tjentišta=Tjentište
Bukovici=Bukovica|Bukovice=Bukovica|Zrmanji=Zrmanja|Zrmanje=Zrmanja|Strmice=Strmica|Strmica=Strmica|Sutjeske=Sutjeska|Sutjeseci=Sutjeska|Knina=Knin|Benkovca=Benkovac|Gornjim Barama=Gornje Bare|Donjim Barama=Donje Bare
Donjih Bara=Donje Bare|Barama=Bare|Bosanskog Grahova=Bosansko Grahovo|Bosanskom Grahovu=Bosansko Grahovo|Grahova=Grahovo|Širokom Brijegu=Široki Brijeg|Širokog Brijega=Široki Brijeg|Kistanja=Kistanje|Vagnju=Vaganj|Vagnja=Vaganj
Konjica=Konjic|Kupresu=Kupres|Kupresa=Kupres|Neretvi=Neretva|Senja=Senj|Drnišu=Drniš|Drniša=Drniš|Bihaća=Bihać|Vrdovu=Vrdovo|Vrdova=Vrdovo|Vrdovo=Vrdovo|Gračaca=Gračac|Duvna=Duvno|Duvnu=Duvno|Jablanice=Jablanica
Pađena=Pađene|Pađana=Pađene|Pađenima=Pađene|Pađanima=Pađene|Klisa=Klis|Klisu=Klis|Gudući=Guduča|Guduče=Guduča|Zvornika=Zvornik|Zvorniku=Zvornik|Prozora=Prozor|Nevesinja=Nevesinje|Zelovo=Zelovo|Zelovu=Zelovo|Zelova=Zelovo
Travnika=Travnik|Miljevini=Miljevina|Miljevine=Miljevina|Mostara=Mostar|Srime=Srima|Vodica=Vodice|Foče=Foča|Krupi=Krupa|Braču=Brač|Aržana=Aržano|Italiji=Italija|Istri=Istra|Istre=Istra|Velike Popine=Velika Popina|Muća=Muć|Muću=Muć
Srba=Srb|Srbu=Srb|Lovinca=Lovinac|Lapca=Donji Lapac|Donjeg Lapca=Donji Lapac|Crne Gore=Crna Gora|Promini=Promina|Promine=Promina|Karina=Karin|Karinu=Karin|Karina Gornjeg=Gornji Karin|Kalinovika=Kalinovik|Šida=Šid|Perušića=Perušić
Raskrižju=Raskrižje|Korčuli=Korčula|Trsta=Trst|Trstom=Trst|Glamoča=Glamoč|Gospića=Gospić|Visu=Vis|Visa=Vis|Kašića=Kašić|Kašić=Kašić|Rupe=Rupe|Rupa=Rupe|Pećinama=Pećine|Drvara=Drvar|Bari=Bari|Rasline=Raslina|Hercegovini=Hercegovina
Hercegovine=Hercegovina|Dinari=Dinara|Prnjavora=Prnjavor|Mliništa=Mlinište|Mliništima=Mlinište|Stankovaca=Stankovci|Vrane=Vrana|Vrani=Vrana|Čelinama=Čeline|Celinama=Čeline|Banjevaca=Banjevci|Banjevcima=Banjevci|Banievaca=Banjevci|Imotskog=Imotski
Cincar=Cincar|Pirovca=Pirovac|Biogradu=Biograd|Biograda=Biograd|Molatu=Molat|Đevrsaka=Đevrske|Klane=Klana|Klani=Klana|Hanu=Han|Korenice=Korenica|Titove Korenice=Titova Korenica|Primoštena=Primošten|Biokovu=Biokovo|Gaćeleza=Gaćelezi
Višegrada=Višegrad|Dvanjki=Dvainka|Generalskog Stola=Generalski Stol|Soplju=Sopalj|Sopnju=Sopanj|Sopnja=Sopanj|Udbine=Udbina|Sušaka=Sušak|Otočca=Otočac|Sinjajevini=Sinjajevina|Neorić=Neorić|Hrvače=Hrvače|Hrvača=Hrvače|Rijeke=Rijeka
Vrsna=Vrsno|Dicma=Dicmo|Karlovca=Karlovac|Jajca=Jajce|Zlopolje=Zlopolje|Kalebovac=Kalebovac|Kalebovca=Kalebovac|Širokoj Kuli=Široka Kula|Široke Kule=Široka Kula|Dubravica=Dubravice|Dubravice=Dubravice|Bitelić=Bitelić|Kosova=Kosovo
Kosovu Polju=Kosovo Polje|Kosova Polja=Kosovo Polje|Prapatnici=Prapatnica|Prapatnice=Prapatnica|Tribunja=Tribunj|Bilica=Bilice|Moseću=Moseć|Moseća=Moseć|Lišane=Lišane|Lišana=Lišane|Ostrovačkih Lišana=Lišane Ostrovičke|Andrijevice=Andrijevica
Brštanova=Brštanovo|Brštanovu=Brštanovo|Treskavici=Treskavica|Šujice=Šuica|Šuice=Šuica|Šujici=Šuica|Dobrog Sela=Dobro Selo|Dobrosela=Dobroselo|Popovog Dola=Popov Do|Ogorja=Ogorje|Golubića=Golubić|Golubiću=Golubić|Golubić=Golubić
Oklaja=Oklaj|Mrkonjić Grada=Mrkonjić Grad|Tičevu=Tičevo|Vještica Gori=Vještić Gora|Beograda=Beograd|Pljevlja=Pljevlja|Zlatiboru=Zlatibor|Balinovcu=Balinovac|Nunića=Nunić|Peulje=Peulje|Gornje Peulje=Gornje Peulje|Palisadu=Palisad
Palisada=Palisad|Banje Luke=Banja Luka|Ervenika=Ervenik|Gornjem Erveniku=Gornji Ervenik|Međara=Međare|Slovenije=Slovenija|Teslića=Teslić|Pive=Piva|Pivi=Piva|Radučića=Radučić|Polače=Polača|Polača=Polača|Koprivnice=Koprivnica
Čavli=Čavle|Neuma=Neum|Šolti=Šolta|Gošiću=Gošić|Gošiču=Gošić|Gošića=Gošić|Zlatnom Boru=Zlatni Bor|Svilaji=Svilaja|Svilcji=Svilaja|Obrovca=Obrovac|Kozare=Kozara|Šehovića=Šahovići|Šehovići=Šahovići|Potravlju=Potravlje|Srebrniku=Srebrnik
Jajincima=Jajinci|Ozren=Ozren|Turovca=Turovac|Turovcu=Turovac|Smrdelja=Smrdelje|Staroj Straži=Stara Straža|Smričak=Smričak|Doboja=Doboj|Koliba Koritnik=Kolibe Koritnik|Močin Koliba=Močin Kolibe|Doljana=Doljani|Ljubinčić=Ljubinčić
Pridrage=Pridraga|Dachau=Dachau|Budaka=Budak|Budaku=Budak|Otišića=Otišić|Otišić=Otišić|Uništa=Uništa|Medak=Medak|Karlobaga=Karlobag|Suhoru=Suhor|Konjskoj Glavi=Konjska Glava|Mala Raduća=Mala Raduća|Kruška Vas=Kruška Vas
Ljubine Poljane=Ljubina Poljana|Bruvno=Bruvno|Piramatovci=Piramatovci|Plivi=Pliva|Mljetu=Mljet|Banjici=Banjica|Žabljaku=Žabljak|Zečeva=Zečevo|Jablanova Vrha=Jablanov Vrh|Kuli Atlagića=Kula Atlagić|Atlagića=Atlagić|Martin-Broda=Martin Brod
Martin Brodu=Martin Brod|Tari=Tara|Jagodnje=Jagodnja|Mateševo=Mateševo|Mateševa=Mateševo|Tišovcu=Tiškovac|Parčića=Parčić|Parčići=Parčić|Šestina=Šestine|Han-Pijeska=Han Pijesak|Ciste Velike=Cista Velika|Smilčića=Smilčić|Smiljčića=Smilčić
Dazline=Dazlina|Danila Kraljica=Danilo Kraljice|Srpskom Klancu=Srpski Klanac|Srpskog Klanca=Srpski Klanac|Bjelopolju=Bjelopolje|Trilja=Trilj|Gornjeg Milanovca=Gornji Milanovac|Šibenika=Šibenik|Trebinja=Trebinje|Bradine=Bradina
Glamočkom=Glamočko polje|Stončici=Stončica|Brčkoga=Brčko|Splita=Split|Delnica=Delnice|Konjevrate=Konjevrate|Konjevrati=Konjevrate|Trebinjske Lastve=Lastva|Trnovu=Trnovo|Trnova=Trnovo|Brotinje=Brotinja|Baške Vode=Baška Voda
Labina=Labin|Komiži=Komiža|Ličke Kaldrme=Lička Kaldrma|Ličke Kcldrme=Lička Kaldrma|Velike Glave=Velika Glava|Mandoline=Mandalina|Privlači=Privlaka|Jadovniku=Jadovnik|Krivaji=Krivaja|Ilirske Bistrice=Ilirska Bistrica|Ostrovice=Ostrovica
Bijeli Potok=Bijeli Potok|Sremske Mitrovice=Sremska Mitrovica|Lovreća=Lovreć|Šidskih Banovaca=Šidski Banovci|Krašića=Krašić|Gornjoj Morači=Gornja Morača|Kukuruzovca=Kukuruzovac|Pivke=Pivka|Pelješca=Pelješac|Vrpolja=Vrpolje|Vrpolje=Vrpolje
Buzeta=Buzet|Bibinju=Bibinje|Radašinovaca=Radašinovci|Bile Vlake=Bila Vlaka|Kladnja=Kladanj|Kruševa=Kruševo|Kruševo=Kruševo|Unešića=Unešić|Javorku=Javorak|Stona=Ston|Popine=Popina|Maloj Popini=Mala Popina|Žegara=Žegar|Ugljanu=Ugljan
Kotor Varoša=Kotor Varoš|Konjuha=Konjuh|Bosanske Krupe=Bosanska Krupa|Viteza=Vitez|Gerova=Gerovo|Prviću=Prvić|Borovnu=Borovno|Skradinskog Polja=Skradinsko Polje|Kordunu=Kordun|Kijeva=Kijevo|Kijevo=Kijevo|Lisini=Lisina|Čiste Male=Čista Mala
Čiste Velike=Čista Velika|Čista Velika=Čista Velika|Šubićevcu=Šubićevac|Subićevcu=Šubićevac|Žute Lokve=Žuta Lokva|Lozovca=Lozovac|Maovice=Maovice|Donjeg Vakufa=Donji Vakuf|Gornjeg Vakufa=Gornji Vakuf|Maglića=Maglić|Lošinju=Lošinj|Lošinja=Lošinj
Tovarnici=Tovarnica|Čazmi=Čazma|Dazlinske Dubrave=Dazlinska Dubrava|Nikšića=Nikšić|Sandžaku=Sandžak|Sandžaka=Sandžak|Pivskog Manastira=Pivski Manastir|Posušja=Posušje|Aleksinca=Aleksinac|Košute=Košute|Pitomače=Pitomača|Mladenovca=Mladenovac
Tijesna=Tijesno|Srijemu=Srem|Bijelog Polja=Bijelo Polje|Bijeljine=Bijeljina|Biljanima=Biljane|Stinice=Stinica|Stinici=Stinica|Bugojna=Bugojno|Jamnjaku=Jamnjak|Jamnjak=Jamnjak|Kamešnice=Kamešnica|Varivoda=Varivode|Kali=Kali|Jelinjaku=Jelinjak
Čvrsnici=Čvrsnica|Skradina=Skradin|Drežnice=Drežnica|Raduši=Raduša|Dvornica=Dvornice|Zlatara=Zlatar|Prijedoru=Prijedor|Slovenske Bistrice=Slovenska Bistrica|Ključa=Ključ|Bosanske Krajine=Bosanska krajina|Cetini=Cetina|Vrbasu=Vrbas
Poličnika=Poličnik|Otrića=Otrić|Otriću=Otrić|Ludbrega=Ludbreg|Ćićariji=Ćićarija|Rijeci Crnojevića=Rijeka Crnojevića|Komu=Kom|Divosela=Divoselo|Prvić Luci=Prvić Luka|Debelom Brdu=Debelo brdo|Šipova=Šipovo|Vrhovina=Vrhovine|Očestova=Očestovo
Turbeta=Turbet|Kaprija=Kaprije|Maksimiru=Maksimir|Arezzo=Arezzo|Oštarija=Oštarije|Sonkovića=Sonković|Ljubova=Ljubovo|Lepenice=Lepenica|Ivoševaca=Ivoševci|Fužina=Fužine|Nove Varoši=Nova Varoš|Rastovca=Rastovac|Rujišta=Rujište|Orlovcu=Orlovac
Limu=Lim|Roškog=Roški slap|Roškom=Roški slap|Štikada=Štikada|Vještić=Vještić Gora|Bosiljevo=Bosiljevo|Grobničkom=Grobničko polje|Mjesecu=|Sarajlije=
'''.replace('\n', '|').strip('|').split('|') if p)
CASES = json.loads((HERE / 'places' / 'case_forms.json').read_text(encoding='utf-8'))['forms']
MISSING: Counter = Counter()
NO_DEATH_PLACE: Counter = Counter()


def place_of(text: str) -> str:
    """"u zaseoku Draga — Burnji Primošten" is Draga, Primošten; "u Zatonu" is Zaton, Šibenik"""
    t = re.sub(r'\s+', ' ', text).strip(' .,;')
    t = re.sub(r'^(?:zas\w*ku|naselju|selu|otoku|okolici)\s+', '', t)
    t = re.sub(r'\s+(?:zemljoradni\w*|radnik|đak|učenik|pekar|krojačka.*|trgovački.*|domaćica|hrvat\w*|J)$', '', t, flags=re.I)
    t = re.sub(r'^Prvi\S*\s*-?\s*-*\s*[Šš]epurin[iu]', 'Prvić-Šepurini', t)
    t = re.sub(r'^Prvi\S*\s*-?\s*-*\s*Lu[co]i', 'Prvić-Luci', t)
    if not t:
        return ''
    first = max((k for k in PLACE if t.startswith(k) or t[:1].upper() + t[1:] == k or (t[:1].upper() + t[1:]).startswith(k)), key=len, default='')
    if not first or t[len(first):len(first) + 1].isalpha():
        MISSING[text] += 1
        return ''
    village = PLACE[first]
    rest = [p.strip(" .,;•i'") for p in re.split(r'\s*[—–()-]\s*|\s+kod\s+|\s+na\s+|\s+u\s+|\s+općina\s+|,\s*', t[len(first):])]
    larger = [LARGER.get(p, PLACE.get(p, p if p in PLACE.values() or p in ('Drniš', 'Sinj', 'Benkovac', 'USA', 'SAD') else '')) for p in rest if p]
    larger = [p for p in larger if p and p != village] if village != 'Sapina Doca' else []      # its hamlets stand in brackets
    if village == 'Šibenik' or (village in ELSEWHERE and not larger):
        return village
    return f'{village}, {larger[-1] if larger else "Šibenik"}'


# ── the bio ─────────────────────────────────────────────────────────────────
UNITS = [(r'\b(?:4\.?|IV\.?)\s*splitsk|\b4\.?\s*dalmatinsk', 8), (r'\b(?:1\.?|I\.)\s*dalmatinsk', 36), (r'\b(?:2\.?|II\.)\s*dalmatinsk', 7),
         (r'\b(?:3\.?|III\.)\s*dalmatinsk', 46), (r'\b(?:11\.?|XI\.?)\s*dalmatinsk', 53), (r'\b(?:12\.?|XII\.?)\s*dalmatinsk', 50),
         (r'\b(?:6\.?|VI\.?)\s*dalmatinsk', 103), (r'\b1\.?\s*proletersk\w*\s+(?:udarn\w*\s+)?brigad|\b[Pp]rv\w+ proletersk\w* brigad', 1),
         (r'\b2\.?\s*proletersk\w*\s+(?:udarn\w*\s+)?brigad', 39), (r'\b3\.?\s*(?:proletersk\w*\s+)?sandžačk', 5),
         (r'\b4\.?\s*(?:proletersk\w*\s+)?crnogorsk|\b4\.?\s*proletersk\w*\s+brigad', 40), (r'\b5\.?\s*(?:proletersk\w*\s+)?crnogorsk|\b5\.?\s*proletersk\w*\s+brigad', 41),
         (r'\b6\.?\s*(?:proletersk\w*\s+)?istočno-?\s?bosansk', 42), (r'\b13\.?\s*proletersk', 6), (r'Mosorsk\w*\s+(?:partizansk\w*\s+)?odred', 148),
         (r'\b(?:4\.?|IV\.?)\s*pomorsk\w*(?:-|\s+)obaln\w*\s+sektor', 168), (r'\b(?:19\.?|XIX\.?)\s*(?:sjevernodalmatinsk\w*\s+)?divizij', 79),
         (r'\b9\.?\s*(?:dalmatinsk\w*\s+)?divizij', 145), (r'\b[12]\.?\s*prekomorsk', 144), (r'\b4\.?\s*prekomorsk', 166), (r'\b5\.?\s*prekomorsk', 143),
         (r'\bproletersk\w*\s+bataljon\w*\s+Hrvatsk', 120), (r'\b3\.?\s*(?:proletersk\w*\s+)?krajišk', 10)]
MON_NO = {'siječn': 1, 'veljač': 2, 'ožujk': 3, 'travnj': 4, 'svibnj': 5, 'lipnj': 6, 'srpnj': 7, 'kolovoz': 8, 'rujn': 9, 'listopad': 10,
          'studen': 11, 'prosin': 12}
MONTH = rf'(?:{"|".join(MON_NO)})\w*'
ROMAN = {r: i for i, r in enumerate('I II III IV V VI VII VIII IX X XI XII'.split(), 1)}
SAME = r'(?:[Ii]ste|te)\s+godine'
DATE = re.compile(rf'(?:\b(?P<d>\d{{1,2}})\s?[.,]?\s*)?\b(?P<m>{MONTH})(?:\s+(?P<y>194\d\b|{SAME}))?|'
                  rf'\b(?P<d2>\d{{1,2}})\s?[.,]\s*(?P<m2>[IVX]{{1,4}}|\d{{1,2}})\s?[.,]?\s*(?P<y2>194\d\b|{SAME})|'
                  rf'\b(?P<y3>194\d)\b|(?P<y5>{SAME})')
DEATH_VERB = re.compile(
    r'\b(?:(?P<poginuo>[Pp]og\w{0,3}n?u[ol]\w*|[Pp]a[ol]a?\s+(?:je|u|kod|na)\b|(?:je|su)\s+pa[ol]a?\b|[Gg]ine\b|[Ii]zgubi\w*\s+(?:je\s+)?život|'
    r'život\s+(?:je\s+)?izgubi\w*|[Ss]mrtno\s+(?:je\s+|su\s+)?(?:ranjen|pogođen|strada)\w*|[Ss]trada[ol]\w*)|'
    r'(?P<streljan>[Ss]tri?jelj\w*)|'
    r'(?P<ubijen>[Uu]bij\w*|[Uu]bi(?:[lo]\w*)?\b|[Zz]akla[nlo]\w*|[Oo]bje[sš]\w*|[Pp]ogubl\w*|[Uu]moren\w*|[Ss]pal(?:j\w*|ili)\b)|'
    r'(?P<umro>[Uu]mr[oil]\w*|[Uu]mir\w*|[Pp]odle[gž]\w*|[Uu]topi\w*|[Uu]guš\w*|[Ss]mrzn\w*|[Pp]reminu\w*)|'
    r'(?P<nestao>[Nn]esta[ol]\w*|(?:zame\w+|gub\w+|izgubi\w*)\s+(?:(?:mu|joj|im|se|svaki)\s+)*trag|(?:mu|joj)\s+se\s+(?:\w+\s+){0,3}trag))')
# a death told of others: "zbog poginulih drugova", "u zamjenu za strijeljane"
OTHERS = re.compile(r'(?:poginulih|poginulim|ubijenih|strijeljanih|ubijanj\w*|strijeljanj\w*|stradalih|nestalih|umrlih|ubijajući|poginuli|ubojic\w*|spaljen\w*\s+sel)$')
DEATH_PLACE = re.compile(r'\b(?:kod|na|u|blizu|iznad|pri|pred|ispod|oko|između|prema)\s+(?:(?:[a-zčćžšđ]+\s+){0,2}?(?:sela|selu|mjesta|mjestu|otoku|otoka|zaseoku|zaseoka|'
                         r'okolici|brdu|planini|grada|gradu|logoru|logora|području|predjelu|terenu|uvali|moru|groblju)\s+(?:kod\s+)?)?'
                         r'(?P<p>»?[A-ZČĆŽŠĐ][a-zčćžšđ]+(?:[ -][A-ZČĆŽŠĐ][a-zčćžšđ]+){0,2}«?)')
NO_PLACE = re.compile(r'^(?:Talijan|Nijem|Njem|Ustaš|Četni|Sjevernodal|NO|Skoj|Krajem|Početkom|Sredinom|Srbi|Jugoslav|Nakon|Poslije|Hrvat|Mosorsk|Dana|Marko|Ivan|Bude|Vic[ea]|'
                      r'God|Kao|Od|Za|Partij|Savez|Njih|Komand|Mjesn|Narodno)')


def died_at(found: str) -> str:
    """"na području Livna", "kod sela Zelovo", "na Sutjesci" -> Livno, Zelovo, Sutjeska; a direction ("u Italiju",
    "prema Livnu") is no place of death"""
    name = re.search(r'[A-ZČĆŽŠĐ].*', found).group(0).strip('»« ')
    if found.startswith('prema '):
        return ''
    got = DIED_AT.get(name) or (CASES.get(name) if re.match(r'(?:u|na|pri)\b', found) else None) or PLACE.get(name)
    if not got:
        NO_DEATH_PLACE[found] += 1
    return got or ''


def sentences(text: str) -> list[str]:
    return re.split(r'(?:(?<=[a-zšđčćž«»]{2}[.!])|(?<=\d{4}[.!])|(?<=\d{4}\. g\.))\s+(?=[»A-ZČĆŽŠĐ])|(?<=NOP\.|NOV\.|POJ\.|KPJ\.|KPH\.)\s+', text)


def when(text: str, before: str, last: bool) -> tuple[str, str]:
    """(year, date) of the text's last date, or of its fullest (the first where two are as full); "iste godine" and a
    month alone take the year named last before them"""
    year = (re.findall(r'\b(194\d)\b', before) or [''])[-1]
    best = ('', '')
    for m in DATE.finditer(text):
        g = m.groupdict()
        y = g['y'] or g['y2'] or g['y3'] or ''
        mo = next((n for k, n in MON_NO.items() if (g['m'] or '').lower().startswith(k)), 0)
        if g['m2']:
            mo = ROMAN.get(g['m2']) or (int(g['m2']) if g['m2'].isdigit() and 1 <= int(g['m2']) <= 12 else 0)
        if not y.isdigit():
            later = re.match(r'\W{0,3}(194\d)', text[m.end():]) if g['m'] and not y else None
            y = later.group(1) if later else year
        year = y or year
        d = int(g['d'] or g['d2'] or 0)
        date = (f'{y}-{mo:02d}' + (f'-{d:02d}' if 1 <= d <= 31 else '')) if y and mo else ''
        if y and (last or not best[0] or len(date) > len(best[1])):
            best = (y, date)
    return best


def death_of(bio: str) -> dict:
    """How, when and where: from the last sentence that tells of his death"""
    ss = sentences(bio)
    for i in range(len(ss) - 1, -1, -1):
        s = ss[i]
        hits = [m for m in DEATH_VERB.finditer(s) if not OTHERS.search(m.group(0))]
        if not hits:
            continue
        m = hits[-1]
        kind = next(k for k, v in m.groupdict().items() if v)
        # the date after the verb, in full where one is; else the last before it ("Ožujka 1943. podlegao je ranama"; not
        # the day he joined: "stupa 9. rujna 1943. ... u kojoj je i poginuo prosinca 1944")
        y, date = when(s[m.start():], ' '.join(ss[:i]) + ' ' + s[:m.start()], last=False)
        if not y:
            y, date = when(s[:m.start()], ' '.join(ss[:i]), last=True)
        place = ''
        for span in (s[m.start():], s[:m.start()]):                        # after the verb first, then before it
            for p in DEATH_PLACE.finditer(span):
                place = '' if NO_PLACE.match(p.group('p').lstrip('»')) else died_at(p.group(0))
                if place:
                    break
            if place:
                break
        return {'death_type': kind, 'death_year': y, 'death_date': date, 'death_place': place}
    return {'death_type': '', 'death_year': '', 'death_date': '', 'death_place': ''}


WORD = re.compile(r'[^\s,()»«„“”:;—–]+')
# a word the OCR broke apart, where it lost a letter or a line's end
BROKEN = [(r'\bZabla u\b', 'Zablaću'), (r'\bTijes\^ nu\b', 'Tijesnu'), (r'\bVo dicama\b', 'Vodicama'), (r'\bGre baštici\b', 'Grebaštici'), (r'\bIvin j\b', 'Ivinj'),
          (r"\bDubra- V'cama\b", 'Dubravicama'), (r'\bTribun j u\b', 'Tribunju'), (r'\bPuti anima\b', 'Putićanima'), (r'\bSup- Ijaku\b', 'Supljaku'), (r'\bGrad ni\b', 'Gradini'),
          (r"\bB'- licama\b", 'Bilicama'), (r'\bDu bravicama\b', 'Dubravicama'), (r'\bPe- Iješu\b', 'Pelješu'), (r'\bDragišić ima\b', 'Dragišićima'), (r'\bPutilanima\b', 'Putićanima'),
          (r'\bB - činama\b', 'Bičinama'), (r'\bDonjem; Polju\b', 'Donjem Polju'), (r'\b(Sonkov|Krkov)i u\b', r'\1iću'), (r'\bGo elezima\b', 'Gaćelezima'), (r'\bKaši[c]? ?u\b', 'Kašiću'),
          (r'\bVa anima\b', 'Vaćanima'), (r'\bSapmu\b', 'Sapinu'), (r'\bZažviću\b', 'Žažviću'), (r'\bSr;mi\b', 'Srimi'), (r'\bZabiaću\b', 'Zablaću'), (r'\bZaton u\b', 'Zatonu'),
          (r"\b6\. brigade 'öljZIAip \"61\.", '6. brigade 19. divizije.'), (r'\böljZIAip\b', 'divizije'), (r'\bDu brav  ?i?\b', 'Dubravi '),
          (rf'([{L}])- I(?=j?[{L}])', r'\1l')]                                               # "puškomitra- Ijezac": an l read as I


def mended(text: str) -> str:
    """The OCR's slips in the bio, word by word, by the table read by hand. The PDF shows the OCR's own text set anew,
    not the page, so there is no scan to read them against: only what can be one word alone is in the table"""
    def one(m: re.Match) -> str:
        w = m.group(0)
        bare = w.strip('.-')
        if w in SLIPS:
            return SLIPS[w]
        return w.replace(bare, SLIPS[bare], 1) if bare in SLIPS else w
    text = text.replace('\xad', '-')
    for pat, good in BROKEN:
        text = re.sub(pat, good, text)
    # a 9 the OCR read as an 8: "rujna 1843", "rođen 1820"; a woman "rođena 1834" keeps it, with no year of birth
    text = re.sub(r'\b18(4[0-5]|[0-2]\d)\b', r'19\1', text)
    text = WORD.sub(one, text)
    text = re.sub(r'(\w)-\s+-(?=\w)', r'\1-', text)                                        # "NOP- -om" across two lines
    text = re.sub(r'\s+([.,;])(?=\s|$)', r'\1', text)                                      # "Hrvat ."
    text = re.sub(r'\s([.,])(?=[a-zčćžšđA-ZČĆŽŠĐ])', r'\1 ', text)                         # "Betini .radnik"
    text = re.sub(r'(\d)\s?,\s?(godine)', r'\1. \2', text)
    return re.sub(r'\s+', ' ', text).strip()


def born_of(bio: str) -> tuple[str, str]:
    m = re.match(rf'{BORN_WORD}\W*(?P<rest>.*)', bio)
    if not m:
        return '', ''
    rest = m.group('rest')
    y = re.search(r'\b(1[89]\d\d)\b', rest[:70])
    p = re.search(r"(?:^|[\s.~•])(?:[uUjJdüv]|na)\s+((?:zas\w*ku\s+|naselju\s+|selu\s+|otoku\s+|okolici\s+)?[A-ZČĆŽŠĐžščć](?:[^,.]|(?<=\bJ)\.)*?)(?=,|\.|\s1[89]\d\d|$)", rest[:110])
    # "rođen 1942. u Danilu Gornjem, zemljoradnik": the book's slip, the year of something else
    return (y.group(1) if y and 1850 <= int(y.group(1)) <= 1940 else ''), (p.group(1) if p else '')


def parse(e: dict, n: int) -> dict:
    head, bio = head_of(join_lines(e['lines']))
    nm = name_of(head)
    bio = mended(bio)
    year, where = born_of(bio)
    also = nm['last'].split('-') if '-' in nm['last'] else []
    if nm['born_name']:
        also.append(nm['born_name'])
    rec = {'soldier_id': f'{PREFIX}{n:06d}',
           'name': f"{nm['last']} {nm['first']}" + (f" »{nm['nick']}«" if nm['nick'] else '') + (f", {nm['father']}" if nm['father'] else ''),
           'last_name': nm['last'], 'also': also, 'first_name': nm['first'], 'nick': nm['nick'], 'fathers_name': nm['father'],
           'birth_year': year, 'born_in': place_of(where), **death_of(bio), 'units': sorted({c for pat, c in UNITS if re.search(pat, bio)}),
           'additional_info': (f"{nm['more']} — " if nm['more'] else '') + bio, 'list': TITLE}
    pno, _, _, _, x1, y1 = e['boxes'][0]
    rec.update(pdf_file=f'{BOOK}.pdf', pdf_page=pno - FIRST + 1, pdf_x=round(e['x'], 1), pdf_y=round(e['y'], 1),
               pdf_x_end=round(x1, 1), pdf_y_end=round(y1, 1))
    e['head'] = head
    return rec


# ── who goes in ─────────────────────────────────────────────────────────────
# the mixed lists' rules (parse_mosorski_odred_2) read most of it, but they pass over one whom the entry also calls a
# sympathizer ("Simpatizer je NOP-a. U NOV stupa u rujnu 1943."): where this book says he joined, he is a fighter
ARMY = r'(?:(?-i:NOV|NOB|NOVJ|NOVI)\b(?:-u)?|partizane\b|borbu\b|naro[dđ]nooslobod\w*ačku\s+(?:vojsku|borbu))'
JOINED = re.compile(rf'\bu\s+{ARMY}\s+(?:je\s+|se\s+)?(?:\S+\s+){{0,2}}?(?:stup|odlaz|otiš|odla|prel|preš|poš[ao]|uključ|priključ)\w*|'
                    rf'\b(?:stup\w*|otiš\w*|odlaz\w*|odlask\w*|prelaz\w*|preš\w*)\s+(?:je\s+|se\s+)?(?:(?!sin|brat|muž|kć|ćerk|otac|oca|njen|njegov)[^\s.;]+\s+){{0,5}}?u\s+{ARMY}|'
                    r'\b(?:stup\w*|ulaz\w*|uš[aeo]\w*|nala[zž]\w*|bori\w*|pristup\w*|raspoređ\w*|upuć\w*)\s+(?:[^\s.;]+\s+){0,4}?(?:u\s+)?(?:(?:njen\w*\s+)?(?:sastav|redov)\w*\s+)?'
                    r'(?:\d+\.?\s+|Sjevernodal\w+\s+)(?:[^\s.;]+\s+){0,3}?(?:brigad|divizij|bataljon|odred|korpus)\w*|'
                    r'\bpriključ\w*\s+(?:se\s+)?(?:\S+\s+)?partizanima\b|\b(?:operativn|vojn)\w+\s+jedinic[ui]\b|\b(?:pomorsk\w+[\s-]+obaln\w+|obaln\w+)\s+sektor|\b[Ll]eteć\w+\s+(?:partizansk\w+\s+)?čet|\bmornaric\w+\s+(?-i:NOV)\b|\bpoš[ao]\w*\s+(?:je\s+)?u\s+(?:(?-i:NOV|NOB)\b|partizane)|\bsudjeluj\w*\s+u\s+borbama\b', re.I)
NOT_JOINED = re.compile(r'\bnije\s+(?:otiš|stup|mog)\w*\s+u\s|\bsin\w*\s+(?:se\s+)?(?:odla|nala|stup|otiš)\w*\s+u\s+(?:NOB|NOV|partizan)\w*|odlaska\s+\S+\s+(?:sin|muž|brat)\w*', re.I)
# the movement's other people as this book words them: who worked in it, helped it or joined it, or was taken for that;
# not a sympathizer alone, nor one taken for a son or a brother in it
CAUSE = r'(?:(?-i:NOP|NOB|NOV|NOF)\b|narodnooslobodilačk\w+\s+(?:pokret|borb|vojsk|front)\w*|partizan(?:e|a|ima|sk\w+\s+(?:jedinic|pokret|borc|odred)\w*)\b)'
ACTIVE = re.compile(rf'\b(?:rad(?:i|io|ila|ili|u|om|a|ila|eći)?|radnik\w*|sudjel\w*|sudioni\w*|djel(?:uje|ovao|ovala|ovati|ovanj\w*|atno\w*)|uključ\w*|učestv\w*|priključ\w*|pristup\w*|'
                    rf'pripad\w*|poma[gž]\w*|pomo[gć]\w*|su?ra[dđ]\w*|organiz\w*|aktiv\w*|prevoz\w*|skuplja\w*|prikuplja\w*|propagira\w*|zadat\w*|vez[ue]|krenu\w*)\s+'
                    rf'(?:(?!sin|brat|muž|kć|ćerk|simpat)[^\s.;]+\s+){{0,6}}?{CAUSE}|'
                    rf'{CAUSE}\s+(?:je\s+|se\s+)?(?:\S+\s+){{0,3}}?(?:rad[ei]|radi[ol]|sudjel|djeluj|djelova|aktiv|pomaga|učestv|uključ|priključ)\w*|'
                    r'(?<!simpatizer\s)(?<!simpatizera\s)(?<!simpatizerka\s)(?-i:\bSkoj\w*|\bKP[JH]?\b|\bM?NOO\w*)', re.I)
# read by hand where the words mislead: '' a fighter, 'activist', None left out
BY_HAND = {
    'Barić Šime, Tome': 'activist',           # "Uslijed bolesti nije otišao u NOB"
    'Bilić Mirko, Ante': 'activist',          # tried to leave for NOV, was sent back
    'Bilušić Matija, Mate': None, 'Huljev-Gačina Jerka, Paška': None, 'Šalamun Božo, Ferde': None, 'Sladić Antica »Ženica«': None,   # their kin fought
    'Crvak Momčilo, Mladena': 'activist', 'Gojanović Blaž, Blaža': 'activist', 'Jurković Savinka »Milica«, Nike': 'activist',           # in the Party's work
    'Grubelić Roko, Paška': 'activist', 'Milin Šinka': 'activist', 'Kapov Marko, Nikole': 'activist', 'Perina Stipe, Jose': 'activist',
    'Mudronja Frane »Barakin«, Mihe': 'activist', 'Musić Ive, Roka': 'activist', 'Perna Franko, Nikole': 'activist', 'Pema Franko, Nikole': 'activist',
    'Poljičak Ante, Mate': 'activist', 'Mitrov Nikola »Lolo«, Ante': 'activist', 'Radovčić Jerka, Stipe': 'activist',
    'Šarić Ivo': 'activist', 'Škugor Stipe, Jose': 'activist',   # "Davao je podatke partizanima"; a guide of those who left
    'Grgurev Anton »Tonči«, Frane': '',       # one of the leaders of the detachment sent to Lika
    'Ivas Jakov, Jerka': 'activist',
    'Milošević Ciprijan, Jose': '',           # "krenuo je za Drvar u borbu", caught on the way
    'Nadoveza Nikola, Save': '',              # "U vlastitoj zane je otišao 1942": the line's OCR
    'Rak Marko »Prka«, Jakova': '', 'Stipaničev Mlado »Marko«, Marka': '', 'Šuškov Frane, Ive': '',   # with the Istrian, the Lika, the Dilj partisans
    'Rak Toma, Nike': '',                     # "pripadnik radne jedinice Komande Šibenik"
    # children of three and nine who went to the partisans with their mothers
    'Grubišić Krste »Mišo«, Petra': 'participant', 'Konjevoda Vesela, Ante': 'participant', 'Milković Mirko, Stipe': 'participant',
    'Samohod Branko, Ante': None,             # a boy of eight, killed by a mine
}
# the war's victims, whose entries the shelling puts among the words of an army
SHELLED = re.compile(r'(?:artiljerij|minobacač|topovsk)\w*', re.I)


def role_of(r: dict) -> str | None:
    """'' for a fighter, 'activist', or None for the war's other dead, who stay out"""
    info = r['additional_info']
    if r['name'] in BY_HAND:
        return BY_HAND[r['name']]
    if SHELLED.search(info) and not JOINED.search(info) and not ACTIVE.search(info):
        return None
    if mos.fighter_or_officer(r) or (JOINED.search(info) and not NOT_JOINED.search(info)):
        return ''
    return 'activist' if mos.activist(r) or ACTIVE.search(info) else None


def cut_pdf() -> None:
    """The site's PDF: the list alone, pp. 10-358 of the book's (then scripts/repack_pdfs.py)"""
    import fitz
    with fitz.open(SRC) as src, fitz.open() as out:
        out.insert_pdf(src, from_page=FIRST - 1, to_page=LAST - 1)
        out.set_metadata({'title': TITLE})
        out.save(PDF, garbage=4, deflate=True, use_objstms=1)
    print(f'{PDF.name}: {LAST - FIRST + 1} pages, {PDF.stat().st_size / 1e6:.1f} MB')


# deaths whose date the reader took from the arrest, the joining or a wound (board 93, every entry with an exact date on a card
# with the year alone or none read, 2026-12-14): the day after ("a sutradan je ubijena"), the year or month alone where the entry
# says no more, '' where it gives no date of death
DEATHS = {
    '9206000085': '1941-10-29',  # Antulov Mate Ivan: was 1941-10-25
    '9206000103': '1943',  # Aras Krste Krste: was 1942-10, when he joined (he fell in the 4th offensive)
    '9206000130': '1944',  # Badžim Krste Marko: was 1944-07
    '9206000149': '1942-07-02',  # Balin Ive Estera: was 1942-07-01
    '9206000222': '1943-10',  # Bašić Luke Kreše: printed 14. 10. 1941, after Italy's capitulation; his comrades' entries: 10. 10. 1943
    '9206000250': '1942-08-11',  # Belamarić Ante Ante: was 1942-08-10
    '9206000252': '1941-10-13',  # Belamarić Vlade Ante: was 1941-10-12, shot the day after he was taken
    '9206000686': '1943',  # Čače Virgilija Ivanića: was 1943-11-05, the day she was wounded
    '9206000733': '',  # Čeko Ivana Jere: was 1943-09
    '9206000744': '1943',  # Čelar Iva Vice: was 1942-10, when he joined (he fell on the Sutjeska)
    '9206000753': '1943',  # Čičmir Krste Krste: was 1943-03-29
    '9206000973': '',  # Džepina Mate Blaž: was 1943-06-12
    '9206001025': '1943-03',  # Erceg Marka Tome: was 1943-03-15
    '9206001330': '1943',  # Grgurev Mihovila Josip: was 1943-09
    '9206001608': '1941-10-13',  # Junaković Stipe Drago: was 1941-10-12, as Belamarić
    '9206001782': '1943-07-02',  # Juroš Mandalina: was 1943-07-01, shot the day after she was taken
    '9206001783': '1943',  # Juroš Nikole Vice: was 1942-11
    '9206001820': '1943-04-05',  # Kapov Marka Ljubo: was 1943-04-04
    '9206001847': '1944',  # Karadžole Jose Vinko: was 1944-07
    '9206001878': '1944',  # Klarin Marka Julije: was 1944-12
    '9206002290': '',  # Lovrić Šime Nikola: was 1943-11
    '9206002881': '1944',  # Ničeno Ive Jakov: was 1944-05-25
    '9206003047': '1942-08-11',  # Pekas Mate Vinko: was 1942-08-10
    '9206003073': '',  # Periša Ive Anica: was 1943-09-09
    '9206003162': '',  # Petković Marka Vica: was 1942-09
    '9206003252': '',  # Poljičak Luke Mate: was 1943-04-05
    '9206003477': '1943-02',  # Reškov Jakova Mile: was 1943-02-03
    '9206003642': '1943',  # Sladić Marka Albert: was 1942-02
    '9206003646': '1943-04-05',  # Sladić Jose Ante: was 1943-04-04
    '9206003854': '1943',  # Šeneta Luke Stipe: was 1943-02
    '9206003979': '1943',  # Šoda Ante Ante: was 1943-03-15
    '9206004106': '',  # Tomaš Grge Miho: was 1943-10
    '9206004317': '1941-10-13',  # Vrljević Miloša Duško: was 1941-10-12
}

# how he died, where "smrtno stradao" or "izgubio život" had read as poginuo (2026-12-14)
KINDS = {
    '9206000681': 'umro',  # Cvitan Mate Vica, of hunger
    '9206002837': 'umro',  # Mrša Jakova Mate, of hunger on Molat
    '9206003881': 'ubijen',  # Šikić Petra Fabijan, in the gas chamber of Dachau
}


def main() -> None:
    if '--pdf' in sys.argv:
        return cut_pdf()
    raw = read()
    if '--raw' in sys.argv:
        text = '\n'.join(f"{i}\t{e['page']}.{e['col']}\t{join_lines(e['lines'])}" for i, e in enumerate(raw, 1))
        (HERE / '.cache' / 'znaci-dec' / 'sibenik-raw.txt').write_text(text, encoding='utf-8')
    ofz.corpus()
    every = [parse(e, i) for i, e in enumerate(raw, 1)]                    # the IDs by the place among all the book's dead
    recs = []
    for r in every:
        role = role_of(r)
        if role:
            r['role'] = role
        if role is not None:
            recs.append(r)
    for r in recs:
        if r['soldier_id'] in DEATHS:
            died = DEATHS[r['soldier_id']]
            r['death_year'], r['death_date'] = died[:4], died if len(died) > 4 else ''
        if r['soldier_id'] in KINDS:
            r['death_type'] = KINDS[r['soldier_id']]
    roles = Counter(r.get('role', 'borac') for r in recs)
    print(f'{len(every)} entries, {dict(roles)}, {len(every) - len(recs)} left out')
    if '--dropped' in sys.argv:
        for r in recs:
            if not r.get('role') and not JOINED.search(r['additional_info']):
                print(f"  F?? {r['soldier_id'][-4:]} {r['name']} | {r['additional_info']}")
        for r in every:
            if r.get('role') or r not in recs:
                print(f"  {'ACT' if r.get('role') else 'OUT'} {r['soldier_id'][-4:]} {r['name']} | {r['additional_info']}")
        return
    OUT.write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding='utf-8')
    for k in ('last_name', 'first_name', 'fathers_name', 'birth_year', 'born_in', 'death_type', 'death_year', 'death_date', 'death_place', 'units'):
        print(f"  {k}: {sum(bool(r[k]) for r in recs)}", end='')
    print(f"\n  units: {Counter(u for r in recs for u in r['units']).most_common()}\n  places not read: {MISSING.most_common(60)}\n  "
          f"death places not read: {sum(NO_DEATH_PLACE.values())}, {NO_DEATH_PLACE.most_common(40)}")
    if '--sample' in sys.argv:
        random.seed(int(sys.argv[sys.argv.index('--sample') + 2]) if len(sys.argv) > sys.argv.index('--sample') + 2 else 6)
        for r in random.sample(recs, int(sys.argv[sys.argv.index('--sample') + 1])):
            print(f"  {r['name']} [{r['born_in']}] {r['birth_year']} {r['death_type']} {r['death_date'] or r['death_year']} <{r['death_place']}> {r['units']} {r.get('role', '')} | {r['additional_info'][-230:]}")


if __name__ == '__main__':
    main()
