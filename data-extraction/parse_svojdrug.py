"""
*Својдрушки родослов* (Библиотека "Хроника села"; Poreklo library, doc 00000414), a book across units, on Svojdrug and
Rogačica by Bajina Bašta. Its list "Изгинули и нестали у Другом светском рату у Својдругу и Рогачици" (scan pp. 30-33,
book pp. 28-31), Cyrillic, the surname and the given name in capitals, the father between: "ДОДИЋ Душана ЉУБИША, борац
НОВЈ, члан КПЈ, рођен 1923. ..." The OCR reads п as и and г as Г or Т in the lower case ("иоГинуо", "Тодине"), mended
before reading.

The list holds the war's dead of both villages: the partisans' fighters are taken, the movement's people as activists
(the mixed lists' rule, _poreklo_bios.kind); the Chetniks, Ljotić's volunteers, the Bulgarians' and the Germans'
victims and those who vanished with no word of their side are out.

Output: data-extraction/poreklo/svojdrug-entries.json (IDs 9170xxxxxx, in the list's order).
Usage: python data-extraction/parse_svojdrug.py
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
from poreklo_text import load  # noqa: E402

BOOK = 'svojdrug.json'
OUT = HERE / 'poreklo' / 'svojdrug-entries.json'
PREFIX = '9170'
OFFSET = 2
TITLE = 'Svojdruški rodoslov'
LIST = 'Izginuli i nestali u Drugom svetskom ratu u Svojdrugu i Rogačici'
CAP = "А-ЯЂЈЉЊЋЏ\\]'"
START = re.compile(rf'^[{CAP}]{{3,}}\S*\s+(?:[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+\s+)?[{CAP}]{{2,}}')
NAME = re.compile(rf'^(?P<last>[{CAP}]{{3,}}\S*?)\s+(?:(?P<fat>[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)\s+)?(?P<given>[{CAP}]{{2,}}(?:\s*[—–-]\s*[А-ЯЂЈЉЊЋЏа-яђјљњћџ]+(?:\s[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)?)?)\s*,\s*(?P<rest>.*)$')


def mend(t: str) -> str:
    t = re.sub(r'([А-ЯЂЈЉЊЋЏ]{2,}И)Б\b', lambda m: m.group(1) + 'Ћ', t)        # "ДОДИБ" is Додић
    t = re.sub(r'(?<=[а-яђјљњћџ])Г(?=[а-яђјљњћџ])|(?<=[а-яђјљњћџ])Г\b', 'г', t)
    for a, b in (('иоГин', 'погин'), ('иогин', 'погин'), ('Подин', 'погин'), ('Тодин', 'годин'), ('Године', 'године'),
                 ('ирииад', 'припад'), ('ириад', 'припад'), ('арииад', 'припад'), ('Робачиц', 'Рогачиц'), ('РоТачиц', 'Рогачиц'),
                 ('РоГачиц', 'Рогачиц'), ('Родачиц', 'Рогачиц'), ('НОВ]', 'НОВЈ'), ('KH]', 'КПЈ'), ('СаојдруГ', 'Својдруг'),
                 ('СвојдруТ', 'Својдруг'), ('буГар', 'бугар'), ('Га ', 'га '), ('иоШкиаач', 'поткивач'), ('иамо/тик', 'помоћник'),
                 (']', 'Ј'), ('(Јвојдруг', 'Својдруг'), ('(Јаојдруг', 'Својдруг'), ('(*Јаојдруг', 'Својдруг'), ('(јоојдруг', 'Својдруг'),
                 ('Саојдруг', 'Својдруг'), ('Сеојдруг', 'Својдруг'), ('годинеу', 'године у'), ('ЊУБ', 'ЉУБ'), ("'Б", 'Ћ'), ("'ћ", 'Ћ')):
        t = t.replace(a, b)
    return t


def surname(w: str) -> str:
    w = w.replace("'Б", 'Ћ').replace("'ћ", 'Ћ')
    w = re.sub(r'(?:ВИ|И)[БЋ]$', lambda m: m.group(0)[:-1] + 'Ћ', w)
    return latin(w).capitalize()


def main():
    V.corpus()
    book = load(BOOK)
    items = B.paragraphs(book, range(30, 34), START, begin='ИЗГИНУ', end='ПОСЛЕРАТНИ', any_line=True,
                         skip=re.compile(r'^Својдру|^\d{2}$|откривање|исиред школе|^СВОЈДРУГУ'))
    entries, counts = [], Counter()
    for r in items:
        t = mend(re.sub(r'\s+', ' ', r['text']))
        m = NAME.match(t)
        if not m:
            print('UNREAD', t[:80])
            continue
        rest = m.group('rest')
        role = B.kind(rest)
        if role == 'out' or re.search(r'четни\w* јединиц|у четницима|добровољц|недићев', rest):
            counts['out'] += 1
            continue
        given = re.split(r'\s*[—–-]\s*', m.group('given'))
        p = {'last': surname(m.group('last')), 'father': latin(m.group('fat') or ''),
             'given': V.given_word(given[0].capitalize()), 'nick': V.given_word(given[1].capitalize()) if len(given) > 1 else '',
             'born': (re.search(r'рођен\w*\s+(?:у\s+\S+\s+)?(1[89]\d\d)', rest) or [None, ''])[1] or ''}
        d = V.death(latin(rest))
        fell = re.search(r'погин|нестао|убијен|стрељан|умро', rest)
        death = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': d.get('place', '') or B.died_at(rest),
                 'type': 'nestao' if 'нестао' in rest else 'ubijen' if re.search(r'убијен|стрељан', rest) else 'poginuo'} if fell else None
        village = 'Rogačica, Bajina Bašta' if 'Рогачиц' in rest[:60] else 'Svojdrug, Bajina Bašta' if 'Својдруг' in rest[:60] else ''
        entries.append(B.record(f'{PREFIX}{len(entries) + 1:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                list_title=LIST, info=f'{LIST}: {latin(t)}', born_in=village, death=death, role=role))
        counts[role or 'fighter'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries:
        print(f"  {e['name']} {e['birth_year']} {e.get('role', '')} † {e['death_year']} | {e['additional_info'][len(LIST) + 2:150]}")


if __name__ == '__main__':
    main()
