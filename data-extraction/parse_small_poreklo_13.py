"""
Three books of the Poreklo library that name only a few fighters each, books across units, in one parser:

9202  *80 година од исељавања српских породица из Мађарске у Краљевину СХС: Бата – Путниково 1924–2004* (doc
      00000306): the colony of Serbs from Bata in Hungary by Uzdin (srez Kovačica). Its chapter on the street names
      (scan 115, book p. 111; book page = scan page minus 4): "Пред крај Другог светског рата 1944. године на Сремском
      фронту су из Путникова погинула три борца: Давид Милић, рођен 1925. године, Благоје Радовановић, рођен 1918.
      године и Станко Миловановић, рођен 1925. године." All three in.
9204  *Пантићи: родослов, Брусница на Сави* (Михаило Пантић and Ђорђе Пантић, Biblioteka "Hronika sela", 1998; doc
      00000283): the family of Mala Brusnica by Bosanski Brod. "Учесници у II светском рату у борби против окупатора
      и усташа" (scan 40, book p. 34; book page = scan page minus 6): six men named by their fathers, "1. Игњо, син
      Митров.", and "Сви су били у јединицама Српске војске у отаџбини да би касније прешли у НОВ": they came over to
      us, so they are in (the rule in docs/claude/corrections.md). Of the family's dead (scans 39-40), Rastko and
      Stevo, "погинуо у борби 1945.", under "страдали у усташким логорима и изгинули у борби против усташа", with no
      army named, are references only ('unstated'); the camp victims and Ilija, fallen as a soldier of the JVuO, are
      out.
9205  *Сто година Треће београдске гимназије* (doc 00009053): "Ученици Треће мушке гимназије погинули у
      партизанским редовима у 1942–1943. години били су: Радослав Валчић, ученик осмог разреда гимназије и Ранко
      Крекић, свршени матурант." (scan 96, book p. 94; book page = scan page minus 2). Both in.

Output: data-extraction/poreklo/putnikovo-entries.json, pantici-entries.json and treca-gimnazija-entries.json (IDs
<book>000001-...).
Usage: python data-extraction/parse_small_poreklo_13.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from poreklo_text import load, viewer_url  # noqa: E402

PUTNIKOVO = ('Pred kraj Drugog svetskog rata 1944. godine na Sremskom frontu su iz Putnikova poginula tri borca: David '
             'Milić, rođen 1925. godine, Blagoje Radovanović, rođen 1918. godine i Stanko Milovanović, rođen 1925. '
             'godine.')
PANTICI = 'Učesnici u II svetskom ratu u borbi protiv okupatora i ustaša'
PANTICI_ALL = ('Svi su bili u jedinicama Srpske vojske u otadžbini da bi kasnije prešli u NOV.')
PANTICI_DEAD = 'Članovi roda Pantića stradali u ustaškim logorima i izginuli u borbi protiv ustaša'
TRECA = ('Učenici Treće muške gimnazije poginuli u partizanskim redovima u 1942–1943. godini bili su: Radoslav Valčić, '
         'učenik osmog razreda gimnazije i Ranko Krekić, svršeni maturant.')

# book, page copy, title, book page = scan - offset, rows of (no., surname, father, given, born, born in, list,
# the book's words, death year, scan, extra fields)
BOOKS = [
    ('putnikovo', '9202', 'Bata – Putnikovo 1924–2004', 4, [
        (1, 'Milić', '', 'David', '1925', 'Putnikovo, Kovačica', 'Naziv ulica', PUTNIKOVO, '1944', 115,
         {'death_type': 'poginuo', 'death_place': 'Sremskom frontu'}),
        (2, 'Radovanović', '', 'Blagoje', '1918', 'Putnikovo, Kovačica', 'Naziv ulica', PUTNIKOVO, '1944', 115,
         {'death_type': 'poginuo', 'death_place': 'Sremskom frontu'}),
        (3, 'Milovanović', '', 'Stanko', '1925', 'Putnikovo, Kovačica', 'Naziv ulica', PUTNIKOVO, '1944', 115,
         {'death_type': 'poginuo', 'death_place': 'Sremskom frontu'}),
    ]),
    ('pantici', '9204', 'Pantići: rodoslov, Brusnica na Savi', 6, [
        (1, 'Pantić', 'Mitar', 'Ignjo', '', '', PANTICI, f'1. Ignjo, sin Mitrov. {PANTICI_ALL}', '', 40, {}),
        (2, 'Pantić', 'Mitar', 'Petar', '', '', PANTICI, f'2. Petar, sin Mitrov. {PANTICI_ALL}', '', 40, {}),
        (3, 'Pantić', 'Jovo', 'Petar', '', '', PANTICI, f'3. Petar, sin Jovin. {PANTICI_ALL}', '', 40, {}),
        (4, 'Pantić', 'Kosto', 'Rajko', '', '', PANTICI, f'4. Rajko, sin Kostin. {PANTICI_ALL}', '', 40, {}),
        (5, 'Pantić', 'Sretko', 'Mihailo', '', '', PANTICI, f'5. Mihailo, sin Sretkov. {PANTICI_ALL}', '', 40, {}),
        (6, 'Pantić', 'Stevica', 'Dragutin', '', '', PANTICI, f'6. Dragutin, sin Stevičin. {PANTICI_ALL}', '', 40, {}),
        (101, 'Pantić', 'Sretko', 'Rastko', '1926', '', PANTICI_DEAD, '1. Rastko, sin Sretkov 1926. poginuo u borbi '
         '1945.', '1945', 39, {'death_type': 'poginuo', 'reference_only': 'unstated'}),
        (102, 'Pantić', 'Jovo', 'Stevo', '1926', '', PANTICI_DEAD, '2. Stevo, sin Jovin 1926. poginuo u borbi 1945.',
         '1945', 39, {'death_type': 'poginuo', 'reference_only': 'unstated'}),
    ]),
    ('treca-gimnazija', '9205', 'Sto godina Treće beogradske gimnazije', 2, [
        (1, 'Valčić', '', 'Radoslav', '', '', 'Poginuli u partizanskim redovima', TRECA, '', 96,
         {'death_type': 'poginuo'}),
        (2, 'Krekić', '', 'Ranko', '', '', 'Poginuli u partizanskim redovima', TRECA, '', 96,
         {'death_type': 'poginuo'}),
    ]),
]


def main():
    for name, prefix, title, offset, rows in BOOKS:
        book = load(f'{name}.json')
        entries = []
        for no, last, father, given, born, born_in, list_title, words, died, scan, extra in rows:
            e = {'soldier_id': f'{prefix}{no:06d}', 'name': ' '.join(x for x in (last, father, given) if x),
                 'last_name': last, 'also': [], 'first_name': given, 'nick': '', 'fathers_name': father,
                 'birth_year': born, 'born_in': born_in, 'death_year': died, 'survived': False, 'units': [],
                 'additional_info': f'{list_title}: {words}', 'list': list_title, 'book_title': title,
                 'source_url': viewer_url(book, scan), 'source_page': scan - offset}
            e.update(extra)
            entries.append(e)
        out = HERE / 'poreklo' / f'{name}-entries.json'
        out.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
        print(len(entries), 'entries ->', out.name)


if __name__ == '__main__':
    main()
