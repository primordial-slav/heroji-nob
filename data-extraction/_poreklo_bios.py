"""
What the village books of the Poreklo library's twelfth fetch share (2026-11-26, survey 12's lists): lists of short
bios, one paragraph a man, his name first ("Павковић Ранка Војислав (1922–1987), земљорадник, од 24. јануара 1944,
1. војвођанска бригада 10. дивизије."), with no hanging indent, so an entry is known by its name at the start of a line
after a line that ended a sentence.

  paragraphs(book, pages, start, ...)   the entries of a list: [{page, head, text}], lines joined, hyphens mended
  person(text)                          {last, father, given, nick, born, died, rest, cyr} of a bio's opening
  kind(text)                            None (a fighter), 'activist', 'participant' or 'out', by the bio's words
  record(...)                           an entries-file record in the books across units' shape
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parent / 'scripts'))
import _poreklo_lists as L  # noqa: E402
import _village_books as V  # noqa: E402
from _parser_scaffold import cyrillic_to_latin as latin  # noqa: E402
from poreklo_text import page_lines, viewer_url  # noqa: E402

CU, CL = 'А-ЯЂЈЉЊЋЏ', 'а-яђјљњћџ'
LU, LL = 'A-ZČĆŽŠĐ', 'a-zčćžšđ'
# a name at the start of a line: a surname and one or two more names, Cyrillic or Latin ("• Антонијевић Луке Лазар")
NAME = re.compile(rf"^[•·.\s]*(?:[{CU}][{CL}]+|[{LU}][{LL}]+)(?:[–-](?:[{CU}][{CL}]+|[{LU}][{LL}]+))?,?\s+"
                  rf"(?:[{CU}{LU}]\.\s*|[{CU}][{CL}]+\s+|[{LU}][{LL}]+\s+)?(?:[{CU}][{CL}]+|[{LU}][{LL}]+)")
ENDS = re.compile(r'[.;:)!]\s*\d{0,3}\s*$|[–-]\s*$(?<![^\d]–\s)')       # a sentence (or a footnote mark) ended
PAGE_NO = re.compile(r'^\s*\d{1,4}\s*$')


def mend(text: str, line: str) -> str:
    """the next line joined on: "Противтен–" + "ковска" is one word, "Сремски фронт –" + "Сансли Мост" two"""
    if re.search(rf'[{CL}{LL}][–—-]\s*$', text) and re.match(rf'[{CL}{LL}]', line):
        return re.sub(r'[–—-]\s*$', '', text) + line
    return f'{text} {line}' if text else line


def paragraphs(book: dict, pages, start=NAME, *, cols: int = 1, begin: str | None = None, end: str | None = None,
               head: re.Pattern | None = None, skip: re.Pattern | None = None, margin: float | None = None,
               any_line: bool = False) -> list[dict]:
    """The entries of a list on pages. begin/end: text that opens/closes the list (the list runs from the first page
    when begin is None); head: a heading inside the list (kept on each entry as 'head'); skip: lines to drop
    (footnotes, captions); margin: an entry's first line starts left of it (a hanging indent); any_line: a name opens
    an entry even when the line before didn't end a sentence"""
    out, on, cur_head = [], begin is None, ''
    prev_end = True
    for p in pages:
        if str(p) not in book['pages']:
            continue
        for col in page_lines(book, p, cols):
            for ln in col:
                t = re.sub(r'\s+', ' ', ln.text).strip()
                if not t or PAGE_NO.match(t) or re.fullmatch(r'[\W_]{1,3}', t):
                    continue
                if not on:
                    if begin and begin in t:
                        on = True
                        if head and head.search(t):                 # the list's own heading opens it
                            cur_head = head.search(t).group(head.groups and 1 or 0).strip()
                    continue
                if end and end in t:
                    return out
                if skip and skip.search(t):
                    continue
                if head and head.search(t):
                    cur_head = head.search(t).group(head.groups and 1 or 0).strip()
                    prev_end = True
                    continue
                opens = bool(start.match(t)) and (prev_end or any_line) and (margin is None or ln.x0 < margin)
                if opens or not out:
                    if not start.match(t):
                        continue
                    out.append({'page': p, 'head': cur_head, 'text': re.sub(r'^[•·.\s]+', '', t)})
                else:
                    out[-1]['text'] = mend(out[-1]['text'], t)
                prev_end = bool(ENDS.search(t))
    return out


YEARS = re.compile(r'^\(?\s*(?:р\.\s*|r\.\s*|рођен[а]?\s+|rođen[a]?\s+)?(1[89]\d\d)(?:\.?\s*[–—-]\s*(1[89]\d\d|19__))?\)?')


def person(text: str) -> dict | None:
    """the man an entry opens with: "Павковић Ранка Војислав (1922–1987), ..." -> Pavković, Ranka, Vojislav, 1922,
    1987; a nickname after a dash ("Живота–Жика"); "Николић Д. Никола, р. 1894" (an initial)"""
    t = L.fix(text) if re.search(f'[{CU}]', text[:30]) else text
    t = re.sub(r'(?<![А-Яа-яЂЈЉЊЋЏђјљњћџ])Њ(?=у[бб])', 'Љ', t).replace('Њубо', 'Љубо')    # "Њубомир" (the OCR's Њ for Љ)
    t = re.sub(r'^[•·.\s]+', '', t)
    m = re.match(rf"^(?P<last>[{CU}{LU}][{CL}{LL}]+(?:[–-][{CU}{LU}][{CL}{LL}]+)?)\s*,?\s+"
                 rf"(?:(?P<init>[{CU}{LU}](?:[љњЉЊj])?)(?:\.\s*|\s+(?=[{CU}{LU}][{CL}{LL}]))|(?P<gen>[{CU}{LU}][{CL}{LL}]+)\s+(?=[{CU}{LU}][{CL}{LL}]+))?"
                 rf"(?P<given>[{CU}{LU}][{CL}{LL}]+)(?:\s*[–-]\s*(?P<nick>[{CU}{LU}][{CL}{LL}]+))?(?P<rest>.*)$", t)
    if not m:
        return None
    rest = m.group('rest').strip(' ,')
    y = YEARS.match(rest)
    born, died = (y.group(1), y.group(2) or '') if y else ('', '')
    if not born:
        b = re.search(r'\b(?:р\.|r\.|рођен[а]?|rođen[a]?)\s*(?:је\s+|je\s+)?(1[89]\d\d)', rest)
        born = b.group(1) if b else ''
    cyr = bool(re.search(f'[{CU}{CL}]', m.group('given')))
    rd = (lambda w: latin(w)) if cyr else (lambda w: w)
    father = m.group('init') or m.group('gen') or ''
    lastw = m.group('last')
    last = '-'.join(V.name_word(x) for x in re.split('[–-]', lastw)) if cyr else lastw
    return {'last': last, 'father': rd(father), 'given': V.given_word(m.group('given')) if cyr else m.group('given'),
            'nick': (V.given_word(m.group('nick')) if cyr else m.group('nick')) if m.group('nick') else '',
            'born': born, 'died': died if died != '19__' else '', 'rest': rest, 'cyr': t, 'is_cyr': cyr}


REAR = re.compile(r'позадин|pozadin|илегал|ilegal|одборни|odborni|скојев|skojev|курир|kurir|сарадни|saradni|'
                  r'активист|aktivist|НОО|NOO|АФЖ|AFŽ|теренск|terensk', re.I)
OUT = re.compile(r'солун|solun|заробљеништв|zarobljeništv|логораш|logoraš|ратова 1912|ratova 1912|'
                 r'\bу четни|\bu četni|четничк\w* (?:бригад|корпус|одред|команд)|četničk\w* (?:brigad|korpus|odred|komand)|'
                 r'равногор|ravnogor|недићев\w* страж|nedićev\w* straž|љотић|ljotić|\bу домобран|\bu domobran|'
                 r'\bу усташ|\bu ustaš|командир\w* .{0,30}четни|komandir\w* .{0,30}četni|специјалн\w* полициј|'
                 r'specijaln\w* policij|сарадњ\w* са (?:Немцима|окупатор)|saradnj\w* sa (?:Nemcima|okupator)|'
                 r'убили га партизани|ubili ga partizani', re.I)        # of the other side: served there, not killed by it
MONTH = r'(?:јан|феб|мар|апр|мај|јун|јул|авг|сеп|окт|нов|дец|jan|feb|mar|apr|maj|jun|jul|avg|sep|okt|nov|dec)\w*'
JOINED = re.compile(r'\b(?:од|od)\s+(?:\d{1,2}\.\s*)?(?:\w+\s+)?(?:194[1-5]|1042)\b|\bу\s+НОР|\bu\s+NOR|\bНОР-?у?\b|\bNOR-?u?\b'
                    r'|,\s*' + MONTH + r'\s+194[1-5],|мобилисан\w* у јесен 1944|mobilisan\w* u jesen 1944|милициј|milicij'
                    r'|народне одбране|narodne odbrane'
                    r'|\bпартизан|\bpartizan|бригад|brigad|одред|odred|дивизиј|divizij|батаљон|bataljon|КНОЈ|KNOJ', re.I)


def kind(text: str) -> str | None:
    """None: a fighter; 'activist'; 'participant' (joined the movement, the bio tells no more); 'out' (no fighter of
    the war of 1941-1945, or of the other side). By the bio's words, read in Latin by the mixed lists' rule"""
    lat = latin(text)
    r = V.role(lat)
    if r is None:
        return None
    if OUT.search(text) and not re.search(r'бригад|brigad|одред\w* од|odred\w* od|борац|borac', text, re.I):
        return 'out'
    if r == 'activist' or REAR.search(text):
        return 'activist'
    if JOINED.search(text):
        return 'participant'
    return 'out'


VERB = re.compile(r'(?:погин|умр|страда|стрељан|убијен|утопи|pogin|umr|strada|streljan|ubijen|utopi)\w*', re.I)
AT = re.compile(r'(?:^|\s)(?:код|у|на|близу|kod|u|na|blizu)\s+(?!НО[БРВ]|NO[BRV])((?:[А-ЯЂЈЉЊЋЏA-ZČĆŽŠĐ][^\s,.;()]+)'
                r'(?:\s+(?:код\s+|kod\s+)?[А-ЯЂЈЉЊЋЏA-ZČĆŽŠĐ][^\s,.;()]+)?)')
VILLAGE_AT = re.compile(r'(?:у|u)\s+(?:атару\s+|ataru\s+)?(?:сел[ау]|sel[au])\s+([А-ЯЂЈЉЊЋЏA-ZČĆŽŠĐ][^\s,.;()]+(?:\s+[А-ЯЂЈЉЊЋЏA-ZČĆŽŠĐ][^\s,.;()]+)?)')
DASH = re.compile(r'\s[-–]\s+([А-ЯЂЈЉЊЋЏA-ZČĆŽŠĐ][^\s,.;()]+)')


def died_at(text: str) -> str:
    """where he fell or died: the first place after the verb ("погинуо 15.4.1945. код Вишеграда", "погинуо августа
    1944. на Копаонику", "у борби против Немаца - Горажде"); none for a common noun ("у шековићкој болници")"""
    v = VERB.search(text)
    if not v:
        return ''
    span = text[v.end():v.end() + 140]
    m = VILLAGE_AT.search(span) or AT.search(span) or DASH.search(span)
    return latin(m.group(1)) if m else ''


def record(sid: str, p: dict, *, book: dict, page: int, offset: int, title: str, list_title: str, info: str,
           born_in: str = '', death: dict | None = None, survived: bool = False, role: str | None = None,
           units=None) -> dict:
    """a record of the entries file; death: {'year', 'date', 'place', 'type'} when he fell or died in the war"""
    death = death or {}
    name = ' '.join(x for x in (p['last'], p['father'], p['given']) if x)
    e = {'soldier_id': sid, 'name': name, 'last_name': p['last'], 'also': [], 'first_name': p['given'],
         'nick': p.get('nick', ''), 'fathers_name': p['father'], 'birth_year': p.get('born', ''), 'born_in': born_in,
         'death_year': death.get('year', ''), 'survived': survived and not death, 'units':
         list(units) if units is not None else V.units_of(re.sub(r'\b\d{1,2}\.\s*proletersk\w*\s+(?:divizij|korpus)\w*', 'divizije', latin(info))), 'additional_info': info, 'list': list_title,
         'book_title': title, 'source_url': viewer_url(book, page), 'source_page': page - offset}
    if re.match(r'NO[BRV]\b|NO[BR][–-]', death.get('place', '') or ''):
        death = {**death, 'place': ''}
    for k, f in (('date', 'death_date'), ('place', 'death_place'), ('type', 'death_type')):
        if death.get(k):
            e[f] = death[k]
    if role:
        e['role'] = role
    return e
