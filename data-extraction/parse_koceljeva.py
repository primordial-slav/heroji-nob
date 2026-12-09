"""
*Спомен-обележја општине Коцељева* (Зоран А. Живановић, the catalogue of the Koceljeva museum's exhibition for the
"Noć muzeja" of 17 May 2014; Biblioteka "Janko Veselinović", Koceljeva 2014; Poreklo library, doc 00002122), a book
across units: it gives the text of every memorial of the municipality, village by village, and so the names of the
fallen of the NOB on the villages' plaques and monuments (scans 18-66; book page = scan page minus 4), in Cyrillic.

In, as fighters who fell:
    Koceljeva (scan 18): the monument of 1952, "Ова горе су имена другова који су погинули у НОВ. Спомен диже народ
        НО општине Коцељева": 73 names in two columns, and above them Žića Dimitrijević and Nikola Đukić, "члан СКОЈ-а
        од 1943.", whose house plaques in Subotica (scans 64-65) say they fought in the III podgorska četa and were
        shot by the Chetniks early in January 1944 at Pecka. The monument is the NO opština's: of its names, those its
        villages' own plaques give too (Bresnica, Subotica, Mali Bošnjak) are one entry with those, under the village;
        the rest have no village (most bear Koceljeva's own surnames, but the opština had other villages too).
    The plaques of the teacher Dimitrije Diša Atić, "један од првобораца", shot at Gornji Milanovac (scan 19), of the
        narodni heroji Milorad Mića Stanojlović (Koceljeva and Družetić, scans 20 and 49) and Dragan Srnić (Draginje,
        scan 43).
    Batalage (scan 26): "Погинули борци од 1941-1945. године на фронту" (22), and as activists "Илегални радници НОП-а
        стрељани 29. јуна 1944. године" (14; the memorial where they were shot, scan 28, stands in Batalage).
    Brdarica (scan 29, 22; the same 22 on Draginje's monument, scan 41, are one entry each), Bresnica (scan 30, 8),
    Goločelo (scan 32, 23), Donje Crniljevo (scan 35, 26, the plaque of "народ Доњег Црниљева и Галовића", so no
    village), Draginje (scan 41, 26), Zukve (scan 51, 18), Ljutice (scan 55, 20), Mali Bošnjak (scan 56, 12),
    Svileuva (scan 61, 49), Subotica (scan 62, 15), Bukovine (scan 66, 12).

In as references only (`reference_only`, the user's decision of 2026-11-27 for Trajkovski's memorials: no record of
their own, a reference where a record or another book names them): Družetić's plaque "Борцима и жртвама фашистичког
терора палим у току НОР" (scan 47, 32 besides the hero), which does not tell the fighters from the victims;
Gradojević's "Палим борцима у Другом светском рату" (scan 33, 10) and the three "палих у Другом светском рату" of Donje
Crniljevo's plaque of the First World War (scan 35, all died in 1941), which do not say on which side.

Out: the dead of the Balkan wars and the First World War, the victims of fascist terror (Batalage, Bresnica), those
Batalage's monument lists as shot in camps, the three of Ljutice who fell in the April war of 1941, and Šabačka
Kamenica's monument, whose transcription does not say which of its three plates holds the Second World War.

The lists are typed here from the OCR, its slips mended: Б for Ђ ("Бурић", "Борђе", "Бокић": Ђурић, Ђорђе, Ђокић),
Њ for Љ ("Њубиша"), B for В in initials, and the two columns of Koceljeva's monument read one after the other.
Koceljeva's monument was read on its page image (2026-12-09, before the user's rule "OCR text only" for the Poreklo
library stopped further looks): Ђурић Чедомир, Ћирић Здравко (the OCR's "'Eth", "EHF.-nh"), Панић Михајло,
Малезановић, and Никола Ђукић above, whom Subotica's OCR gives as Вукић and Букић: he is Ђукић there too, and Mali
Bošnjak's "Бирић Здравко" is Ћирић. The OCR's "Њутице" is the village of Ljutice (Њ for Љ; the units' books have
"Ljutice, Koceljevo").

Output: data-extraction/poreklo/koceljeva-entries.json (IDs 9196LLNNNN: the list's number LL and the name's NNNN in
it as printed; a name merged into another list's entry has no ID of its own).
Usage: python data-extraction/parse_koceljeva.py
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
from _parser_scaffold import cyrillic_to_latin as latin  # noqa: E402
from poreklo_text import load, viewer_url  # noqa: E402

BOOK = 'koceljeva.json'
OUT = HERE / 'poreklo' / 'koceljeva-entries.json'
PREFIX = '9196'
OFFSET = 4
TITLE = 'Spomen-obeležja opštine Koceljeva'
OPSTINA = 'Koceljeva'

# no., scan, village (the born_in's first part, '' for none), the list's title, kind ('fallen', 'activist', 'mixed',
# 'unstated'), the death where all share one, the names as printed ("Презиме [И.] Име", ";" between them)
LISTS = [
    (1, 18, '', 'Spomenik palim borcima NO opštine Koceljeva (1952): Ova gore su imena drugova koji su poginuli u NOV',
     'fallen', None, """
Гачић Момчило; Грчић Илија; Гигић Спасоје; Бабовић Коста; Антонић Живорад; Антонић Љубиша; Антонић Симеон;
Алимпић Љубисав; Аћимовић Боривоје; Божић Србислав; Бирташевић Драгић; Бабовић Боривоје; Бранковић Цветин;
Бранковић Живојин; Ђурић Младен; Ђурић Чедомир; Ивановић Боривоје; Илинчић Сретен; Јовић Душан; Јовановић Немања;
Јовановић Ђорђе; Јефтић Слободан; Јефтић Војин; Крсмановић Миленко; Крсмановић Јован; Крсмановић Миодраг;
Живановић Предраг; Живановић Војин; Лукић Видоје; Лукић Милутин; Лукић Пантелија; Милинковић Момир; Милинковић Марко;
Малезановић Љубомир; Мијатовић Душан; Милићевић Драгутин; Марковић Драго;
Васић Србољуб; Гошић Видоје; Ђукић Радмило; Ђукић Ђорђе; Ђенић Миломир; Глишић Александар; Панић Владимир;
Николић Живорад; Нинковић Момир; Николић Љубисав; Николић Светомир; Панић Михајло; Петровић Милорад;
Недељковић Војислав; Недељковић Александар; Неговановић Витомир; Николић Ч. Александар; Николић Л. Александар;
Павловић Милош; Поповић Спасоје; Пауновић Никола; Петровић Александар; Петровић Момчило; Павловић Стојимир;
Петровић Војин; Пантелић Никола; Пантелић Светомир; Пантелић Живојин; Ранковић Александар; Радовановић Момчило;
Радовановић Јован; Ранковић Славко; Радивојевић Драгомир; Тодоровић Здравко; Ћирић Здравко; Филиповић Александар"""),
    (2, 19, '', 'Koceljeva: Spomen-ploča učitelju i prvoborcu NOB-a Dimitriji Diši Atiću (1954)', 'fallen',
     {'type': 'streljan', 'place': 'Gornjem Milanovcu'}, 'Атић Димитрије – Диша'),
    (3, 20, 'Družetić', 'Koceljeva i Družetić: spomen-bista i spomen-ploča narodnom heroju Miloradu Mići Stanojloviću',
     'fallen', {'type': 'poginuo', 'date': '1942-09-30', 'year': '1942', 'place': 'Mliništu'},
     'Станојловић С. Милорад – Мића'),
    (4, 26, 'Batalage', 'Batalage: Ilegalni radnici NOP-a streljani 29. juna 1944. godine', 'activist',
     {'type': 'streljan', 'date': '1944-06-29', 'year': '1944', 'place': 'Batalage'}, """
Иконовић Живорад – Жика; Ђурић Сретен; Ђурић Тривун; Ђурић Коста; Ђурић Радосав; Тодоровић Ђорђе; Тодоровић Радован;
Тодоровић Милорад; Јовановић Миомир; Радовановић И. Милорад; Танасић Михаило; Зарубац Живорад; Јелић Драгољуб;
Гајић Бранимир"""),
    (5, 26, 'Batalage', 'Batalage: Poginuli borci od 1941–1945. godine na frontu', 'fallen', None, """
Тодоровић Маринко; Тодоровић Живорад; Тодоровић Иван; Тодоровић Радомир; Тодоровић Р. Милорад; Тодоровић Борисав;
Ђурић Здравко; Јовановић Милош; Иконовић Данило; Иконовић Драгослав; Томић Тихомир; Томић Борисав; Томић Веселин;
Танасић Миодраг; Атанацковић Веселин; Пашић Живадин; Ранковић Златомир; Ранковић Милорад; Марковић Богољуб;
Јошић Миодраг; Петронић Бранислав; Гајић Драгутин"""),
    (6, 29, 'Brdarica', 'Brdarica: Palim borcima u NOV 1941–1945. (1972)', 'fallen', None, """
Антонић М. Александар; Антонић М. Никола; Арсеновић В. Живојин; Илић Д. Божидар; Илић С. Драгутин; Јевтић М. Миливој;
Јевтић В. Жарко; Јанковић М. Живорад; Младеновић Д. Живан; Миловановић Г. Љубисав; Митровић В. Милутин;
Митровић Ч. Миодраг; Митровић В. Александар; Митровић П. Павле; Поповић Р. Митар; Протић Ж. Милован;
Петровић М. Љубомир; Павловић Ж. Радован; Радојчић Б. Александар; Радојчић М. Бранимир; Ранковић Л. Драгослав;
Младеновић Ј. Трифун"""),
    (7, 30, 'Bresnica', 'Bresnica: Palim borcima u NOR-u (1974)', 'fallen', None, """
Антонић Живорад; Антонић Љубиша; Антонић Симеун; Лукић Видоје; Милинковић Момир; Милинковић Марко; Петровић Милорад;
Неговановић Витомир"""),
    (8, 32, 'Goločelo', 'Goločelo: Palim borcima iz sela Goločela 1941–1945. (1974)', 'fallen', None, """
Васић Д. Витомир; Васић Д. Нинко; Грујић Ч. Борисав; Илић М. Драгић; Игњатовић П. Борисав; Јовић Д. Добросав;
Јовић Д. Душан; Јовић Ф. Радован; Јовић Ж. Милован; Мијаиловић К. Милојко; Марковић Т. Живорад; Перић С. Радоје;
Петровић И. Аксентије; Симић Д. Паун; Станисављевић М. Миодраг; Тодоровић М. Милован; Трифуновић З. Богољуб;
Урошевић Живорад; Урошевић Ж. Петар; Урошевић Д. Сретен; Урошевић Срећко; Филиповић З. Слободан; Селенић Милутин"""),
    (9, 33, 'Gradojević', 'Gradojević: Palim borcima u Drugom svetskom ratu (1989)', 'unstated', None, """
Лазић Драгољуб; Мићић Јелисав; Мићић Владисав; Мићић Р. Драгољуб; Мићић С. Драгољуб; Росић Милован; Росић Сретен;
Ристивојевић Мијаило; Симић Миладин; Тодоровић Миодраг"""),
    (10, 35, '', 'Donje Crniljevo: Spomen palim borcima u NOR od 1941. do 1945. godine (narod Donjeg Crniljeva i '
     'Galovića, 1952)', 'fallen', None, """
Цвејић Лазар; Пурешевић Живко; Дамњановић Нинко; Дамњановић Светозар; Јовановић К. Живорад; Јовановић Ж. Живорад;
Илић Војин; Тадић Живко; Гачић Радоје; Вучинић Душан; Вучинић Миленко; Павловић Предраг; Митровић Станоје;
Ђурђевић Слободан; Ђурђевић Недељко; Петровић Душан; Николић Љубисав; Поповић Милутин; Николић Златомир; Васић Сретен;
Гојковић Живојин; Јовановић Сретен; Јовановић Драгољуб; Вукашиновић Сретен; Недић Милорад; Илић Слободан"""),
    (11, 41, 'Draginje', 'Draginje: Pali borci iz Draginja (spomenik palim borcima iz Draginja i Brdarice, 1956)',
     'fallen', None, """
Андрић Бошко; Андрић В. Милован; Андрић Т. Милован; Алексић Живорад; Бајић Живорад; Васић Љубомир; Јовић Живко;
Јаковљевић Милорад; Јовановић Милован; Јовановић Александар; Ивановић Момчило; Ивановић Мирослав; Лазаревић Цветин;
Модреновић Александар; Максић Живорад; Нинковић Здравко; Обрадовић Радомир; Ранковић Јездимир; Ранковић Миодраг;
Ранковић Милан; Стевановић Живорад; Стевановић Чедомир; Симић Микаило; Савић Момчило; Тешић Живорад; Урошевић Милош"""),
    (12, 43, '', 'Draginje: Spomen-ploča narodnom heroju Draganu Srniću', 'fallen', {'type': 'poginuo', 'year': '1941'},
     'Срнић Драган'),
    (13, 47, 'Družetić', 'Družetić: Borcima i žrtvama fašističkog terora palim u toku NOR iz sela Družetića od 1941. '
     'do 1945. godine (1961)', 'mixed', None, """
Станојловић М. Милеса; Станојловић С. Милорад; Станојловић П. Лазар; Велимировић К. Недељко; Петровић Б. Живорад;
Симић М. Милан; Симић М. Момир; Илић В. Димитрија; Арсенић Љ. Живан; Јеросимић Р. Властимир; Мирковић И. Славољуб;
Којић Р. Раденко; Ранковић П. Драгиша; Продановић М. Драгољуб; Секулић Василије; Станојловић М. Милутин;
Станојловић М. Мирослав; Станојловић Д. Пантелија; Станојловић Ј. Миливоје; Станојловић Б. Момчило;
Велимировић Б. Светозар; Петровић Г. Душан; Симић В. Адам; Савић С. Десимир; Арсенић Б. Станко;
Јеросимић Т. Аксентија; Маринковић Г. Богосав; Миливојевић М. Ђорђе; Живковић Т. Миодраг; Павловић С. Боривој;
Ђокић Ч. Аврам; Живковић В. Момчило"""),
    (14, 51, 'Zukve', 'Zukve: Palim borcima sela Zukava u NOB 1941–1945.', 'fallen', None, """
Аврамовић Михаило; Аврамовић Новак; Антонић Иван; Антонић Михаило; Антонић Милосав; Антонић Душан; Драгићевић Милан;
Ђорђевић Јордан; Јелић Драгољуб; Јелић Борисав; Јелић Живан; Јелић Душан; Марјановић Богдан; Марјановић Јордан;
Миловановић Живојин; Павловић Илија; Павловић Чедомир; Сокић Боривој"""),
    (15, 55, 'Ljutice', 'Ljutice: Oni padoše za slobodu svoga naroda 1941–1945. (1980)', 'fallen', None, """
Драгићевић Љ. Милорад; Вукић Д. Милинко; Живковић Ж. Живота; Ивановић Здравко; Илић М. Живојин; Игњатовић Д. Милорад;
Матић П. Пантелија; Марковић А. Ненад; Михајловић Ј. Боривоје; Михајловић Ж. Остоја; Миловановић С. Маринко;
Мићић В. Ненад; Николић М. Тихомир; Павловић Д. Милорад; Пантелић Д. Војислав; Перић С. Живадин;
Ранковић Мил. Драгиша; Ранковић П. Боривоје; Ранковић Миод. Новак; Спасојевић Ж. Драгутин"""),
    (16, 56, 'Mali Bošnjak', 'Mali Bošnjak: Pali borci u Narodnooslobodilačkom ratu od 1941. do 15. maja 1945. '
     'godine (1957)', 'fallen', None, """
Ћирић Здравко; Јевтић Воин; Јевтић Слободан; Бранковић Цветин; Бранковић Живојин; Павловић Станимир; Николић Светомир;
Ранковић Владисав; Ивановић Боривој; Милићевић Драгутин; Милићевић Чедомир; Марковић Петар"""),
    (17, 61, 'Svileuva', 'Svileuva: Spomen-ploča palim borcima sela Svileuve 1941–1945. (1954)', 'fallen', None, """
Бојић Цветин; Бимбашић Д. Драгиша; Бимбашић М. Живорад; Бимбашић С. Живорад; Васић М. Живојин; Вићентић Живко;
Даниловић Живан; Ђокић Драгољуб; Ђокић Војислав; Ђурић Ч. Јанко; Живановић Милош; Живановић Драгољуб; Илић Д. Ратомир;
Илић В. Марко; Исаиловић Драгић; Јањић Р. Момчило; Јањић Р. Сретен; Јањић Р. Милорад; Јелисавчић Веселин;
Јелисавчић Јован; Јовановић Михаило; Јовановић Душан; Којић Јован; Лазаревић Милован; Лазаревић Михаило;
Лазаревић Борисав; Младеновић Здравко; Марковић Драгољуб; Митровић Живојин; Митровић Маринко; Митрић Сретен;
Милићевић Михаило; Момировић Милош; Милановић Петар; Нешковац Живојин; Нешовановић Боривоје; Нешовановић Продан;
Нинковић Живорад; Петровић Бранислав; Петровић Радосав; Пуретић Миодраг; Пуретић Богољуб; Ристивојчевић Војислав;
Ристивојчевић Бранислав; Ристивојчевић Младен; Ристивојчевић Гаврило; Софранић Милорад; Станојчић Мијаило;
Јовановић П. Миомир"""),
    (18, 62, 'Subotica', 'Subotica: Palim borcima u NO borbi od 1941. do 1945. (1957)', 'fallen', None, """
Ђукић Никола; Димитријевић Живорад; Васић Србољуб; Глишић Александар; Живановић Војин; Живановић Драгић;
Живановић Предраг; Илинчић Сретен; Лукић Милутин; Пантелић Никола; Пантелић Светомир; Пантелић Ратко; Петровић Војин;
Радивојевић Драгомир; Тодоровић Здравко"""),
    (19, 66, 'Bukovine', 'Bukovine: Palim borcima u NO ratu sela Bukovine', 'fallen', None, """
Поповић Д. Живота; Пајић Душан; Пајић Живота; Марковић Живота; Петровић М. Милојко; Глигорић Ж. Славко;
Мирковић В. Милисав; Мирковић В. Владисав; Сенић В. Драгослав; Сенић Д. Владисав; Јанковић Ж. Златомир;
Крсмановић М. Жарко"""),
    (20, 35, '', 'Donje Crniljevo: tri borca pala u Drugom svetskom ratu na spomen-ploči palim borcima Prvog svetskog '
     'rata (invalidi Donjeg Crniljeva i Galovića)', 'unstated', {'type': 'poginuo', 'year': '1941'}, """
Вучинић Драгољуб; Петровић Ђурађ; Станковић Душан"""),
]
# what other plaques of the book add to an entry: (list, name as typed) -> the text added
MORE = {
    (2, 'Атић Димитрије – Диша'): 'U ovoj školi radio je kao učitelj Dimitrije – Diša Atić, jedan od prvoboraca i '
        'pokretača Narodnooslobodilačke borbe ovog kraja. Streljan je u Gornjem Milanovcu od strane nemačkih okupatora '
        'i domaćih izdajnika.',
    (3, 'Станојловић С. Милорад – Мића'): 'Narodni heroj Milorad – Mića Stanojlović 1919–1942. U ovoj kući živeo je '
        'narodni heroj Milorad – Mića Stanojlović, komandir I voda prateće čete Vrhovnog štaba NOV i POJ. Poginuo '
        '30. septembra 1942. godine na Mliništu. Na spomeniku u Družetiću: Stanojlović S. Milorad „Mića“ – narodni '
        'heroj.',
    (12, 'Срнић Драган'): 'Narodni heroj Dragan Srnić 1914–1941.',
    (18, 'Ђукић Никола'): 'Na spomeniku palim borcima NO opštine Koceljeva (1952): Nikola Đukić – član SKOJ-a od '
        '1943. Na rodnoj kući u Subotici: U ovoj kući rodio se i živeo Nikola Đukić, član SKOJ-a, borac III podgorske '
        'čete partizanskog odreda. Streljan je od strane četnika početkom januara 1944. godine u Peckoj.',
    (18, 'Димитријевић Живорад'): 'Na spomeniku palim borcima NO opštine Koceljeva (1952): Žića Dimitrijević – član '
        'SKOJ-a od 1943. Na rodnoj kući u Subotici: U ovoj kući rodio se i živeo Živorad – Žića Dimitrijević, član '
        'SKOJ-a, borac III podgorske čete partizanskog odreda. Streljan je od strane četnika početkom januara 1944. '
        'godine u Peckoj.',
}
DEATHS = {(18, 'Ђукић Никола'): {'type': 'streljan', 'year': '1944', 'place': 'Peckoj'},
          (18, 'Димитријевић Живорад'): {'type': 'streljan', 'year': '1944', 'place': 'Peckoj'}}
BORN = {(3, 'Станојловић С. Милорад – Мића'): '1919', (12, 'Срнић Драган'): '1914'}
NICKS = {(18, 'Димитријевић Живорад'): 'Žića'}
UNITS = {(3, 'Станојловић С. Милорад – Мића'): [112]}            # the Vrhovni štab's escort company
# Koceljeva's monument of 1952 names men its villages' plaques name too; the forms differ in a letter or two
SAME_GIVEN = {'Simeon': 'Simeun', 'Vojin': 'Voin', 'Borivoje': 'Borivoj'}
SAME_LAST = {'Jeftić': 'Jevtić'}
MERGE_INTO = (7, 16, 18)                        # Bresnica, Mali Bošnjak, Subotica: villages of the NO opština Koceljeva
# Brdarica's 22 on Draginje's monument (scan 41), as printed there: one entry each with Brdarica's own plaque
BRDARICA_ON_DRAGINJE = """
Арсеновић Живојин; Антонић Александар; Антонић Никола; Илић Драгутин; Илић Божидар; Јевтић Миливој; Јевтић В. Жарко;
Јанковић Живорад; Митровић Александар; Митровић Павле; Митровић Миодраг; Митровић Милутин; Миловановић Љубисав;
Младеновић Трифун; Младеновић Живан; Петровић Љубомир; Протић Милован; Поповић Митар; Ранковић Драгослав;
Радојчић Александар; Радојчић Бранимир; Павловић Радован"""
DRAGINJE_TITLE = 'Draginje: Imena partizanskih boraca iz Brdarice na spomeniku u Draginju (1956)'


def names(text: str) -> list[str]:
    return [n.strip() for n in re.split(r';', ' '.join(text.split())) if n.strip()]


def parse(name: str) -> tuple[str, str, str, str]:
    """"Тодоровић Р. Милорад" -> (last, father initial, given, nick), in Latin"""
    nick = ''
    if ' – ' in name:
        name, nick = name.split(' – ', 1)
    parts = name.split()
    last, rest = parts[0], parts[1:]
    father = ''
    if rest and rest[0].endswith('.'):
        father, rest = rest[0][:-1], rest[1:]
    return latin(last), latin(father), latin(' '.join(rest)), latin(nick)


def key(last: str, given: str) -> tuple[str, str]:
    return SAME_LAST.get(last, last), SAME_GIVEN.get(given, given)


def main():
    book = load(BOOK)
    entries, by_list = [], {}
    for no, scan, village, title, kind, death, text in LISTS:
        for i, raw in enumerate(names(text), 1):
            last, father, given, nick = parse(raw)
            death_here = dict(DEATHS.get((no, raw)) or death or ({'type': 'poginuo'} if kind != 'activist' else {}))
            printed = latin(raw)
            info = f'{title}: {printed}.'
            if (no, raw) in MORE:
                info += ' ' + MORE[(no, raw)]
            e = {'soldier_id': f'{PREFIX}{no:02d}{i:04d}',
                 'name': ' '.join(x for x in (last, father, given) if x), 'last_name': last, 'also': [],
                 'first_name': given, 'nick': NICKS.get((no, raw), nick), 'fathers_name': father,
                 'birth_year': BORN.get((no, raw), ''),
                 'born_in': f'{village}, {OPSTINA}' if village else '',
                 'death_year': death_here.get('year', ''), 'survived': False, 'units': UNITS.get((no, raw), []),
                 'additional_info': info, 'list': title, 'book_title': TITLE,
                 'source_url': viewer_url(book, scan), 'source_page': scan - OFFSET}
            for k, f in (('date', 'death_date'), ('place', 'death_place'), ('type', 'death_type')):
                if death_here.get(k):
                    e[f] = death_here[k]
            if kind == 'activist':
                e['role'] = 'activist'
            if kind in ('mixed', 'unstated'):
                e['reference_only'] = kind
            by_list.setdefault(no, []).append((raw, e))
    # Koceljeva's monument: a name a village of the opština gives too is that village's entry
    village_keys = Counter()
    for no in MERGE_INTO:
        for raw, e in by_list[no]:
            village_keys[key(e['last_name'], e['first_name'])] += 1
    merged = 0
    kept = []
    for raw, e in by_list[1]:
        k = key(e['last_name'], e['first_name'])
        hits = [x for no in MERGE_INTO for _, x in by_list[no] if key(x['last_name'], x['first_name']) == k]
        if len(hits) == 1:
            hit = hits[0]
            if e['first_name'] != hit['first_name'] and e['first_name'] not in hit['also']:
                hit['also'].append(e['first_name'])
            hit['additional_info'] += f" {LISTS[0][3]}: {latin(raw)}."
            merged += 1
            print(f'  Koceljeva 1952 {latin(raw)!r} -> {hit["soldier_id"]} {hit["name"]} ({hit["born_in"]})')
        else:
            if len(hits) > 1:
                print(f'  Koceljeva 1952 {latin(raw)!r}: {len(hits)} villages\' entries, kept apart')
            kept.append((raw, e))
    by_list[1] = kept
    # Brdarica on Draginje's monument
    brd = {(e['last_name'], e['first_name']): e for _, e in by_list[6]}
    for raw in names(BRDARICA_ON_DRAGINJE):
        last, father, given, nick = parse(raw)
        e = brd.pop((last, given))
        e['additional_info'] += f' {DRAGINJE_TITLE}: {latin(raw)}.'
    assert not brd, brd
    # the hero is on Družetić's plaque: his entry says so (MORE); the plaque's other names stay as they are
    for no in sorted(by_list):
        entries += [e for _, e in by_list[no]]
    ids = Counter(e['soldier_id'] for e in entries)
    assert max(ids.values()) == 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    kinds = Counter('reference only' if e.get('reference_only') else e.get('role', 'fighter') for e in entries)
    print(len(entries), 'entries ->', OUT.name, dict(kinds), f'({merged} names of Koceljeva\'s monument merged)')


if __name__ == '__main__':
    main()
