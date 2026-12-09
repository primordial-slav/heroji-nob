"""
*Липар* (the monograph of the village of Lipar near Kula, until 1941 the volunteers' colony Sokolac, Emušić; Poreklo
library, doc 00000149), a book across units: its chapters 4.7 and 4.8 (scans 393-401, book pp. 371-379; book page =
scan page minus 22), in Cyrillic:

    4.7 "Активни учесници НОП-а од 1941. године из Липара" (scan 393): 18 who took part in the NOP from 1941 and do
        not hold the Spomenica, run on in one paragraph ("(3) Вуковић (Симе) Илија, (4) Дутина (Спасоја) Новак").
        Nothing says which of them fought: a fallen fighter among them is a fighter, the rest go in as participants.
    4.7 "Носиоци 'Партизанске споменице' из Липара" (scan 393), each with a short biography (4.7.1, scans 394-399):
        15 holders of the Partisan Spomenica 1941, all in as partisans.
    4.8 "Липарчани погинули у Ослободилачком рату 1941-1945." (scans 399-401): the 42 fighters on the village's
        monument, numbered, the surname, the father in brackets and the given name, most with the year and place of
        death ("13. Зракић (Милоша) Вељко, погинуо 1944. код Бингула"). Photos of some stand between the entries,
        each with its caption; the captions are left aside.

Five are in two lists and have one entry: the fallen Bodrožić Momčilo, Gajić Đuro, Opačić Jovan and Ratković Miro
held the Spomenica, the fallen Krajnović Janko, Marić Gojko and Plećaš Gojko ("(Мане)" in 4.8, "(Манојла)" in 4.7) were
participants of 1941. Out: the 54 victims of fascist terror (4.8, scans 401-403) and the book's appendices (Prilozi
1-45, scans 544-603: documents of the colony, its agrarian community and the camps of 1941-1945; Prilog 33, the
colonists who died in exile, is a photograph the OCR cannot read).

The lists are typed here from the OCR, its slips mended by the alphabetical order and the biographies (the OCR's Б
for Ђ: "Буро" is Ђуро, "Бурић" between Доват and Зракић is Ђурић; Њ for Љ: "Њубиша"). The biographies are read
from the OCR, their slips mended in FIX.

Output: data-extraction/poreklo/lipar-entries.json (IDs 9195xxxxxx: the fallen 000001-000042 by their number, the
other holders of the Spomenica 000101-000115 by theirs, the other participants of 1941 000201-000218 by theirs).
Usage: python data-extraction/parse_lipar.py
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
import _village_books as V  # noqa: E402
from _parser_scaffold import cyrillic_to_latin as latin  # noqa: E402
from poreklo_text import load, page_lines, viewer_url  # noqa: E402

BOOK = 'lipar.json'
OUT = HERE / 'poreklo' / 'lipar-entries.json'
PREFIX = '9195'
OFFSET = 22
TITLE = 'Lipar: srpska dobrovoljačka kolonija u Bačkoj'
FALLEN = 'Liparčani poginuli u Oslobodilačkom ratu 1941-1945'
SPOMENICA = 'Nosioci „Partizanske spomenice“ iz Lipara'
ACTIVE = 'Aktivni učesnici NOP-a od 1941. godine iz Lipara'

# no., surname, father (genitive, as printed), given name, the death as printed
FALLEN_LIST = """\
1|Арамбашић|Боже|Радивој|
2|Билић|Николе|Новак|погинуо 1943. у Барањи
3|Бодрожић|Димитрија|Момчило|погинуо 1944. на Корчули
4|Буквић|Тодора|Ђуро|стрељан у Бечкереку 1943. г.
5|Беаковић|Симе|Миливој|погинуо 1944.
6|Вуковић|Томе|Мирко|погинуо 1945. код Вуковара
7|Вукобрат|Милоша|Драгутин|погинуо 1945. код Светозарева
8|Гужвица|Ђорђа|Светозар|погинуо 1944. год.
9|Гајић|Николе|Ђуро|погинуо 1943. г. у Београду
10|Доват|Раде|Саво|погинуо 1943. год.
11|Доват|Ђуре|Жарко|погинуо 1944. год.
12|Ђурић|Саве|Стеван|погинуо на Сутјесци 1943. год.
13|Зракић|Милоша|Вељко|погинуо 1944. код Бингула
14|Јаворина|Миле|Вида|погинула 1944. у Босни
15|Јањић|Тодора|Ђуро|погинуо 1945. код Вировитице
16|Кекић|Милоша|Душан|погинуо 1945. на Сремском фронту
17|Косановић|Дане|Драгутин|погинуо 1944. у Новом Саду
18|Ковач|Станише|Душан|погинуо 1944. у Срему
19|Крајновић|Илије|Јанко|погинуо 1941. у Лици
20|Климента|Ђорђа|Милан|погинуо 1944. год.
21|Марић|Илије|Гојко|убијен 1941. на Бањици
22|Марјановић|Васе|Љубомир|погинуо 1944. код Слатинова
23|Марјановић|Шпире|Меланија|погинула 1943. у Босни
24|Миланко|Лазе|Никола|погинуо 1945. године
25|Матић|Душана|Димитрије|
26|Миловић|Ђуре|Бранко|погинуо 1944. у Мославини
27|Миловић|Ђуре|Радомир|погинуо 1944. у Славонији
28|Миловић|Ђуре|Душанка|
29|Опачић|Јована|Јован-Ђуро|
30|Обрадовић|Илије|Љубиша|погинуо 1945. код Брчког
31|Плећаш|Мане|Гојко|погинуо 1941. код Тулара
32|Пашајлић||Владо|
33|Ракић|Стевана|Никола|погинуо 1944. код Кучева
34|Ракић|Миле|Петар|
35|Ратковић|Васе|Миро|стрељан 1944. код Пожаревца
36|Сердар|Петра|Роса|погинула 1945. код Шида
37|Сердар|Филипа|Милош (Милан)|
38|Тадић|Боже|Јован|погинуо 1944. год.
39|Трешњић|Јована|Грујо|погинуо 1945. године
40|Човић|Миле|Петар|погинуо 1945. код Вировитице
41|Човић||Душан|
42|Човић||Дане|"""

# the death's place, as printed (the locative or genitive), for the site's places
PLACES = {'Барањи': 'Baranji', 'Корчули': 'Korčuli', 'Бечкереку': 'Bečkereku', 'Вуковара': 'Vukovara',
          'Светозарева': 'Svetozareva', 'Београду': 'Beogradu', 'Сутјесци': 'Sutjesci', 'Бингула': 'Bingula',
          'Босни': 'Bosni', 'Вировитице': 'Virovitice', 'Сремском фронту': 'Sremskom frontu', 'Новом Саду': 'Novom Sadu',
          'Срему': 'Sremu', 'Лици': 'Lici', 'Бањици': 'Banjici', 'Слатинова': 'Slatinova', 'Мославини': 'Moslavini',
          'Славонији': 'Slavoniji', 'Брчког': 'Brčkog', 'Тулара': 'Tulara', 'Кучева': 'Kučeva',
          'Пожаревца': 'Požarevca', 'Шида': 'Šida'}

# no., surname, father, given name (4.7, scan 393), the fallen number of the same man
SPOMENICA_LIST = """\
1|Бодрожић|Димитрија|Момчило|3
2|Бодрожић|Стевана|Петар|
3|Гајић|Николе|Ђуро|9
4|Драгићевић|Гавре|Стево|
5|Драгићевић-Шијан|Стеве|Савка|
6|Драгићевић-Обрадовић|Стеве|Марија|
7|Дутина|Обрена|Владо|
8|Миланко|Лазара|Стеван|
9|Милошевић|Луке|Никола|
10|Милошевић|Милана|Јања|
11|Обрадовић|Дане|Стеван|
12|Опачић|Јована|Јован-Ђуро|29
13|Ракић|Миле|Бранко|
14|Ратковић|Васе|Миро|35
15|Џомба|Петра|Чедомир|"""

ACTIVE_LIST = """\
1|Бурсаћ||Дмитар|
2|Буковић||Боса|
3|Вуковић|Симе|Илија|
4|Дутина|Спасоја|Новак|
5|Крајновић|Јована|Лука|
6|Крајновић|Боже|Душан|
7|Крајновић|Илије|Јанко|19
8|Миланко|Лазара|Милан|
9|Марић|Илије|Гојко|21
10|Милисављевић||Јела|
11|Почуча|Симе|Душан|
12|Плећаш|Симе|Даринка|
13|Плећаш|Манојла|Миле|
14|Плећаш|Манојла|Гојко|31
15|Плећаш|Љубомира|Славко|
16|Радујко||Вида|
17|Родић|Петра|Стеван|
18|Рнић|Милоша|Петар|"""

# the biographies' slips
FIX = {"'БУРО": 'ЂУРО', '“БУРО': 'ЂУРО', "'Буром": 'Ђуром', 'Буро Гајић': 'Ђуро Гајић', "'ћ": 'Ћ', "'Б": 'Ћ',
       "ГАЈИТ:": 'ГАЈИЋ', 'ОБРАдОВИТт': 'ОБРАДОВИЋ',
       'дИМИТРИЈА': 'ДИМИТРИЈА', 'БОдРОЖИ': 'БОДРОЖИ', 'дРАГИ': 'ДРАГИ', 'дУТИНА': 'ДУТИНА', 'дАНЕ': 'ДАНЕ',
       'ЧЕдОМИР': 'ЧЕДОМИР', 'ПАЗАРА': 'ЛАЗАРА', 'ИЗ\n': 'из\n', ' ИЗ ': ' из ', 'чезе': 'чете', 'илегалабн': 'илегални',
       'дубавске': 'дунавске', 'сел, Удовице': 'селу Удовице', 'ачод': 'а од', 'Мачваснког': 'Мачванског',
       '(1 . осил је 8 ћег': 'Носилац је већег', '_ д „„„„ „ __ ·. ': '', "' 1920.": '1920.', '! доселио': 'доселио',
       '* војног': 'војног', "- ухапшен": 'ухапшен', "'- Смедерева": 'Смедерева', 'осле ослобођења': 'После ослобођења',
       'Конгресу': 'II Конгресу', '|| II Конгресу': 'II Конгресу', '0. Давидовићи': 'с. Давидовићи',
       'у 0.\n': 'у с.\n', 'споменице—': 'споменице–', 'Тауро': 'Ђуро', 'Еуро': 'Ђуро', 'Крушевачко- расинског': 'Крушевачко-расинског',
       'Јајинцима- Београду': 'Јајинцима, Београду'}
HEAD = re.compile(r"^([^\s(]{3,}(?:[-–]\s*[^\s(]+)?)\s*\(")


def bios(book: dict) -> list[tuple[int, str]]:
    """the 15 biographies of 4.7.1, in their order: (scan page, text)"""
    found, cur = [], None
    for page in range(394, 400):
        for line in page_lines(book, page, 1)[0]:
            t = line.text.strip()
            if t.startswith('4.8'):
                return found
            if re.fullmatch(r'\d{3}', t) or t.startswith('4. 7. 1') or t.startswith('1 94 1'):
                continue
            m = HEAD.match(t)
            if m and sum(c.isupper() for c in m.group(1)) >= 0.6 * sum(c.isalpha() for c in m.group(1)):
                cur = [page, t]
                found.append(cur)
            elif cur:
                cur[1] += '\n' + t
    return found


def tidy_bio(text: str) -> str:
    """a biography in Latin, as printed: the slips mended, the lines joined, the name printed above taken off"""
    for a, b in FIX.items():
        text = text.replace(a, b)
    text = re.sub(r'споменице\s*[–—-]\s*', 'споменице ', text)               # "споменице– 1941."
    text = re.sub(r'(\w)[–—]\n(а|у)\b', r'\1-\2', text)                       # "НОР–" then "а од 1941."
    text = re.sub(r'(\w)-\n([а-я])', r'\1\2', text)                          # a word broken at the line's end
    text = re.sub(r'\s*\n\s*', ' ', text)
    text = re.sub(r'(\w)[–—](а|у|ом)\b', r'\1-\2', text)                      # "НОР–а", "НОБ–у", "СКОЈ–а"
    text = re.sub(r'(?<=[\w"”“.])\s*[–—-]\s+(?=\S)', ' – ', text)               # "Соколац– где", "КПЈ- Краљево"
    text = re.sub(r'^[^()]*\([^)]*\)\s*[А-ЯЂЈЉЊЋЏ\-–"“”\s]+?(?=,|\s+[а-я])', '', text)   # the name
    text = latin(text.strip(' ,'))
    text = re.sub(r'\s+([,.;:])', r'\1', text)
    return re.sub(r'\s+', ' ', text).strip()


def death_of(said: str) -> dict:
    if not said:
        return {}
    kind = 'streljan' if 'стрељан' in said else 'ubijen' if 'убијен' in said else 'poginuo'
    year = re.search(r'19[34]\d', said)
    place = next((PLACES[k] for k in PLACES if k in said), '')
    return {'year': year.group(0) if year else '', 'place': place, 'type': kind}


def entry(book, sid, *, last, father, given, page, list_title, info, death=None, survived=False, role=None,
          units=(), born='', born_in=''):
    death = {k: v for k, v in (death or {}).items() if v}
    nick = ''
    if '-' in given:                                                    # "Јован-Ђуро"
        given, nick = given.split('-', 1)
    also = []
    m = re.match(r'(\S+) \((\S+)\)$', given)                            # "Милош (Милан)"
    if m:
        given, also = m.group(1), [m.group(2)]
    e = {'soldier_id': f'{PREFIX}{sid:06d}', 'name': ' '.join(x for x in (last, father, given) if x),
         'last_name': last, 'also': also, 'first_name': given, 'nick': nick, 'fathers_name': father,
         'birth_year': born, 'born_in': born_in, 'death_year': death.get('year', ''),
         'survived': survived and not death, 'units': list(units), 'additional_info': info, 'list': list_title,
         'book_title': TITLE, 'source_url': viewer_url(book, page), 'source_page': page - OFFSET}
    for k, f in (('date', 'death_date'), ('place', 'death_place'), ('type', 'death_type')):
        if death.get(k):
            e[f] = death[k]
    if role:
        e['role'] = role
    return e


def printed(last, father, given):
    return f"{last} ({father}) {given}" if father else f"{last} {given}"


# what a biography says of the man's birth, his death in the war and his units, read by hand (the bios are short)
BIO_FACTS = {
    1: {'born': '1924', 'born_in': 'Sokolac', 'death': {'year': '1944', 'date': '1944-05-10', 'place': 'Vis',
                                                        'type': 'poginuo'}, 'units': [36]},
    2: {'born': '1919', 'units': [7]},
    3: {'born': '1920', 'death': {'year': '1943', 'date': '1943-02-15', 'place': 'Beogradu', 'type': 'poginuo'}},
    4: {'born': '1894', 'born_in': 'Lika'},
    5: {'born': '1926'},
    6: {'born': '1921'},
    7: {'born': '1920', 'born_in': 'Davidovići, Bileća'},
    8: {'born': '1922'},
    9: {'born': '1914', 'born_in': 'Hercegovina'},
    10: {'born': '1920', 'born_in': 'Počitelj, Gospić'},
    11: {'born': '1920'},
    12: {'born': '1922', 'born_in': 'Poljane, Donji Lapac', 'death': {'place': 'Udovice', 'type': 'streljan'}},
    13: {'born': '1915', 'born_in': 'Široka Kula'},
    14: {'born': '1914', 'born_in': 'Sarajevo', 'death': {'year': '1944', 'date': '1944-01-19', 'place': 'Salakovac',
                                                          'type': 'streljan'}},
    15: {'born': '1921', 'units': [109]},
}


def main():
    V.corpus()
    book = load(BOOK)
    texts = bios(book)
    assert len(texts) == 15, [t[1][:40] for t in texts]
    spom = {}
    for row, (page, text) in zip(SPOMENICA_LIST.splitlines(), texts):
        no, last, father, given, fallen_no = row.split('|')
        spom[int(no)] = (last, father, given, int(fallen_no) if fallen_no else None, page, tidy_bio(text))
    active = {}
    for row in ACTIVE_LIST.splitlines():
        no, last, father, given, fallen_no = row.split('|')
        active[int(no)] = (last, father, given, int(fallen_no) if fallen_no else None)
    fallen_in = {f: ('s', n) for n, (*_, f, _p, _t) in spom.items() if f}
    fallen_in.update({f: ('a', n) for n, (*_, f) in active.items() if f})

    entries = []
    for row in FALLEN_LIST.splitlines():
        no, last, father, given, said = row.split('|')
        no = int(no)
        page = 399 if no <= 12 else 400 if no <= 36 else 401
        info = f"{FALLEN}: {no}. {latin(printed(last, father, given))}" + (f', {latin(said)}' if said else '')
        death, units, born, born_in = death_of(said), [], '', ''
        other = fallen_in.get(no)
        if other and other[0] == 's':
            s_last, s_father, s_given, _, s_page, bio = spom[other[1]]
            facts = BIO_FACTS[other[1]]
            info += f". {SPOMENICA}: {other[1]}. {latin(printed(s_last, s_father, s_given))}, {bio}"
            death = {**death, **facts.get('death', {})}
            units, born, born_in = facts.get('units', []), facts.get('born', ''), facts.get('born_in', '')
        elif other:
            a_last, a_father, a_given, _ = active[other[1]]
            info += f". {ACTIVE}: ({other[1]}) {latin(printed(a_last, a_father, a_given))}"
        entries.append(entry(book, no, last=latin(last), father=V.father(father) if father else '', given=latin(given),
                             page=page, list_title=FALLEN, info=info + ('' if info.endswith('.') else '.'),
                             death=death, units=units, born=born, born_in=born_in))
    for no, (last, father, given, fallen_no, page, bio) in spom.items():
        if fallen_no:
            continue
        facts = BIO_FACTS[no]
        entries.append(entry(book, 100 + no, last=latin(last), father=V.father(father), given=latin(given), page=page,
                             list_title=SPOMENICA, info=f"{SPOMENICA}: {no}. {latin(printed(last, father, given))}, "
                                                        f"{bio}" + ('' if bio.endswith('.') else '.'),
                             death=facts.get('death'), survived=not facts.get('death'), units=facts.get('units', []),
                             born=facts.get('born', ''), born_in=facts.get('born_in', '')))
    for no, (last, father, given, fallen_no) in active.items():
        if fallen_no:
            continue
        entries.append(entry(book, 200 + no, last=latin(last), father=V.father(father) if father else '',
                             given=latin(given), page=393, list_title=ACTIVE,
                             info=f"{ACTIVE} (koji nisu nosioci spomenice): ({no}) "
                                  f"{latin(printed(last, father, given))}.", role='participant'))
    ids = Counter(e['soldier_id'] for e in entries)
    assert not [i for i, k in ids.items() if k > 1]
    entries.sort(key=lambda e: e['soldier_id'])
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    counts = Counter((e['list'], e.get('role', 'fighter')) for e in entries)
    print(len(entries), 'entries ->', OUT.name, dict(counts))
    for e in entries:
        print(f"  {e['soldier_id']} {e['name']} [{e['nick']}{' ' + str(e['also']) if e['also'] else ''}] "
              f"b.{e['birth_year']} {e['born_in']} | {e['death_year']} {e.get('death_date', '')} "
              f"{e.get('death_place', '')} {e.get('death_type', '')} {e.get('role', '')} {e['units']} | "
              f"{e['additional_info']}")


if __name__ == '__main__':
    main()
