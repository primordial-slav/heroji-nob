"""
*Црногорско племе Васојевићи* (Ново Б. Делевић; Poreklo library, doc 00009425), a book across units, on the
Vasojevići of Berane, Andrijevica and Lijeva Rijeka. Two lists of the war of 1941-1945, typed below from the pages
(scan pp. 50-52, book pp. 48-50; the scan reads them well but spoils letters: "Војвоцић", "Еуро" for Đuro):

1. "Партизански народни хероји из Васојевића" (24, "Из књиге Народни хероји Југославије"): the surname first, the
   birth year and place, and where and when the fallen fell: "Нeнадовић Г. Драгомир, рођен 1915, погинуо 1942.
   године, Горажде, Беране." (Milan Kuč's place of death the scan cuts off: "погинуо 20. 01. 1942. године код Поли".)
2. "Списак генерала НОВЈ из Васојевића у току Другог светског рата и осталих који су унапређени после рата" (19, "из
   Васојевића, Андријевице, Берана и Лијеве Ријеке"), names alone. Five of them are heroes of the first list (Mirko
   Novović, Dimitrije Vojvodić - Zeka, Savo Joksimović, Živko Živković, Vlado Šćekić): one record each.

Output: data-extraction/poreklo/vasojevici-entries.json (IDs 9142xxxxxx in the lists' order).
Usage: python data-extraction/parse_vasojevici.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _poreklo_lists as L  # noqa: E402
from poreklo_text import load  # noqa: E402

BOOK = 'vasojevici.json'
OUT = HERE / 'poreklo' / 'vasojevici-entries.json'
PREFIX = '9142'
OFFSET = 2
TITLE = 'Vasojevići od Komova do Tifrana i od Nožica do Lješnice'
LIST_HEROES = 'Partizanski narodni heroji iz Vasojevića'
LIST_GENERALS = 'Spisak generala NOVJ iz Vasojevića u toku Drugog svetskog rata i ostalih koji su unapređeni posle rata'
# (no., last, father, given, nick, the entry as printed after the name, birth, born in, death year, death place)
HEROES = [
    (1, 'Nenadović', 'G', 'Dragomir', '', 'rođen 1915, poginuo 1942. godine, Goražde, Berane', '1915', 'Berane',
     '1942', 'Goražde'),
    (2, 'Novović', '', 'Mirko', '', 'rođen 1917, Cecune, Berane', '1917', 'Cecune, Berane', '', ''),
    (3, 'Ojdanić', '', 'Dobrila', '', 'rođena 1920. u selu Lubnice', '1920', 'Lubnice, Berane', '', ''),
    (4, 'Kuč', '', 'Milan', '', 'rođen 1909. u selu Polica, poginuo 20. 01. 1942. godine kod Poli', '1909',
     'Polica, Berane', '1942', ''),
    (5, 'Joksimović', '', 'Savo', '', 'rođen u selu Buče-Jugovine 1913. godine, Berane', '1913', 'Buče, Berane', '', ''),
    (6, 'Pajković', '', 'Đoko', '', 'rođen u selu Lužac 1917. godine, Berane', '1917', 'Lužac, Berane', '', ''),
    (7, 'Popović', '', 'Sekule', '', 'selo Pužac, rođen 1911, poginuo 1942. godine, Kupres', '1911', 'Pužac',
     '1942', 'Kupres'),
    (8, 'Stojanović', 'M', 'Mihailo', 'Puljo', 'selo Pužac, rođen 1918. godine, poginuo 1942. godine', '1918', 'Pužac',
     '1942', ''),
    (9, 'Šćekić', '', 'Vladimir', 'Vlado', 'rođen 1917. godine, Babino, Berane', '1917', 'Babino, Berane', '', ''),
    (10, 'Vojvodić', '', 'Dimitrije', '', 'selo Konjusi, rođen 1908. godine', '1908', 'Konjusi, Andrijevica', '', ''),
    (11, 'Vujošević', '', 'Dušan', '', 'rođen 1912. godine, Berane', '1912', 'Berane', '', ''),
    (12, 'Vukadinović', '', 'Vukadin', '', 'rođen 1915. godine, Mašte, Berane', '1915', 'Mašte, Berane', '', ''),
    (13, 'Zogović', '', 'Vujadin', '', 'Murino, Andrijevica', '', 'Murino, Andrijevica', '', ''),
    (14, 'Živković', '', 'Živko', '', 'rođen 1912. godine, Buče, Berane', '1912', 'Buče, Berane', '', ''),
    (15, 'Pekić', '', 'Danilo', '', 'rođen 1913. selo Kralja, Andrijevica', '1913', 'Kralja, Andrijevica', '', ''),
    (16, 'Deletić', '', 'Branko', '', 'rođen 1913. Gračanica, Andrijevica, poginuo 24. 01. 1942. godine', '1913',
     'Gračanica, Andrijevica', '1942', ''),
    (17, 'Komatina', '', 'Miloš', 'Mišo', 'rođen 1885. godine u Doljnoj Arženici, poginuo 1943. godine', '1885',
     'Doljnja Arženica', '1943', ''),
    (18, 'Maslovarić', '', 'Vojo', '', 'rođen 1914. godine, Dragoslava, Berane, poginuo 1942. godine', '1914',
     'Dragoslava, Berane', '1942', ''),
    (19, 'Mališić', '', 'Miloš', '', 'rođen 1909. godine u Pešca, Berane, poginuo 1941. godine', '1909', 'Pešca, Berane',
     '1941', ''),
    (20, 'Bajić', '', 'Krsto', '', 'rođen 1920. Berane, poginuo 1944. godine', '1920', 'Berane', '1944', ''),
    (21, 'Kruščić', '', 'Vukman', '', 'rođen 1909. godine, poginuo 1942. u Kranjske Bare', '1909', '', '1942',
     'Kranjske Bare'),
    (22, 'Bogavac', '', 'Dragoslav', '', 'rođen 1910. u Beranama, poginuo 1942. godine u Bosni', '1910', 'Berane',
     '1942', 'Bosna'),
    (23, 'Vukić', '', 'Šćepan', '', 'rođen 1914. godine, Lopate, poginuo 1942. godine', '1914', 'Lopate', '1942', ''),
    (24, 'Jevrić', '', 'Radule', '', 'rođen 1911. godine, Konjusi, Andrijevica, poginuo 1942. godine', '1911',
     'Konjusi, Andrijevica', '1942', ''),
]
# (no., the name as printed, last, given, nick, the hero of the first list he is)
GENERALS = [
    (1, 'Danilo Lekić', 'Lekić', 'Danilo', '', None), (2, 'Savo Orović', 'Orović', 'Savo', '', None),
    (3, 'Dimitrije Vojvodić - Zeka', 'Vojvodić', 'Dimitrije', 'Zeka', 10), (4, 'Mirko Novović', 'Novović', 'Mirko', '', 2),
    (5, 'Vido Šoškić', 'Šoškić', 'Vido', '', None), (6, 'Čedo Mijović', 'Mijović', 'Čedo', '', None),
    (7, 'Đuro Lončarević', 'Lončarević', 'Đuro', '', None), (8, 'Dobrosav Praščević', 'Praščević', 'Dobrosav', '', None),
    (9, 'Dr Mirko Krdžić', 'Krdžić', 'Mirko', '', None), (10, 'Miloš Gojković', 'Gojković', 'Miloš', '', None),
    (11, 'Zufer Junić', 'Junić', 'Zufer', '', None), (12, 'Luka Krastatović', 'Krastatović', 'Luka', '', None),
    (13, 'Nikola Krastatović', 'Krastatović', 'Nikola', '', None), (14, 'Lutovac Milun', 'Lutovac', 'Milun', '', None),
    (15, 'Savo Joksimović', 'Joksimović', 'Savo', '', 5), (16, 'Živko Živković', 'Živković', 'Živko', '', 14),
    (17, 'Vlado Šćekić', 'Šćekić', 'Vladimir', 'Vlado', 9), (18, 'Dušan Korać', 'Korać', 'Dušan', '', None),
    (19, 'Pajković Miloš', 'Pajković', 'Miloš', '', None),
]


def main():
    book = load(BOOK)
    men = {}
    for no, last, father, given, nick, rest, birth, born_in, dy, dp in HEROES:
        name = f'{last}' + (f' {father}.' if father else '') + f' {given}' + (f' - {nick}' if nick else '')
        men[no] = {'p': {'last': last, 'father': father, 'given': given, 'nick': nick}, 'page': 50 if no <= 7 else 51,
                   'info': f'{LIST_HEROES}: {no}. {name}' + (f', {rest}' if rest else '') + '.', 'birth': birth,
                   'born_in': born_in, 'dy': dy, 'dp': dp, 'list': LIST_HEROES}
    order = list(range(1, 25))
    for no, shown, last, given, nick, hero in GENERALS:
        text = f'{LIST_GENERALS}: {no}. {shown}.'
        if hero:
            men[hero]['info'] += ' ' + text
            if nick and not men[hero]['p']['nick']:
                men[hero]['p']['nick'] = nick
            continue
        key = f'g{no}'
        men[key] = {'p': {'last': last, 'father': '', 'given': given, 'nick': nick}, 'page': 52, 'info': text,
                    'birth': '', 'born_in': '', 'dy': '', 'dp': '', 'list': LIST_GENERALS}
        order.append(key)
    entries = []
    for i, key in enumerate(order, 1):
        m = men[key]
        fell = bool(m['dy'])
        entries.append(L.entry(f'{PREFIX}{i:06d}', m['p'], book=book, page=m['page'], offset=OFFSET, title=TITLE,
                               list_title=m['list'], born_in=m['born_in'], info=m['info'], birth=m['birth'],
                               death_year=m['dy'], death_place=m['dp'], fell=fell, death_type='poginuo' if fell else ''))
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name)
    for e in entries:
        print(f"  {e['soldier_id']} {e['name']} {e['birth_year']} {e['death_year']} [{e['born_in']}] | "
              f"{e['additional_info'][len(e['list']) + 2:][:120]}")


if __name__ == '__main__':
    main()
