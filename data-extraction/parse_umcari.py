"""
*Умчари* (Библиотека "Хроника села" 055б; Poreklo library, doc 00000320), a book across units, on Umčari by Grocka.
The two plaques of the local veterans' association it copies (scan pp. 146-147, book pp. 144-145), the names in
capitals, a note under some:

    "Палим борцима у Народно-ослободилачком рату 1941–45. год.": the fighters of 1941 ("МИЛОВАНОВИЋ ЉУПЧЕ борац од 1941
        члан ... Партије"), then "(борци од 1944. год.)";
    "Палим жртвама у НОР-у 1941–45. год.": the war's victims, the movement's people among them marked ("ВУЧКОВИЋ ИСИДОРА
        учесник НОП од 1941 стрељана од добровољаца").

Every name of the first plaque is a fighter; of the second, one marked a participant of the movement is taken as one,
the others (the men of the Đorđević families shot as hostages at Požarevac and the rest) are out. The OCR reads Ћ as
'Б and Л as П in the capitals (read as the site's names know them best).

Output: data-extraction/poreklo/umcari-entries.json (IDs 9174xxxxxx, in the plaques' order).
Usage: python data-extraction/parse_umcari.py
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
from parse_verni import variant  # noqa: E402
from poreklo_text import load, page_lines  # noqa: E402

BOOK = 'umcari.json'
OUT = HERE / 'poreklo' / 'umcari-entries.json'
PREFIX = '9174'
OFFSET = 2
TITLE = 'Umčari'
FIGHTERS = 'Palim borcima u Narodno-oslobodilačkom ratu 1941-45. god. (spomen-ploča Saveza boraca Umčari)'
VICTIMS = 'Palim žrtvama u NOR-u 1941-45. god. (spomen-ploča)'
CAP = "А-ЯЂЈЉЊЋЏ'\"" + chr(92) + "]"
NAME = re.compile(rf"^([{CAP}]{{3,}}\S*)\s+(?:([А-ЯЂЈЉЊЋЏ])\.\s*)?([{CAP}]{{2,}}[А-ЯЂЈЉЊЋЏ'Ба-я]*)\b\s*(.*)$")


def word(w: str, part: str) -> str:
    w = w.strip('"\'').replace(']', 'Ј')
    w = re.sub(r"[\"']?Б(?=ОР)", 'Ђ', w)
    w = w.replace("'Б", 'Ћ').replace("'В", 'Ћ').replace('ЊУБ', 'ЉУБ')
    for a, b in (('ЊЕВИ', 'ЉЕВИ'), ('ЊУП', 'ЉУП'), ('ОРЋЕВ', 'ОРЂЕВ'), ("ОР'БЕВ", 'ОРЂЕВ'), ('БУРИ', 'ЂУРИ'), ('МИТЗА', 'МИТРА'),
                 ('ФАЗПАГ', 'ФАЗЛАГ')):
        w = w.replace(a, b)
    w = re.sub(r'И(?:Т[;:З]|Тх|Б|В)$', 'ИЋ', w)
    w = re.sub(r'(?<=ОР)[\'"]?Б(?=ЕВИ)', 'Ђ', w)
    return variant(w, part)


def main():
    V.corpus()
    book = load(BOOK)
    entries, counts = [], Counter()
    for page, title in ((146, FIGHTERS), (147, VICTIMS)):
        group = ''
        for col in page_lines(book, page, 2):
            rows, on = [], False
            for ln in col:
                t = re.sub(r'\s+', ' ', ln.text.strip())
                if re.search(r'ПАПИМ БОРЦИМА|ПАПИМ$|ЖРТВАМА У НОР|1941–45\. ГОД|НАРОДНО–ОСЛОБОДИЛАЧКОМ', t):
                    on = True
                    continue
                if re.search(r'Грађани|Савез Бораца|признање својим|социјалистичке Југ|^УМЧАРИ', t):
                    on = False
                if not on:
                    continue
                if re.match(r'^\((?:борци|стрељани)', t):
                    group = t
                    continue
                m = NAME.match(t)
                if m and not re.match(r'^(?:КП|НОП|НОР|СКОЈ)', t):
                    rows.append({'m': m, 'note': m.group(4), 'group': group})
                elif rows:
                    rows[-1]['note'] = (rows[-1]['note'] + ' ' + t).strip()
            for r in rows:
                last, init, given, _ = r['m'].groups()
                note = r['note'].strip()
                if title == VICTIMS:
                    if not re.search(r'учесни|партиз|борац', note):
                        counts['out'] += 1
                        continue
                    role = 'participant'
                else:
                    role = None
                p = {'last': latin(word(last, 'last')).capitalize(), 'father': latin(init or ''),
                     'given': V.given_word(latin(word(given, 'first')).capitalize()), 'nick': '', 'born': ''}
                group_txt = ' ' + latin(r['group']) if r['group'] and title == FIGHTERS else ''
                info = f"{title}{group_txt}: {p['last'].upper()} {(p['father'] + '. ') if p['father'] else ''}{p['given'].upper()}" + \
                       (f', {latin(note)}' if note else '') + '.'
                d = V.death(latin(note))
                death = {'year': d.get('year', ''), 'place': d.get('place', '') or B.died_at(note),
                         'type': 'ubijen' if re.search(r'стрељ|бати', note) else 'umro' if 'умро' in note else 'poginuo'}
                entries.append(B.record(f'{PREFIX}{len(entries) + 1:06d}', p, book=book, page=page, offset=OFFSET, title=TITLE,
                                        list_title=title, info=info, born_in='Umčari, Grocka', death=death, role=role))
                counts[role or 'fighter'] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    print(' | '.join(e['name'] for e in entries))


if __name__ == '__main__':
    main()
