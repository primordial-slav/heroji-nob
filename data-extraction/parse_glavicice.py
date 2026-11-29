"""
*Главичице '81* (Poreklo library, doc 00006392), a book across units, on the village of Glavičice by Bijeljina. Its
table "Погинули борци у НОР-у из села Главичице" (scan pp. 55-59, book pp. 53-57), numbered, Cyrillic: the name (surname, the father's
genitive or initial, the given name, often broken over two lines: "Михајловић Илије Цвје– / тко"), the year he joined,
the year he died, and a note: "1. Михајловић Илије Цвје–тко 1941. 1944. Погинуо на Крагујевцу 15. мајевичкој бригади".

Despite its title the table holds all the village's people of the movement, by the year they joined, with the year
they died, in the war or after it: a man killed in the war is a fighter who fell; one whose note names a unit or calls
him a fighter is a fighter; one the note calls a collaborator, a councillor or a member of the party, the SKOJ or the
AFŽ is an activist; one with no note a participant. The list after it, those interned in Jasenovac, is out.

Output: data-extraction/poreklo/glavicice-entries.json (IDs 9150xxxxxx, by the table's number).
Usage: python data-extraction/parse_glavicice.py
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

BOOK = 'glavicice.json'
OUT = HERE / 'poreklo' / 'glavicice-entries.json'
PREFIX = '9150'
TITLE = "Glavičice '81"
LIST = 'Poginuli borci u NOR-u iz sela Glavičice'
VILLAGE = 'Glavičice, Bijeljina'
ROW = re.compile(r'^(?:(\d{1,3})[.1]?\s+|\.\s+)?(.+?)\s+(19\d\d)\.?(?:\s+(19\d\d)\.?|\s+–)?\s*(.*)$')
FIGHT = re.compile(r'борац|бригад|одред|КНОЈ|Погинуо|погинуо|командир|официр|Стријељан од четника у')
# rows the OCR broke beyond the rules (read on the scan's OCR boxes): number -> (name, joined, died, note)
ROWS = {45: ('Перић Крсмана Драгиња', '1943', '1944', 'Умрла у селу као члан СКОЈ–а'),
        75: ('Михајловић Илије Млађан', '1943', '1975', 'Умро у селу као борац Мајевичког одреда')}
ACT = re.compile(r'сарадник|одборник|Одборник|КПЈ|СКОЈ|АФЖ|предсједник|позадин')


def rows(book: dict) -> list[dict]:
    out, on = [], False
    for p in range(55, 60):
        for ln in page_lines(book, p)[0]:
            t = re.sub(r'([а-я])-(19\d\d)', r'\1- \2', ln.text.strip())
            if 'ПОГИНУЛИ БОРЦИ' in t:
                on = True
                continue
            if 'ИНТЕРНИРАНИ' in t:
                return out
            if not on or re.fullmatch(r'_?\d{2}_+\.?', t):
                continue
            left = ' '.join(w.text for w in ln.words if w.x0 < 6000)
            right = ' '.join(w.text for w in ln.words if w.x0 >= 6000)
            m = ROW.match(t)
            if m and (m.group(1) or t.startswith('.')) and ln.x0 < 3900:
                out.append({'page': p, 'no': int(m.group(1)) if m.group(1) else None, 'name': m.group(2),
                            'joined': m.group(3), 'died': m.group(4) or '', 'note': m.group(5)})
            elif out:
                if left and re.search(r'[–-]\s*$', out[-1]['name']):
                    out[-1]['name'] = re.sub(r'\s*[–-]\s*$', '', out[-1]['name']) + left
                elif left and (re.fullmatch(r'[а-яђјљњћџw]{1,3}', left.split()[0]) and
                               len(out[-1]['name'].split()[-1].strip(';')) <= 5):       # "Ми" + "лан", "Драги;" + "wa"
                    first, _, more = left.partition(' ')
                    out[-1]['name'] = out[-1]['name'].rstrip(';') + first.replace('wa', 'ња')
                    right = f'{more} {right}'.strip()
                elif left and re.fullmatch(r'[А-ЯЂЈЉЊЋЏа-яђјљњћџ]+', left) and left[0].isupper():
                    out[-1]['name'] += ' ' + left
                elif left:
                    right = f'{left} {right}'.strip()
                out[-1]['note'] = f"{out[-1]['note']} {right}".strip()
    return out


def main():
    V.corpus()
    book = load(BOOK)
    entries, counts = [], Counter()
    last_no = 0
    for r in rows(book):
        no = r['no'] or last_no + 1
        last_no = no
        if no in ROWS:
            r.update(zip(('name', 'joined', 'died', 'note'), ROWS[no]))
        name = re.sub(r'\s*—\s*', '–', r['name'])
        name = re.sub(r'(\S)\s*[–-]\s+(?=[а-я])', r'\1', name)                      # "Ми– лан", "Бро– ћо"
        name = re.sub(r'^([А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)\s*[–-]+\s*([А-ЯЂЈЉЊЋЏ][а-яђјљњћџ]+)\s+', r'\1-\2 ', name)  # "Савић — Вилић"
        name = re.sub(r'([а-яђјљњћџ]) (ј|ја)(?= |$)', r'\1\2', name)                    # "Анцри ја"
        name = re.sub(r'([а-яђјљњћџ]) ј ([а-яђјљњћџ])', r'\1ј\2', name)                  # "Цви ј етина"
        name = name.replace('Анцриј', 'Анђриј').replace('Бо је Њубо', 'Боје Љубо')
        name = re.sub(r'Мла-\s*\.?\s*Бан', 'Млађан', name)
        p = B.person(name)
        if not p:
            print('UNREAD', r)
            continue
        note = re.sub(r'\s+', ' ', r['note']).strip()
        fell = bool(r['died']) and int(r['died']) <= 1945 and bool(re.search(r'Погинуо|Стријељан|погинуо', note))
        role = None if FIGHT.search(note) else 'activist' if ACT.search(note) else 'participant'
        if fell and role:
            role = None if 'Погинуо' in note else role
        died = f", {r['died']}." if r['died'] else '.'
        info = f"{LIST}: {latin(name)}, {r['joined']}.{died} {latin(note)}".strip()
        d = V.death(latin(note)) if fell else {}
        death = {'year': r['died'], 'date': d.get('date', ''), 'place': d.get('place', '') or B.died_at(note),
                 'type': 'ubijen' if 'Стријељан' in note else 'umro' if 'Умр' in note else 'poginuo'} if fell else None
        e = B.record(f'{PREFIX}{no:06d}', p, book=book, page=r['page'], offset=2, title=TITLE, list_title=LIST,
                     info=info, born_in=VILLAGE, death=death, survived=not fell and bool(r['died']), role=role)
        entries.append(e)
        counts[('fell' if fell else 'lived', role or 'fighter')] += 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries[::6]:
        print(f"  {e['name']} {e.get('role', '')} † {e['death_year']} {e.get('death_place', '')!r} | {e['additional_info'][43:150]}")


if __name__ == '__main__':
    main()
