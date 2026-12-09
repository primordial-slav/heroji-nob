"""
*Шеховци, село које нестаје* (Славко Ћурановић, Geografsko društvo Republike Srpske, Banja Luka, knjiga 34; Poreklo
library, doc 00008730), a book across units: most of the village's fighters were in the 7. krajiška brigada (unit 48),
and the book names its men of the brigade's 1st company of the 3rd battalion, each with his father, birth, duty,
when he joined and, for nine, the day and place he fell on the Sutjeska (scans 50-51, book pp. 48-49; book page = scan
page minus 2), in Cyrillic: "2. Бојанић, Томе Стојан, борац 1. чете 3. батаљона, рођен 1926. у Шеховцима, члан
НОБ-а од 1942., погинуо на Брљеву код Мратиња 2. маја 1943. године."

All 14 are in, with the unit. Out: the victims of the Ustaše's terror of 1941 on the plaque of the partisan cemetery at
Gornji Šehovci (scans 46-49).

The list is typed here from the OCR: 'ћ for Ћ ("'ћурановћ").

Output: data-extraction/poreklo/sehovci-entries.json (IDs 9199000001-9199000014, by the list's numbers).
Usage: python data-extraction/parse_sehovci.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from _parser_scaffold import cyrillic_to_latin as latin  # noqa: E402
from poreklo_text import load, viewer_url  # noqa: E402

BOOK = 'sehovci.json'
OUT = HERE / 'poreklo' / 'sehovci-entries.json'
PREFIX = '9199'
OFFSET = 2
TITLE = 'Šehovci, selo koje nestaje'
LIST = 'Iz Šehovaca u Sedmoj krajiškoj brigadi bili su sljedeći borci'
VILLAGE = 'Šehovci, Mrkonjić Grad'
UNIT = 48

# no.|surname|father (genitive)|given|nick|born|born in (blank: Šehovci)|the entry after the name, as printed|scan
ROWS = """\
1|Арежина|Мије|Перо||1926||борац 1. чете 3. батаљона, рођен у Шеховцима 1926., учесник НОБ-а од 1942. године.|50
2|Бојанић|Томе|Стојан||1926||борац 1. чете 3. батаљона, рођен 1926. у Шеховцима, члан НОБ-а од 1942., погинуо на Брљеву код Мратиња 2. маја 1943. године.|50
3|Бошкић|Николе|Димитрије||1913||десетар у 1. чети 3. батаљона, рођен 1913. у Шеховцима. НОБ-а од 1941., крајем рата командир чете.|50
4|Ћурановић|Јове|Душан||1919||десетар у 1. чети 3. батаљона, рођен 1919. у Шеховцима, учесник НОБ-а од 1941. Погинуо на Јаворку код Мратиња, 30. маја 1943. године.|51
5|Ћурановић|Пере|Лако||1924|Gustovara|десетар у 1. чети 3. батаљона, рођен у Густовари 1924., члан НОБ-а од 1941. Погинуо на Зеленгори 10. јуна 1943. године.|51
6|Еремија|Лаке|Милан||1926||борац 1. чете 3. батаљона, рођен 1926. у Шеховцима, у НОБ-у од 1942. Погинуо на Јаворку код Мратиња 2. јуна 1943. године.|51
7|Еремија|Лазара|Никола||1923||борац 1. чете 3. батаљона, рођен 1923. у Шеховцима. У НОБ-у од 1942. Погинуо на Милинкладама код Тјентишта 9. јуна 1943. године.|51
8|Јарић|Раде|Бранко||1919||командир вода у 1. чети 3. батаљона. Рођен 1919. у Шеховцима. У НОБ-у од 1941. године. Погинуо на планини Сињајевини 17. маја 1943. године.|51
9|Каурин|Пере|Драгиња||1924||борац 1. чете 3. батаљона, рођена 1924. у Шеховцима, учесник НОБ-а од 1942. Погинула на Зеленгори 10. маја 1943. године.|51
10|Кудра||Миле||1923||борац 1. чете 3. батаљона, рођен 1923. у Шеховцима, у НОБ-у од 1942. Погинуо на Зеленгори 12. јуна 1943. године.|51
11|Лекић|Пере|Милан||1926||борац 1. чете 3. батаљона, рођен 1926. у Шеховцима. У НОБ-у од 1942. године.|51
12|Пејић|Остоје|Никола||1922||борац 1. чете 3. батаљона, рођен 1922. у Шеховцима, у НОБ-у од 1941. Погинуо код Брљева јужно од Мратиња, 3. јуна 1943. године.|51
13|Сладојевић|Николе|Марко||1927||борац 1. чете 3. батаљона, рођен 1927. у Шеховцима. У НОБ-у од 1942. године.|51
14|Шкрбић|Душана|Симо|Шкрбо|1926||борац 1. чете 3. батаљона, рођен у Шеховцима 1926. У НОБ-у од 1942. године.|51
"""
DEATHS = {2: ('1943-05-02', 'Brljevu'), 4: ('1943-05-30', 'Javorku'), 5: ('1943-06-10', 'Zelengori'),
          6: ('1943-06-02', 'Javorku'), 7: ('1943-06-09', 'Milinkladama'), 8: ('1943-05-17', 'Sinjajevini'),
          9: ('1943-05-10', 'Zelengori'), 10: ('1943-06-12', 'Zelengori'), 12: ('1943-06-03', 'Brljeva')}
SURVIVED = {3}                                  # "крајем рата командир чете"; the others say nothing


def main():
    book = load(BOOK)
    entries = []
    for row in ROWS.strip().split('\n'):
        no, last, father, given, nick, born, born_in, text, scan = row.split('|')
        no, scan = int(no), int(scan)
        head = f'{no}. {last}, {father + " " if father else ""}{given}{" – " + nick if nick else ""}, '
        e = {'soldier_id': f'{PREFIX}{no:06d}', 'name': latin(' '.join(x for x in (last, father, given) if x)),
             'last_name': latin(last), 'also': [], 'first_name': latin(given), 'nick': latin(nick),
             'fathers_name': latin(father), 'birth_year': born,
             'born_in': f'{born_in}, Mrkonjić Grad' if born_in else VILLAGE, 'death_year': '',
             'survived': no in SURVIVED, 'units': [UNIT], 'additional_info': f'{LIST}: {latin(head + text)}',
             'list': LIST, 'book_title': TITLE, 'source_url': viewer_url(book, scan), 'source_page': scan - OFFSET}
        if no in DEATHS:
            date, place = DEATHS[no]
            e.update({'death_year': date[:4], 'death_date': date, 'death_place': place, 'death_type': 'poginuo'})
        entries.append(e)
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, sum(1 for e in entries if e['death_year']), 'fell')


if __name__ == '__main__':
    main()
