"""
*Лакташка жупа: прошлост и садашњост* (Живко Вујић, Laktaši 2013; Poreklo library, doc 00001846), a book across
units: its chapter on the 22 villages of the župa (scans 55-177) closes each village with the dead of the wars, and
for the Second World War names the fighters of the NOV who fell, most with the years of birth and death ("Погинули
борци НОВ су: Љубо Василић (1921–1943); Ђурађ Вранчић (1906–1941); Јевто (1897–1944) и Стојан Глигорић (1911—1943)"),
then the victims of the Ustaše and the men of the royal army (JVO), in Cyrillic. The author follows the book
*Laktaši u Narodnooslobodilačkoj borbi i revoluciji 1941–1945* (Laktaši 1981) and the villages' plaques.

In, as fighters who fell: the NOV's fallen of 20 villages (Dovići gives none, Devetina names its dead without saying
in which army), with Milan Radman, "погинуо недалеко од тог мјеста као партизан, 19. јуна 1942." (Boškovići's school
bore his name), Dušan Mrđa of the roadside monument by Boškovići ("који није из Бошковића") and the two fighters of
the NOR buried at Drugovići whom its list does not name (Krstan Gvozden, Gojko Ljubojević); the dates after the war
(1946, 1947) are as printed. The men the author counts among the NOB's activists (Kadinjani, Kriškovci, Miloševci,
Slatina, Šušnjari) go in as activists, those of them in a sentence of the fallen with the death.

In as references only (`reference_only`, as the user decided for Trajkovski's memorials on 2026-11-27: no record of
their own): those the author names as dead in the war beside a plaque's fighters without calling them fighters
(Aleksići's Petar Mokricki, Ljubatovci's four, Devetina's four), and Rajičevci's four who "took part in the war".

Out: the victims of terror, the royal army's men (JVO), the war of 1992-1995 and the earlier wars.

The lists are typed here from the OCR, one name a item, a surname printed once for several given names repeated for
each ("Јевто (1897–1944) и Стојан Глигорић" -> Јевто Глигорић, Стојан Глигорић), the OCR's slips mended: 'ћ for Ђ and
Ћ ("'ћурађ", "'ћеркета": Ђурађ, Ћеркета), "hypo for Ђуро, Њ for Љ, footnote marks dropped ("Кресојевић'в").

Output: data-extraction/poreklo/laktasi-entries.json (IDs 9197VVNNNN: the village's number VV in the book's order,
the name's NNNN in its list).
Usage: python data-extraction/parse_laktasi.py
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

BOOK = 'laktasi.json'
OUT = HERE / 'poreklo' / 'laktasi-entries.json'
PREFIX = '9197'
TITLE = 'Laktaška župa: prošlost i sadašnjost'
OPSTINA = 'Laktaši'

# village no., village, scan, then its lists: (kind, the list's title, names "Име Презиме (рођен–погинуо)" with ";"
# between them); kinds: 'fallen', 'activist fallen', 'activist', 'unstated' and 'unstated living' (references only),
# 'fallen elsewhere' (a fighter whose village the book doesn't give)
VILLAGES = [
    (1, 'Aleksići', 56, [
        ('fallen', 'Poginuli borci NOR-a', """
Илија Вукић (1914–1941); Никола Рогић (1926–1945); Мирко Стегић (1905–1942)"""),
        ('unstated', 'Na spomen-ploči ispred škole u Boškovićima je i ime', 'Петар Мокрицки (1920–1946)')]),
    (2, 'Boškovići', 61, [
        ('fallen', 'Poginuli borci NOV', """
Љубо Василић (1921–1943); Ђурађ Вранчић (1906–1941); Јевто Глигорић (1897–1944); Стојан Глигорић (1911–1943);
Раде Добрњац (1921–1947); Бошко Кресојевић (1919–1944); Драган Кресојевић (1925–1945); Јово Кресојевић (1920–1945);
Љубо Кресојевић (1920–1945); Урош Кресојевић (1921–1946); Остоја Кресојевић; Љубица Радинковић (1930–1944);
Милан Радинковић (1916–1943); Виктор Ролих (1922–1945); Дара Тадић (1922–1944); Васо Теодоровић (1916–1944);
Остоја Пејић (1923–1944)"""),
        ('fallen elsewhere', 'Biste Milana Radmana, koji je poginuo nedaleko od tog mjesta kao partizan, 19. juna '
         '1942, pred školom u Boškovićima', 'Милан Радман'),
        ('fallen elsewhere', 'Spomenik krajputaš palom borcu iz Drugog svjetskog rata kraj magistralnog puta u '
         'Boškovićima (koji nije iz Boškovića)', 'Душан Мрђа')]),
    (3, 'Veliko Blaško', 66, [
        ('fallen', 'U Drugom svjetskom ratu poginuli borci NOV', """
Станоја Блажић; Милан Вукосављевић; Живко Драгић; Милан Драгић; Ђорђо Мајсторовић; Миливој Савић; Никола Станковић""")]),
    (4, 'Gumjera', 73, [
        ('fallen', 'Poginuli Poljaci, borci NOV', """
Павле Алексиљ (1926–1944); Станко Алексиљ (1924–1944); Јан Каљита (1916–1944); Станко Кијевски (1918–1944);
Станко Клеха (1920–1944); Антун Кожух (1918–1944); Станко Комуш (1922–1944); Лудвиг Кушмић (1917–1944);
Антун Матијевић (1918–1944); Фалтин Мјечек (1917–1945); Јан Золотарски (1920–1943)""")]),
    (5, 'Devetina', 77, [
        ('unstated', 'U Drugom svjetskom ratu poginuli su', """
Илија Фетко (1906–1944); Штефан Курела (1926–1944); Славко Нахирни (1928–1944); Гена Кубина (1926–1942)""")]),
    (7, 'Drugovići', 87, [
        ('fallen', 'U Drugom svjetskom ratu iz Drugovića su poginuli borci NOV', """
Ђуро Аулић (1908–1944); Ненад Бундало (1914–1944); Коста Бундало (1923–1944); Славољуб Бундало (1918–1945);
Славко Бундало (1920–1944); Вид Бундало (1894–1946); Костадин Бјелошевић (1923–1946); Никола Дујдуп (1913–1942);
Вацлав Вено Хавлик (1916–1942); Саван Којадиновић (1921–1944); Рајко Копреновић (1915–1945);
Недељко Манојловић (1916–1943); Васкрсија Стегић (1924–1944); Витомир Стегић (1916–1944); Дамјан Стегић (1907–1941);
Бошко Стегић (1913–1943); Милош Широњић (1922–1943); Крстан Улетиловић (1925–1944); Доста Улетиловић (1925–1944)"""),
        ('fallen elsewhere', 'U drugovićkom groblju sahranjeni su borci NOR-a', """
Крстан Гвозден (1943); Гојко Љубојевић (1945)""")]),
    (8, 'Jaružani', 93, [
        ('fallen', 'U Drugom svjetskom ratu poginuli su borci NOV (Crnovrška partizanska četa)', """
Стево Бабић; Јово Ђурић; Гојко Ћеркета; Миливој Ћеркета; Раде Јањић; Петко Ћеркета""")]),
    (9, 'Kadinjani', 98, [
        ('fallen', 'Poginuli borci u Drugom svjetskom ratu', """
Богдан Башић; Драган Глигорић; Душан Маџар; Ратко Курузовић; Остоја Тешановић; Миомир Вујасиновић"""),
        ('activist', 'Aktivisti NOV', 'Милан Курузовић; Стојан Станковић; Милица Тешановић')]),
    (10, 'Koljani', 103, [
        ('fallen', 'Kao borci NOR-a u Drugom svjetskom ratu poginuli su', """
Нада Веселић (1928–1945); Ђорђо Копрен (1925–1943); Недељко Милинковић (1926–1943)""")]),
    (11, 'Kriškovci', 107, [
        ('fallen', 'Poginuli u Drugom svjetskom ratu kao pripadnici NOV', """
Драго Букара (1925–1944); Остоја Букара (1925–1945); Милорад Букара (1928–1944); Бранко Бундало (1925–1944);
Јаков Ћустић (1927–1944); Илија Ћустић (1927–1944); Ратомир Рајо Ћејић (1918–1944); Војислав Гајић (1922–1944);
Војислав Јуришић (1926–1944); Душан Кнежевић (1923–1944); Јован Кнежевић (1904–1945); Здравко Лазић (1919–1944);
Драгутин Рашић (1923–1944); Бранко Сикимић (1926–1944); Борко Шикања (1923–1944); Новак Вуксан (1920–1944)"""),
        ('activist fallen', 'Poginuli kao aktivisti NOB', 'Стево Ћустић (1905–1944); Стево Солдат (1904–1944)')]),
    (12, 'Ljubatovci', 114, [
        ('fallen', 'U Drugom svjetskom ratu poginuo je kao borac NOR-a', 'Давид Теодоровић (1924–1946)'),
        ('unstated', 'A još su poginuli (imena na spomen-ploči u Boškovićima, kod škole)', """
Алекса Гамбер (1915–1946); Голуб Ђурић (1910–1943); Милан Савић (1900–1946); Давид Ћетојевић (1917–1943)""")]),
    (13, 'Malo Blaško', 123, [
        ('fallen', 'Poginuli u Drugom svjetskom ratu kao borci NOV', 'Милан Милинковић; Милан Поповић; Мирко Шкорић')]),
    (14, 'Milosavci', 129, [
        ('fallen', 'Poginuli borci NOV u Drugom svjetskom ratu', """
Стојан Билић (1922–1944); Богдан Босанчић (1919–1946); Раде Вранчић (1922–1943); Јован Врховац (1922–1944);
Стево Врховац (1909–1945); Васкрсија Дамјановић (1919–1941); Гојко Јаковљевић; Раде М. Предраговић (1916–1941);
Васкрсија Савић (1927–1944)""")]),
    (15, 'Miloševci', 133, [
        ('fallen', 'Poginuli u Drugom svjetskom ratu kao borci NOR-a', """
Саво Марић (1924–1942); Коста Савић (1926–1943)"""),
        ('activist fallen', 'Poginuli kao aktivisti NOR-a', 'Петко Пејчиновић (1900–1941); Саван Пејчиновић (1918–1941)'),
        ('fallen', 'Poginuli borci čija se imena nalaze na spomen-ploči u Čardačanima', """
Урош Бунић (1919–1946); Саво Малкић (1925–1944)""")]),
    (16, 'Papažani', 138, [
        ('fallen', 'U NOV-i bilo je 16 učesnika od kojih su poginuli', """
Војислав Билић (1921–1944); Томо Вулин (1926–1946); Душан Вукмановић (1921–1944); Владо Сандаљ (1924–1944);
Раде Чупић (1920–1945)""")]),
    (17, 'Rajičevci', 142, [
        ('fallen', 'U Drugom svjetskom ratu poginuo je kao borac NOR-a', 'Благоје Тришић (1926–1944)'),
        ('unstated living', 'U ratu su još učestvovali', 'Љубо Бабић; Михајило Батинар; Илија Вујић; Милан Дабић')]),
    (18, 'Slatina', 151, [
        ('fallen', 'U Drugom svjetskom ratu kao borci NOV poginuli su', """
Драго Бабић; Ђорђо Бабић; Лудвиг Баша; Милорад Васић; Душан М. Вукојевић; Глиго Вукић; Ћирил Жњидорич; Франц Паулин;
Јован Пејчиновић; Божидар Ренер; Рајко Станојевић; Лука Суботић; Немања Тривић; Франц Црнетић;
Петар Перо Штековић; Данило Штубељ"""),
        ('activist fallen', 'Poginuli aktivisti NOB', """
Алекса Бабић; Васо Будиша; Перо Грбић; Блаже Млађеновић; Марко Млађеновић; Саво Млађеновић; Вера Николић;
Стево Штековић""")]),
    (19, 'Ćetojevići', 159, [
        ('fallen', 'U Drugom svjetskom ratu poginulo je sedam boraca NOV', """
Душан Орловић; Душан Тривић; Миланко Тривић; Драган Ћетојевић; Мирко Ћетојевић; Станко Ћетојевић;
Стојанка Ћетојевић""")]),
    (20, 'Čardačani', 165, [
        ('fallen', 'U Drugom svjetskom ratu poginuli su borci NOV', """
Драган Готовац (1921–1943); Вид Ћејић; Ђуро Протић (1912–1943); Јован Протић (1923–1943)""")]),
    (21, 'Šeškovci', 169, [
        ('fallen', 'Poginuli u Drugom svjetskom ratu kao pripadnici NOV', """
Милош Бабић (1922–1942); Миле Јованчевић (1922–1943); Милош Купрешанин (1920–1941); Милка Милашиновић (1923–1944);
Бојин Михајловић (1922–1944); Живко Михајловић (1928–1945); Саван Сандић (1905–1945); Рајко Сандић (1922–1945);
Војислав Сандић (1925–1944); Владимир Сандић (1923–1944); Богољуб Сандић (1925–1944); Ненад Савковић (1925–1944);
Средоје Субић (1905–1943); Рајко Звиздало (1921–1944)"""),
        ('fallen', 'U knjizi Laktaši u NOB i revoluciji 1941–1945. nema Miće Rakića, ali je njegovo ime ispisano sa '
         'ostalim borcima na spomen-ploči postavljenoj na društvenom domu', 'Мићо Ракић')]),
    (22, 'Šušnjari', 176, [
        ('fallen', 'U Drugom svjetskom ratu poginuli su', 'Гојко Бабић (борац НОВ)'),
        ('activist fallen', 'U Drugom svjetskom ratu poginuli su', 'Ђурађ Бабић (активиста НОР)')]),
]
NICKS = {'Ратомир Рајо Ћејић': ('Ратомир', 'Рајо'), 'Вацлав Вено Хавлик': ('Вацлав', 'Вено'),
         'Петар Перо Штековић': ('Петар', 'Перо')}
DATES = {'Милан Радман': '1942-06-19'}
FATHERS = {'Раде Јањић': 'Cvijo'}                # Jaružani's "Раде (Цвијо) Јањић": the father in the nominative
MORE = {
    'Остоја Кресојевић': 'Ime Ostoje Kresojevića ne nalazi se na spomen-ploči u Boškovićima, a ima ga u knjizi '
                         'Laktaši u NOB i revoluciji 1941–1945. str. 388.',
    'Раде Јањић': 'Poginuli su i Rade (Cvijo) Janjić i Petko Ćerketa, čija su imena takođe na toj spomen-ploči '
                  '(kod barake u Ćetojevićima).',
    'Дамјан Стегић': 'U drugovićkom groblju sahranjeni su borci NOR-a: Krstan Gvozden (1943), Gojko Ljubojević (1945), '
                     'Damjan Stegić (1906–1941) i dvojica nepoznatih boraca.',
}
YEARS = re.compile(r'\s*\((?:(\d{4})–)?(\d{4})\)$')


def items(text: str) -> list[str]:
    return [n.strip() for n in ' '.join(text.split()).split(';') if n.strip()]


def main():
    book = load(BOOK)
    entries = []
    for vno, village, scan, lists in VILLAGES:
        n = 0
        for kind, title, text in lists:
            for raw in items(text):
                n += 1
                name, born, died = raw, '', ''
                m = YEARS.search(name)
                if m:
                    born, died = m.group(1) or '', m.group(2)
                    name = name[:m.start()]
                note = ''
                m = re.search(r'\s*\((борац НОВ|активиста НОР)\)$', name)
                if m:
                    note, name = m.group(1), name[:m.start()]
                nick = ''
                if name in NICKS:
                    given, nick = NICKS[name]
                    last = name.split()[-1]
                else:
                    parts = name.split()
                    last, given = parts[-1], ' '.join(parts[:-1])
                father = ''
                m = re.match(r'(\S+) (\S)\.$', given)                      # "Раде М." Предраговић
                if m:
                    given, father = m.group(1), latin(m.group(2))
                father = FATHERS.get(name, father)
                where = village if kind != 'fallen elsewhere' else ''
                fallen = kind in ('fallen', 'activist fallen', 'unstated', 'fallen elsewhere')
                printed = latin(raw)
                info = f'{village}, {title}: {printed}.'
                if name in MORE:
                    info += ' ' + MORE[name]
                e = {'soldier_id': f'{PREFIX}{vno:02d}{n:04d}',
                     'name': ' '.join(x for x in (latin(last), father, latin(given)) if x),
                     'last_name': latin(last), 'also': [], 'first_name': latin(given), 'nick': latin(nick),
                     'fathers_name': father, 'birth_year': born,
                     'born_in': f'{where}, {OPSTINA}' if where else '', 'death_year': died if fallen else '',
                     'survived': False, 'units': [], 'additional_info': info, 'list': f'{village}: {title}',
                     'book_title': TITLE, 'source_url': viewer_url(book, scan)}
                if fallen:
                    e['death_type'] = 'poginuo'
                if kind.startswith('activist'):
                    e['role'] = 'activist'
                if kind.startswith('unstated'):
                    e['reference_only'] = 'unstated'
                if name in DATES:
                    e['death_date'], e['death_year'] = DATES[name], DATES[name][:4]
                entries.append(e)
    ids = Counter(e['soldier_id'] for e in entries)
    assert max(ids.values()) == 1
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    kinds = Counter('reference only' if e.get('reference_only') else e.get('role', 'fighter') for e in entries)
    print(len(entries), 'entries ->', OUT.name, dict(kinds))


if __name__ == '__main__':
    main()
