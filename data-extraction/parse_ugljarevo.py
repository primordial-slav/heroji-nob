"""
*Угљарево: од оца до сукурдова* (Властимир – Лале Б. Терзић, Beograd 2002, Biblioteka "Hronike sela"; Poreklo
library, doc 00000229), a book across units: the village by Trstenik gives its participants of the NOR in three lists
(scans 137-141, book pp. 135-139; book page = scan page minus 2), in Cyrillic, each "1. АНТОНИЈЕВИЋ (Милутина)
РАДОСАВ, рођен 1926, учесник НОР-а од 1944. Приштинска јединица, 21. српске дивизије;":

    "Учесници НОР-а који су из рата изашли живи" (31), "Учесници НОР-а одсељени ван општине Трстеник" (4), and
    "Учесници НОР-а погинули или нестали у току рата" (4: the fallen with the day and place).

The book says "40 бораца (5 погинулих)"; it lists 39. All are in: the fighters and the labour battalion's men (who
count, the user's word of 2026-10-14) as fighters, the members of the local committees of liberation, the underground
workers and the one interned at Mauthausen as activists, the man of the Komanda mesta Trstenik with no duty given as a
participant. Animović Vitomir, an underground worker of the NOP from 1942, was killed by the Chetniks in 1947 as the
village's teacher: in, as printed.

The OCR's slips mended: Б, 'Б, Т:, Тт for Ћ in the surnames ("МИТРОВИБ"), Ђ ("БОР'БЕВИБ" Ђорђевић, "БОРБЕ" Ђорђе),
Њ for Љ, the split letters ("ДРАГ АН", "МИЛОЈ Е"); "РАДОВНОВИБ (Радомира) ВОЈИСЛАВ", the brother of Radovanović
Vladeta, is Радовановић, as in the 4. srpska brigada's book.

Output: data-extraction/poreklo/ugljarevo-entries.json (IDs 9198LNNNNN: the list L (1, 2, 3) and the number).
Usage: python data-extraction/parse_ugljarevo.py
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from _parser_scaffold import cyrillic_to_latin as latin  # noqa: E402
from poreklo_text import load, viewer_url  # noqa: E402

BOOK = 'ugljarevo.json'
OUT = HERE / 'poreklo' / 'ugljarevo-entries.json'
PREFIX = '9198'
OFFSET = 2
TITLE = 'Ugljarevo: od oca do sukurdova'
VILLAGE = 'Ugljarevo, Trstenik'
LISTS = {1: ('Učesnici NOR-a koji su iz rata izašli živi', 137),
         2: ('Učesnici NOR-a odseljeni van opštine Trstenik', 140),
         3: ('Učesnici NOR-a poginuli ili nestali u toku rata', 141)}

# list|no|surname|father (genitive)|given|born|in the NOR from|what follows, as printed (mended)|scan
ROWS = """\
1|1|Антонијевић|Милутина|Радосав|1926|1944|Приштинска јединица, 21. српске дивизије|137
1|2|Булатовић|Марка|Светислав|1925|1944|Радни батаљон Крушевац|137
1|3|Булатовић|Мирка|Радослав|1923|1944|Штабна јединица, 1. Армије|137
1|4|Васиљевић|Тасе|Милош|1920|1944|Радни батаљон Крушевац|137
1|5|Вучковић|Вилотија|Драгоје|1922|1944|Друга бригада, 6. личке пролетерске дивизије|137
1|6|Вучковић|Вилотија|Милоје|1924|1944|Четврта бригада, 21. српске дивизије|137
1|7|Дојчиновић|Јованчета|Ђорђе|1916|1944|Инжињеријски батаљон, 22. српске дивизије|137
1|8|Ђорђевић|Милуна|Драган|1927|10. 11. 1944|Друга бригада, 1. чета, 1. батаљон|137
1|9|Јовановић|Светислава|Душан|1905|1944|Месни НОО Угљарево|137
1|10|Кошутић|Витомира|Милоје|1925|1944|Четврта бригада, 21. српске дивизије|137
1|11|Манојловић|Јована|Драгиша|1926|1942|Илегални радник за НОП; у интернацији — логор Матхаузен|138
1|12|Марковић|Живојина|Ратко|1915|1944|Први артиљеријски дивизион, 6. крајишке дивизије|138
1|13|Марић|Данила|Јован|1897|1944|Месни НОО Угљарево|138
1|14|Обрадовић|Михајла|Радич|1899|1944|Месни НОО Угљарево|138
1|15|Обрадовић|Добривоја|Стаменко|1925|1944|Радни батаљон Крушевац|138
1|16|Павловић|Владимира|Војислав|1918|1944|Четврта бригада, 21. српске дивизије|138
1|17|Павловић|Миливоја|Мирослав|1924|1944|Радни батаљон Крушевац|138
1|18|Петровић|Вукадина|Милоје|1910|1944|Месни НОО Угљарево|138
1|19|Петровић|Радоја|Милета|1925|1944|Команда места Трстеник|138
1|20|Петрашиновић|Живана|Драгослав|1920|1944|Радни батаљон Крушевац|138
1|21|Радовановић|Радомира|Владета|1921|1944|Други батаљон, 1. чета, 6. личке дивизије|138
1|22|Радовановић|Радомира|Војислав|1927|1944|Четврта бригада, 21. српске дивизије|138
1|23|Радосављевић|Антонија|Бранислав|1924|1944|Радни батаљон Крушевац|138
1|24|Савић|Спасоја|Драгослав|1908|1944|Одборник НОО Љубостиња|138
1|25|Сретеновић|Драгише|Мирослав|1925|1944|Осма црногорска бригада, 1. пролет. дивизије|139
1|26|Ступљанин|Милуна|Рајко|1921|1944|Осма бригада, 4. крајишке дивизије|139
1|27|Стојадиновић|Милуна|Александар|1891|1944|Одборник НОО Љубостиња|139
1|28|Терзић|Радомира|Драгослав|1921|1944|Друга бригада, 19. српске дивизије|139
1|29|Терзић|Станоја|Миодраг|1921|1944|Пета тенковска бригада|139
1|30|Терзић|Мијушка|Станоје|1899|1944|Месни НОО Угљарево|139
1|31|Топаловић|Борисава|Милан|1927|1944|Једница за везу при 6. личкој дивизији|139
2|1|Јевремовић|Јаблана|Милоје|1915|1944|Артиљеријска бригада, 4. крајишке дивизије|140
2|2|Радовановић|Радомира|Душан|1923|1944|Прва бригада 5. крајишке дивизије|140
2|3|Стојадиновић|Драгутина|Милоје|1926|1944|Чета за везу 6. личке дивизије|140
2|4|Стојадиновић|Драгутина|Миодраг|1925|1944|Радни батаљон Крушевац|140
3|1|Анимовић|Чедомира|Витомир|1915|1942|Илегални позадински радник НОП-а, погинуо 26. 05. 1947. од четника Д. М. на радном месту учитеља у основној школи у Угљареву|141
3|2|Здравковић|Пантелије|Радисав|1925|1944|Прва бригада 21. српске дивизије, погинуо 11. 05. 1945. у борби за ослобођење Загреба|141
3|3|Митровић|Радомира|Милош|1925|1944|Трећа бригада, 4. крајишке дивизије, погинуо 25. 01. 1945. на положају Мала Вашица, Шид|141
3|4|Петровић|Јевтимија|Властимир|1923|1944|Друга личка бригада, 6. личке дивизије, погинуо 07. 03. 1945. Дуго Село – Словенија|141
"""
# a brigade named by its own number ("Друга личка бригада"), or as the division's brigade where that is one only (the
# 6. lička divizija's 2nd brigade is the 2. lička; the 21. srpska's 4th is the 4. srpska, where the book's men are)
UNITS = {'Друга бригада, 6. личке': [3], 'Друга личка бригада': [3], 'Четврта бригада, 21. српске': [21],
         'Осма црногорска бригада': [38], 'Осма бригада, 4. крајишке': [14]}
ACTIVIST = ('НОО', 'Илегални')
PARTICIPANT = ('Команда места',)
DEATHS = {(3, 1): {'type': 'poginuo', 'date': '1947-05-26', 'year': '1947', 'place': 'Ugljarevu'},
          (3, 2): {'type': 'poginuo', 'date': '1945-05-11', 'year': '1945', 'place': 'Zagreba'},
          (3, 3): {'type': 'poginuo', 'date': '1945-01-25', 'year': '1945', 'place': 'Mala Vašica'},
          (3, 4): {'type': 'poginuo', 'date': '1945-03-07', 'year': '1945', 'place': 'Dugo Selo'}}


def main():
    book = load(BOOK)
    entries = []
    for row in ROWS.strip().split('\n'):
        lst, no, last, father, given, born, since, what, scan = row.split('|')
        lst, no, scan = int(lst), int(no), int(scan)
        printed = f'{no}. {last} ({father}) {given}, рођен {born}, учесник НОР-а од {since}. {what}.'
        title = LISTS[lst][0]
        units = next((u for k, u in UNITS.items() if what.startswith(k)), [])
        e = {'soldier_id': f'{PREFIX}{lst}{no:05d}', 'name': latin(f'{last} {father} {given}'),
             'last_name': latin(last), 'also': [], 'first_name': latin(given), 'nick': '',
             'fathers_name': latin(father), 'birth_year': born, 'born_in': VILLAGE, 'death_year': '',
             'survived': lst != 3, 'units': units, 'additional_info': f'{title}: {latin(printed)}', 'list': title,
             'book_title': TITLE, 'source_url': viewer_url(book, scan), 'source_page': scan - OFFSET}
        death = DEATHS.get((lst, no))
        if death:
            e['death_year'] = death['year']
            e.update({f: death[k] for k, f in (('date', 'death_date'), ('place', 'death_place'), ('type', 'death_type'))})
        if what.startswith(ACTIVIST) or 'Одборник' in what:
            e['role'] = 'activist'
        elif what.startswith(PARTICIPANT):
            e['role'] = 'participant'
        entries.append(e)
    assert max(Counter(e['soldier_id'] for e in entries).values()) == 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    kinds = Counter(e.get('role', 'fighter') for e in entries)
    print(len(entries), 'entries ->', OUT.name, dict(kinds), 'units', Counter(u for e in entries for u in e['units']))


if __name__ == '__main__':
    main()
