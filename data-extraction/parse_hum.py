"""
Миодраг Стевановић, *Село Хум* (2014, Библиотека "Хроника села" 386; Poreklo library, doc 00000850), the chronicle of
the village of Hum near Niš, a book across units. Its lists, in Cyrillic (book page = scan page minus 2):

    "Списак Хумљана партизана од 1944. године" (scans 145-146): 97 numbered, the given name and the family's name as
        the village says it ("36. Вука Милошов", "23. Воја — Јоца Динин"), in alphabetical order. The book: the
        party's cell and the village's illegal NOO led them out to the partisan base on Kamenički vis, and from the
        Niški, Ozrenski and other odredi they went into the brigades and divisions of southern Serbia.
    "Списак мобилисаних регрута – Хумљана за Сремски фронт" (scan 146): the 17 called up in November 1944, the
        surname first ("12. Стаменковић Ранко").
    "погинули у току Другог светског рата по фамилијама села" (scans 62-64): the village's 27 dead by families
        ("Милошови – Вука, најстарији син Миланов ..., погинуо 1944. године у рату као партизан"). The twenty partisans
        go in, fourteen of them as the list entry they are (their death added to it); out are the three the
        partisans killed for working with the Chetniks (Попови Бора, Кушинци Мија, Тасинци Бранко), the two soldiers of
        the royal army killed in 1941 (Дракинци Чеда, Стевановци Света), the three killed in the bombing of Niš and
        Прићанчини Цека, whom the Bulgarians killed.
    The prose on the war (scans 104-111, 117): Danilo and Nada Prica, the party's surveyor and the village teacher
        who built its NOP aktiv; the first partisans of autumn 1943 (Raca Jovanov, Dobri Pengin, Vuka Stevanov, Mile
        Muljski; Branko Tasin, "убијен као пребег", stays out); the activists the book names: the aktiv and the NOO
        (Kosta, Draža and Persa Jovanov, Voja and Živko Ivin, Petronije Babadinkin, Vlada Milojin), the village's
        armed desetina (Krsta Jovanov, Dragutin Lutkin) and the SKOJ (Lena Muljska's witness).

The OCR of the lists is good but for its known slips (Њ for Љ, "Б for Ђ, ћ for Ћ, "Boja" in Latin letters, a
number lost at the head of a column); the names are typed here from it, each checked against its place in the
alphabetical order (no. 5 is "Бора Љ. Стојков", printed before "Бора М.", no. 57 "Ђоне", no. 88 "Ћира").

Output: data-extraction/poreklo/hum-entries.json (IDs 9194xxxxxx: the partisans of 1944 000001-000097 by their
number, the recruits 000101-000117, the fallen in no list 000201 on, the prose's partisans 000301 on, its activists
000401 on).
Usage: python data-extraction/parse_hum.py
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

BOOK = 'hum.json'
OUT = HERE / 'poreklo' / 'hum-entries.json'
PREFIX = '9194'
OFFSET = 2
TITLE = 'Selo Hum'
VILLAGE = 'Hum, Niš'
PARTISANS = 'Spisak Humljana partizana od 1944. godine'
RECRUITS = 'Spisak mobilisanih regruta – Humljana za Sremski front'
FALLEN = 'Poginuli u Drugom svetskom ratu po familijama sela'
WAR = 'Humljani u Drugom svetskom ratu'
ACTIVISTS = 'Aktivisti Narodnooslobodilačkog pokreta iz Huma'

# no. -> (given, the father's initial or the second name, family, nick), as printed
LIST_1944 = """\
Бане||Милошов|
Божа||Јованов|
Божа||Оџин|
Божа||Павлов|
Бора|Љ.|Стојков|
Бора|М.|Стојков|
Борча||Динин|
Бранко||Вулин|
Бранко||Јованов|
Бранко||Јолин|
Бранко||Радонов|
Бранко||Стојински|
Буле||Цигански|
Ване||Рачин|
Ване||Стеванов|
Вањча||Ивински|
Велко||Дудкин|
Веља||Бозин|
Веља||Прићанчин|
Влада||Динин|
Влада||Марков|
Влада||Ристанин|
Воја||Динин|Јоца
Воја||Ардавуков|
Воја||Динин|
Воја||Дудкин|
Воја||Попов|
Воја||Прићанчин|
Воја||Радонов|
Воја||Рачин|
Воја||Станчин|
Воја||Ћирков|
Воја||Цекин|
Вука||Динин|
Вука||Јованов|
Вука||Милошов|
Вука||Стаменков|
Вука||Стојков|
Вука||Танкин|
Вука||Чучилов|
Вуле||Ћирков|
Вуне||Динин|
Гоца||Чучилов|
Диса||Тасин|
Добри||Ардавуков|
Добри||Живанов|
Добри||Качаров|
Добри||Стаменков|
Добри||Тасин|
Добри||Тевин|
Добри||Цекин|
Добри||Чучилов|
Драга||Милошов|
Драга||Тевин|
Душан||Динин|
Душан||Здравков|
Ђоне||Ивин|
Јеленко||Качаров|
Јеленко||Митин|
Јова||Стеванов|
Јова||Чучилов|
Лимча||Пенгин|
Мија||Кушин|
Миле||Живанов|
Мира||Цигански|
Мита||Бојанин|
Мита||Оџин|
Младен||Качаров|
Никола||Ивин|
Петко||Цекин|
Петроније||Марков|
Раде||Динин|
Раде||Живанов|
Раде||Петков|
Рака||Стојински|
Ратко||Радонов|
Ратко||Чучилов|
Роде||Митин|Џаџа
Роде||Јолин|
Сава||Динин|
Света||Пенгин|
Станимир||Радонов|
Стеван|Милојин|Стојински|
Стевча||Кушин|
Тоша||Динин|
Тоша||Пенгин|
Тоша||Ристанин|
Ћира||Јолин|
Цане||Милошов|
Цане||Попов|
Чеда|||Моша
Чеда||Динин|
Чеда||Дракин|
Чеда||Здравков|
Чеда||Рачин|
Чеда||Стојински|
Чеда||Тасин|"""

# no. -> surname, given, nick
RECRUIT_LIST = """\
Божиновић|Добривоје|
Жикић|Боривој|
Жикић|Борисав|
Илијић|Миливој|
Илић|Миливој|
Јанковић|Војислав|Пирићанчин
Јовановић|Вукадин|
Крстић|Боривоје|
Милојевић|Владимир|
Поповић|Чедомир|
Радовановић|Милисав|
Стаменковић|Ранко|
Стевановић|Димитрије|Цека
Стефановић|Димитрије|
Стојановић|Вукадин|
Ћирковић|Борисав|
Ћирковић|Бранко|"""

# the fallen partisans: (where: a list's number, 'r' + a recruit's number, or None), family, given, father, scan,
# the entry as printed, the death {year, place, type}
FALLEN_LIST = [
    (None, 'Ивин', 'Света', 'Лиска', 62,
     'Ивинци – Света, син Лиске, као слуга у Каменици и шеснаестогодишњак отишао у партизане са сином свога газде, '
     'а погинуо као првоборац 1941. године у борби са четницима код села Јошаница, северозападно од Сокобање',
     {'year': '1941', 'date': '1941-11-27', 'place': 'Jošanica', 'type': 'poginuo'}),
    (36, 'Милошов', 'Вука', 'Милан', 63,
     'Милошови – Вука, најстарији син Миланов а супруг Стојанкин, погинуо 1944. године у рату као партизан',
     {'year': '1944', 'type': 'poginuo'}),
    (73, 'Живанов', 'Раде', 'Душан', 63, 'Живановци – Раде, син Душана, погинуо у рату као партизан',
     {'type': 'poginuo'}),
    (46, 'Живанов', 'Добри', '', 63, 'Живановци – Добри, син Маре а супруг Дике, погинуо у рату као партизан',
     {'type': 'poginuo'}),
    (59, 'Митин', 'Јеленко', '', 63, 'Митинци – Јеленко, брат Савин и супруг Декин, погинуо у рату као партизан',
     {'type': 'poginuo'}),
    (None, 'Стеванов', 'Вука', 'Милан', 63,
     'Стевановци – Вука, син јединац Миланов и супруг Бонин, погинуо 1944. године у рату као партизан – командир '
     'вода', {'year': '1944', 'place': 'Bukovik', 'type': 'poginuo'}),
    (82, 'Радонов', 'Станимир', 'Сретко', 63,
     'Радоновци – Станимир, син Сретков и супруг Канин, погинуо 1944. године у рату као партизан',
     {'year': '1944', 'type': 'poginuo'}),
    (58, 'Качаров', 'Јеленко', '', 63, 'Качарови – Јеленко, супруг Лепин, погинуо у рату као партизан',
     {'type': 'poginuo'}),
    ('r12', 'Стаменковић', 'Ранко', '', 63,
     'Стаменковци – Ранко, син Драге, погинуо на Сремском фронту (основан после 20. X 1944, пробијен 12-14. IV '
     '1945) као војник', {'place': 'Sremskom frontu', 'type': 'poginuo'}),
    (67, 'Оџин', 'Мита', 'Душан', 63, 'Оџинци – Мита, син Душанов, погинуо 1944. године у рату као партизан',
     {'year': '1944', 'type': 'poginuo'}),
    (65, 'Цигански', 'Мира', 'Тане', 63, 'Цигани – Мира, син Танетов, погинуо 1945. године у рату као партизан',
     {'year': '1945', 'type': 'poginuo'}),
    (13, 'Цигански', 'Буле', '', 63, 'Цигани – Буле, Станин супруг, погинуо у рату као партизан',
     {'type': 'poginuo'}),
    (None, 'Јолин', 'Миодраг', 'Микаило', 63,
     'Јолинци – Миодраг, син Микаилов, умро 1945. године од последица рањавања у партизанима',
     {'year': '1945', 'type': 'umro'}),
    (61, 'Чучилов', 'Јова', 'Димитрије', 63,
     'Чучиловци – Јова, син Димитријев, погинуо 1944. године у рату као партизан', {'year': '1944', 'type': 'poginuo'}),
    (81, 'Пенгин', 'Света', 'Лаза', 64, 'Пенгинци – Света, син Лазин, погинуо 1944. године у рату као партизан',
     {'year': '1944', 'type': 'poginuo'}),
    (None, 'Прићанчин', 'Мита', 'Цека', 64,
     'Прићанчини – Мита, син Цеке а супруг Божике, погинуо у рату као партизан', {'type': 'poginuo'}),
    (35, 'Јованов', 'Вука', 'Лиса', 64, 'Јовановци – Вука, син Лисин, погинуо 1944. године у рату као партизан',
     {'year': '1944', 'type': 'poginuo'}),
    (None, 'Ћирков', 'Милан', 'Милутин', 64,
     'Ћирковци – Милан, син Милутинов, супруг Видин, погинуо 1944. године као партизан',
     {'year': '1944', 'type': 'poginuo'}),
    (41, 'Ћирков', 'Вуле', 'Тоза', 64, 'Ћирковци – Вуле, син Тозин, супруг Крсјанин, погинуо 1944. године као партизан',
     {'year': '1944', 'type': 'poginuo'}),
    (74, 'Петков', 'Раде', 'Благоје', 62,
     'Петковци – Раде, син јединац Благојев, несрећно је погинуо као војник 1945. године, при чишћењу оружја',
     {'year': '1945', 'type': 'poginuo'}),
]

# what the prose says of a fallen man beyond his family's entry
MORE = {
    ('Ивин', 'Света'): (111, 'Једини првоборац из Хума ...; газдин син Бранислав Петровић Кременко повео га је са '
                             'собом у партизане у тек основани Озренски одред; погинуо у борби Одреда против 11. '
                             'добровољачког (љотићевског) одреда код сокобањског села Јошаница 27. новембра 1941'),
    ('Стеванов', 'Вука'): (110, 'из прве групе хумских партизана, отишле у партизане у јесен 1943; погинуо у борби '
                                'са четницима на планини Буковик'),
    ('Ћирков', 'Милан'): (105, 'члан наоружане партизанске десетине села, чувао је њено оружје на појати свог оца'),
}

SKOJ = 'Активисти СКОЈ-а села Хума, по сведочењу Лене Муљске, били су: она, Дале и Ружа Дракински, Вица и Ђурђа Тасински, Чеда Бабадинкин'

# the prose's partisans and activists: id, family, given, nick, scan, list, the book's words, role, death, units,
# born in the village
PROSE = [
    (301, 'Прица', 'Данило', '', 106, WAR,
     'комуниста, члан актива НОП-а Удружења геометара и геодета; премеравајући хумски атар од 1937. са женом Надом '
     'формирао актив НОП-а у Хуму; од четничке потере побегао на Каменички вис; политички комесар у Сврљишком '
     'одреду; борци из села Лалинца ступили су у везу са четницима и једне ноћи побили све комунисте на челу са '
     'Данилом Прицом (почетком августа 1942. нестао је Сврљишки одред)', None,
     {'year': '1942', 'type': 'ubijen'}, [], False),
    (302, 'Прица', 'Нада', '', 107, WAR,
     'комуниста, учитељица у хумској школи; у партизане на Каменички вис отишла у мају 1943; на партијској техници '
     'у Хуму и на Каменичком вису, члан Партијског повереништва КПЈ за нишки срез; преживела рат, носилац '
     'Партизанске споменице 1941', None, None, [], False),
    (303, 'Јованов', 'Раца', '', 111, WAR,
     'из прве групе хумских партизана (јесен 1943); пратилац и телохранитељ секретара ОК КПЈ Десимира Јововића '
     'Чиче; борац Озренског одреда, касније 9. бригаде; официр, војну каријеру завршио као потпуковник; умро 2012',
     None, None, [165], True),
    (304, 'Пенгин', 'Добри', '', 111, WAR,
     'из прве групе хумских партизана (јесен 1943); преживео рат, постао официр, завршио Војно училиште у Русији; '
     'ражалован из ЈНА, преживео Голи оток', None, None, [], True),
    (305, 'Муљски', 'Миле', '', 110, WAR,
     'из прве групе хумских партизана (јесен 1943); преживео рат, вратио се у село кожухарском занату; „гневан на '
     'власт ... што је заборављен као борац НОБ-а“', None, None, [], True),
    (401, 'Јованов', 'Коста', 'Деда Коста', 107, ACTIVISTS,
     'члан актива НОП-а; одржавао везе и преносио поруке између нишке партијске и војне организације и Озренског и '
     'Сврљишког одреда; у његовој кући основан НОО села 1943; носилац Партизанске споменице 1941; делегат на првој '
     'скупштини АСНОС-а 1944', 'activist', None, [], True),
    (402, 'Јованов', 'Дража', '', 109, ACTIVISTS,
     'старији син Костин, члан актива НОП-а и КПЈ, партијски повереник за партизанске одреде (Пиротски и Бабички); '
     'са Владом Милојином и Војом Ивином 1942. превео одбегле затворенике нишког логора до Каменичког виса; '
     'Партизанска споменица 1941', 'activist', None, [], True),
    (403, 'Јовановска', 'Перса', '', 109, ACTIVISTS,
     'Дражина жена, члан актива НОП-а; са учитељицом Надом организатор женске групе „позадинских радника“ '
     '(прилози, одећа за борце на Каменичком вису, неговање рањених партизана); Партизанска споменица 1941; члан '
     'КПЈ 1944', 'activist', None, [], True),
    (404, 'Ивин', 'Воја', '', 105, ACTIVISTS,
     'члан актива НОП-а; са Дражом Јовановим и Владом Милојином 1942. превео одбегле затворенике нишког логора до '
     'Каменичког виса', 'activist', None, [], True),
    (405, 'Ивин', 'Живко', '', 105, ACTIVISTS, 'члан актива НОП-а села', 'activist', None, [], True),
    (406, 'Бабадинкин', 'Петроније', '', 105, ACTIVISTS, 'члан актива НОП-а села, помагао Данилу Прици при премеру',
     'activist', None, [], True),
    (407, 'Милојин', 'Влада', '', 109, ACTIVISTS,
     'Владимир (Влада) Милојевић (Милојински), члан актива НОП-а и Извршног одбора илегалног НОО Хум; обављајући '
     'позадинске послове није био борац у јединицама НОБ-а; умро 1952', 'activist', None, [], True),
    (408, 'Јованов', 'Крста', '', 105, ACTIVISTS, 'члан наоружане партизанске десетине села', 'activist', None, [],
     True),
    (409, 'Луткин', 'Драгутин', '', 105, ACTIVISTS, 'члан наоружане партизанске десетине села', 'activist', None, [],
     True),
    (410, 'Муљска', 'Лена', '', 117, ACTIVISTS, SKOJ, 'activist', None, [], True),
    (411, 'Дракинска', 'Дале', '', 117, ACTIVISTS, SKOJ, 'activist', None, [], True),
    (412, 'Дракинска', 'Ружа', '', 117, ACTIVISTS, SKOJ, 'activist', None, [], True),
    (413, 'Тасинска', 'Вица', '', 117, ACTIVISTS, SKOJ, 'activist', None, [], True),
    (414, 'Тасинска', 'Ђурђа', '', 117, ACTIVISTS, SKOJ, 'activist', None, [], True),
    (415, 'Бабадинкин', 'Чеда', '', 117, ACTIVISTS, SKOJ, 'activist', None, [], True),
]


def entry(book, sid, *, last, given, father='', nick='', page, list_title, info, born_in=VILLAGE, death=None,
          survived=False, role=None, units=()):
    death = {k: v for k, v in (death or {}).items() if v}
    e = {'soldier_id': f'{PREFIX}{sid:06d}', 'name': ' '.join(x for x in (last, father, given) if x),
         'last_name': last, 'also': [], 'first_name': given, 'nick': nick, 'fathers_name': father, 'birth_year': '',
         'born_in': born_in, 'death_year': death.get('year', ''), 'survived': survived and not death,
         'units': list(units), 'additional_info': info, 'list': list_title, 'book_title': TITLE,
         'source_url': viewer_url(book, page), 'source_page': page - OFFSET}
    for k, f in (('date', 'death_date'), ('place', 'death_place'), ('type', 'death_type')):
        if death.get(k):
            e[f] = death[k]
    if role:
        e['role'] = role
    return e


def main():
    book = load(BOOK)
    fallen = {}
    for where, *rest in FALLEN_LIST:
        fallen[where if where is not None else (rest[0], rest[1])] = rest
    entries = []
    rows = LIST_1944.splitlines()
    assert len(rows) == 97, len(rows)
    for no, row in enumerate(rows, 1):
        given, second, family, nick = row.split('|')
        printed = ' '.join(x for x in (given, second, family) if x)
        if nick:
            printed = f'{given} — {nick} {family}'.strip() if family else f'{given} — {nick}'
        info = f'{PARTISANS}: {no}. {latin(printed)}'
        page, death, father = (145 if no <= 72 else 146), None, ''
        initial = second[:-1] if second.endswith('.') else ''
        if no in fallen:
            family_f, given_f, father, scan, said, death = fallen[no]
            info += f'. {FALLEN}: {latin(said)}'
        e = entry(book, no, last=latin(family), given=latin(given), father=latin(father or initial), nick=latin(nick),
                  page=page, list_title=PARTISANS, info=info + '.', death=death, survived=False)
        if second and not initial:
            e['name'] = ' '.join(x for x in (latin(family), latin(second), latin(given)) if x)
        entries.append(e)
    rows = RECRUIT_LIST.splitlines()
    assert len(rows) == 17, len(rows)
    for no, row in enumerate(rows, 1):
        last, given, nick = row.split('|')
        printed = f'{last} {given}' + (f' {nick}' if nick and last != 'Стевановић' else '')
        if last == 'Стевановић':
            printed = f'{last} {nick} {given}'
        info = f'{RECRUITS} (novembar 1944): {no}. {latin(printed)}'
        death, father = None, ''
        if f'r{no}' in fallen:
            _, _, father, scan, said, death = fallen[f'r{no}']
            info += f'. {FALLEN}: {latin(said)}'
        entries.append(entry(book, 100 + no, last=latin(last), given=latin(given), father=latin(father),
                             nick=latin(nick), page=146, list_title=RECRUITS, info=info + '.', death=death))
    n = 0
    for (family, given), (_, _, father, scan, said, death) in ((k, v) for k, v in fallen.items() if isinstance(k, tuple)):
        n += 1
        info = f'{FALLEN}: {latin(said)}'
        if (family, given) in MORE:
            info += f'. {WAR}: {latin(MORE[(family, given)][1])}'
        entries.append(entry(book, 200 + n, last=latin(family), given=latin(given), father=latin(father), page=scan,
                             list_title=FALLEN, info=info + '.', death=death))
    for sid, family, given, nick, scan, list_title, said, role, death, units, local in PROSE:
        e = entry(book, sid, last=latin(family), given=latin(given), nick=latin(nick), page=scan,
                  list_title=list_title, info=f'{list_title}: {latin(said)}.', born_in=VILLAGE if local else '',
                  death=death, survived=death is None and role is None, role=role,
                  units=units)
        entries.append(e)
    ids = Counter(e['soldier_id'] for e in entries)
    assert not [i for i, k in ids.items() if k > 1]
    entries.sort(key=lambda e: e['soldier_id'])
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    counts = Counter((e['list'], e.get('role', 'fighter'), 'dead' if e['death_year'] or e.get('death_type') else '')
                     for e in entries)
    print(len(entries), 'entries ->', OUT.name)
    for k, v in sorted(counts.items()):
        print('  ', v, k)
    for e in entries:
        print(f"  {e['soldier_id']} {e['name']} [{e['nick']}] | {e['death_year']} {e.get('death_place', '')} "
              f"{e.get('role', '')} {e['units']} | {e['additional_info'][:110]}")


if __name__ == '__main__':
    main()
