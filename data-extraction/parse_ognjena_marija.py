"""
*Огњена Марија Ливањска* (Будо Симоновић; Poreklo library, doc 00010289), a book across units: the Ustaše's slaughter
of the Serbs of Čelebić by Livno at the pit of Bikuša on Ilindan (2 August) 1941. It names those who came out of the pit
alive (scans 93-94, book pp. 89-90; book page = scan page minus 4), each with what became of him, in Cyrillic
ijekavica: "Вујановић Саве Петар (био касније борац и носилац „Споменице 1941”), Вујановић Марка Илија (као борац
погинуо 1943. године), ...".

A mixed list: in are the 21 the book says later fought (borac, oficir, podoficir, nosilac Spomenice 1941, proleter,
the 1. proleterska brigada), as fighters; out the rest, the massacre's survivors, whom the Ustaše caught again or who
died of their wounds, and the group in the photograph of 1944 on scan 93 (they are of the list too).

Typed here from the OCR, which reads the book's italics badly ("Сиоменице" Spomenice, "иоГинуо", "Појинуо" poginuo,
"иролеШер" proleter). Kozomara Rada Lazo "kasnije poginuo kao ... 1943. godine": the word after "kao" cannot be read
from the OCR ("tipa/zezne}?"); the two others of the list who fell in 1943 "kao proleter" make it likely, so he is in,
with the word left out. Vujanović Špira Rajko's death after the war, which the OCR garbles, is cut short.

Output: data-extraction/poreklo/ognjena-marija-entries.json (IDs 9203000001-9203000037 by the place in the list).
Usage: python data-extraction/parse_ognjena_marija.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from poreklo_text import load, viewer_url  # noqa: E402

BOOK = 'ognjena-marija.json'
OUT = HERE / 'poreklo' / 'ognjena-marija-entries.json'
PREFIX = '9203'
OFFSET = 4
TITLE = 'Ognjena Marija Livanjska'
VILLAGE = 'Čelebić, Livno'
LIST = 'Preživjeli iz jame Bikuše iz Čelebića (1941)'

# no. in the list|surname|father (genitive)|given|nick|what the book says of him, as printed|death year|scan
ROWS = """\
1|Vujanović|Save|Petar||bio kasnije borac i nosilac „Spomenice 1941”||93
2|Vujanović|Marka|Ilija||kao borac poginuo 1943. godine|1943|93
3|Vujanović|Vasa|Jovo||nosilac „Spomenice 1941”, oficir||93
4|Vujanović|Vasa|Gajo|Zekan|takođe kasnije bio borac Narodnooslobodilačke vojske||93
5|Vujanović|Špira|Rajko||i on potom bio borac u redovima NOV; poslije Drugog svjetskog rata se oženio Hrvaticom; ipak je dočekao grozomornu smrt ...||93
8|Vujanović|Špire|Simo||kasnije poginuo kao borac NOR-a||94
10|Kozomara|Mitra|Špiro||bio poslije borac i poginuo iste godine od Italijana|1941|94
11|Kozomara|Rada|Lazo||prekinuo žicu i pobjegao prije nego što su ga doveli nad jamu, kasnije poginuo kao [...] 1943. godine|1943|94
12|Milutin|Boža|Pero||bio kasnije borac||94
14|Rosić|Todora|Milan||kasnije borac, nosilac „Spomenice 1941”||94
15|Rosić|Jova|Marko||kasnije borac, poginuo kao proleter 1943. godine|1943|94
16|Crnogorac|Boža|Rade||kasnije borac, oficir||94
17|Crnogorac|Pera|Mijo||bio potom borac, nosilac „Spomenice 1941”||94
19|Crnogorac|Jovana|Sava||bio potom borac||94
20|Crnogorac|Ilije|Luka||pobjegao iznad same jame, kasnije bio borac, oficir, nosilac „Spomenice 1941”||94
21|Crnogorac|Nika|Ilija||kao i Kozomara prekinuo žicu i pobjegao pri sprovođenju prema jami, kasnije borac, oficir, nosilac „Spomenice 1941”||94
23|Crnogorac|Nika|Rajko||poginuo kao borac Prve proleterske brigade||94
29|Erceg|Boža|Đorđe||kasnije poginuo kao proleter 1943. godine|1943|94
31|Erceg|Vase|Mijo||bio kasnije borac||94
34|Radić|Jova|Đorđe||kao borac poginuo 1943. godine|1943|94
37|Radić|Jova|Niko||kasnije bio borac, podoficir||94
"""
UNITS = {23: [1]}


def main():
    book = load(BOOK)
    entries = []
    for row in ROWS.strip().split('\n'):
        no, last, father, given, nick, words, died, scan = row.split('|')
        no, scan = int(no), int(scan)
        name = f'{last} {father} {given}' + (f', zvani {nick}' if nick else '')
        e = {'soldier_id': f'{PREFIX}{no:06d}', 'name': f'{last} {father} {given}', 'last_name': last, 'also': [],
             'first_name': given, 'nick': nick, 'fathers_name': father, 'birth_year': '', 'born_in': VILLAGE,
             'death_year': died, 'survived': False, 'units': UNITS.get(no, []),
             'additional_info': f'{LIST}: {name} ({words})', 'list': LIST, 'book_title': TITLE,
             'source_url': viewer_url(book, scan), 'source_page': scan - OFFSET}
        if 'poginuo' in words:
            e['death_type'] = 'poginuo'
        entries.append(e)
    OUT.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(entries), 'entries ->', OUT.name, sum('death_type' in e for e in entries), 'fell')


if __name__ == '__main__':
    main()
