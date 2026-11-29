"""
*Седам деценија Учитељске школе у Светозареву* (Poreklo library, doc 00008461), a book across units, on the teachers'
school of Svetozarevo (Jagodina). Its list "Ученици школе пали за слободу у II светском рату" (scan pp. 243-245, book
pp. 241-243), Cyrillic, the surname and the given name in capitals: "ДОДИЋ РАДОМИР, рођен 22. XI 1922. године у
Милутовцу код Трстеника. Погинуо као комесар Расинског партизанског одреда на Јастрепцу 1942. године"; the OCR reads
Ћ as 'Б, 'Н or Т. in the capitals.

A pupil the list names fallen in the partisans' ranks is a fighter; one the occupiers shot or the Chetniks killed,
whom the list counts among the fallen for freedom with no word of his part, a participant (the mixed lists' rule).
The pupils of the first generations killed in the wars of 1912-1918, before it, are out.

Output: data-extraction/poreklo/svetozarevo-entries.json (IDs 9171xxxxxx, in the list's order).
Usage: python data-extraction/parse_svetozarevo.py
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

BOOK = 'svetozarevo.json'
OUT = HERE / 'poreklo' / 'svetozarevo-entries.json'
PREFIX = '9171'
OFFSET = 2
TITLE = 'Sedam decenija Učiteljske škole u Svetozarevu'
LIST = 'Učenici škole pali za slobodu u II svetskom ratu'
CAP = "А-ЯЂЈЉЊЋЏ'"
START = re.compile(rf"^['\"]?[{CAP}BACI/\[Tx]{{3,}}\S*\s+[{CAP}дљ]{{3,}}")
FIX = [("'Б", 'Ћ'), ("'Н", 'Ћ'), ("И'Б", 'ИЋ'), ('ВИБ', 'ВИЋ'), ('ВИТ.', 'ВИЋ'), ('ЧИТ.', 'ЧИЋ'), ("'ЊОР'БЕВИ'Б", 'ЂОРЂЕВИЋ'),
       ("'БЕКИ'Б", 'ЂЕКИЋ'), ("'БУКИ'Б", 'ЂУКИЋ'), ("ЖИРОПА'БА", 'ЖИРОПАЂА'), ("ЈА'БИМОВИ'Б", 'ЈАЋИМОВИЋ'), ('BACI/[Tx', 'ВАСИЋ'),
       ('МИХАЈловит.', 'МИХАЈЛОВИЋ'), ('САВКИТ.', 'САВКИЋ'), ("'БУРЧИТ.", 'ЂУРЧИЋ'), ('дРАГОЊУБ', 'ДРАГОЉУБ'), ('БОГОљУБ', 'БОГОЉУБ'),
       ('БРАНИСПАВ', 'БРАНИСЛАВ'), ('РАДИСАВЊЕВИ', 'РАДИСАВЉЕВИ'), ('ДОДИ', 'ДОДИ'), ('рођсн', 'рођен'), ('ЛЊИгу', 'Љигу'),
       ('ЊИгу', 'Љигу'), ('Поги- дуо', 'Погинуо'), ('Погинуо у НОР-у', 'Погинуо у НОР-у')]


def main():
    V.corpus()
    book = load(BOOK)
    items = B.paragraphs(book, range(243, 246), START, begin='ПАЛИ ЗА СЛОБОДУ', any_line=True,
                         skip=re.compile(r'^\d{2,3}$|^16 cena|деценија'))
    entries, counts = [], Counter()
    for r in items:
        t = re.sub(r'\s+', ' ', r['text'])
        for a, b in FIX:
            t = t.replace(a, b)
        m = re.match(r"^['\"]?(?P<last>[А-ЯЂЈЉЊЋЏ]{3,})\s+(?P<given>[А-ЯЂЈЉЊЋЏ]{3,})(?:\s*[–-]\s*(?P<nick>[А-ЯЂЈЉЊЋЏ]+))?\s*[,.]\s*(?P<rest>.*)$", t)
        if not m:
            if re.match(r'^[А-ЯЂЈЉЊЋЏ]', t) and not re.match(r'^[А-ЯЂЈЉЊЋЏ][а-я]', t):
                print('UNREAD', t[:80])
            continue
        rest = m.group('rest')
        if re.search(r'^\d{3}$', rest) or not re.search(r'194\d|НОР|НОБ|партизан|четни', rest):
            continue
        fought = re.search(r'[Пп]огин|партизан|одред|чете|борац|комесар|командир|хероја|офанзив|[Нн]естао', rest)
        role = None if fought else 'participant'          # shot, killed or "страдао у току НОР-а": the list's word only
        born = re.search(r'рођен\w*\s+(?:\d{1,2}[.,]\s*\S{1,4}\s+)?(1[89]\d\d)', rest)
        place = re.search(r'године\s+[уy]\s+(?:селу\s+)?([А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+(?:\s[А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)?)', rest)
        d = V.death(latin(rest))
        death = {'year': d.get('year', ''), 'date': d.get('date', ''), 'place': d.get('place', '') or B.died_at(rest),
                 'type': 'ubijen' if re.search(r'трељан|бијен|аклан', rest) else 'poginuo'}
        last = latin(m.group('last')).capitalize()
        last = 'Đorđević' if last.startswith(('Njor', 'Đor')) else last
        p = {'last': last, 'father': '', 'given': V.given_word(m.group('given').capitalize()),
             'nick': V.given_word(m.group('nick').capitalize()) if m.group('nick') else '', 'born': born.group(1) if born else ''}
        entries.append(B.record(f'{PREFIX}{len(entries) + 1:06d}', p, book=book, page=r['page'], offset=OFFSET, title=TITLE,
                                list_title=LIST, info=f'{LIST}: {latin(t)}', born_in=latin(place.group(1)) if place else '',
                                death=death, role=role))
        counts[role or 'fighter'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries:
        print(f"  {e['name']} {e['birth_year']} [{e['born_in']}] {e.get('role', '')} † {e['death_year']} {e.get('death_place', '')!r}")


if __name__ == '__main__':
    main()
