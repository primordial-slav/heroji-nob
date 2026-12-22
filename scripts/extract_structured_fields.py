"""
Fill the structured fields shown in the soldier modal from each record's additional_info:
birth_place, ethnicity, occupation, rank, unit_detail, death_type, death_date, death_place.

Only EMPTY fields are filled; values set by corrections (or by hand) are never touched.
Precision over recall: a field is left empty unless the text says it plainly.

The books differ in layout, but share the building blocks:
    Prva proleterska   1925, Trlić, Ub, Srbija, Srbin, muzičar, u NOB od ..., IV bataljon, borac, poginuo 17. 01. 1945, Orolik, Vinkovci
    Prva lička         5. 5. 1927, Božidarevac, Trstenik, zemljoradnik, u NOB od 5. 11. 1944, 1. bataljon
    Druga lička        rođen 1924. u s. Ćuić Krčevina - T. Korenica. Borac 2. bataljona. Poginuo na Udbini 22. 08. 1942. godine
    Ljubljanska        1914, Sanski most, SR Bih, padel 1.11.1944 v Trnovcu, Metlika
    Treća proleterska  desetar 3. desetine, rođen 1920, Radoinja, Nova Varoš, radnik, član KPJ od 1941.
    13. proleterska    1923. Ljubljana. Poginuo 16. IV 1944. u Cvitanovićima kod Jajca.
    2. dalmatinska     11.11. 1923. Mali Iž, Zadar. Hrvat, zemljoradnik. U NOV od 26. 7. 1942. ... Poginuo 20. 5. 1943. na Sutjesci.
    4. splitska        1923, Donji Dolac, Omiš, 3. bat., borac, poginuo 8. 12. 1944, Inkuša, Otrić, Gračac
    Prva vojvođanska   1921, Budisava (Titel), borac, umro u bolnici, mesto smrti: Sombor
    5. kozaračka       borac, rođen 1912, u s. Gornji Usorac, Sanski Most, poginuo 3. decembra 1944, u Erdeviku, Srem
    2. vojvođanska     rođen 1920, Brajići — Boka kotorska, Crnogorac, zemljoradnik, stupio u NOVJ 1944, borac.

Death places are printed in the locative/genitive ("na Sutjesci", "kod Šida"); they are turned into the nominative
("Sutjeska", "Šid") only when that form is a known place (a birthplace or an existing death place in the data).
Otherwise the printed phrase is kept as is.

Usage:
    python scripts/extract_structured_fields.py            # dry run: coverage per brigade + samples
    python scripts/extract_structured_fields.py --apply    # write the brigade JSONs
    python scripts/extract_structured_fields.py --sample 20 --brigade 7
"""
from __future__ import annotations
from safe_write import write_text

import argparse
import difflib
import hashlib
import json
import os
import pickle
import random
import re
import sys
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, str(Path(__file__).parent))
from name_utils import BRIGADE_CONFIGS, OSTALI_CODES  # noqa: E402
from cleanup_text_fields import live_json_files  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


@lru_cache(maxsize=1)
def case_table() -> dict:
    """data-extraction/places/case_forms.json, the forms read against their entries: 'forms' (a case -> its
    nominative) and 'kept' (read and left as printed), which the vote's new endings give way to"""
    try:
        t = json.loads((ROOT / 'data-extraction' / 'places' / 'case_forms.json').read_text(encoding='utf-8'))
    except FileNotFoundError:
        return {'forms': {}, 'kept': set()}
    return {'forms': t.get('forms', {}), 'kept': set(t.get('kept', []))}


FIELDS = ['birth_place', 'ethnicity', 'occupation', 'rank', 'unit_detail', 'death_type', 'death_date', 'death_place', 'party']
# Units whose parser sets the fields itself and whose text is written from them, not printed: Druga proleterska's
# list gives only names under a place and date ("poginuo 1. juna 1943, Tjentište (Sutjeska); ..."), and read again
# its campaign's period would be a death date, "poginuo ili nestao" a death
PARSER_FIELDS = {39, 121, 150, 170, 171, 172, 173}   # Druga proleterska; the pioneer company (its 1990s deaths are no
                                           # falls); the protection battalion (its bases are the unit detail, its
                                           # birth dates read as deaths); the Cankarjev bataljon (its deserters and
                                           # men who fell on the other side); the Kokrški odred (its section
                                           # headings in each entry read as places); the company „Ernest
                                           # Telman“ (accounts of ours from its story, the fields typed with them)
# the books of those units that print a bio all the same, read as any other: the Druga proleterska's Borci Sutjeske
# chapter and its Požega company's dead (2026-10-24: 1,234 records, and the 195 of its own list that merged a Borci
# Sutjeske entry, had gone unread with the unit)
READ_IN_PARSER_UNITS = {'borci-sutjeske-druga-proleterska.pdf', 'pozega-cete.pdf'}


def parser_set(code: int, entry: dict) -> bool:
    """the entry's fields are its parser's, never read from its text"""
    return code in PARSER_FIELDS and (entry.get('pdf_file') or '') not in READ_IN_PARSER_UNITS
# places of death the data held in the locative or misspelt, often enough that the known places' vote picked them
# (2026-10-15): the place they are. fix_place puts a place of death in this form, after "u", "na", "kod" as well.
LOCATIVE_PLACES = {'Manjači': 'Manjača', 'Peći': 'Peć', 'Jajcu': 'Jajce', 'Čačku': 'Čačak', 'Laćarku': 'Laćarak',
                   'Somborn': 'Sombor', 'Somboru': 'Sombor', 'Zadr': 'Zadar', 'Zadru': 'Zadar', 'Sabac': 'Šabac',
                   'Šapcu': 'Šabac', 'Sapcu': 'Šabac', 'Stoca': 'Stolac', 'Sremeka Mitrovica': 'Sremska Mitrovica',
                   'Žumberk': 'Žumberak', 'Žumberku': 'Žumberak',     # (the vote's "na Žumberku" -> Žumberk)
                   'Ibra': 'Ibar', 'Ibru': 'Ibar',
                   # the rivers men drowned in (2026-12-14)
                   'Korane': 'Korana', 'Korani': 'Korana', 'Une': 'Una', 'Uni': 'Una', 'Drave': 'Drava', 'Vrbasa': 'Vrbas',
                   'Vrbasu': 'Vrbas', 'Jezavi': 'Jezava', 'Plitvičkim Jezerima': 'Plitvička jezera',
                   'Plitvičkim jezerima': 'Plitvička jezera',
                   # "kod Pljevalja" stood on 174 cards as the town's name (2026-12-14)
                   'Pljevalja': 'Pljevlja', 'Jajc': 'Jajce', 'Pelješc': 'Pelješac', 'Pelješcu': 'Pelješac'}


def fix_place(value: str) -> str:
    """A place of death with each part that is one of LOCATIVE_PLACES (alone or after its preposition, before a
    bracket) put right: "Manjači, Banja Luka" -> "Manjača, Banja Luka", "u Somborn" -> "Sombor", "na Manjači (Ključ)" ->
    "Manjača (Ključ)"; any other part as it was"""
    out = []
    for part in value.split(','):
        m = re.fullmatch(r'(\s*)(?:(?:u|na|kod)\s+)?([^(),]+?)(\s*\([^)]*\))?(\s*)', part)
        if m and m.group(2) in LOCATIVE_PLACES:
            part = f'{m.group(1)}{LOCATIVE_PLACES[m.group(2)]}{m.group(3) or ""}{m.group(4)}'
        out.append(part)
    return ','.join(out)


# a trade or an abbreviation of one, and the stray words of the bio, which a birthplace read from a list's columns
# can end with ("Konjevrate, Šibenik, ugost.", "Brzi Brod, Niš zemljoradnik", "Ljubuški. radnik u Beogradu")
# (lowercase: a village's name is capitalized, "Gornje Trgovište" is no "trg."; a trade capitalized only after a full
# stop, "SSSR. Zemljoradnik")
TRADE = re.compile(r'(?:zemljo|poljo|građ|ugos|trg\.|ptt|stud|učen|đak|rad(?:nik|nica)|seljak|domać|krojač|stolar|kovač|obuć|'
                   r'činovn|služben|šofer|mehan|bravar|tesar|zidar|pekar|mesar|brijač|težak|ribar|mornar|nadničar|'
                   r'izbegl|izbjegl)\w*\.?')
TRADE_AFTER_STOP = r'(?:Zemljoradnik|Radnik|Radnica|Student|Učenik|Đak|Seljak|Domaćica|Činovnik|Službenik|Trgovac)\b'


def own_name(place: str, s: dict) -> bool:
    """A birthplace that is the man's own name: an entry that opens with it gives the reader its first words ("BELIĆ
    Stevan, ličnost iz ...", "Bajić, Branko; ubijen 1942.", "Markušev Svetislav: komesar ..."). His whole surname first,
    then his given name: a village named after a family alone ("Bajići") stays (2026-12-22)"""
    words = lambda v: re.findall(r'[^\W\d_]+', (v or '').lower())                              # noqa: E731
    last, first, there = words(s.get('last_name')), words(s.get('first_name')), words(place)
    return bool(last and first and there[:len(last)] == last and first[0] in there[len(last):])


def clean_birthplace(value: str) -> str:
    """A birthplace without the words of the bio its reader took along: a trade after the place, after a comma, a
    full stop or a space ("Hvar, ugos.", "Kučevo. student prava", "Crna Trava građevinski radnik"), a word cut at a
    line's end ("zemljo-", "i"), an ethnicity ("Zemun, Nemac"), the stray marks of the scan ("obućar'"); the place
    names' own small words stay ("Šćepan polje", "Bijeli potoci")"""
    # after a whole word's full stop (not an initial's: "V. šušnjar", "G. vrsinje"), the bio's words: "Novi Sad. monter",
    # "SSSR. Zemljoradnik"; not the place's own ("Zapuntel. o. Molat", "Liješta. opština Titograd")
    bio = (r'(?:(?=[a-zčćžšđ])(?:' + TRADE.pattern + r'|borac|živ\w+|rad\w+|izbegl\w*|izbjegl\w*|gimnaz\w*|telefon\w*|'
           r'monter|štriker|voskar|desetar|komandant\w*|zam\.|čl\.|\w+arsk[ia]\b|metalsk\w*|poljoprivredn\w*|učitelj\w*|'
           r'seosk\w*|svršen\w*)|'
           + TRADE_AFTER_STOP + ')')                     # not "-ni", "-ski" at large: "Šempeter v Sav. dolini"
    v = re.sub(r'[\^`*]+', '', value)                                   # the scan's marks, never a name's letters
    v = re.split(r'(?<=[A-Za-zčćžšđČĆŽŠĐ]{3})\.\s+(?=' + bio + ')', v, maxsplit=1)[0]
    # "Niš zemljoradnik", "Crna Trava građevinski radnik"; not "Laj kovač (ili Lazarevac)", "Novo radnik Miloševo"
    v = re.sub(r'\s+(?:' + TRADE.pattern + r')(?:\s+[a-zčćžšđ][\w.-]*)*\s*$', '', v)
    parts = [p.strip(" ^'`*") for p in v.split(',')]                     # the scan's marks first: "Srbin^", "Kozje'"
    while len(parts) > 1:
        last = parts[-1].strip()
        if (not last or TRADE.fullmatch(last.strip(" ^'`*")) or re.match(r'^(?:zemljo|poljo)-', last, re.I)
                or re.fullmatch(r'[a-zčćžšđ]{1,3}\.?', last) or re.search(r'\d', last) or last in ETHNIC
                or re.fullmatch(r'[A-ZČĆŽŠĐ][a-zčćžšđ]{1,3}-\s+\.?\s*[a-zčćžšđ]+', last)               # "Mus- . liman", not "Sin-j"
                or re.match(r'^[a-zčćžšđ]+(?:ačka|ička|ska)\s+brigad', last)):
            parts.pop()
            continue
        break
    out = ', '.join(p.strip() for p in parts).strip(" ,^'`*") if parts else ''
    out = re.sub(r'\)\.$', ')', out)                                    # "Šabac (opština). zemljoradnik"
    out = tidy_birthplace(out)
    norm = lambda s: re.sub(r'\s*,\s*', ',', s.strip())                                    # noqa: E731
    return value if norm(out) == norm(value) else out                 # nothing taken off: as it was, its spacing too


# what a bio says of a man that no birthplace holds: a duty, a unit, the party, the war (2026-10-21: "Borac brigade",
# "Zamjenik (pomoćnik) komesara brigade", "Štab brigade", "Lastovo, MC brigada", "Timok, Bio borac Boljevačkog
# bataljona", "Mitraljeskoj četi Drugog bataljona"); a part that holds one of these words is no place
NOT_PLACE_WORD = re.compile(
    r'\b(?:borac|borca|boraca|brigad\w*|bataljon\w*|bat\.|odred\w*|čet[aei]|štab\w*|stab(?:a|u)?|divizij\w*|'
    r'komandir\w*|komandant\w*|komesar(?:a|i|u|om|ka)?|zam(?:j)?enik\w*|pomoćnik\w*|vodnik\w*|desetar\w*|delegat\w*|kurir\w*|'
    r'bolničar\w*|puškomitraljez\w*|mitraljez\w*|član\w*|čl\.|(?-i:SKOJ\w*|KPJ|NOB\w*|NOV|NOVJ|NOR|NOO)|poginu\w*|'
    r'politički|političk[aoi]|obavje?štajn\w*|obaveštajn\w*|odbornik\w*|sekretar\w*|referent\w*|intendant\w*|'
    r'oficir\w*|podoficir\w*|udarn\w*\s+grup\w*|partizansk\w*\s+odred\w*|[ŠS]pansk(?:i|a|og|ih)|bio\s+(?:je|u)|'
    r'bila\s+je|učesnik\w*|pripadnik\w*|pokret\w*|simpatizer\w*|kandidat\w*|aktivist\w*|revolucionar\w*|'
    r'primljen\w*|do\s+rata|clan|(?-i:KPO|ZPO|BPC|GDO|NOO|KP))\b', re.I)
# the same words where a bio's sentence runs on after the place without a comma: "Split borac", "Sombor desetar",
# "Bečej politički delegat", "Sukošana poginuo", "Turčinovcu, Virovitica, Hrvat član Skoja", "Hrvat čl. SKOJ-a"
# (lowercase only: a village's own words are capitalized)
NOT_PLACE_TAIL = re.compile(
    r'\s+(?:(?:Srbin|Srpkinja|Hrvat|Hrvatica|Crnogorac|Crnogorka|Musliman|Muslimanka|Slovenac|Slovenka|Jevrejin|'
    r'Mađar|Slovak)\s+)?(?:borac|desetar|politički|polit\.?|član|čl\.?|poginu\w*|umro|umrla|vodnik|komandir\w*|'
    r'delegat\w*|kurir|bolničar\w*|puškomitraljezac|mitraljezac|komesar\w*|[tf]\s+v\s+NOV|u\s+NOB|'
    r'(?:\w+(?:ski|čki|čkn)\s+)?pomoćnik)(?!\w).*$')
# a Yugoslav republic or province named after the place (the books of the 1970s and 80s): "Krasica, Bakar, SR
# Hrvatska", "Vreli, SO Istok, SAP Kosovo", "S. Brodac, Bijeljina, SRBiH"; a foreign state keeps its name without
# the abbreviation ("Sokolovca (SR Rumunija)" -> "(Rumunija)")
YU_REPUBLIC = re.compile(r'^(?-i:SR|SAP)\s*-?\s*(?:Hrvatsk\w*|Srbij\w*|Sloveni\w*|Bosn\w*(?:\s+i\s+Hercegovin\w*)?|BiH|'
                         r'Crn\w*\s+Gor\w*|Črn\w*\s+gor\w*|Makedonij\w*|Kosov\w*|Vojvodin\w*|SG)\.?$|'
                         r'^(?-i:SRBiH|SRBIH|SRS|SRH|SRCG|SRM|SFRJ)\.?(?:\s+\S+)?$|^Jugoslo?ven\w*(?:\s+\w+\s+porekla)?$|'
                         r'^Jevrej\w*$', re.I)
UNCLEAR_WORD = {'otac', 'ob', 'ili', 'vodni', 'pravoslavni', 'poljoprivredni', 'pol', 'iz', 'sa', 'živeo', 'nije', 'roćen',
                'rođen', 'roden', 'zvani', 'zvana', 'rod', 'udata', 'udana', 'kod', 'u', 'na', 'd'}


DASH_PREPOSITIONS = {'u', 'na', 'kod', 'iz', 'pri', 'v', 'od', 'do', 'za', 'sa', 's', 'pod', 'nad', 'blizu'}
DASH_NAMES = {'Kotor', 'Herceg', 'Skender', 'Ivanić', 'Mrkonjić'}


def dash_as(text: str, m: re.Match) -> str:
    """What an em dash between two words of a bio stands for: a comma between a village and its municipality
    ("Kostel Bregu—Pregrada"), nothing after a preposition ("u — Staniseljićima"), a hyphen in a town's name
    ("Kotor—Varoš", "Herceg—Novi")"""
    before = re.search(r'(\S+)$', text[:m.start()])
    word = before.group(1) if before else ''
    if word.lower() in DASH_PREPOSITIONS:
        return ' '
    if word in DASH_NAMES:
        return '-'
    return ', '


def tidy_birthplace(value: str) -> str:
    """A birthplace without what an older reading left in it (2026-10-21): the parts that name a duty, a unit or the
    party (NOT_PLACE_WORD; nothing left of them: no birthplace), the bio's words run on after the place
    (NOT_PLACE_TAIL), a Yugoslav republic after it (YU_REPUBLIC), "s." for selo before it, a woman's maiden or married
    name before it ("rod. Fiamengo, Komiža" -> "Komiža"), an unclosed bracket ("Varna (", "Trnjanama (verovatno,
    Aleksinac") and a first letter the scan set small ("črna pri Stahovici" -> "Črna pri Stahovici"); a dash between a
    village and its municipality is read as a comma in the text (dash_as)"""
    v = value.strip()
    if not v:
        return v
    v = re.sub(r'^(?:rod\.|rođ\.|rođena|udata|udana|ud\.)\s+[A-ZČĆŽŠĐ][\w-]+,\s*(?=[A-ZČĆŽŠĐ])', '', v)
    v = re.sub(r'^s\.\s+(?=[A-ZČĆŽŠĐ])', '', v)                                  # "s. Jalovik, Šabac": selo
    v = re.sub(r'\s+-\s*(?=,|$)', '', v)                                          # "Lozovik -, Svetozarevo"
    # an unclosed bracket: the book's doubt ("(verovatno, Aleksinac" is the municipality), the rest of a note, or a
    # bracket the scan made of nothing ("Varna (", "(Italijan")
    if v.count('(') > v.count(')'):
        v = re.sub(r'\s*\((?:verovatno|vjerovatno|možda),\s*', ', ', v, count=1)
        v = re.sub(r'\s*\((?:verovatno|vjerovatno|možda|ili|podr|tadašnja|danas)\b[^)]*$', '', v)
        v = re.sub(r'\s*\(\s*$', '', v)
        if v.startswith('(') and ')' not in v:
            v = v[1:]
    if v.count(')') > v.count('(') and v.endswith(')'):
        v = v[:-1].rstrip()                                                        # "Jabuka, Pančevo)"
    v = re.sub(r'\s*\([^()]*\)', lambda m: '' if NOT_PLACE_WORD.search(m.group(0)) else m.group(0), v)  # "(vodnik)"
    v = re.sub(r',?\s+(?-i:SR|SAP)\s*-?\s*(?:Hrvatsk\w*|Srbij\w*|Sloveni\w*|Bosn\w*(?:\s+i\s+Hercegovin\w*)?|BiH|'
               r'Crn\w*\s+Gor\w*|Makedonij\w*|Kosov\w*|Vojvodin\w*)$', '', v)         # "Gornji Brežević SR Srbija"
    v = re.sub(r'(?<=[a-zčćžšđ]{3})\.$', '', v)                                    # "Krnule, Mionica. u NOB"
    parts = [p.strip() for p in v.split(',')]
    parts = [re.sub(r'^SO\s+(?=[A-ZČĆŽŠĐ])', '', p) for p in parts]               # "SO Istok": its općina
    parts = [re.sub(r'\b(?:SR|NR|SFR)\s+(?=[A-ZČĆŽŠĐ][a-zčćžšđ]+\)?$)', '', p)     # "(SR Rumunija)", "SR Mađarska"
             if not YU_REPUBLIC.match(p) else p for p in parts]
    # a part that names a duty or a unit ends the place ("Lukovo, Svrljig . Borac brigade": its sentence too)
    keep = []
    for p in parts:
        stop = next((m.start() for m in re.finditer(r'(?<=[a-zčćžšđ]{2})\s*\.\s+', p)
                     if NOT_PLACE_WORD.search(p[m.end():])), None)
        p = p[:stop].strip() if stop is not None else p
        if not p or YU_REPUBLIC.match(p) or (p in ETHNIC and (keep or p not in ('Grk', 'Rom'))):
            continue                    # "Musliman, Travnik"; not the village Grk ("Grk, Sremska Mitrovica")
        tail = NOT_PLACE_TAIL.search(p)
        if tail:
            p = p[:tail.start()].strip()
            if (p and p not in ETHNIC and not NOT_PLACE_WORD.search(p) and p not in ('Bio', 'Bila', 'Kao', 'Je')
                    and not re.fullmatch(r'[A-ZČĆŽŠĐ][a-zčćžšđ]{0,3}\.', p)):
                keep.append(p)          # "Split borac"; not "Ml." of "Ml. vodnik-komandir voda"
            break
        if NOT_PLACE_WORD.search(p):
            break
        keep.append(p)
    v = ', '.join(keep)
    if re.match(r'^[a-zčćžšđ]', v):
        first = re.match(r'^[a-zčćžšđ]+', v).group(0)
        if first in UNCLEAR_WORD or (len(first) < 3 and not v[len(first):].startswith('.')) or re.search(r'\d|[^\w\s,.()\'’-]', v):
            return ''                                       # "ob.", "otac", "politički", "nije imao ni 16. godina."
        v = v[0].upper() + v[1:]
    return v.strip(' ,')


# names-only lists of the fallen, books across units whose men without a record are in Ostali borci (122): "Deseta
# krajiška udarna brigada, Đeletovci: Dušan Ačić, vodnik." gives no birthplace; the duty after a name is read, and
# build_ostali_borci.py sets the death from the entry's own fields
NAME_LISTS = {'u-rovovima-srema-poginuli.pdf', 'sremski-front-poginuli.pdf', 'bitka-kod-oborova-poginuli.pdf',
              'vis-spomenica-1941.pdf', 'vis-zrtve-nob.pdf', 'moslavina-spomenica-1941.pdf',
              'krapina-uspomene-nob-u-kamenu.pdf', 'zagreb-spomenici-revolucije.pdf'}
# a unit's roster by its sub-units, a duty and a name a line ("Komanda pozadine: sekretar intendanta"): the heading is
# the sub-unit and the duty the rank; nothing else is read (the heading is no birthplace)
ROSTERS = {'1-bokeljska-spisak.pdf'}
# the 1964 census of the war's dead (the Museum of Genocide Victims' PDFs): its entries' fields are the census's columns
CENSUS = 'muzejgenocida.rs/'
# Borci Sutjeske prints the duty at the battle, then "krajem rata ..." the duty at the war's end: the first is the rank
DUTY_BEFORE_WAR_END = set(range(40, 50))
U, L = 'A-ZČĆŽŠĐ', 'a-zčćžšđ'

MONTHS = ('januara|februara|marta|aprila|maja|juna|jula|avgusta|augusta|septembra|oktobra|novembra|decembra|'
          'siječnja|veljače|ožujka|travnja|svibnja|lipnja|srpnja|kolovoza|rujna|listopada|studenoga?|prosinca|'
          'januarja|februarja|marca|junija|julija|'                         # the Slovene books' ("padel 12. marca 1944")
          'januar|februar|mart|april|maj|jun|jul|avgust|august|septembar|oktobar|novembar|decembar|jeseni|proleća|leta|zime|proljeća|ljeta')
YEAR = r'(?:18|19)\d\d'
DATE = (rf'(?:(?:\d{{1,2}}|00)\.\s?(?:\d{{1,2}}|[IVX]{{1,4}})\.?\s?{YEAR}'      # 17. 01. 1945 / 1.11.1944 / 16. IV 1944
        rf'|\d{{1,2}}\.?\s?(?:{MONTHS})\s{YEAR}'                              # 3. decembra 1944 / 4 januara 1945
        rf'|(?:(?:krajem|početkom|sredinom|polovinom|koncem|tokom|u toku|u)\s)?(?:{MONTHS})\s(?:mj?esec[au]\s)?{YEAR}'   # aprila 1945
        rf'|(?:(?:(?<![a-zčćžšđ])|(?<=\bu))(?:krajem|početkom|sredinom|polovinom|koncem|tokom|u toku|[Pp]roljeće|[Pp]roleće|[Ll]jeto|[Ll]eto|[Jj]esen|[Zz]ima)\s)?{YEAR})'
        rf'(?:\.?\s*god(?:ine|\.))?')
DATE_RE = re.compile(DATE)
MONTH_SET = set(MONTHS.split('|'))
MONTH_WORDS = sorted(w for w in MONTH_SET if len(w) >= 5 and w not in ('jeseni', 'proleća', 'proljeća', 'ljeta'))
BIRTH_DATE_RE = re.compile(rf'^(?:[Rr]ođen[a]?\s+(?:je\s+)?)?(?:{DATE}|[\s.,]*\.\.[\s.]*)[.,]?\s*')

DEATH_KW = {
    'poginuo': 'poginuo', 'poginula': 'poginuo', 'padel': 'poginuo', 'padla': 'poginuo', 'pal': 'poginuo',
    'umro': 'umro', 'umrla': 'umro', 'umrl': 'umro', 'preminuo': 'umro', 'podlegao': 'umro', 'podlegla': 'umro',
    'nestao': 'nestao', 'nestala': 'nestao',
    # "utopio se u Savi aprila 1945", "udavio se u Drimu 24. IV 1945", "smrznuo se na maršu" (2026-12-14, board 94): the
    # kind the units' parsers give it; after the war it is "umro" (death)
    'utopio': 'poginuo', 'utopila': 'poginuo', 'udavio': 'poginuo', 'udavila': 'poginuo',
    'smrznuo se': 'poginuo', 'smrznula se': 'poginuo', 'podlegel': 'umro',
    'streljan': 'streljan', 'streljana': 'streljan', 'strijeljan': 'streljan', 'strijeljana': 'streljan', 'ustreljen': 'streljan',
    'ubijen': 'ubijen', 'ubijena': 'ubijen', 'zaklan': 'ubijen', 'zaklana': 'ubijen',
    'obješen': 'ubijen', 'obješena': 'ubijen', 'obešen': 'ubijen', 'obešena': 'ubijen', 'ubit': 'ubijen', 'ubita': 'ubijen',
}
# the Slovene lists' missing ("pogrešan od 20. julija 1944", "(pogrešan 14.2. 1945)", "pogrešan na pohodu"), as their
# parsers set them; not the Serbo-Croatian "pogrešan podatak"
MISSING = r'pogrešana?(?=\s*(?:od|na|pri|v|ob|kot|leta|\d|[),.;]|$))'
DEATH_RE = re.compile(r'\b(' + '|'.join(DEATH_KW) + rf')\b|\b({MISSING})', re.I)
# the scan's slips in the verb itself, which hid the whole death (board 94): "poginuc kod Klisa", "pogi nuo na Braču", "pog
# nuo", "poginuou Šolti", "poginu« 17. 12. 1944", "po-ginuo"; "poginu 4. 6. 1943" is the aorist
#  (a whole "poginuo" stays as printed, its capital and all: the sentences and "Nestao (poginuo)" are told by them)
VERB_SLIPS = ((re.compile(r'\b(p)oginu-\s?la\b', re.I), r'\1oginula'),
              (re.compile(r'\b(p)oginuou\s*(?=\w)', re.I), r'\1oginuo u '),
              (re.compile(r'\b(p)oginuoje\b', re.I), r'\1oginuo je'),
              (re.compile(r'\b(p)o(?:\.\sginuo|ginuto(?=\s\d))\b', re.I), r'\1oginuo'),             # "Po. ginuo marta 1945"
              (re.compile(r'\b(p)oginuob\.\s*(?=\d|[a-z])', re.I), r'\1oginuo 6. '),       # "poginuob. 4. 1945": a 6
              (re.compile(r'\b(p)(?:(?!oginuo)ogi\s?nu[oc]|og\s?nu[oc]|o[ -]ginuo|oginu(?:c|oo|ö)?(?![\w])|oginu0(?=\W|\d)|oginuo(?=[«*\'"„^\d]|i\b)i?)'
                          r'[«*\'"„(^]*\s*', re.I), r'\1oginuo '),
              # "pognnuo 5. aprila 1945", "poganuo", "pogpnuo", "pogiginuo", "pogi nula" (the 4., 18. and 21. srpska's scans)
              (re.compile(r'\b(p)og(?!inu[ol])(?:\w{0,4}|i?\w? )nuo(?=\W|\d|$)\s*', re.I), r'\1oginuo '),
              (re.compile(r'\b(p)og(?!inu[ol])(?:\w{0,4}|i?\w? )nula(?=\W|\d|$)\s*', re.I), r'\1oginula '),
              # "Do sada vođen kao da se utopio u Savi ... U stvari preplivao Savu, zarobljen od ustaša i ubijen"
              (re.compile(r'\bkao da (?:se |je )?(?:utopio|poginuo|nestao)\b[^;]*?(?=(?-i:\.\s*[A-ZČĆŽŠĐ])|;|$)', re.I), ' '))
# a relative's death told in the man's entry, no death of his: "Jedan je brat poginuo", "Sestra Stana poginula mu je u lipnju
# 1943", "brata koji je kao partizan poginuo 1942", "sin Danilo poginuo je jula 1943" (2026-11-04). Not a duty ("medicinska
# sestra poginula"), the brigade "Braća Radić", nor a man described so with a comma before his death ("sin Videna ..., poginuo")
KIN_DEATH_RE = re.compile(
    r'(?<!medicinska\s)(?<!bolnička\s)(?<!med\.\s)\b(?:[Bb]rat|[Bb]rata|[Bb]raća(?!\s+Radi)|[Ss]estra|[Ss]estru|[Oo]tac|[Oo]ca|[Ss]in|[Ss]ina'
    r'|[Ss]inovi|[Kk]ći|[Kk]ćer|[Kk]ćerka|[Mm]ajka|[Mm]ajku|[Mm]už|[Mm]uža)\b'
    r'[^.;,]{0,40}?\b(?:poginu\w+|str[ie]+ljan\w*|ubijen\w*|umr[oli]\w*|nesta[oli]\w*|utopi[ol]\w*|udavi[ol]\w*)\b[^.;]*')
# the same told after the name: "njen muž Miljenko-Brico, koji je također poginuo u V ofanzivi", "(žena sveštenika Jovana
# Miodragovića, koji je poginuo u Miljevini)": two women stood as fallen (2026-12-14). Not "sin Petra, koji je": that may be he
KIN_WHO_RE = re.compile(
    r'\b(?:muž|brat|otac|majka|sestr[aeu]|žena\s+\w+)\b[^.;]{0,70}?\bkoj[iae]\s+(?:je|su)\s+(?:\w+\s+){0,3}?'
    r'(?:poginu\w+|str[ie]+ljan\w*|ubijen\w*|umr[oli]\w*|nesta[oli]\w*)\b[^.;]*', re.I)
# a death told in the active voice, the soldier its object: "strijeljali ga Nijemci u Užicu", "uhvatili ga četnici i
# zaklali", "koji su ga streljali kod VTZ u Čačku", "ubili su je ustaše" (not "ubio je": he did the killing)
_ACTIVE_VERB = r'(?:streljal|strijeljal|ubil|zaklal|objesil|obesil|zaklao|ubio)[a-z]*'
# (2026-11-04) "streljali je četnici", "zaklali je": the plural's "je" is the woman; "Zaklao ga ustaša": one man, not "ubio je"
ACTIVE_DEATH_RE = re.compile(rf'\b(?:(?:ga|ju|su\s+je)\s+(?:[\w-]+\s+){{0,3}}?(?P<v1>{_ACTIVE_VERB})'
                             rf'|(?P<v2>{_ACTIVE_VERB})\s+(?:su\s+)?(?:ga|ju)\b'
                             rf'|(?P<v3>{_ACTIVE_VERB})\s+su\s+je\b|(?P<v4>(?:streljal|strijeljal|ubil|zaklal|objesil|obesil)i)\s+je\b)', re.I)
# the same with the capture told first: "zarobili ga četnici i poslije zvjerskog mučenja ubili u Makovištu", "uhvatili je
# četnici u Bogatiću i zaklali", "zarobili ga Nijemci kao ranjenika i strijeljali na Palisadu" (2026-12-14, board 94: 50 fallen
# of the Užički and Dragačevski lists without a death on their cards). Within one sentence (a figure's full stop ends
# none), with no one else's death ("ubili mu brata") between
_CAPTURED = r'(?:uhvatil|zarobil|pronašl|otkril|mučil|napal|uhapsil|ranil|izdal|odvel)i'
CAPTURED_THEN_RE = re.compile(
    rf'\b(?:{_CAPTURED}\s+(?:su\s+)?(?:ga|je|ju)|(?:ga|ju|su\s+je)\s+{_CAPTURED})\b'
    r'(?P<mid>(?:[^.;]|(?<=\d)\.){0,140}?)'
    r'(?:\bi|\bpa|\bte|\bzatim|,)\s+(?P<how>(?:[^.;,](?!\b(?:mu|joj|im)\b)){0,45}?)\b'
    r'(?P<v5>(?:streljal|strijeljal|ubil|zaklal|objesil|obesil)i)\b(?!\s+(?:mu|joj|im|još)\b)', re.I)
ACTIVE_KIND = {'streljal': 'streljan', 'strijeljal': 'streljan', 'ubil': 'ubijen', 'zaklal': 'ubijen', 'objesil': 'ubijen',
               'obesil': 'ubijen', 'zaklao': 'ubijen', 'ubio': 'ubijen'}
# who did it, after the verb: "strijeljali ga Nijemci na Banjici", "ubili su ga bugarski vojnici kod Vlasotinca"
_AGENT = (r'(?:Nijemci|Nije\.mci|Nemci|Njemci|Nijemac|Nemac|četnici|ustaše|ustaša|Bugari|Talijani|Italijani|Mađari|domobrani|Švabe|'
          r'ljotićevci|Ljotićevci|nedićevci|Nedićevci|žandari|žandarmi|SS-ovci|esesovci|okupatori|fašisti|balisti|legionari|'
          r'Čerkezi|Arnauti|zelenokadrovci|(?:njemačk|nemačk|bugarsk|talijansk|italijansk|mađarsk|ustašk|četničk|domobransk)\w*'
          r'\s+(?:vojnici|vojska|patrola|jedinice|stražari|žandari))')
AGENT_RE = re.compile(rf'^\s*,?\s*{_AGENT}(?:\s+(?:DM|Draže\s+Mihailovića))?(?:\s+i\s+{_AGENT})?\b')
# A day of the war printed right before the death verb, nothing between but a comma, a full stop or "godine": "1. 4.
# 1943. nestao sa položaja", "4. 4. 1945, Umro u Glavnoj voj. bolnici", "27. X. 1944 umrla"; read only where no date
# follows the verb (2026-10-28, from the 05 session's list). Never one that belongs to another event in its stretch
# of text, back to the comma, semicolon or date before it ("ranjen 6. 3. 1944, umro", "uhvaćen 27. 12. 1941, streljan",
# "u NOB od 9. 9. 1943. Poginuo", "rođen 4. 4. 1925, poginuo"), the end of a range ("2.07—12.10.1944. Umro"), or a
# death after the war ("20.10.1944, umro posle rata")
PRE_DATE_RE = re.compile(rf'(?<![\d.—–-])(\d{{1,2}}\.\s?(?:\d{{1,2}}|[IVX]{{1,4}})\.?\s?194[1-5]|\d{{1,2}}\.?\s?(?:{MONTHS})\s194[1-5])'
                         r'\.?\s*,?\s*(?:god(?:ine|\.)\s*)?$')
# another event the date may belong to, in its stretch back to the comma, semicolon or date before it
OTHER_EVENT_RE = re.compile(r'\b(?:(?:ranjen|ranjav|uhvać|uhvat|uhapš|uhaps|osuđ|osudi|zarobl|zarobi|internir|odveden|odvel|'
                            r'deportov|demobil|upućen|prebačen|rođen|roden|stupi|doša|došl|preša|prešl|ujet|aretir|zaprt|'
                            r'obole|razbole)\w*|rođ\.|rod\.|od|do|'
                            r'u\s+NO[BV]\w*)(?![\w])', re.I)
# a wound, an arrest or a capture anywhere in the sentence: "Ranjen kod Suvog Dola, kod Blaca, 16. juna 1944", unless
# the date starts a clause of its own ("Interniran novembra 1943. ... i 19. januara 1944. streljan", "prenesen u
# bolnicu u Valjevu, gde je 25. novembra 1944. podlegao ranama")
WOUND_OR_ARREST_RE = re.compile(r'\b(?:ranjen|ranjav|uhvać|uhvat|uhapš|uhaps|zarobl|zarobi|internir|osuđ|osudi|odveden|odvel|'
                                r'ujet|aretir|zaprt|obole|razbole)\w*',
                                re.I)
CLAUSE_OPENER_RE = re.compile(r'(?:\b(?:i|in|a|te|pa)|\b(?:gde|gdje|kada|kad|koji|koja)(?:\s+je)?|\bje\s+bil[ao]?)\s*$', re.I)


def before_verb_date(before: str, after: str) -> str | None:
    """before: the text up to the death verb; after: the text after it"""
    m = PRE_DATE_RE.search(before)
    if not m or re.match(r'\s*\(?(?:posle|poslije|nakon|po)\s+(?:rata|oslobođenja|osvoboditvi|vojni)', after, re.I):
        return None
    lead = before[:m.start()]
    if re.search(r'\bizmeđu\b', lead[-45:]):
        return None                                     # "između 11. XII 1944. i 8. I 1945. umro": a span, not a day
    if CLAUSE_OPENER_RE.search(lead):
        return m.group(1).strip()                       # "ujet in 17. decembra 1944 ustreljen": a clause of its own
    dates = max((d.end() for d in DATE_RE.finditer(lead)), default=-1)
    cut = max(lead.rfind(','), lead.rfind(';'), dates)
    if OTHER_EVENT_RE.search(lead[cut + 1:]):
        return None
    sentence = max(lead.rfind(';') + 1, max((s.end() for s in re.finditer(rf'\.\s+(?=[{U}])', lead)), default=0))
    if WOUND_OR_ARREST_RE.search(lead[sentence:]):
        return None
    return m.group(1).strip()
# the enemy a battle was fought against, beside its place: "u borbi protiv Nijemaca i ustaša kod Garevca", "u borbi s
# Nijemcima na Mikuljači", "protiv albanskih balista"
_ENEMY = (r'(?:Nijem|Njem|Nem|četni|ustaš|domobran|Talijan|Italijan|Bugar|Mađar|neprijatelj|okupator|balist|SS|esesov|Čerkez|'
          r'Švab|fašist|legionar|ljotić|Ljotić|nedić|Nedić|žandar|Arnaut|zelenokadrov|kvisling|Kozak|Vlasov|albansk|'
          r'njemačk|nemačk|ustašk|četničk|bugarsk|talijansk|italijansk|mađarsk|domobransk|neprijateljsk|fašističk)[\w-]*')
# whose men they were: "četnici DM", "protiv četnika Draže Mihailovića"
_LEADER = r'(?:\s+(?:DM|D\.\s?M\.|Draže\s+Mihailovića|Draže|Ljotića|Nedića|Pavelića))?'
ENEMY_RE = re.compile(rf'\b(?:protivu?|sa?|od)\s+{_ENEMY}{_LEADER}(?:(?:\s*,\s*|\s+i\s+|\s+)(?:{_ENEMY}){_LEADER})*')
# a battle, an attack, a crossing named before its place: "u bici na Sutjesci", "u bici za ranjenike na Neretvi", "u
# borbama kod Bijeljine", "pri napadu na Kotor Varoš", "pri prelasku preko Drave", "u toku bitke na Neretvi"
BATTLE_RE = re.compile(r'\b(?:u\s+(?:bici|bitci|bitki|borbama|jednoj\s+od\s+borbi(?:\s+brigade)?|okršaju|sukobu|zasjedi|zasedi|pokretu|'
                       r'toku\s+(?:bitke|borbi|borbe))(?:\s+za\s+ranjenike)?|(?:pri|prilikom)\s+(?:napadu|napada|prelasku|'
                       r'prelaska|proboju|proboja|povlačenju|povlačenja)|na\s+položaju|na\s+položajima)\b\s*', re.I)


# two villages' lists of their fallen that print only the years or the month beside the name, the heading saying the rest
# (2026-12-14, 40 men without a death on their cards): "Poginuli borci, Piskavica: Bukša Đure Milutin (1915–1944), borac 11.
# krajiške brigade", "Poginuli Srbi iz Duvna u NOR-u 1941–1945, Baljci: 85. Ćevap Stevana Đorđe, 1903, 04—1943. Piva borac 5. ..."
FALLEN_LIST_RE = re.compile(
    r'^Poginuli borci, [^:]+: [^(;]+\(1[89]\d\d\s*[–—-]\s*(?P<died>194[1-5])\), borac\b'
    r'|^Poginuli Srbi iz Duvna[^:]*: (?:\d+\. )?[^,]+, 1[89]\d\d, (?:(?P<month>0\d|1[0-2])\s?[–—.-]\s?)?(?P<year>194[1-5])[.,]?\s*(?P<place>.*?)\s+borac\b')
MONTH_SLIPS = {'juno': 'juna', 'novemb': 'novembra', 'febmara': 'februara', 'maria': 'marta'}


# A man who took his own life (board 100, 2026-12-14: 50 cards had no death, a score more the census's): "izvršio samoubistvo",
# "ubio se", "sam se ubio", "se je sam ustrelil"; an attempt is none ("pokušao izvršiti", "u nameri da izvrši")
SELF_KILLED_RE = re.compile(
    r'\bi[sz]t?vrši(?:o|la)\s+(?:je\s+)?(?P<mid>(?:19\d\d\.?\s+)?)samou\w+'
    r'|\b(?:(?:sam|sama|nehotice|nehotično|slučajno)\s+)?se\s+(?:je\s+)?(?:(?:sam|sama|nehotice|slučajno)\s+)?(?:ubi(?:o|la)|ustreli?la?)\b(?!\s+(?:ga|je|ju)\b)'
    r'|\bubi(?:o|la)\s+(?:je\s+)?se\b(?:\s+(?:slučajno|nehotice))?', re.I)
# so as not to be taken alive, hunted, wounded, or by accident: the books' "poginuo"; in prison, ill, or in despair: "umro"
_NOT_TAKEN = re.compile(r'\bda\s[^.;]{0,60}?\bruk[eu]\b|\buruke\b|\bopkol|zarobljavanj|predavši|došli da ga|otkri(?:li|ven|vanj)|bezizlazn|nehoti|slučaj', re.I)
_IN_DESPAIR = re.compile(r'depresi|rastrojst|obol[ei]|razbol|\btifus|mučen|\bzatvor|\blogor|nepoznatih razloga', re.I)
_HUNTED = re.compile(r'ranjen|ranjav|ranil|\bruke\b|četni|ustaš|N[ij]*em[ac]|neprijat|teror|proganjan|proboj|borb|žandar|mađar|bugar|[Ii]talijan', re.I)
# "da ne bi živ pao u ruke neprijatelju 8-IV-1944 u Kavadaru", "da ne padne ustašama u ruke u Rastoci": out of the way of the
# day and the place after it; so the weapon, a commissar's duty, the terror that drove him
_LEST_RE = re.compile(r'\s*,?\s*\bda\s+(?:[^\s.;,\d]+\s+){1,7}?(?:u\s?ruke|[^\s.;,\d]+(?:ke|ve)\s+ruke)\b(?:\s+(?:n\w*p\w*ij\w*|gestapo\w*|(?:agent\w*\s+)?Specijaln\w+\s+polici\w+|'
                      r'N[ij]*emcima|N[ij]*emaca|četnicima|ustašama|fašistima|nedićevcima))?\s*,?', re.I)
_SELF_HOW_RE = re.compile(r'\s*,?\s*\b(?:(?:ručnom\s+)?bombom|trovanjem|v[j]?ešanjem|iz\s+puške|kao\s+teški\s+ranjenik(?:\s+na\s+nosilima)?|obol[ij]\w*\s+od\s+tifusa|'
                          r'pod\s+pritiskom\s+[^.;,\d]*?terora|(?:od|zbog)\s+terora\s+[^.;,\d]*|u\s+bijegu\s+pred\s+\w+|u\s+(?:psihičkom|nervnom)\s+rastrojstvu|'
                          r'u\s+(?:teškoj\s+)?depresi\w+(?:\s+stanju)?|u\s+agoniji|iz\s+nepoznatih\s+razloga)\b', re.I)
_DAY_BEFORE_RE = re.compile(rf'(?P<day>(?:\d{{1,2}}\.\s?(?:\d{{1,2}}\.|[IVX]{{1,4}}\.?|(?:{MONTHS}))\s?|(?:(?:krajem|početkom|sredinom)\s+)?(?:{MONTHS})\s)194\d)'
                            r'\.?\d?\s*(?:god(?:ine|\.))?\s*,?\s*(?:je\s+)?$', re.I)


_HYPHEN_DATE_RE = re.compile(r'(?<![\w-])([l\d]?\d)\s?-\s?((?:[IVXl1]\s?){1,5})-\s?(194\d)(?!\d)')


def hyphen_dates(text: str) -> str:
    """"Poginuo 29-X-1941 u Šujici", as the books of the national heroes print their days (2026-12-14: 125 of them showed the
    year alone, and the census's place): "29. X 1941", the month's I also where the scan read 1 or l ("15-111-1945")"""
    def day(m):
        month = re.sub(r'\s', '', m.group(2)).replace('1', 'I').replace('l', 'I')
        if month not in ('I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'):
            return m.group(0)
        return f"{m.group(1).replace('l', '1')}. {month} {m.group(3)}"
    return re.sub(r',(?=\s+Za\s+narodnog\s+heroja\b)', '.', _HYPHEN_DATE_RE.sub(day, text))


def self_killed(text: str) -> str:
    """The entry with his suicide told as the books tell any other death, "poginuo" or "umro", the day printed before it
    ("u decembru 1943. godine izvršio samoubistvo", "5. prosinca 1944. ubila se") behind it, for death() to read"""
    m = SELF_KILLED_RE.search(text)
    if not m or DEATH_RE.search(text[:m.start()]):
        return text
    before, after = text[:m.start()], text[m.end():]
    ends = [s.end() for s in re.finditer(rf'(?<=[{L}]{{3}})\.\s+(?=[{U}])|(?<=19\d\d)\.\s+(?=[{U}])|;\s', before)]
    here = before[ends[-1] if ends else 0:]                             # his sentence, and the one before it
    near = before[ends[-2] if len(ends) > 1 else 0:]
    stop = re.search(rf'^\s*\.\s+(?=[{U}])|(?<=[{L}]{{2}})\.\s+(?=[{U}])|;\s|(?<=19\d\d)\.\s+(?=[{U}])|,\s+(?=Za\s+narod)', after)
    rest, tail = (after[:stop.start()], after[stop.start():]) if stop else (after, '')
    told = here + m.group(0) + rest
    year = re.search(r'19(?:4[6-9]|[5-9]\d)', rest) or re.search(r'po(?:sle|slije)\s+(?:rata|oslobođenja)', here + rest)
    if year or not _NOT_TAKEN.search(told) and (_IN_DESPAIR.search(near + rest) and not re.search(r'ranjeni[kc]|teško ranjen', near + rest)
                                                or not _HUNTED.search(near + rest)):
        verb = 'umrla' if re.search(r'ila\b', m.group(0)) else 'umro'
    else:
        verb = 'poginula' if re.search(r'ila\b', m.group(0)) else 'poginuo'
    rest = _SELF_HOW_RE.sub('', _LEST_RE.sub(' ', rest))
    day = None if DATE_RE.search(rest) else _DAY_BEFORE_RE.search(re.sub(
        rf'\bu\s+({_LOC_MONTHS})\s+(?=194\d)', lambda l: _GENITIVE_MONTH[l.group(1).lower()] + ' ', before))
    when = m.group('mid') or (day.group('day') + '. ' if day else '')
    return f'{before}{verb} {when}{rest.strip()}{tail}'


SAME_YEAR_RE = re.compile(r'\b((?:poginu|umr|streljan|strijeljan|ubijen|nesta)\w*(?:\s+je)?\s+(?:[^\s.,;]+\.?\s+){0,3}?)iste\s+god(?:ine\b|\.)')


def same_year(text: str) -> str:
    """"U NOVJ od 27. X 1944, poginuo 27. XII iste godine kod sela Tojšići": the year is the last one named before it (the
    14. srpska dates its fallen so; 70 cards had the place and no date, 2026-12-14)"""
    def year(m):
        years = re.findall(r'(?<!\d)19[34]\d(?!\d)', text[:m.start()])
        return f'{m.group(1)}{years[-1]}. godine' if years else m.group(0)
    return SAME_YEAR_RE.sub(year, text)


def scan_slips(text: str) -> str:
    """The scans' slips in the words a death is told in, where they hide the date or the place behind them: "1943, godine u
    Grmeču", "1945. godnne kod Donjeg Rajića", "12. aprpla 1944. na Mokrom Dolu", "ubici na Sutjesci", "u napdu na Dvor",
    "u jaruzi Usovičkog Potoka kod Tjentišta" (2026-11-04)"""
    t = re.sub(r'\b((?:18|19)\d\d)\s*,\s*(god(?:ine|\.))', r'\1. \2', text)
    t = re.sub(r'\bgo[dđ][a-zčćžšđ]{2,3}[ec]\b(?<!godine)', 'godine', t)
    t = re.sub(r'\bu\s?(?=(?:prolj?eće|lj?eto|jesen)\s+19[34]\d)', '', t)        # "u Rastoci u jesen 1944", "uproleće 1944"
    t = re.sub(r'\bubici\b', 'u bici', t)
    t = re.sub(r'\bu\s+napdu\b', 'u napadu', t)
    # (board 94) a month in the locative is the date's ("poginuo kod Travnika u maju 1944": it stood at the place's end, and
    # the card kept the year alone); a date's dots the scan made commas or dropped ("7. 3, 1945", "30 4. 1945", "27 IX 1943")
    t = re.sub(rf'\bu\s+({_LOC_MONTHS})\s+(?=(?:18|19)\d\d)', lambda m: _GENITIVE_MONTH[m.group(1).lower()] + ' ', t, flags=re.I)
    t = re.sub(r'(?<![\d./-])(\d{1,2})(?:[.,]\s?|\s)(0?[1-9]|1[0-2]|[IVX]{1,4})[.,]\s?(?=19\d\d)', r'\1. \2. ', t)
    t = re.sub(r'(?<![\d./-])(\d{1,2})\s([IVX]{1,4})\s(?=19\d\d)', r'\1. \2 ', t)
    # (board 95) the year in two digits: "poginuo 25. 9. 42. pri napadu na Jajce", "poginuo 20. 4. 45. god."
    t = re.sub(r'(?<![\d./-])(\d{1,2}\.\s?(?:0?[1-9]|1[0-2]|[IVX]{1,4})\.\s?)(4[1-5])\.?(?=[\s,;]|$)(?!\s?\d)', r'\g<1>19\2.', t)
    # the day the scan made letters: "poginuo I. veljače 1945", "umro u Moroviću U. 04. 1945" (the 11th: his second entry prints
    # "11. 04. 1945"), "II. 07. 1944"; a month with its capital ("Juna 1943"), which the date's pattern doesn't know
    t = re.sub(rf'\b(U|II|I)\.\s?(?=(?:[IVX]{{1,4}}\.?|(?:0?[1-9]|1[0-2])\.|{MONTHS})\s?194[1-5])',
               lambda m: {'I': '1. '}.get(m.group(1), '11. '), t)
    t = re.sub(rf'\b({MONTHS.title()})(?=\s19[34]\d)', lambda m: m.group(1).lower(), t)
    t = re.sub(r'\bu\s+jaruzi\s+[^,.;]*?\s+(?=kod\s)', '', t)
    # what is left of "godine" after the year stood at the place's end ("na Grkavcu . godin", "kod Medka . god", "na Drvaru .
    # godne"), and so did a month cut short or misread before it ("na Braču juno 1944", "kod Knina novemb 1944")
    t = re.sub(r'(?<=\b19[34]\d)[\s.]*\b(?:godin|go\sdine|godne|gocline|goline|gorttnp|godgae|odine|uodinc|ine|god(?=\s*$|\si\she\b))\b\.?', '. godine', t)
    t = re.sub(r'(?<=\b19[34]\d)\.\s\.(?=godine\b)', '. ', t)
    t = re.sub(r'\b(juno|novemb|febmara|maria)(?=\s19[34]\d)', lambda m: MONTH_SLIPS[m.group(1)], t)
    # "u" the scan or the book made a capital or a "V": "Poginuo V borbi protiv Nijemaca", "umro u bolnici V Zemunu", "1943.U
    # Brodarevu" (never after a full stop and a space, where a new sentence starts: "U Brigadi od 1944")
    t = re.sub(r"(?<!\.\s)(?<![\w.])V'?\s(?=(?:borb|bici|rejonu|pokretu|širem|Zemunu)\w*)", 'u ', t)
    t = re.sub(rf'(?:(?<=\b19[34]\d\.)|(?<=[a-zčćžšđ,]\s)|(?<=^\s))U\s(?=borb|š[iu]\w|konc|[{U}][a-zčćžšđ])', ' u ', t)
    t = re.sub(r'\b(Krajem|Početkom|Sredinom)(?=\s(?:[a-zčćžšđ]+\s)?19[34]\d)', lambda m: m.group(1).lower(), t)

    def month(m):
        word = m.group(2)
        if word in MONTH_SET:
            return m.group(0)
        near = difflib.get_close_matches(word, MONTH_WORDS, n=1, cutoff=0.72)
        if near == ['marta'] and word[0] == 'a':   # (board 95) "15. aprpta 1945", "13. apršta": April, not March
            near = ['aprila']
        return f'{m.group(1)}{near[0]}{m.group(3)}' if near else m.group(0)
    return re.sub(r'(\b\d{1,2}\.\s*)([a-zčćžšđ]{4,10})(\s+(?:18|19)\d\d)', month, t)
# (board 97, 2026-12-14) what stands between the verb and the place in the longer books: whom the fight was against ("u
# borbi protiv njemačkih i četničkih snaga u selu Dolima", "protiv njemačkih snaga, dijelovi 7. SS „Princ Eugen“ divizije,
# kod Hadžića"), whose attack it was ("prilikom napada njemačkih jedinica na njen odred u Bučiku"), the offensive ("za
# vrijeme 6. neprijateljske ofanzive, u borbama na području Karaule"), his unit told by "isti" or "njen", the half of a month
_TO_PLACE = (r'(?:(?:selu|sela|selima|brdu|brda|vrhu|planini|planine|mjestu|mjesta|mestu|mesta|rejonu|reonu|području|okolini|predjelu|blizini|'
             r'zaseoku|koliba|kolibama|koti|visu|rijeci|reci|položaju|položajima|kosi|putu|mostu|frontu|s\.|željezničke\s+stanice|železničke\s+stanice)\s*)?')
_AT_PLACE = rf'(?:u|v|na|kod|iznad|ispod|pod|oko|pored|preko|ispred|blizu|kraj|između|pri|za|sremskom)\s+{_TO_PLACE}(?-i:[{U}])'
_FOUGHT = rf'(?:(?!\bprotivu?\b|\s{_AT_PLACE}|,\s+(?!{_ENEMY})(?-i:[{U}])|(?:{MONTHS})\.?,?\s+(?-i:[{U}])|[^\d\sIVX]\s*\.\s+(?-i:[{U}])).)'
# (what, its stand-in, whether it goes also where a place stands before it: True, False, or 'after', there alone)
FIGHT_WORDS = (
    (re.compile(rf'\b(?:u\s+)?(?:(?:žestokoj\s+|teškoj\s+)?borb(?:i|ama)\s+)?\bprotivu?\s+{_FOUGHT}{{3,120}}(?=,?\s{_AT_PLACE}|,\s+(?-i:[{U}]))', re.I), ', ', False),
    (re.compile(rf'\b(?:prilikom|pri|u|za\s+vr[ij]*eme)\s+napad[au]\s+{_ENEMY}(?:\s+i\s+{_ENEMY})*(?:\s+(?:snaga|jedinica|trupa|avijacije|aviona))?'
                rf'(?:\s+na\s+(?-i:[{L}])\w*(?:\s+(?!u\b|na\b|kod\b)(?-i:[{L}])\w*)?)?(?=[\s,.]|$)', re.I), ' ', False),
    (re.compile(rf'\b(?:prilikom|pri|u)\s+napad[au]\s+na\s+(?:{_ENEMY}\s+)?(?:uporište|garnizon|položaj\w*|kolonu|posadu)\s+(?=(?:u\s+|kod\s+|na\s+)?(?-i:[{U}]))', re.I), ' ', False),
    (re.compile(r',?\s*\b(?:za|u)\s+vr[ij]*eme\s+(?:trajanja\s+)?(?:[IVX]+\.?|\d\.|prve|druge|treće|četvrte|pete|šeste|sedme)\s+(?:neprijateljske\s+)?of[ae]nzive\b,?', re.I), ' ', True),
    (re.compile(r',?\s*\bu\s+(?:toku\s+)?\d\.\s+(?:neprijateljsk(?:oj|e)\s+)?of[ae]nziv[ei]\b,?', re.I), ' ', True),
    (re.compile(r',?\s*\bu\s+(?:njen\w+\s+redovima|ist(?:oj|om)\s+(?:brigadi|jedinici|bataljonu|diviziji|odredu|četi))\b', re.I), ' ', True),
    (re.compile(r'\bu\s+(?:prvoj|drugoj)\s+polovini\b', re.I), ' ', True),
    # "na Raduši u bici za ranjenike na Neretvi", "na Zelengori u bici na Sutjesci": the battle after the place it was at
    (re.compile(rf',?\s*\bu\s+(?:početku\s+borbe|bit?ci)\s+(?:za\s+ranjeni\w+\s+)?na\s+(?:rijeci\s+)?(?-i:[{U}])\w+', re.I), '', 'after'),
    (re.compile(r'\bza\s+vr[ij]*eme\s+borb[ei]\b(?:\s+za\s+oslobođenje(?:\s+grada)?)?', re.I), ' ', True),
    (re.compile(r'^\s*,?\s*nesretnim\s+slučajem\b', re.I), ' ', True),
    (re.compile(r',?\s*\bna\s+dužnosti\b.*$|,?\s*\b(?:u\s+(?:završn\w+\s+)?borb\w+\s+)?za\s+oslobođenje\s+.*$'
                r'|\s*[—–-]\s*prim\.?\s*red\b.*$', re.I), '', 'after'),
    (re.compile(rf',?\s*\bna\s+dužnosti\s+(?:(?-i:[{L}])\w*\s+){{1,4}}(?={_AT_PLACE})', re.I), ' ', False),
    (re.compile(r'\s*(?:\bUkopan\w*|\.\s+hranjen\w*|\bpri\s+odstupanju)\b.*$'), '', True),         # (the last sentence's period lost)
    (re.compile(rf'\b(?:u\s+blizini|nedaleko\s+od|u\s+predjelu|na\s+položajima\s+u\s+okolini)\s+(?={_TO_PLACE}(?-i:[{U}]))', re.I), 'kod ', True),
    # the side of a village it was on is read as "kod": "južno od Mratinja", "kod sela Orah, severno od Nikšića"
    (re.compile(rf'\b(?:(?:sj?evero|jugo)?(?:istočno|zapadno)|sj?everno|južno)\s+od\s+(?={_TO_PLACE}(?-i:[{U}]))', re.I), 'kod ', True),
)
_PLACE_BEFORE_RE = re.compile(rf'(?:^|[\s(]){_AT_PLACE}', re.I)


def fight_words(clause: str) -> str:
    whole = clause
    for rx, to, always in FIGHT_WORDS:
        clause = rx.sub(lambda m: to if always is True or bool(_PLACE_BEFORE_RE.search(m.string[:m.start()])) == (always == 'after')
                        else m.group(0), clause)
    if clause.count('(') > clause.count(')') and ')' not in clause and re.search(r'prim\.?\s*red', whole):
        clause = clause.rstrip(' .') + ')'              # the editors' own guess: "kod Zvornika (moguće kod Vlasenice — prim. red.)"
    return re.sub(r'\)\s*\.?\s*$', '', clause) if '(' not in clause else clause


# the kind of place before its name: "kod sela Ravanaca", "kod mesta Đurđevac", "na planini Ozren", "na brdu Mlađevcu";
# a place it is near: "u području Kupresa", "u okolini Zvornika", "u kanjonu Pive", "ispred Slavonskog Broda", "preko Drave"
_KIND_GEN = r'(?:sela|koliba|mesta|mjesta|grada|varoši|zaseoka|zaselka|planine|brda|rijeke|reke|vrha|kote|r\.|s\.)'
NEAR_RE = re.compile(rf'\b(?:ispred|preko|iza|ispod|iznad|blizu|pored|kraj|(?:u|na)\s+(?:području|podrucju|okolini|okolici|'
                     rf'(?:širem\s+)?rejonu|reonu|prostoru|dolini|kanjonu))\s+(?=(?:{_KIND_GEN}\s*)?[{U}])')
KIND_RE = re.compile(rf'\bkod\s+{_KIND_GEN}\s*(?=[{U}])')
ON_KIND_RE = re.compile(rf'\b(na|u)\s+(?:brdu|planini|kosi|koti|vrhu|uzvišici|rijeci|reci|r\.)\s*(?=[{U}])')
REGION_RE = re.compile(rf'\b(u|na)\s+(istočn|zapadn|centraln|srednj|južn|sjevern|severn|sjeveroistočn|severoistočn|jugoistočn|'
                       rf'jugozapadn|sjeverozapadn|severozapadn)(oj)\s+(?=[{U}])')
# words of time and circumstance beside a place of death that the cuts before leave: a season, a month in the locative
# ("u studenom 1944. kod Knina"), a day without its year ("Umro 14. maja u bolnici u Zagrebu"), "24. VII iste godine",
# "sutradan", "posle rata u Splitu", the night between two days, the unit he fell in ("kod Knina u 2. dalmatinskoj
# brigadi", "(35. divizija)"), a column of the wounded, a landing, the road he crossed ("pri proboju preko ceste kod
# Debele Međe")
_LOC_MONTHS = ('januaru|februaru|martu|aprilu|maju|junu|julu|avgustu|augustu|septembru|oktobru|novembru|decembru|'
               'siječnju|veljači|ožujku|travnju|svibnju|lipnju|srpnju|kolovozu|rujnu|listopadu|studenom|studenome|prosincu')
_GENITIVE_MONTH = dict(zip(_LOC_MONTHS.split('|'), (
    'januara|februara|marta|aprila|maja|juna|jula|avgusta|augusta|septembra|oktobra|novembra|decembra|'
    'siječnja|veljače|ožujka|travnja|svibnja|lipnja|srpnja|kolovoza|rujna|listopada|studenog|studenog|prosinca').split('|')))
DEATH_NOISE_RE = re.compile(          # (a season or a month as a whole word: not "u Jesenju", "u Majuru", "Zimić")
    rf'\b(?:(?:u\s+(?:zimu|proljeće|proleće|jesen|ljeto|leto)|ujesen|zimi|(?:u\s+)?(?:{_LOC_MONTHS}))(?!\w)|'
    rf'(?:\d{{1,2}}\.\s*)?(?:[IVX]{{1,4}}\.?\s+|(?:{MONTHS})\s+)?iste\s+godine|sutradan|istog\s+dana|narednog\s+dana|'
    rf'(?:posle|poslije|nakon)\s+(?:rata|oslobođenja)|u\s+noći\s+između\s+\d{{1,2}}\.?\s*i|'
    rf'\d{{1,2}}\.\s*(?:[IVX]{{1,4}}\b\.?|\d{{1,2}}\.|(?:{MONTHS})\b)|'
    rf'u\s+koloni\s+ranjenika|(?:u|pri)\s+desantu|preko\s+(?:ceste|puta|pruge|druma)|'
    rf'u\s+\d+\.\s*(?:[\w-]+\s+){{0,2}}(?:brigad|divizij|korpus|bataljon|čet|odred)\w*)|\(\s*\d+\.\s*div\w*\s*\)', re.I)
OPEN_SPAN_RE = re.compile(rf'(?P<place>[{U}][^\d;:]*?)?[,.\s]*(?P<born>1[89]\d\d)?\s*[—–-]+\s*(?P<died>19[0-4]\d)?')
# what a month range leaves when its last month and the year are read as the date: "na Neretvi februar—mart 1943"
TRAILING_MONTH_RE =re.compile(rf'(?:(?:[\s,]+|\s*[—–-]\s*)(?:{MONTHS}|juni|juli)\b)+\s*[—–-]?\s*$'
                               r'|\s+u\s+(?:januaru|februaru|martu|aprilu|maju|junu|julu|avgustu|septembru|oktobru|novembru|'
                               r'decembru)\b.*$')


def place_words(clause: str) -> str:
    """A place of death as the reader can put it in the nominative: the kind of place out of its way ("kod sela
    Ravanaca" is "kod Ravanaca", "na planini Ozren" "na Ozren"), what it is near read with "kod" ("u području Kupresa",
    "ispred Otoka", "preko Drave"), a region with its capital ("u istočnoj Bosni"), the nominative a book prints in
    brackets beside the case ("na Bijeljinu (Bijeljina)", "na Vrpolje (Sanski Most)"), and a few places told by what
    stood there"""
    c = re.sub(r'\b(?:na|u)\s+sremskom\s+frontu\b', 'na Sremskom frontu', clause)
    c = re.sub(r'\bu\s+š\.\s*logoru\b', 'u Šapcu', c)                  # the Mačvanski odred's Šabac camp of 1941
    c = re.sub(r'\bkod\s+VTZ\s+u\s+Čačku\b', 'Čačak', c)               # the Vojnotehnički zavod, where Čačak's hostages were shot
    c = re.sub(r'\bna\s+Krušiku,?\s+u\s+Valjevu\b', 'Krušik, u Valjevu', c)   # the Krušik camp in Valjevo
    c = re.sub(r'\b(?:u|v)\s+(?:VPB|CPB|PB)\b\s*', '', c)               # a partisan hospital: "u VPB Petrova gora"
    c = REGION_RE.sub(lambda r: f'{r.group(1)} {r.group(2).capitalize()}{r.group(3)} ', c)
    c = KIND_RE.sub('kod ', NEAR_RE.sub('kod ', c))
    c = ON_KIND_RE.sub(r'\1 ', c)
    c = re.sub(rf'\s*\(([{U}][^()]*)\)', r', \1', c)
    return clean_segment(re.sub(r'\s+', ' ', c))


# what follows a place of death that is no place, from where the bio ran on (2026-10-25): the unit ("Sutjeska, u
# sastavu Centralne bolnice", "Grahovo, u Desetoj crnogorskoj udarnoj brigadi", "Dubci, Omiš, u Mosorskom PO"), a
# duty ("Suvaja, Bosanska Krupa, politički delegat voda"), "narodni heroj", a month or a year ("Knin, novembra"),
# "sahranjen ...", "kao ...", "u činu ...", "bio ...", "u patroli"
DEATH_TAIL_RE = re.compile(
    r'^(?:u\s+sastavu\b|(?:u|iz)\s+(?:\S+\s+){0,4}?(?:brigad\w*|odred\w*|bataljon\w*|čet[aiu]|divizij\w*|korpus\w*|PO|NOPO|'
    r'eskadron\w*|bolnic\w*)\b|(?:politički\s+)?delegat\b|komandir|komandant|komesar|zam[j]?enik|pomoćnik|borac\b|desetar|'
    r'vodnik|kurir|bolničar|intendant|narodni\s+heroj|kao\s|u\s+činu|bio\s|bila\s|u\s+patroli|u\s+povratku|sahranjen|'
    r'pokopan|ostao\s|nije\s|od\s+(?:rana|tifusa|posledica|posljedica|mine|granate|bombe|metka)|(?:' + MONTHS + r')\b|\d)', re.I)


# a duty or the unit he fell in, wherever it stands after the place, not only after a comma (2026-10-30, from
# check_fields.py's list): "u Sremu komandir voda", "na Visu na dužnosti političkog komesara", "u Kloštru Podravskom u
# sastavu brigade »Braće Radića", "Blato na Cetini, Omiš u Mosorskom bataljonu", "Goražde, obaveštajni oficir
# bataljona", "Pljevalja, referent saniteta bataljona", "na Banjici . bio komandir čete"; a bracket of such words
# ("kod Cetingrada (narodni heroj)", "G. Daruvar (kao borac KNOJ-A)", "u Bizovcu (nakon odlaska iz brigade)"); and the
# unit before the place ("u Kosovskom bataljonu kod Bisiljgrada", "V brigadnom previjalištu u Ježevici")
_DUTY = (r'(?:politički|polit\.|pol\.)\s+(?:komesar|delegat)\w*|obaveštajni\s+oficir|referent\s+saniteta|'
         r'(?:omladinski\s+)?rukovodilac|komandir\s+(?:voda|čete|bataljona)|zam[j]?enik\s+(?:političkog\s+)?\w+|'
         r'narodni\s+heroj')
# the words between "u" and the unit: no comma and no other preposition ("u Sandžaku, posle napuštanja bataljona" and
# "u Laćarku u brigadnom previjalištu" name a place first)
_UNIT_WORD = r'(?:(?!(?:u|v|kod|na|pri|iz)\s)(?:[IVX]+\.|\d+\.|[^\s,.;()]+)\s+)'
_UNIT_PHRASE = r'(?:u|v)\s+' + _UNIT_WORD + r'{0,3}?(?:brigad\w*|bataljon\w*|previjališt\w*|previja\.lišl\w*)'
# and (2026-10-31, the checks' list) when or how after the place: "u Zagrebu posle rata", "na Golniku posle
# oslobođenja", "u Somboru posle ranjavanja na Batini", "Zeleni Brijeg nakon povratka iz Njemačkog logora", "kod Gata
# na povratku za Omiš", "kod Vinkovaca Odlikovan Ordenom narodnog heroja", "kod Pukiša u sanitetu Brigade"
TAIL_ANYWHERE_RE = re.compile(
    r'\s*[,.;—–]?\s*(?:\b(?:na\s+dužnosti|na\s+osiguranju|u\s+svojstvu|u\s+sastavu|kao\s+(?:borac|ranjenik|komandir|komesar|politički|'
    r'član))\b|\b' + _UNIT_PHRASE + r'\b|\b(?:' + _DUTY + r')\b|\b(?:bio|bila|zbog)\s|'
    r'(?:\bneposredno\s+)?\b(?:posle|poslije|nakon)\b|\bna\s+povratku\b|\bOdlikovan\w*\b|\bu\s+sanitetu\b|'
    # how he fell, from the deaths a heading had hidden until 2026-11-04: "u Prijepolju u jurišu na most", "na Treskavcu kod
    # Kalinovika grupacijom Draže Mihailovića", "na Sutjesci u toku pete ofanzive", "Ivanje, Prijepolje od muslimanske
    # milicije", "na Prijeboju kod Plitvica novembra mjeseca", "Zvečanje, Omiš u Mosorskom PO"
    r'(?:\bsa?\s+\S+\s+)?\bgrupacijom\b|\bu\s+jurišu\b|\b(?:u\s+toku|tokom)\b|\bupavši\b|\bu\s+izviđanju\b|\bu\s+čišćenju\b|'
    r'\bna\s+transportu\b|'
    r'\bod\s+(?:tih\s+|istih\s+)?pos(?:l|lj)edica\b|\bod\s+(?:pegavog\s+)?tifusa\b|\bod\s+(?:ostataka|muslimanske)\b|'
    r'\(strijeljan\)|\bborac\s+NOV\b|\bkod\s+svoje\s+kuće\b|\bu\s+tzv\.|\bu\s+prvoj\s+polovini\b|\bkao\W+član\b|'
    r'\bne[sre]\w*ćnim\s+slučajem\b|\bu\s+\S+\s+PO\b|\b\S+\s+i\s+četnicima\b|\b(?:' + MONTHS + r')\s+mjeseca\b).*$', re.I)
UNIT_FIRST_RE = re.compile(r'^(?:' + _UNIT_PHRASE + r'|I?kao\s+' + _UNIT_WORD + r'{0,4}?(?:bataljona|čete|brigade|voda))\b'
                           r'(?:\s*\([^)]*\))?[\s,.]*(?=(?:u|v|kod|na)\s)', re.I)
DUTY_BRACKET_RE = re.compile(r'\s*\((?=[^)]*(?:heroj|komesar|komandir|borac|brigad|bataljon|odlaska|\bbi[ol]a?\b|verovatno|vjerovatno))[^)]*\)?')
# what is no place at all: the unit alone ("u Petrovačkom bataljonu", "(N dalmatinska brigada)", "V borbama brigade"),
# the bio's sentence ("Bio je vojni instruktor u četi", "Po oslobađanju postaje komandir čete", "; po poročilu ...")
NO_PLACE_RE = re.compile(r'^(?:' + _UNIT_PHRASE + r'|[(]?\S+\s+(?:dalmatinska|crnogorska|krajiška)\s+brigad\w*\)?|'
                         r'V\s+borbama\b.*|Bio\b.*|Po\s+oslobađanju\b.*|;.*|iz\s+[KM]PO\b.*|'
                         # the brigade alone ("Brigadi", "U Brigadi može biti od", "u Brigadi, datum i mjesto
                         # nepoznati"), the hero's proclamation, a date (2026-10-31); "na putu za Srbiju" stays
                         r'(?:u\s+)?KNOJ(?:-?[ua])?(?:[\s,.]+godine\b.*)?|(?:u\s+)?Brigadi\b.*|(?:Za\s+narodnog\s+heroja|Proglašen)\b.*|[\d.\s]+)$', re.I)
# the census's column holding a unit where its place of death should be ("21.brigada,3.korpus", "1 brigada 1 divizija",
# "Prešernova brigada"): no place to keep or cut
CENSUS_UNIT_RE = re.compile(r'^(?:\d+\s*\.?\s*[^\W\d]*\s*(?:brigad|divizij|korpus|odred)\w*|[A-ZČĆŽŠĐ]\w+\s+(?:brigad|divizij|odred)\w*)'
                            r'\s*(?:[,\s]\s*\d*\s*\.?\s*\w*\s*(?:korpus|divizij|brigad)\w*)?$', re.I)


# (board 101, 2026-12-15) the fight, the enemy, the wound and the half of a month a place of death ran on into: "na Raduši u
# bici za ranjenike na Neretvi", "na Bandri kod Gračanice-protiv Nemaca", "u Crnjelovu od četnika", "kod Otoka od nagazne
# mine", "na Majevici ti borbi" (the scan's "u borbi"), "kod Šćepan Polja u drugoj polovini", "Mostar, podlegao ranama"
_HOW_ENEMY = (r'(?:SS\W|četni\w+|ustaš\w+|Nemaca|Nijemaca|Bugara|Italijana|Talijana|bugarsk\w+|njemačk\w+|nemačk\w+|italijansk\w+|'
              r'talijansk\w+|n[j]?em\.|ostataka|neprijatelj\w*)')
HOW_TAIL_RE = re.compile(
    r'[\s,.;—–-]*(?:\bu\s+(?:početku\s+)?(?:bici|bitci|borbe)\s+(?:za|na)\b|\bu\s+(?:prvoj|drugoj)\s+(?:p|io\s)\s?o?lovini\b|'
    r'(?:\b(?:u|i|y|ti|blizu)|\.\s*B\s+y)\s+borb(?:i|ama)\b(?!\s+(?:u|na|kod|za|oko)\s)|(?:(?<=[aeiou])u)?\s+borb(?:i|ama)$|'
    r'(?:\bu\s+)?\b(?:protivu?|pritiv|irotiv|protvi|progivu)\s+\S|\bu\s+(?:protivudaru|prodoru)\b|'
    r"\bod\s+" + _HOW_ENEMY + r"|\bs[a]?\s+(?:Nijemcima|Nemcima|četnicima|ustašama|(?:\w+\s+)?ostacima)\b|"
    r'\bod\s+(?:nagazne\s+)?(?:mine|granate|bombe|bacača)\b|\bod\s+(?:zadobi\w+\s+rana|(?:ratn\w+\s+)?[pi]osl?j?edica?\w*\s+(?:ranjavanja|rata)?)|'
    r'\bpodlega[ol]\w*\s+ranama\b|\bu\s+koloni\s|\bu\s+poteri\b|\bza\s+vr[ij]*eme\s+rata\b|\bneposredno\s+po\b|\bčisteći\b|'
    r'\b(?:ostata?ka|ostacima|odmetničke\s+zasjede|avijacije)$|-(?:i\s+belogard|fašis)\w+$|\bnavodno\b|\s(?:od\s+|i\s+antikomunističke\s+)?bande$|,\s*(?:ubijen|poginu|umr[ol]|strij?eljan)\w*$|\bna\s+njemačkog\s+generala\b|\bi\s+bačen\w*\b(?!.*,\s*(?-i:[A-ZČĆŠŽĐ]))|[.\W]*\bIzveštaj\s+Saniteta\b|'
    r"'?\bs[ae][hn]ranj?e?n?\w*\b|\(\s*(?:podleg|umr[ol]|ranjen|uhvaćen|zarobljen|strij?eljan)).*$", re.I)
# nothing of a place in it: a grave ("Sahranjen u Iloku": where he lies is not where he fell), the enemy's attack on his
# hospital, "Četnici", the report the list was made from
GRAVE_RE = re.compile(r'^(?:S[ae][hn]ran\w*\b.*|(?:Nemaca|Nijemaca|Italijana)\b.*\bna\s+bolnicu|(?:Nemaca|Nijemaca)\s+i\s.*|Četnici|'
                      r'Izveštaj\s+Saniteta\b.*|Porodica\s+ga\s+prenela\b.*|Zar(?:ob)?\s*(?:[.,]+\s*(?:i\s+)?(?:stre\w*|ubij\w*|obje\w*|nest\w*|ilikv)?|[.,]*\s*-\s*(?:stre\w*|ubij\w*|obje\w*|nest\w*|ilikv))\.?(?:velj\.?)?)$', re.I)


def tidy_death_place(value: str) -> str:
    """A place of death without what the bio ran on with after it (DEATH_TAIL_RE, TAIL_ANYWHERE_RE): each part from the
    first that is no place is cut, the place itself stays; a value that is nothing but a unit or a sentence of the bio
    is no place at all (''); one that is nothing but the other words is left as it is"""
    # the 34. divizija's and the census's "Zavr. oper.", "Zavr.oper.trst": the war's last operations, then the place
    value = re.sub(r'^Zavr\.\s?(?:oper|borbe)\b[\s.,]*', '', value)
    if not value:
        return ''
    parts = [p.strip() for p in value.split(',')]
    if CENSUS_UNIT_RE.match(value.strip()):
        return value                    # the census's column holding a unit ("21.brigada,3.korpus"): no place to keep
    for i, p in enumerate(parts[1:], 1):
        if DEATH_TAIL_RE.match(p):
            value = ', '.join(q for q in parts[:i] if q).strip(' ,.') or value
            break
    v = value
    bracket = DUTY_BRACKET_RE.sub('', v)
    if bracket != v:
        v = bracket.rstrip(' ,')
        if not v.strip(' ,.;'):
            return ''                   # nothing but the bracket: "(V crnogorska brigada)"
    v = UNIT_FIRST_RE.sub('', v)
    if NO_PLACE_RE.match(v.strip()) or GRAVE_RE.match(v.strip()):
        return ''
    v = re.sub(r'^u\s+bici\s+(?:za\s+ranjenike\s+)?(?=na\s)', '', v, flags=re.I)      # "u bici za ranjenike na Neretvi"
    v = re.sub(rf'(?<=[a-zčćžšđ]{{3}})rejon\s+(?=[{U}])', ', rejon ', v)                # glued: "na Bandrirejon Gračanice"
    v = re.sub(r'\b(kod)\s+kod\b', r'\1', re.sub(r',\s*-\s+(?=u\s)', ', ', v))
    m = HOW_TAIL_RE.search(v)
    if m and len(v[:m.start()].strip(' ,.;—–-(')) >= 3:
        v = v[:m.start()].strip(' ,.;—–-')
    m = TAIL_ANYWHERE_RE.search(v)
    if m and m.start() >= 3:
        cut = re.sub(r'(?:\s+\.\s*\S{0,2})+$', '', v[:m.start()])          # "na Banjici . g. Bio komesar čete"
        cut = re.sub(r'[,\s]+(?:u|v|na|kod)$', '', cut).strip(' ,.;—–(')   # "Bioča, Podgorica, u, omladinski ..."
        if len(cut) >= 3:
            v = cut
    if v.count(')') > v.count('('):
        v = v.replace(')', '').strip(' ,.')     # the bio's bracket closing after the place: "(umro poslije rata u Županji)"
    return v or value
# the next soldier's entry glued into a bio: a sentence that starts with a surname in capitals (the scan may garble
# its first letters: "iRCEGOVIĆ", "miMUNOVIĆ"); not an abbreviation such as "NOB" or "KPJ"
# A heading is a word in capitals and a name after a sentence's end (2026-11-04): this hid the death behind a Roman month ("u NOB
# od 27. VII 1941, ... poginuo"), a unit ("Borac 1. KPO. Poginuo", "u 4. POS. Umro") or a list's own number ("100. KRAUS OSKAR"):
# 654 records showed none. A full stop after a number other than a year ends no sentence.
GLUED_RE = re.compile(r'(?:(?<=[a-zčćžšđ)»«"])|(?<=\d{4}))[.;]\s+\S{0,2}(?![IVX]+\b)(?!(?:NOB|NOV|NOVJ|NOR|NOO|NOP|KPJ|SKOJ|SSSR|JNA|BiH|SAD|'
                      r'SFRJ|SUBNOR|KNOJ|OZNA|UDB|AVNOJ|ZAVNOH|ZAVNOBiH|ASNOM|SNOS|AFŽ|USAOJ|VŠ|NDH|SS|GODINE|NARODNI|NAPOMENA)\b)'
                      r'[A-ZČĆŽŠĐ]{3,}\b\s+\(?[A-ZČĆŽŠĐ]')

ETHNIC = {
    'Srbin', 'Srpkinja', 'Hrvat', 'Hrvatica', 'Crnogorac', 'Crnogorka', 'Slovenac', 'Slovenka', 'Slovenec', 'Slovenka',
    'Musliman', 'Muslimanka', 'Makedonac', 'Makedonka', 'Jevrejin', 'Jevrejka', 'Židov', 'Židovka', 'Mađar', 'Mađarica',
    'Slovak', 'Slovakinja', 'Albanac', 'Albanka', 'Šiptar', 'Rus', 'Ruskinja', 'Rumun', 'Rumunka', 'Italijan', 'Italijanka',
    'Talijan', 'Talijanka', 'Nemac', 'Nijemac', 'Čeh', 'Čehinja', 'Bugarin', 'Bugarka', 'Rusin', 'Rusinka', 'Ukrajinac',
    'Poljak', 'Poljakinja', 'Grk', 'Rom', 'Ciganin', 'Turčin', 'Jugosloven', 'Jugoslaven', 'Francuz', 'Englez', 'Austrijanac',
}

# functions / ranks, longest first; genitive forms after a number are units, not ranks
_UNITS_GEN = r'(?:odeljenja|odjeljenja|odelenja|desetine|voda|[čć]ete|baterije|bataljona|brigade|divizije|korpusa|odreda|štaba)'
# a duty with the unit's number between: "Komandant 2. bataljona", "komandir I. čete" (stored without it: ranks())
_UNIT_NO = r'(?:(?:\d{1,2}|[IVX]{1,4})\.?\s?)?'
RANK_PATTERNS = [
    rf'zam(?:j)?enik (?:političkog |polit\. )?komesara(?: {_UNIT_NO}{_UNITS_GEN})?',
    rf'pomoćnik (?:političkog |polit\. )?komesara(?: {_UNIT_NO}{_UNITS_GEN})?',
    rf'zam(?:j)?enik komand(?:ira|anta)(?: {_UNIT_NO}{_UNITS_GEN})?',
    rf'(?:politički|polit\.) (?:komesar|delegat)(?: {_UNIT_NO}{_UNITS_GEN})?',
    rf'(?:zam(?:j)?enik |pomoćnik )?politkomesara?(?: {_UNIT_NO}{_UNITS_GEN})?',     # the Mosor odred's one word
    rf'komesar(?: {_UNIT_NO}{_UNITS_GEN})',
    rf'komand(?:ir|ant)(?: {_UNIT_NO}{_UNITS_GEN})',
    rf'načelnik (?:štaba|saniteta|veze)(?: {_UNIT_NO}{_UNITS_GEN})?',
    rf'referent (?:saniteta|za vezu|za ishranu)(?: {_UNITS_GEN})?',
    rf'sanitetski referent(?: {_UNITS_GEN})?',
    rf'obaveštajni oficir(?: {_UNITS_GEN})?', rf'obavještajni oficir(?: {_UNITS_GEN})?',
    rf'(?:omladinski|skojevski) rukovodilac(?: {_UNITS_GEN})?', rf'sekretar SKOJ-a(?: {_UNITS_GEN})?',
    rf'intendant(?: {_UNITS_GEN})?', rf'ekonom(?: {_UNITS_GEN})?',
    r'(?:vodni|četni|politički) delegat', r'delegat (?:prvog |drugog |trećeg |četvrtog |\d\. )?voda',
    r'(?:mlađi|stariji) vodnik', r'(?:ml|st)\.\s?vodnik', r'vodnik I\. klase', r'kapetan I\. klase',
    r'general-(?:major|lajtnant|potpukovnik)',
    r'borac', r'borec', r'kuvar(?:ica)?', r'kuhar(?:ica)?', r'bolničar(?:ka)?', r'kurir(?:ka)?', r'desetar', r'vodnik', r'podnarednik', r'narednik', r'zastavnik',
    r'potporučnik', r'poručnik', r'kapetan', r'major', r'potpukovnik', r'pukovnik',
    r'puškomitraljezac', r'mitraljezac', r'nišand[žz]ija', r'minobacačlija', r'bombaš', r'izviđač', r'obave[šs]tajac', r'obavještajac',
    r'telefonist(?:a|kinja)', r'telegrafist(?:a|kinja)', r'radiotelegrafist(?:a|kinja)', r'vezist(?:a|kinja)',
]
RANK_RE = re.compile(r'(?<![\w-])(' + '|'.join(RANK_PATTERNS) + r')(?![\w-])', re.I)

# A sub-unit named without a number is no place either: "Jurišna četa", "PK baterija", "Bat. pri diviziji",
# "Zamjenik (pomoćnik) komesara bataljona"
UNIT_WORD_RE = re.compile(r'\bčet[aeiu]\b|bataljon|\bbat\.|baterij', re.I)
# A sub-unit's number: in figures, or a Roman numeral in capitals ("I četa", "IV bat."), in mixed case where the scan
# set a letter small ("iV bataljon", "Vi bataljon": VI) only before a space or a dot, and in small letters only with
# its dot ("i. čete"). Never the word "i" ("komesar čete i bataljona", "komandir voda i čete"), the Slovene "v" ("v
# četi", "v vodu za zvezo") or a place's letters run into the abbreviation č. ("Ljubljana-Vič", "Ivič"): 2026-10-28,
# after Miočinović Stevo's "i četa"
ROMAN_UNIT_NO = r'(?-i:[IVX]{1,4}(?=\.?\s|\.|bataljon|čet|vod|desetin)\.?|[IVX][IVXivx]{1,3}(?=\.?\s)\.?|[ivx]{1,3}[IVX][IVXivx]{0,2}(?=\.?\s)\.?|[ivx]{1,4}\.)'
UNIT_RE = re.compile(r'(?<![\w.])(\d{1,2}\.|' + ROMAN_UNIT_NO + r')\s?(četa|čete|četi|č\.?|bataljon|bataljona|bataljonu|batalj\.?|bat\.?|desetina|desetine|vod|voda|vodu)'
                     r'(?![\w])', re.I)
SPECIAL_UNITS = [
    (re.compile(r'\b(\d\.\s?(?:kordunaški|makedonski|slovenački|slovenski|ličk[i]|dalmatinski|udarni|omladinski))\s+bataljon', re.I), '{} bataljon'),
    (re.compile(r'\bprateć(?:a|e|oj)\s+čet[aeiu]\b', re.I), 'prateća četa'),
    (re.compile(r'\bomladinsk(?:a|e|oj) čet[aei]', re.I), 'omladinska četa'),
    (re.compile(r'\bradn(?:a|e|oj)\s+čet[aeiu]\b', re.I), 'radna četa'),
    (re.compile(r'\bbataljon(?:a|u)? Garibaldi', re.I), 'bataljon Garibaldi'),
    (re.compile(r'\bprištapsk(?:e|ih) jedinic', re.I), 'prištapske jedinice'),
    (re.compile(r'\b(izviđačk|inžinjerijsk|protivtenkovsk|protivavionsk|protivoklopn|prištapsk|sanitetsk|mitraljesk)(?:a|e|oj)\s+čet[aei]\b', re.I), '{}a četa'),
    (re.compile(r'\bčet[aei]\s+za\s+vezu\b', re.I), 'četa za vezu'),
    (re.compile(r'\b(protivtenkovsk|protivavionsk|artiljerijsk)(?:a|e|oj)\s+baterij[aei]\b', re.I), '{}a baterija'),
    (re.compile(r'\bintendantur(?:a|e|i)\b', re.I), 'intendantura'),
]

# Divisions whose roll names each man's brigade with his battalion ("borac 4. čete 2. bataljona 19. srpske brigade",
# "1. četa 3. bat. 14. brig.", "Tešanj, 18. brigada"): in a division a battalion means nothing without its brigade,
# which joins the sub-unit ("4. četa, 2. bataljon, 19. srpska brigada"; the user's report of 2026-10-26: "U diviziji:
# 1. bataljon"). The other divisions' parsers give the brigade themselves (32., 34., 8., 51.).
BRIGADE_IN_UNIT = {19, 33}
BRIGADE_NAMED_RE = re.compile(rf'(?<![\w.])(\d{{1,2}})\.\s*((?:[{L}-]+\s+){{0,2}}?)(?:NOU\s+)?brig(?:ad[aeiu]|\.)?(?![{L}])')


def brigade_named(text: str) -> str:
    """The first numbered brigade the entry names, in the nominative: "19. srpske brigade" is 19. srpska brigada"""
    m = BRIGADE_NAMED_RE.search(text)
    if not m:
        return ''
    words = []
    for w in m.group(2).split():
        w = re.sub(r'^erpsk', 'srpsk', w.strip('-').lower())          # the scan's "erpske", "srpsks"
        w = re.sub(r'sks$', 'ske', w)
        if len(w) < 2:
            continue                                                  # a stray letter: "19. srpske b brigade"
        words.append(re.sub(r'(sk|čk|šk|ck|n)(?:e|oj|u|a)$', r'\1a', w))
    return ' '.join([f'{m.group(1)}.'] + words + ['brigada'])

# Borci drugih jedinica (122) gathers men of every unit: "1. bataljon" says nothing there without the brigade or
# odred the entry names ("Borac 1. bataljona 4. sandžačke narodnooslobodilačke udarne (NOU) brigade", "u 2. četi
# Kozaračkog odreda"); with neither, no sub-unit (2026-10-30: the comrades link counted every 1. bataljon in it)
OSTALI = 122
HIGHER_UNIT = re.compile(r'brigad|odred|divizij|korpus|\bpuk\b|eskadril', re.I)
BRIGADE_LOOSE_RE = re.compile(rf'(?<![\w.])(\d{{1,2}}\.|(?-i:[IVX]{{1,5}})\.?)\s*'
                              rf'((?:(?!(?i:bataljon|bat\.|čet|vod|desetin|odred))[{U}{L}.-]+\s+|\(NOU\)\s+){{0,4}}?)'
                              rf'brig(?:ad[aeiu]|\.)?(?![{L}])')
ODRED_NAMED_RE = re.compile(rf'\b([A-ZČĆŽŠĐ][{L}]+?(?:sk|čk|ck|šk|n))(?:og|om|i|a)\s+(?:NOP\s+|NOP-a\s+|partizansk\w*\s+|'
                            rf'narodnooslobodila\w*\s+)?odred(?:a|u|om)?(?![{L}])')


def brigade_named_loose(text: str) -> str:
    """The first numbered brigade the entry names, the filler words left out: "4. sandžačke narodnooslobodilačke udarne
    (NOU) brigade" is 4. sandžačka brigada, "5. prolet. crnogorskoj brigadi" 5. proleterska crnogorska brigada"""
    from standardize_fields import roman_value
    m = BRIGADE_LOOSE_RE.search(text)
    if not m:
        return ''
    number = m.group(1).rstrip('.')
    if not number.isdigit():
        number = str(roman_value(number) or '')
        if not number:
            return ''
    words = []
    for w in m.group(2).split():
        w = w.strip('-').lower()
        if re.match(r'\(?nou\)?$|narodnooslobodila|udarn|no$', w) or len(w) < 2:
            continue
        w = 'proleterska' if w.startswith('prolet') else re.sub(r'(sk|čk|šk|ck|n)(?:e|oj|u|a)$', r'\1a', w.strip('.'))
        words.append(w)
    return ' '.join([f'{number}.'] + words + ['brigada'])


def odred_named(text: str) -> str:
    """The odred the entry names, in the nominative: "Kozaračkog odreda" is Kozarački odred"""
    m = ODRED_NAMED_RE.search(text)
    return f'{m.group(1)}i odred' if m else ''


# a brigade by its number with the division after it: "3. brig. 6. lič. prol. DNT", "1. brigadi VII banijske divizije"
BRIGADE_DIVISION_RE = re.compile(rf'(?<![\w.])(\d{{1,2}})\.\s*brig(?:ad[aeiu]|\.)?\s*,?\s*(\d{{1,2}}\.|(?-i:[IVX]{{1,5}})\.?)'
                                 rf'\s*(?:[{U}{L}-]+\.?\s+){{0,3}}?(?:divizij\w*|div\.|D[{U}]{{1,3}}\b)')


def higher_unit(text: str) -> str:
    """The brigade or odred a Borci drugih jedinica entry names, which its sub-unit needs: a brigade by its name ("4.
    sandžačka brigada"), a numbered one with its division ("3. brig. 6. lič. prol. DNT" is 3. brigada 6. divizije; the
    reader had cut the division and the card said "3. brigada", 2026-11-20), an odred; a bare number names none"""
    from standardize_fields import roman_value
    b = brigade_named_loose(text)
    if len(b.split()) > 2:
        return b
    m = BRIGADE_DIVISION_RE.search(text)
    if m:
        d = m.group(2).rstrip('.')
        d = d if d.isdigit() else str(roman_value(d) or '')
        if d:
            return f'{m.group(1)}. brigada {d}. divizije'
    return odred_named(text)


# the soldier's duty printed after where he fell, to the end (8. krajiška ends every bio so); all lowercase,
# so a name glued on after it (5. kozaračka, 21. slavonska) keeps the clause from passing for a place
DUTY_AFTER_PLACE = re.compile(
    r',\s*(?:[a-z]\s+)?(?:(?:politi\w+|zamjenik\w*|zamenik\w*|pomoćnik\w*|pompćnik\w*)\s+)*'
    r'(?:komandir\w*|komandant\w*|komesar\w*|vodnik|desetar|ekonom|četn\w+\s+bolničar\w*|bolničar\w*|borac|kurir|'
    r'intendant\w*|\w*mitraljez\w*|(?:(?:omladinsk|skojevsk|partijsk)\w+\s+)?rukovodilac)\b[^A-ZČĆŽŠĐ]*$')
# ("u mestu" first: "poginuo ... u mestu Bačevac", 51. divizija's Savić, names the place in the nominative)
PREP = r'(?:u mestu|u mjestu|u|na|kod|v|pri|nad|pod|iznad|ispod|blizu|kraj|pored|oko|između|izmedu|prema|pred|za|iz|na putu za|u selu|u s\.|s\.|selo|u rejonu|rejon)'
STOP_PLACE = re.compile(r'^(?:u NOB|u NOV|u NOVJ|u NOR|u brigadi|u \d|član|stupio|stupila|borac od|od \d|od [a-z]|sa |iz |zvan[ai]|ili |'
                        r'drugih|nema |ostali|nepoznat|\(drugih|\(nema|\(nedostaju)', re.I)
# a nickname, another surname, a title ("dr.; ", "ing.; " in the Slovene lists) before the bio
NICK_PREFIX = re.compile(r'^(?:(?:zvan[ai]|ili|rođ\.|roj\.|por\.)\s[^;]{0,60};\s*|(?:dr|ing|arh|mr)\.;\s*)+')
# The heading a list's parser sets before each entry, up to a colon: the list's title, the village or sub-unit it is
# printed under ("Pali borci, Zalužnica: Bolješić I. Ivan", "Poginuli, strijeljani i umrli borci NOR-a 1941-1945. sa
# teritorije Lovćenskog NOP odreda, Kotorski srez, Grbalj: ...", "Mosorski partizanski odred, II dio: komande mjesta,
# partijsko-politički i terenski radnici Mosora: 1921, Krilo-Jesenice, Omiš"), or the village alone ("Mogorić, općina
# Medak: 1925, seljanka"). Only its village is a birthplace, never the title or a sub-unit: their words, and a note's
# heading that starts with a preposition ("U Almanahu Brigade: borac"); a bio's "Borci, Konjic" is not read by this
TITLE_WORDS = (
    r'\b(?:borc[ie]\w*|boraca|borec|pali|palih|padl\w*|poginul\w*|žrtv\w*|spisak|popis|seznam|pregled|nosioc\w*|nosilc\w*|'
    r'nosilec|štab\w*|kad[ae]r\w*|sastav\w*|rukovod\w*|starje?šin\w*|almanah\w*|naredb\w*|heroj\w*|učesni\w*|udeležen\w*|'
    r'radnic\w*|zdravstv\w*|odred\w*|brigad\w*|bataljon\w*|divizij\w*|korpus\w*|jedinic\w*|komand\w*|imena|jevrej\w*|'
    r'spomenic\w*|pripadni\w*|vod[au]?|desetin\w*|čet[aeiu]|baterij\w*|eskadril\w*|dio|del|listu?|NOB|NOR|NOV|NOP|NOVJ|'
    r'POS|S?NOUB|KNOJ)\b')
NOTE_START = r'^(?:U|Na|Iz|Za|Od|Kod|Sa|Pri|V)\s'
HEADING_TITLE = re.compile(f'{TITLE_WORDS}|{NOTE_START}', re.I)
# a note in the bio's place, a capitalized preposition and a title's word: "U Almanahu Brigade; nepismen.", "U PT vodu"
# (not a locative a book printed so, "U Trnovcu, T. Korenica", nor the Slovene "Za vrhe")
NOTE_RE = re.compile(f'{NOTE_START}.*{TITLE_WORDS}', re.I)
# the municipality or district a heading names after the village ("Mogorić, općina Medak", "Kotorski srez")
ADMIN = re.compile(r'\b(?:op(?:ć|č|št)in\w*|občin\w*|srez\w*|sreza|kotar\w*|okrug\w*)\b', re.I)
# the scan's marks, which no village's name has ("Mbežanja/}", "Prča- |")
JUNK = re.compile(r'[/{}|<>\[\]=+#@$%&~]')
# lists whose heading names the area they cover, not a village (the Montenegrin Spomenica's municipality, its
# birthplace a column the builder of Ostali borci sets; the holders of the spomenica in Moste-Polje): no birthplace
AREA_HEADINGS = {'spomenica-crnogorskim-antifasistima.pdf', 'moste-polje-spomenica-1941.pdf'}
# what Extractor.second_look doesn't read: lists whose text names where he lived after the war or tells namesakes apart
NO_SECOND_LOOK = {75, 84}
# lists that print the duty first, then where he is from (the Treća proleterska's fallen, the 11. dalmatinska, the 4. proleterska at formation)
DUTY_FIRST_BIO = {5, 40, 53}
# the units whose rolls print a Slovene address, a house number after the village
SLOVENE_ROLLS = {4, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 141, 142, 150, 164, 167, 170, 171}
NOT_VILLAGE = {'Padel', 'Padla', 'Bil', 'Bila', 'Ranjen', 'Ranjena', 'Umrl', 'Umrla', 'Ujet', 'Ujeta', 'Ubit', 'Ubita', 'Rojen', 'Rojena', 'Izginil', 'Izgubil'}
# a republic after a place in a book's born_in
REPUBLIC_PART = re.compile(r'Hrvatska|Srbija|Slovenija|Bosna i Hercegovina|BiH|Crna Gora|Makedonija|Vojvodina|Kosovo')
# a verb before "iz": he came from there, it says nothing of where he is from
FROM_VERB = re.compile(r'(?:doš[ao]|doš[lL]a|stig|pobeg|pobjeg|prebeg|prebjeg|vrati|otiš|preš|izaš|izbeg|izbjeg|premešt|premješt|prekomand|prebač|upuć|pušten|odveden|proteran|protjeran|uhvać|krenu|interniran)\w*')


def list_colons(s: str, at_end: bool = False) -> list[int]:
    """Where the colons are that end a heading or a clause: outside brackets ("Draškova Kutina (danas: Taskovići)" has
    none) and followed by a space and more text (not the scan's "Golubincr:ma", "Irr:g"); at_end: also one that ends the
    text, a heading whose entry starts with the death the text was cut at ("..., Grbalj: poginuo krajem 1944")"""
    out, depth = [], 0
    for i, ch in enumerate(s):
        if ch in '([':
            depth += 1
        elif ch in ')]':
            depth = max(0, depth - 1)
        elif ch == ':' and not depth and (re.match(r'\s+\S', s[i + 1:]) or (at_end and not s[i + 1:].strip())):
            out.append(i)
    return out

# Books whose list has no column for a trade: 22. divizija (birthplace | date | place of death), 34. divizija (duty,
# brigade, birth, joined, place and date of death: its duty "miner" is a sapper, "Mrežn. Venac" a village)
NO_OCCUPATION = {96, 97}
# 34. divizija's column "Datum pogibije" as the book abbreviates it: "07.09.44", "04.1945", "trav. 45", "jes.1944"
HR_MONTHS = ('siječnja', 'veljače', 'ožujka', 'travnja', 'svibnja', 'lipnja', 'srpnja', 'kolovoza', 'rujna', 'listopada',
             'studenoga', 'prosinca')
HR_MONTH_STEMS = (('sij', 1), ('velj', 2), ('ožuj', 3), ('trav', 4), ('svib', 5), ('lip', 6), ('srp', 7), ('kolov', 8),
                  ('ruj', 9), ('list', 10), ('stud', 11), ('pros', 12))
HR_SEASONS = (('prolj', 'proljeća'), ('jes', 'jesen'), ('ljet', 'ljeto'), ('kraj', 'krajem'))   # "pro." is spring or December
# 6. dalmatinska's place of death as its parser takes it: "za Knin", "kod Mokrog Polja", "kod Livna, Dragnić"; not one
# the scan garbled ("za Sop-Ije", "kod Ur~ kiča", "za Dragi nić", "kod Kule Atlagića lì. VI")
_NAME_103 = rf'[{U}][{L}]+(?:\s+(?:[{U}][{L}]+|kod|na)){{0,3}}'
PLACE_103 = re.compile(rf'(?:{PREP}\s+)?{_NAME_103}(?:,\s+{_NAME_103})*')


ABBREV = {'Podr', 'Grub', 'Bos', 'Vel', 'Gor', 'Gornj', 'Donj', 'Mal', 'Slav', 'Pož', 'Nov', 'Star', 'Dol', 'Hrv', 'Sjev', 'Sev',
          'Juž', 'Zap', 'Ist', 'Crn', 'Kos', 'Mitr', 'Aleks', 'Petr', 'Brd', 'Polj', 'Sel', 'Gradiš', 'Orah', 'Mikl'}


# a unit's word cut short before the unit's name or its initials is no sentence's end where a death clause names the
# unit ("poginuo kao komesar bat. Karlovačke brig. 34. div. u Žumberku 10. 9. 1944.", "Poginuo u 1. bat. 3. brig. 6. lič.
# prol. DNT u Srijemu 28. 4. 1943.", "kao vodnik 1. brig. KNOJ-a kod Generalskog Stola", "sekretar org. KPH u 5. div."):
# about 155 entries, most of them the Karlovac and Lika volumes', had lost their place and day (2026-11-19, Sekulić Mane
# Miloš); not before a sentence of its own ("borac 2. bat. Poginuo 1943.")
UNIT_ABBREV = {'bat', 'brig', 'div', 'prol', 'kord', 'lič', 'org', 'opć', 'odr', 'korp', 'dalm', 'slav', 'krajiš'}
UNIT_NAMED = re.compile(rf'[{U}]{{2,}}\b|[{U}][{L}]+\s+(?:[{L}]+\s+){{0,2}}?(?:brig|div|odr|bat|korp|sektor|PO\b|NO[VP])')


def sentences(t: str, units: bool = False) -> list[str]:
    """Split at sentence ends, not at the dots of dates, abbreviations ("Podr. Slatina") or initials; units: nor at a
    unit's word cut short before the unit's name (UNIT_ABBREV)."""
    out, start = [], 0
    for m in re.finditer(rf'(?:(?<=[{L}]{{3}})|(?<=[{L}]\))|(?<=\d{{4}}))\.\s+(?=[{U}])', t):
        word = re.search(r'(\w+)$', t[:m.start()])
        if word and word.group(1) in ABBREV:
            continue
        if units and word and word.group(1) in UNIT_ABBREV and UNIT_NAMED.match(t, m.end()):
            continue
        out.append(t[start:m.start()])
        start = m.end()
    out.append(t[start:])
    return [p for p in out if p]


def clean_segment(s: str) -> str:
    return re.sub(r'\s+', ' ', s).strip(' .,;:-—\'"«»')


def looks_ethnic(s: str) -> bool:
    """An OCR-damaged ethnicity ("Srbvd") is not a place."""
    return len(s) <= 10 and ' ' not in s and any(
        difflib.SequenceMatcher(None, s, e).ratio() >= 0.75 for e in ('Srbin', 'Hrvat', 'Srpkinja', 'Crnogorac', 'Musliman'))


def is_placeholder(s: str) -> bool:
    return not re.search(r'[^\s.,…]', s)


FOLD = str.maketrans('čćđšž', 'ccdsz')
# Short words that end a trade honestly ("kmečki sin", "kmečka hči"); any other of three letters or fewer at the end
# of one is an abbreviation cut off at its dot: "podoficir bjv", "podoficir biv. RM", "radnik čl."
SHORT_TAILS = {'sin', 'hči'}
# a duty in a unit, printed where a trade could stand: "četna bolničarka"
UNIT_DUTY_RE = re.compile(r'^(?:četn|vodn|bataljonsk|brigadn|divizijsk|korpusn)\w*\s')
# a part in the war, printed where a trade could stand: "Smederevo, učesnik u NOB od 1943" (2026-10-27)
PARTICIPANT_RE = re.compile(r'^(?:učesni(?:k|ca)|pripadni(?:k|ca))\b', re.I)


def plausible_occupations(occ: Counter) -> Counter:
    """The words read as trades, without a stray letter ("ž"), a word cut short ("zemlj." for zemljoradnik, "radni"),
    an abbreviation left at the end ("podoficir bjv") or a duty ("četna bolničarka")."""
    whole = {o: n for o, n in occ.items() if ' ' not in o and n >= 50}

    def ok(w: str) -> bool:
        tokens = w.split()
        if len(w) < 3 or not re.search('[aeiou]', w):
            return False
        if len(tokens) > 1 and whole.get(''.join(tokens), 0) >= 20 * occ[w]:
            return True                                                     # a word split in two: "kroj ač"
        if len(tokens) > 1 and len(tokens[-1]) <= 3 and tokens[-1] not in SHORT_TAILS:
            return False
        if UNIT_DUTY_RE.match(w) and RANK_RE.search(w):
            return False
        if PARTICIPANT_RE.match(w):
            return False
        # the start of a far more common trade, cut there ("zemlj", "radni"); not a word of its own ("stolar")
        return not (len(tokens) == 1 and any(o.startswith(w) and len(o) > len(w) and n >= 20 * occ[w]
                                             for o, n in whole.items()))
    return Counter({w: n for w, n in occ.items() if ok(w)})


def same_word(a: str, b: str) -> bool:
    """b is a, misread: a letter read wrong ("zemljoradiik", "domađica", "radnmk"), its marks lost ("dak" for đak), or
    in a long word a letter more or less, or two read wrong ("zemljradnik", "zemljroadnik"). Never another word read
    into it: "kotlar" is not "kolar", "učesnik" not "učenik", "seljanka" not "seljak", "podoficir biv" not
    "podoficir bjv", the genitive "zemljoradnika" not the woman's "zemljoradnica", the Slovene "trgovec" and
    "študent" not "trgovac" and "student"."""
    if a.translate(FOLD) == b.translate(FOLD):
        return a.translate(FOLD) == a
    ta, tb = a.split(), b.split()
    if len(ta) != len(tb) or sum(x != y for x, y in zip(ta, tb)) != 1:
        return False
    a, b = next((x, y) for x, y in zip(ta, tb) if x != y)
    if a[0] != b[0] or a[-1] != b[-1]:
        return False
    if len(a) != len(b):
        return min(len(a), len(b)) >= 9 and abs(len(a) - len(b)) == 1 and difflib.SequenceMatcher(None, a, b).ratio() >= 0.9
    diff = [(x, y) for x, y in zip(a, b) if x != y]
    if len(diff) == 1:
        (x, y), = diff
        if {x, y} == {'k', 'c'} or (x in 'aeiou' and y in 'aeiou' and len(a) < 9):
            return False
        return len(a) >= 6
    return len(diff) == 2 and len(a) >= 9


class Extractor:
    def __init__(self, occupations: Counter, places: Counter):
        self.occupations = set(occupations)
        self.places = places
        # OCR-misspelt occupations map to the common spelling: "zemljradnik", "zemljoradiik" -> "zemljoradnik",
        # "domačica" -> "domaćica" (the commonest such spelling, twenty times as common at least); a genitive to its
        # nominative: "zemljoradnika" -> "zemljoradnik"
        self.occ_spelling = {}
        common = sorted(((n, w) for w, n in occupations.items() if n >= 50), reverse=True)
        for w, n in occupations.items():
            target = next((c for m, c in common if m >= 20 * n and c != w and same_word(w, c)), None)
            if not target and w.endswith('a') and occupations.get(w[:-1], 0) >= max(50, 20 * n):
                target = w[:-1]
            if not target and ' ' in w and occupations.get(w.replace(' ', ''), 0) >= max(50, 20 * n):
                target = w.replace(' ', '')                                 # "zemljo radnik", "kroj ač"
            if target:
                self.occ_spelling[w] = target
        for w, target in self.occ_spelling.items():                 # "zemllradnik" -> "zemjoradnik" -> "zemljoradnik"
            while target in self.occ_spelling and self.occ_spelling[target] != w:
                target = self.occ_spelling[target]
            self.occ_spelling[w] = target

    def occupation(self, w: str) -> str:
        return self.occ_spelling.get(w, w)

    def is_occupation(self, w: str) -> bool:
        """A trade, unless the word is a known place written as one: "Drvar" (the town; "drvar" is a woodcutter), or
        where she was born: "u činovničkoj porodici"."""
        if re.match(r'u\s', w):
            return False
        return w.lower() in self.occupations and not (w[:1].isupper() and self.places.get(w, 0) >= 2)

    def trade_of(self, w: str) -> str | None:
        """A segment of the bio as a trade: as printed, or before the words run on after it ("avio-mehaničar rođen
        19", "opančarski radnik u Belom Polju", "radnik u NOB od"), and a craft's worker the trades seen so far lack
        ("krznarski radnik"); two trades or a word after a dash ("zemljoradnik - ribar", "radnik — šofer", "domaćica - živela u
        Kruševcu", "Borac - obućar"), and a nationality the scan ran on to it ("zemljoradnik Crnogorac", "Srbic zemljoradnik")"""
        for part in re.split(r'\s*(?:--|—|–|\s-\s)\s*', w):
            trade = self._one_trade(part)
            if trade:
                return trade
        return None

    def _one_trade(self, w: str) -> str | None:
        plain = re.sub(r'^(?:Srbi\w*|Hrvat\w*)\s+', '', ' '.join(x for x in w.split() if x not in ETHNIC))
        for c in dict.fromkeys((w, re.split(r'\s+(?:rođen\w*|u|na|kod|iz|Iz|od|stupio|stupila|živi|živio|živela|živjela)\s', w)[0], plain)):
            rest = w[len(c):]
            # not a career after the war ("Oficir u penziji") or a rank in it ("oficir u NOV"): no trade before it
            if re.match(r'\s+u\s+(?:penzij|penz\b)', rest) or (
                    c.lower() in ('oficir', 'podoficir', 'zastavnik') and re.match(r'\s+u\s+(?:NOV|NOVJ|JNA|JA)\b', rest)):
                continue
            if self.is_occupation(c) and c.lower() != 'borac':
                return self.occupation(c.lower())
            if re.fullmatch(rf'[{L}]+(?:ski|čki|ški)\s+(?:radni(?:k|ca)|službeni(?:k|ca)|činovni(?:k|ca)|inženjer|tehničar|pomoćni(?:k|ca)|nameštenik|namještenik)', c):
                return c
            # a compound whose last word is a trade: "avio-mehaničar", "učenik-metalac"
            if re.fullmatch(rf'[{L}]+-[{L}]+', c) and c.lower().split('-')[-1] in self.occupations:
                return c.lower()
        return None

    def no_place(self, s: str) -> bool:
        """A segment of the bio that is no place: an ethnicity, a trade, a duty or a unit, a clause, a number, a phrase
        too long for a village's name, a word in lowercase"""
        return bool(s in ETHNIC or looks_ethnic(s) or self.is_occupation(s) or RANK_RE.fullmatch(s) or UNIT_RE.search(s)
                    or UNIT_WORD_RE.search(s)
                    or any(rx.search(s) for rx, _ in SPECIAL_UNITS)
                    or STOP_PLACE.match(s) or DEATH_RE.search(s) or re.search(r'\d', s)
                    # the bracket after a village names its municipality ("Gornjem Zirovcu (Dvor na Uni)"): not counted
                    or len(re.sub(r'\s*\([^()]*\)', '', s)) > 40 or len(re.sub(r'\s*\([^()]*\)', '', s).split()) > 4
                    or not re.match(rf'^(?:[{U}]|\((?=[{U}])|(?:s|sv|st)\.\s[{U}])', s))

    def village_like(self, s: str) -> bool:
        """A heading's part, or the words before a colon, that can be a village: a place by the bio's rules, and no
        title, sub-unit, municipality or scan's marks"""
        return not (self.no_place(s) or HEADING_TITLE.search(s) or ADMIN.search(s) or JUNK.search(s) or list_colons(s))

    def heading(self, t: str):
        """A list's heading before the entry (HEADING_TITLE): the village it names, as parts ("Pali borci, Zalužnica"
        -> ["Zalužnica"], "Krš — Gradina, općina Kosinj" -> ["Krš", "Gradina"]), the entry's text after it, and whether
        a title comes before the village; None when the text starts with no heading. The heading ends at the first
        sentence's first colon, or a later one where the words between are a title's ("Mosorski partizanski odred, II
        dio: komande mjesta, ...: 1921, Krilo")"""
        if not re.match(rf'[{U}]', t):
            return None
        first = sentences(t)[0]
        colons = list_colons(first, at_end=True)
        if not colons:
            return None
        end = colons[0]
        for c in colons[1:]:
            if re.search(r'\d', first[end:c]):
                break
            end = c
        head, body = first[:end], NICK_PREFIX.sub('', t[end + 1:].strip())
        village, titled = [], False
        for p in (clean_segment(p) for p in re.split(r'[,;]', re.sub(r'\s[—–-]\s', ', ', head))):
            if p and self.village_like(p):
                village.append(p)
                if len(village) == 3:
                    break
            elif village:
                break
            else:
                titled = True
        return village, body, titled

    # ── birth / ethnicity / occupation ───────────────────────
    def life(self, text: str, code: int, group_heading: bool = False) -> dict:
        out = {}
        # the word as the scans spell it: "roden" (Druga lička's memoir book), "roćen" (19. birčanska, 7. krajiška),
        # "rođe n", "-ođen" (its first letter lost), "rodjen", "rod. 1921" (not "rod. Fiamengo", a maiden name)
        t = re.sub(r'(?:\b([Rr])o(?:d|ć|dj)e\s?n|(?<![\w])-ođen)(a?)\b', lambda r: f"{r.group(1) or 'r'}ođen{r.group(2)}", text)
        t = re.sub(r'\b([Rr])od\.\s*(?=1[89]\d\d)', r'\1ođen ', t)
        if code == 58:
            t = re.sub(r'^(?:dr\.;\s*)?r\.\s*(?=1[89]\d\d)', 'rođen ', t)     # Kalnički odred: "r. 1922; Martinišće, Zabok"
        if code == 75 and not re.match(r'^(?:iz|rođ)\b', t):
            t = ''                                                        # 12. vojvođanska's roster: where they lived, no birthplace
        if code == 84:
            t = ''              # 13. vojvođanska's roster: names only; "POPOV MILAN (MOKRIN)" tells namesakes apart, no birthplace
        if code == 71 and re.match(r'^(?:pad(?:el|la)\s+)?[a-z]+a\s+19[34]\d\b', t):
            t = ''                                                        # 1. slovenska artilerijska: "novembra 1944, Jama" is a death
        if code == 51:
            # 3. makedonska: where he came from, then the year: "iz s. Nikuline, rođen 1922. god., poginuo ..."
            t = re.sub(r',?\s*\brođen[a]?\s+[^,]*', '', t)
        if code == 119:
            # Požarevački odred: "iz Smoljinca" is where he came from; only "rođen 1910. g. u Kučevu" says where he was born
            t = re.sub(r'\b([Rr])ođ\.', r'\1ođen', t)
        # a maiden name set before the bio (5. proleterska's Partizanke: "rođena Perunović; Rođena 1894. godine u ...")
        t = re.sub(r'(?:^|(?<=;\s))rođena\s+[A-ZČĆŽŠĐ][\w-]*;\s*', '', t)
        t = re.sub(rf'(?<=[{L}])\s+:\s+(?=[{U}])', ' ', t)                  # the scan's speck: "Pljevlja, Crna : Gora"
        # a function printed before "rođen" (Treća proleterska, 5. kozaračka): "desetar 3. desetine, rođen 1920, ..."
        m = re.search(r'\b[Rr]ođen[a]?\b', t)
        if m and not re.search(r'\b[Rr]ođen[a]?\b', text) and m.start() and self.heading(t):
            # a list's heading before the name where the scan spelt "roden": the heading's reading below (it takes
            # "roden" too), which gives its village where the birth names none ("Borci poginuli u NOR-u, Ališići:
            # ALIŠIĆ Salke IBRAHIM, roden, 1914"), as before the scans' spellings were read as "rođen" above
            m = None
        head = t[:m.start()] if m else ''
        heading = None
        late_heading = None
        if m:
            # a list's heading before an entry whose birth names no place ("Borci poginuli u NOB, Usorci: VUJKOVIĆ Stevana
            # MILICA, rođena 1904, domaćica"): its village below, as for the scan's "roden" (2026-11-03)
            late_heading = self.heading(t) if m.start() else None
            t = t[m.start():]
        elif code in (15, 119):
            t = ''                                                        # 1. šumadijska always says "Rođen ..."
        elif code == 35 and ',' not in t:
            t = ''                                                        # the 32. division's roster: a nickname at most
        elif code == 50:
            # 12. dalmatinska: the duty, then where he came from: "borac 3. č, 2. bat., iz Svirča, Hvar, pog. ..."
            im = re.search(rf'\biz\s+(?=[{U}])', t)
            head = t[:im.start()] if im else t
            t = t[im.start():] if im else ''
        elif code in (25, 32):
            # the duty, the year of birth, the birthplace: "borac, 1920, Valjak - Orahovica, u NOB od ..." (Tuzlanski
            # odred, 21. tuzlanska); a year after the enlistment or the death is no year of birth
            ym = re.match(r'^[^\d]*?\b1[89]\d\d[.,]\s*', t)
            t = t[ym.end():] if ym and not re.search(r'pogin|umr|nesta|NOB|Brigad|Odred|\bod\b', ym.group(0)) else ''
        else:
            heading = self.heading(t)
            if heading:
                # a list's heading leads: the place after the scan's "roden", "rađen" in the entry ("Gornji Kraj:
                # Gostović Mane Dane, roden 1901. godine u Gostovu Polju"), else the heading's village ("Pali borci,
                # Zalužnica: Bolješić I. Ivan"), else the place after a year of birth that starts the entry ("...: 1921,
                # Krilo-Jesenice, Omiš"); never the title, nor the entry's name after it
                village, body, _ = heading
                m = re.search(r'\b(?:[Rr][oa][dđĐa]|[xi]o[dđ])en(a?)\b', body)      # roden, rađen, roaena, xodena
                if m:
                    born = f'rođen{m.group(1)} {body[m.end():].lstrip()}'
                    bm = BIRTH_DATE_RE.match(born)
                    rest = born[bm.end():] if bm and bm.group(0).strip() else re.sub(r'^rođena?\s+', '', born)
                    if not re.match(rf'u\s+[{U}]', rest):
                        m = None                    # no place said: "roden 1893. Učesnik oktobarske revolucije"
                bm = BIRTH_DATE_RE.match(body)
                rest = body[bm.end():] if bm and bm.group(0).strip() else ''
                # a heading of several villages ("Pavlovac—Vrebac—Zavode, općina Medak: 1904, Vrebac, seljak"): the
                # entry's own village, where it names a known one, says which
                own = len(village) > 1 and rest and self.places.get(clean_segment(re.split(r'[,;]|\.\s', rest)[0]))
                if m:
                    t = born
                elif village and not own:
                    t = ''
                elif re.match(r'u\s', rest) or self.places.get(clean_segment(re.split(r'[,;]|\.\s', rest)[0])):
                    t = body                        # "1921, Krilo-Jesenice, Omiš", "1924. u Omišu"; not the scan's
                else:                               # "1923 Mberagragazđ, 24"
                    t = ''
        bm = BIRTH_DATE_RE.match(t)
        if bm and (bm.group(0).strip() or m):
            t = t[bm.end():]
        elif m:
            t = re.sub(r'^[Rr]ođen[a]?\s+', '', t)
        else:
            # "Jere, 1919. Šibenik" (a name glued in front) — a date after one word: the place follows it
            dm = DATE_RE.search(t[:30])
            if dm and dm.start() > 0 and re.fullmatch(rf'[{U}][{L}]+[,.]?\s*', t[:dm.start()]):
                t = t[dm.end():].lstrip('., ')
            elif re.match(r'^\s*(?:\.\s*)+', t):
                t = re.sub(r'^[\s.,…]+', '', t)
        t = re.sub(r'^us\.\s*', 'u s. ', t.strip())                            # OCR "us. Lalincu"
        # where he came from: "iz Zavlake, Donji Lapac" (Prva lička), "iz Gostuše, srez nišavski" (25. srpska brigada),
        # "iz Ribnika, Ključ" (13. krajiška)
        from_place = code in (2, 31, 50, 51, 58, 73, 75, 79, 118, 124) and re.match(rf'^iz\s+[{U}]', t) is not None
        if from_place:
            t = re.sub(r',\s*srez\s+[a-zčćžšđ]+', '', t[3:])
        elif re.match(rf'^(?:kod|na|pri|v|nad|pod|blizu|iz)\s', t):
            t = ''                                                            # "1944. kod Tovarnika." is not a birthplace
        locative = from_place or re.match(r'^u\s+(?!s\.?\s|selu)', t) is not None   # "rođen u Donjem Lapcu" (locative)
        t = re.sub(r'^(?:u\s+selu|u\s+s\.?|u|s\.?|selo|g\.)\s+', '', t)
        t = re.sub(r'\s[—–-]\s', ', ', t)                                     # "Studenec - Ig", "Brajići — Boka kotorska"
        if code in (3, 25, 32):
            t = re.sub(rf'(?<=[{L}])-(?=[{U}])', ', ', t)                       # Druga lička: "Nebljusi-D. Lapac"
        first_sentence = sentences(t)[0] if t else ''
        segs = [clean_segment(s) for s in re.split(r',|;', first_sentence)]
        place = []
        for s in segs:
            if not s or is_placeholder(s):
                if place:
                    break
                continue
            colon = list_colons(s)
            if colon:
                # a colon ends the place: "u Stančićima: član KPJ" (the book's slip for ";"); the text after it is the
                # entry, a title before it no place ("u Almanahu: borac")
                s = clean_segment(s[:colon[0]])
                if s and self.village_like(s):
                    place.append(s)
                break
            if (heading and JUNK.search(s)) or NOTE_RE.match(s):
                break                                   # an entry under a heading: "1920 Mbežanja/};??? 24"
            tail = re.match(r'^(.*\S)\s+(\S+)$', s)
            if (tail and (tail.group(2) in ETHNIC or tail.group(2) in self.occupations)   # "Italija Talijan" (comma missing)
                    and re.match(rf'^[{U}]', tail.group(1))):                      # not "brigadni telegrafist"
                # a sentence the split above missed ends the place: "Mali Mokri Lug. Beograd. zemljoradnnk"
                cut = next((m.start() for m in re.finditer(rf'\.\s+(?=[{U}])', tail.group(1))
                            if not re.search(rf'(?:^|\s)(?:[{U}][{L}]?|{"|".join(ABBREV)})$', tail.group(1)[:m.start()])), None)
                place.append(clean_segment(tail.group(1)[:cut]))
                break
            if self.no_place(s):
                break
            place.append(s)
            if len(place) == 3:
                break
        if not place and late_heading and late_heading[0] and ':' in text[:m.start() if m else 0]:
            heading = late_heading
        if not place and heading and heading[0] and len(heading[0]) > 1 and group_heading:
            # a heading of several villages joined by dashes, "Pavlovac—Vrebac—Zavode", where the entry names none of
            # them: the heading as printed, which says he is of one of them
            place, locative = [' — '.join(heading[0])], False
        elif not place and heading and heading[0]:
            # the heading's village, in the nominative; one after a list's title ("Pali borci, Zalužnica") is the
            # list's, not the entry's: read_all takes it only where no entry's bio says where he was born, and it
            # teaches the known places nothing (a village that opens the text, "Mogorić, općina Medak: 1925", is read
            # as the bio's first word)
            place, locative = list(heading[0]), False
            if heading[2]:
                out['_heading'] = True
        if place:
            if locative or any(' kod ' in p for p in place):                  # "u selu Makcima kod Velikog Gradišta"
                place = [self.nominative(p, keep=True, locative=bool(locative) and i == 0) for i, p in enumerate(place)]
            bp = ', '.join(place)
            bp = re.sub(r',\s*\(', ' (', bp)                               # "Budisava, (Titel)"
            bp = re.sub(r'\s+-\s+', ', ', bp)                              # "Ćuić Krčevina - T. Korenica"
            out['birth_place'] = bp
        # ethnicity and occupation: the words of the bio up to the death clause
        words = [clean_segment(s) for s in re.split(r'[,;]\s*|\.\s', text)]
        for i, w in enumerate(words):
            if w in ETHNIC:
                out['ethnicity'] = w
                trade = self.trade_of(words[i + 1]) if i + 1 < len(words) else None
                if trade:
                    out['occupation'] = trade
                break
        if code in NO_OCCUPATION:
            out.pop('occupation', None)
        elif 'occupation' not in out:
            # the trade stands after the birth: in the bio's first words, else from the year on where the bio opens with
            # a unit and a date ("borac 3. č. 3. bat., r. 18. 12. 1919, Ljubitovica, Trogir, zemljoradnik", the 11.
            # dalmatinska); the first words first, since that first bare year may be a later date's ("Dvorjanci, općina
            # Duga Resa: 1927, seljak, Hrvat. Stupio u NOV 15. 9. 1944", the Karlovac lists; Sanski Most's "rođen 1923,
            # zemljoradnik, ..., stupio u NOB 29. 5. 1943")
            born_at = next((i for i, w in enumerate(words[:12]) if re.fullmatch(YEAR, w)), 0)
            trade = next((t for start in dict.fromkeys((0, born_at)) for w in words[start:start + 8]
                          for t in [self.trade_of(w)] if t), None)
            if trade:
                out['occupation'] = trade
        if 'birth_place' not in out and code not in NO_SECOND_LOOK:
            place = re.sub(r'\s*\((?:nema|nije|ili|ne zna|otac|sin|žena|sada|verovatno)[^()]*\)', '', self.second_look(text, code))
            if plausible_place(place):
                out['birth_place'] = place
                out.pop('_heading', None)
        if head:
            out['_head'] = head
        return out

    def read_place(self, raw: str, inflected: bool = True) -> str:
        """The place at the start of raw, up to the first word that is none, its first part in the nominative"""
        raw = re.sub(r'\s[—–-]\s', ', ', raw)
        place = []
        for s in re.split(r',|;', sentences(raw)[0] if raw else ''):
            s = clean_segment(s)
            if not s or is_placeholder(s) or self.no_place(s) or ADMIN.search(s) or NOTE_RE.match(s):
                break
            place.append(s)
            if len(place) == 3:
                break
        if not place:
            return ''
        if inflected:
            place = [self.nominative(p, keep=True, locative=i == 0) for i, p in enumerate(place)]
        while len(place) > 1 and REPUBLIC_PART.fullmatch(place[-1]):
            place.pop()
        return ', '.join(dict.fromkeys(place))

    def second_look(self, text: str, code: int) -> str:
        """The birthplace of an entry the reading above found none in, where a list says it in its own way (each way read
        from the site's entries that had none, 2026-11-03). Only what the entry itself prints; "iz" and "rodom od" say
        where he came from, which the lists print in the birthplace's stead."""
        t = re.sub(r'\bROđen', 'Rođen', text)
        t = re.sub(r'\b([Rr])(?:ođe[ipa]|sfen|ođel)\b', r'\1ođen', t)            # the scans' "rođei", "rođep", "rsfen"
        t = re.sub(r'\b([Rr])ađen(?=\s+1[89]\d\d)', r'\1ođen', t)
        t = re.sub(r'\b[Rr]oj(?:en[a]?|\.)\s*(?=(?:\d{1,2}\.\s*){0,2}1[89]\d\d)', 'rođen ', t)    # "rojen 10. februarja 1927 v Križu"
        body = re.sub(r'^[^:]{3,140}:\s*(?=\S)', '', t) if ':' in t[:141] else t       # after a list's heading
        body = re.sub(r'^\d{1,4}[.)]\s*', '', body)
        # "(1920, Dušanovac, Negotin). U NOVJ od ...", "Italijan; (1925, Italija)": the 14. srpska's birth in brackets
        m = re.match(rf'^(?:[^;(]{{1,40}};\s*)?\(1[89]\d\d[.,]\s*([{U}][^()]*)\)', body)
        if m:
            return self.read_place(m.group(1), inflected=False)
        # the birth itself, where the date is set off by a comma ("rođen 1925., u Brestovu, Doboj"), after "r." or in the
        # Slovene "v" ("r. 1927, Stenjak, Teslić"; "rođen 1. 1. 1927 v Križu"), or where a garbled year stands
        m = re.search(rf'(?:\b[Rr]ođen[a]?(?:\s+je)?|(?:^|(?<=[:;,]\s))r\.)\s*(?P<date>\d{{1,2}}-[IVXL]+-1[89]\d\d|{DATE})?(?:\s+\S{{2,6}}\.)?[.,]?\s*(?P<prep>u\s+selu|u\s+s\.|u|v|s\.|selo)?\s*(?=[{U}])', t)
        if m and (m.group('date') or m.group('prep')):
            place = self.read_place(t[m.end():], inflected=bool(m.group('prep')) and not re.search(r's\.|selo|selu', m.group('prep')))
            if place:
                return place
        # born near a place, or in its surroundings: "rođen 1923. kod T. Korenice", "rođen u okolini Han Pijeska"
        m = re.search(rf'\b[Rr]ođen[a]?\s+(?:{DATE}[.,]?\s*,?\s*)?(?:kod|blizu|nedaleko\s+od|u\s+okolini|iz\s+okoline)\s+(?P<place>[{U}][^,;.]*(?:\.\s*[{U}][^,;.]*)?)', t)
        if m and not self.no_place(clean_segment(m.group('place'))):
            return 'kod ' + clean_segment(m.group('place'))
        m = re.search(rf'\b[Rr]ođen[a]?\s+(?:{DATE}[.,]?\s*,?\s*)?na\s+(?=[{U}])', t)         # "rođen na Brdu Plavšića"
        if m:
            place = self.read_place(t[m.end():])
            if place:
                return place
        # "rodom od Bosanskog Novog", "rodom iz Rudne Glave", the Kalnički odred's "r. 1908; od Novog Marofa;"
        m = re.search(rf'\b[Rr]odom\s+(?:iz|od|sa)\s+(?=[{U}])|(?<=;\s)od\s+(?=[{U}])', t)
        if m:
            place = self.read_place(t[m.end():])
            if place:
                return place
        # a list's "iz X": first in the entry ("iz Novog Sada.", "iz sela Marinovac, srez timočki"), or after the name and
        # the trade in its first sentence ("Horvatić Miro, veterinar iz Zagreba, rođen 1913", "(1892) iz Kanostrevaca"),
        # where no verb stands before it ("došao iz", "izbegao iz", "prebačen iz")
        first = sentences(body)[0] if body else ''
        m = re.search(rf'(?:^|(?<=[\s(]))iz\s+(?P<selo>sela\s+|s\.\s*)?(?=[{U}])', first)
        if m and not FROM_VERB.search(first[:m.start()]):
            place = self.read_place(body[m.end():], inflected=not m.group('selo'))
            if place:
                return place
        # the duty first: "borac 3. bat., 1905, Skokuće, Prijepolje, zemljoradnik"; "borac 1. bat., r. Vertemilje";
        # "desetar, Krasovina, Danilovgrad, 1921"
        if code in DUTY_FIRST_BIO:
            parts = re.split(r',\s*', body, maxsplit=1)
            rest = parts[1] if len(parts) > 1 and self.no_place(clean_segment(parts[0])) else body
            rest = re.sub(rf'^(?:r\.\s*)?(?:{DATE}[.,]?\s*)?', '', rest)
            if re.match(rf'[{U}]', rest):
                return self.read_place(rest, inflected=False)
        # the Slovene rolls' address: "* 1917 Potok 29 pri Mozirju", "Zabiče 26, Ilirska Bistrica", "Osojnik 8 Semič", "por. Jarh, * 1925, Presladol"
        if code in SLOVENE_ROLLS:
            body2 = re.sub(rf'^(?:por|roj)\.\s+[{U}][\w-]+,\s*', '', body)
            m = re.match(rf'^(?:\*\s*1[89]\d\d[,\s]+)?(?P<village>[{U}][{L}]+(?:\s+[{U}]?[{L}]{{2,}})?)\s+\d{{1,3}}[a-z]?(?=[\s,;]|$)\s*,?\s*(?P<rest>[^†;\d]*)', body2)
            if m and m.group('village') not in NOT_VILLAGE:
                rest = m.group('rest').strip()
                if rest.startswith('pri '):
                    return self.read_place(m.group('village') + ' ' + rest, inflected=False)
                return self.read_place(m.group('village') + (', ' + rest if re.match(rf'[{U}]', rest) else ''), inflected=False)
            m = re.match(rf'^\*\s*1[89]\d\d[,\s]+(?=[{U}])', body2)
            if m and body2 != body:
                return self.read_place(body2[m.end():], inflected=False)
        # the year misread: "19211, Progar, zemljoradnik", "191:9, Belegiš"
        m = re.match(rf'^(?:\d{{5}}|\d{{3}}:\d)\s*,\s*(?=[{U}])', body)
        if m:
            return self.read_place(body[m.end():], inflected=False)
        return ''

    # ── death ────────────────────────────────────────────────
    # The Slovene books mark a death with a dagger: "† 1944 Pohorje" in the war (the parsers read those), and in the
    # rosters of survivors "† 1962", "† po osvoboditvi" (after liberation) or a bare "†" for one who has died since
    DAGGER_RE = re.compile(rf'†\s*[;,]?\s*(?:(?P<date>{DATE})|(?P<after>po\s+osvoboditvi|po\s+vojni))?\s*,?\s*(?P<rest>[^;]*)')

    def dagger(self, text: str) -> dict:
        m = self.DAGGER_RE.search(text)
        if not m:
            return {}
        if m.group('after'):
            return {'death_type': 'umro', 'death_date': re.sub(r'\s+', ' ', m.group('after'))}
        if not m.group('date'):
            return {'death_type': 'umro'}
        date = re.sub(r'\.?\s*god(?:ine|\.)$', '', m.group('date')).rstrip('.').strip()
        year = int(re.search(YEAR, date).group(0))
        out = {'death_type': 'poginuo' if year <= 1945 else 'umro', 'death_date': date}
        rest = m.group('rest')
        span = re.match(r'[—–-]\s*19[34]\d\b\s*,?\s*', rest)
        if span:
            # the Tomšičeva's "† 1942—1945 Trebnje": the book doesn't know the year, and 1942 is not the year he fell
            del out['death_date']
            rest = rest[span.end():]
        place = re.sub(r'^(?:v|pri|na|nad|pod)\s+', '', clean_segment(rest))
        if place and len(place) <= 60 and re.match(rf'^[{U}]', place) and not re.search(r'\d', place):
            out['death_place'] = place
        return out

    def death(self, text: str, place_re: re.Pattern | None = None, converted_only: bool = False) -> dict:
        """place_re: the form a book's place of death must have, else none is read; converted_only: only a place put
        in the nominative (a book whose places other units' data repeat in the case it prints)"""
        out = {}
        m = DEATH_RE.search(text)
        active = ACTIVE_DEATH_RE.search(text)
        taken = CAPTURED_THEN_RE.search(text)
        if taken and not (active and active.start() < taken.end()):
            active = taken
        verb_at = None
        mesto = re.search(r'mesto smrti\s*:\s*([^,;.]+(?:\s\([^)]*\))?)', text, re.I)
        if active and (not m or active.start() < m.start()):
            verb = next(v for k, v in active.groupdict().items() if v and re.fullmatch(r'v\d', k)).lower()
            out['death_type'] = next(k for stem, k in ACTIVE_KIND.items() if verb.startswith(stem))
            rest = AGENT_RE.sub('', text[active.end():], count=1)
            rest = re.sub(rf'^\s*[{U}]\w+\s+[{U}]\w+\s+(?=(?:u|na|kod|pri)\s)', '', rest)    # "Zaklao ga ustaša Adam Pištrić u Kuplenskom"
        elif not m:
            if mesto:
                out['death_place'] = clean_segment(mesto.group(1))
            elif '†' in text:
                out = self.dagger(text)
            return out
        else:
            kw = (m.group(1) or '').lower()
            out['death_type'] = DEATH_KW.get(kw, 'nestao')
            rest = text[m.end():]
            if kw[:5] in ('utopi', 'udavi'):
                rest = re.sub(r'^\s+se\b,?', '', rest)               # "utopio se, jula 1944, ...": the river follows
            verb_at = m
        # "poginuo i sahranjen u Čazmi", "umro i sahranjen u Ruševu": the place he was buried is where he died;
        # "podlegao ranama u ...": the wounds are no place
        # the scan's years ("19'45", "19- 1. 1945"); "Poginula je na ...", "Poginuo (nestao) 3. januara 1945"
        rest = re.sub(r"\b19'(\d\d)\b", r'19\1', rest)
        rest = re.sub(r'\b(\d{1,2})-\s(?=\d{1,2}\.\s*(?:18|19)\d\d)', r'\1. ', rest)
        rest = scan_slips(rest)
        rest = re.sub(r'^\s*,?\s*(?:je\s+)?(?:\((?:nestao|nestala|poginuo|poginula|umro|umrla)\)\s*)?', '', rest)
        rest = re.sub(r'^\s*,?\s*i\s+(?:je\s+)?(?:sahranjen|sahranjena|pokopan|pokopana)\b|^\s*ranama\b', '', rest)
        if re.match(rf'^\s*\.\s+[{U}]', rest):
            rest = ''                       # "hrabro poginuo. Član KPJ postao ...": the death's sentence ends at the verb
        # the death clause runs to the end of its sentence, or to "sahranjen" / a new clause
        clause = sentences(rest, units=True)[0] if rest.strip() else ''
        joined = rest.strip() and clause != sentences(rest)[0]     # a unit's cut word kept the clause going (UNIT_ABBREV)
        clause = clause.split(';')[0]                                        # "poginuo u NOB; zvani ...": a note follows
        # "Poginuo 20. IV. 1945. i sahranjen u Buku": nothing but the date before it, the burial place is where he fell
        clause = re.sub(rf'^(\s*(?:{DATE})\.?,?)\s*i\s+(?:je\s+)?(?:sahranjen|sahranjena|pokopan|pokopana)\b', r'\1', clause)
        clause = re.split(r'(?:[,;]|\s+i\b)?\s*(?:sahranjen|sahranjena|pokopan|pokopana|mesto sahrane|mjesto sahrane|a sahranjen|ostao na|nije sahranjen|'
                          r'ostao nesahranjen|nesahranjen|prenijet|prenesen|prenet|prenešen)', clause)[0]
        # not the day a wound was received: "Umro od rane zadobijene 29. septembra 1944. god. u borbi za ..."
        dm = next((d for d in DATE_RE.finditer(clause) if not re.search(r'\bzadobijen\w*\s+$', clause[:d.start()])), None)
        if dm and not 1941 <= int(re.search(YEAR, dm.group(0)).group(0)) <= 2000:
            dm = None                                                     # "umro u bolnici, 1926, Vršac" — that is the birth year
        if dm:
            date = re.sub(r'\.?\s*god(?:ine|\.)$', '', dm.group(0)).rstrip('.').strip()
            date = re.sub(r'^u\s', '', date)
            start = dm.start()
            if dm.group(0).startswith('u ') and start and clause[start - 1].isalpha():
                start += 2                                  # "u Šapcu marta 1945": the "u" is the end of the word before
            after = re.sub(r'^\.?\s*g(?:od)?\b\.?', '', clause[dm.end():])   # "1944. god s. Bukovice", "1942. g. na Motajici"
            if re.match(r'\.\s*\(', after) or (dm.group(0).endswith('godine') and after.startswith('.')):
                after = ''     # a remark: "Oruglica 29/30. jula 1944. (raznela ga bugarska granata)", "... 1942. godine. z"
            if clause[:start].strip():          # "u Korani 20. 6. 1943. kod Slunja": one place, not "u Korani . kod Slunja"
                after = re.sub(rf'^\.\s+(?={PREP}\s)', ' ', after)
                # how he fell, or on what way, said after the day: "kod katuna Zagorke 11. juna 1943. od avionske bombe", "u
                # selu Međaš, kod Kalesije, juna 1943. u povratku sa Sutjeske", "na Visu aprila 1944., pad aviona"
                #  (where a place stands before the day: not "1944. godine od avionske bombe kod Sokolca")
                if re.search(rf'\b{PREP}\s+(?:\w+\s+)?[{U}]', clause[:start]) and (
                        re.match(r'^[\s.,]*u\s+povratku\b', after) or not re.search(rf'\b(?!za\s){PREP}\s+(?:\w+\s+)?[{U}]|,\s*[{U}]', after)):
                    after = re.sub(r'^[\s.,]*(?:od\s|u\s+povratku\b|nesretnim\b|pad\s+aviona\b|borbi\s).*$', '', after)
            night = re.search(r'\d{1,2}\s?/\s?$', clause[:start])         # "u noći 28/29. decembra 1943": the day it ended
            either = re.search(r'\d{1,2}\.\s+ili\s+$', clause[:start])    # "10. ili 12. maja 1945": as printed
            if night:
                start = night.start()
            elif either:
                start = either.start()
                date = either.group(0) + date
            elif re.search(r'\d[.,]$', clause[:start]):
                date = re.search(YEAR, date).group(0)                     # "Senja 2.9. IV 1945": the day is garbled, the year is not
            out['death_date'] = date
            clause = clause[:start] + ' ' + after
        elif verb_at is not None:
            pre = before_verb_date(text[:verb_at.start()], text[verb_at.end():])
            if pre:
                out['death_date'] = pre
        if verb_at is not None and kw[:5] in ('utopi', 'udavi') and re.search(r'19(?:4[6-9]|[5-9]\d)', out.get('death_date') or ''):
            out['death_type'] = 'umro'                  # "utopio se 1948"
        clause = fight_words(clause)
        # how he was killed, before the place: "ubijen vješanjem u Rasinji", "ubijen nožem kod Pakraca"
        clause = re.sub(r'^\s*,?\s*(?:vješanjem|vešanjem|klanjem|nožem|kamom|batinama|maljem|sjekirom|sekirom)\b', ' ', clause)
        # "poginuo kao ranjenik u Centralnoj bolnici na Sutjesci": the words go, not the place
        clause = re.sub(r'\bkao\s+(?:teški\s+|teško\s+)?(?:ranjenik|ranjenica|bolesnik|bolesnica|ranjen[a-z]*)\b', ' ', clause)
        # where lands meet is no place the site can name: "na tromeđi Bosne, Crne Gore, Srbije" (the cut of the duty below
        # took "kao borac Pratećeg bat. ... na tromeđi Bosne" to the comma and left "Crne Gore, Srbije")
        clause = re.sub(r'\bna\s+tromeđi\b.*$', '', clause)
        # right after the verb the duty stands before the place: "Poginuo kao borac 2. brig. 8. div. kod Tržića", "kao komandant u 35. div. na Zuleševu"
        clause = re.sub(rf'^\s*,?\s*kao\s+[^,]*?(?=\s(?:kod|u|na|pri)\s+[{U}]|,|$)', ' ', clause)
        # and the unit he fell in, where a unit's word is cut short in it: "Poginuo u 1. bat. 3. brig. 6. lič. prol. DNT u
        # Srijemu", "u 2. bat. 3. ličke brig. u Ribniku", "u 1. četi 2. bat. 1. LPO u Ličkom Novom" (DEATH_NOISE_RE below
        # takes "u 21. diviziji" before "ispred Pleternice")
        clause = re.sub(rf'^\s*,?\s*u\s+\d+\.\s*(?:(?:bat|brig|div|odr|korp)\.|(?:bat|brig|div|čet|odr|korp)\w*'
                        rf'(?=[^,]*?\b(?:bat|brig|div|odr|korp)\.))[^,]*?'
                        rf'(?=\s(?:kod|u|na|pri|v|blizu|ispred|iznad|ispod|između|iza|preko|pored|kraj|oko)\s+'
                        rf'(?:s\.\s*|sela\s+|selu\s+|rejonu\s+|području\s+|okolini\s+)?[{U}]|,|$)', ' ', clause)
        clause = re.sub(r'\s+kao\s+.*$', '', clause)                     # "poginuo 1943. kao borac 19. divizije"
        # a cause naming the enemy before the place: "od talijanskog bombardiranja u Pazarištu", "od neprijateljskih
        # snaga kod Stoca" (ENEMY_RE below would take "od talijanskog" alone and leave "bombardiranja u Pazarištu")
        clause = re.sub(rf'^[\s,.]*od\s+{_ENEMY}(?:\s+[^,]*?)??(?=,|\s+(?:u|na|kod|v|pri)\s|$)', '', clause)
        # the unit he fell in, named after the place by an ordinal word or set off by a comma: "kod Mojkovca, u Petoj
        # crnogorskoj proleterskoj brigadi", "u IV Crnogorskoj brigadi", "na Sutormanu u Prvoj crnogorskoj brigadi
        # narodne odbrane", "u Brajićima, u Lovćenskom NOP odredu", "na Ibru, u Četvrtoj crnogorskoj "proleterskoj brigadi"
        _unit = r'(?:[Bb]ri[gG]ad|[Dd]ivizij|[Kk]orpus|[Bb]ataljon|[Oo]dred)\w*\b.*$'
        clause = re.sub(r',?\s*\b[uU]\.?\s+(?:[IVX]{1,4}\.?|(?:[Pp]rv|[Dd]rug|[Tt]reć|[Čč]etvrt|[Pp]et|[Šš]est|[Ss]edm|[Oo]sm|'
                        r'[Dd]evet|[Dd]eset|\w+naest)\w*)\s+(?:[\w-]+\s+){0,3}' + _unit, '', clause)
        clause = re.sub(r',\s*[uU]\.?\s+(?:\S+\s+){1,4}' + _unit, '', clause)   # (not "..., u Bataljonu od marta 1943")
        # a cause naming the enemy after the place: "u Dobroti kod Kotora od njemačke zasjede" (ENEMY_RE below would
        # take "od njemačke" alone and leave "zasjede" as the place's tail)
        clause = re.sub(rf'\s+od\s+{_ENEMY}{_LEADER}\s+(?:zasjed|zased|napad|bombardiran|metk|granat|min|avion|patrol)\w*[.,]?\s*$',
                        '', clause)
        # what was going on there, said after the place: "u Moravi prilikom borbe", "u Savi pri prelasku za Slavoniju", "u Limu u poterama bandi"
        going = re.search(r'[\s,.(]+(?:poginu\w+\s+)?(?:(?:i\s+to\s+)?prilikom|nesretnim|nesrećnim|pri\s+(?:povratku|prelasku|prebacivanju)|u\s+poterama)\b', clause)
        if going and re.search(rf'(?:\b{PREP}\s+(?:\w+\s+)?|^[\s.,–—-]*)[{U}]\w', clause[:going.start()]):
            clause = clause[:going.start()]
        clause = BATTLE_RE.sub(' ', clause)
        clause = ENEMY_RE.sub(' ', clause)
        # another version after "ili" ("u Komletincima ili 23. januara kod Mohova"), the unit after "u sastavu" or "iz"
        clause = re.sub(r',?\s*\bu\s+sastavu\b.*$|\s+iz\s+\d+\.\s.*$|\s*\(?\bili\b.*$', '', clause)
        clause = DEATH_NOISE_RE.sub(' ', clause)
        clause = re.sub(r'\b(?:u borbi|u napadu|u akciji|u zarobljeništvu|u bolnici|u logoru|u zatvoru|u ratu|u NO[BR](?:-[iu])?|u noći|noću)'
                        r'(?![\w-])\s*', '', clause)
        # a massacre is no place: "u Vranićkom pokolju", "u pokolju Vranićana"
        clause = re.sub(rf'\bu\s+(?:[{U}]\w+\s+)?pokolju(?:\s+[{U}]\w+)?', '', clause)
        # an offensive is no place: "poginuo u V ofanzivi", "u Grmeču u toku četvrte neprijateljske ofanzive", "na Grmeču
        # tokom četvrte neprijateljske ofanzive"
        clause = re.sub(r'(?:\bu\s+toku\s+|\btokom\s+|\bu\s+)?\b(?:[IVX]+\.?|prv\w*|drug\w*|treć\w*|četvrt\w*|pet\w*|šest\w*|sedm\w*)\s+'
                        r'(?:neprijateljsk\w+\s+)?ofanziv\w*[,.]?\s*', '', clause, flags=re.I)
        clause = re.sub(r'(?:,\s*|\s+)(?:i tu|gde|gdje|protiv|dok|pošto|jer|kada|kad|zajedno|sa(?=\s))\b.*$', '', clause)   # "kod Vrbovca i tu", "..., gdje je i", "(u borbi) sa SS-ovcima"
        clause = re.sub(r'\s*\((?:nema|drugih|nedostaju|ostali)[^)]*\)?', '', clause)
        clause = re.sub(rf'^[{U}]\.,\s*', '', clause.strip())                # "S., Soljani" (OCR)
        clause = re.sub(r'^[\s,.]*(?:od|usled|uslijed|zbog)\s+[^,]*?(?=,|\s(?:u|na|kod|v|pri)\s|$)', '', clause.strip())   # cause of death
        # a hospital is where, not a place: "u Vojnoj bolnici u Šapcu", "u Divizijskoj bolnici"; not a town's ("u
        # Zagrebačkoj bolnici" names the town)
        clause = re.sub(r'\b(?:u|v)\s+(?:(?:Centraln|Divizijsk|Vojn|Korpusn|Oblasn|Brigadn|Partizansk|Armijsk)\w*\s+)?bolnici\b'
                        r'(?:\s+br\.\s*\d+)?(?:\s+(?:NOVJ|NOV(?:\s+i\s+POJ)?|VŠ|(?:[IVX]+\.?\s+)?(?:\w+\s+)?(?:armije|divizije|korpusa|brigade)|'
                        r'[IVX]+\.\s*\w+|\w+\s+vojnog\s+područja))?\s*(?:u\s+MSB\b)?', '', clause, flags=re.I)
        clause = re.sub(r'\(\s*(?:V[SŠ])?\s*\)', '', clause)                    # "na Sutjesci (u Centralnoj bolnici VŠ)"
        # "u bolnici" went with the words of a battle above, its army's name stays: "NOVJ u Jelsi, Hvar"
        clause = re.sub(r'^\s*(?:NOVJ|NOV(?:\s+i\s+POJ)?|VŠ)\b\s*', '', clause.strip())
        clause = re.sub(r'\b(?:S|SH)VPB(?:-\w+)?\b[,\s]*', '', clause)           # the Slovene partisan hospitals' codes
        # words of a time or a circumstance beside the place: "u Sremskoj Mitrovici. krajem novembra (ili početkom
        # decembra)", "u Beogradu poslije težeg ranjavanja", "nakon teškog ranjavanja u Mostaru", "(uhvaćen pri liječenju"
        clause = re.sub(r'\b(?:nakon|poslije|posle)\s+(?:te[šž]\w+\s+)?ranjavanja\b', '', clause)
        clause = re.sub(r'[.,]?\s*\b(?:krajem|početkom|polovinom|sredinom)\b.*$', '', clause)
        clause = re.sub(r'\s*\(?\buhvaćen\w*\b.*$|\s*\bpri\s+(?:lij?ečenju|amputaciji)\b.*$', '', clause)
        # and the cause after the place, with whatever follows it (where he was wounded, by whom): "u Šapcu od posledica
        # ranjavanja", "u selu Koprivni kod Modriče od zadobijenih rana", "Knin od rana zadobijenih na Runjevici",
        # "u Šapcu od strane Nemaca", "Tuzla, ili je umro od tifusa"
        clause = re.sub(r'[\s,.(]*(?:(?:ili\s+je\s+)?umr[oal]\w*\s+)?\b(?:od|usled|uslijed|zbog)\s+(?:posledic|posljedic|zadob|rana\b|rane\b|'
                        r'ranjav|teškog|tešk|tifus|p[j]?egav|bolest|ratnih|rata\b|unutrašnj|iscrplj|smrzav|promrzav|kontuz|oboljen|trovanj|'
                        r'logorsk|strane\b|Igmanskog|avionsk|pada\b|gladi\b|meningit|difterij)\w*.*$', '', clause, flags=re.I)
        place = DUTY_AFTER_PLACE.sub('', clause)                            # "s. Topola kod Banja Luke, ekonom čete"
        if not re.search(r'\b[A-ZČĆŽŠĐ]{3,}\b', place):                     # unless the next entry's NAME is glued on
            clause = place
        clause = clean_segment(re.sub(r'\s+(\))', r'\1', re.sub(r'\s+', ' ', clause)))
        clause = TRAILING_MONTH_RE.sub('', clause)                          # "na Neretvi februar—mart 1943": its first month
        # the place as the reader can convert it ("kod sela Ravanaca" is "kod Ravanaca"); where the site doesn't know
        # it, the place is kept as printed
        conv = place_words(clause)
        if mesto:
            out['death_place'] = clean_segment(mesto.group(1))
        elif (conv and len(conv) <= 70 and not re.search(r'\d', conv)
              and not re.fullmatch(r'(?:[uU]\s+)?NO[BRV]\w*', conv)                # "poginuo 1943. u NOBu, U 4. ofanzivi": the war, no place
              # no unit: "prilikom napada II krajiške brigade i Romanijskog partizanskog odreda na Brezu"
              and not re.search(r'\b(?:brigad|odred|bataljon|divizij|korpus)\w*', conv, re.I)
              # every part a place: not "u Centralnoj , bolnici u Sandžaku", "Sombor, uisled i teških rana"; nor, in a clause a
              # unit's cut word kept going, a text glued on after a lone full stop ("bat. PO »Velebit« u Ploči 26. 3. 1942.
              # fašističkog terora i poginulih u španjolskom"; elsewhere "na Sutjesci . u Centralnoj bolnici" is cut below)
              and not (joined and re.search(r'\s\.\s', conv))
              and all(re.match(rf'^(?:{PREP}\s+)?(?:s\.\s)?[{U}]', p.strip()) for p in conv.split(','))
              and (place_re is None or place_re.fullmatch(clause))):
            place = self.nominative(conv)
            if place == conv and conv != clause and not all(self.places.get(p.strip()) for p in conv.split(',')):
                place = clause
            if not converted_only or self.in_nominative(conv, place):
                out['death_place'] = place
        return out

    @staticmethod
    def in_nominative(clause: str, place: str) -> bool:
        """Every part of the place was put in the nominative, or was printed in it: after "za" a masculine or neuter
        ("za Knin", "za Očestovo"), not "za Rečinu"; never one left as printed after "kod", "na", "u" ("kod Poličnika")"""
        printed, got = [p.strip() for p in clause.split(',')], [p.strip() for p in place.split(',')]
        if re.match(rf'^{PREP}\s', place) or len(printed) != len(got):
            return False
        for p, g in zip(printed, got):
            m = re.match(rf'^({PREP})\s+(.*)$', p)
            prep, bare = (m.group(1), m.group(2)) if m else ('', p)
            if g == bare and (prep not in ('', 'za') or bare.endswith('u')):
                return False
        return True

    def table_22_division(self, text: str) -> dict:
        """22. divizija's table of the fallen, its cells joined by commas, any of them may be empty: the birthplace, the
        day and the place of death ("Pakleštica, 12. IV 1945, Bosut", "4. X 1944, D. Slatina", "Bogojevac, 2. II 1945,
        (umro od rana u Šapcu)"). Without a date the cells can't be told apart."""
        segs = [s.strip() for s in re.split(r';\s+', text)[-1].split(',')]   # "(Rus); SSSR, ...": a note first
        i = next((k for k, s in enumerate(segs) if re.search(r'\d', s)), None)
        if i is None or not re.search(YEAR, segs[i]):
            return {}
        born, date, place = ', '.join(segs[:i]), segs[i], ', '.join(s for s in segs[i + 1:] if s)
        out = {'death_type': 'poginuo'}                                    # a list of the fallen
        if born and re.match(rf'^[({U}]', born) and not re.search(r'[\d;|]', born):
            out['birth_place'] = born
        dm = DATE_RE.fullmatch(date)
        if dm:
            out['death_date'] = re.sub(r'\.?\s*god(?:ine|\.|\b)$', '', date).rstrip('.').strip()
        fate = place.lower()
        if re.search(r'\bumr', fate):
            out['death_type'] = 'umro'
        elif 'streljan' in fate:
            out['death_type'] = 'streljan'
        elif 'nesta' in fate:
            out['death_type'] = 'nestao'
        # where he died of his wounds: "Sakar (umro u Šapcu)", "(umro od rana u Šapcu)", "umro u Beogradu"
        later = (re.search(rf'\(\s*(?:umro|umrla)\b[^()]*?\b(u|kod|na)\s+([{U}][^()]+)\)', place)    # not "(umro kod kuće)"
                 or re.match(rf'^(?:umro|umrla|streljan|nestao)\s+(u|kod|na)\s+([{U}][^()]+)$', place))
        if later:
            at = later.group(2).strip()
            nom = self.nominative(f'{later.group(1)} {at}')
            out['death_place'] = at if nom.startswith(later.group(1) + ' ') else nom
        elif not re.search(r'\bumr', fate) and re.fullmatch(rf'[{U}][^();|]*(?:\([^();|]+\))?', place):
            out['death_place'] = place                                    # the column prints the nominative
        return out

    @staticmethod
    def date_34_division(cell: str) -> str:
        """34. divizija's date of death: "07.09.44" = 7. 9. 1944 (as its parser writes it), "04.1945" = travnja 1945,
        "trav. 45", "jes.1944" = jesen 1944, "1943"; a cell the scan garbled ("14.1044") gives nothing."""
        c = cell.strip(' .,-—')
        m = re.fullmatch(r'(\d{1,2})[.,-]\s?(\d{1,2})(?:[.,-]\s?|\s)(?:19)?(4[1-5])', c)
        if m:
            day, mon = int(m.group(1)), int(m.group(2))
            return f'{day}. {mon}. 19{m.group(3)}' if 1 <= day <= 31 and 1 <= mon <= 12 else ''
        m = re.fullmatch(r'(\d{1,2})[.,]\s?(?:19)?(4[1-5])', c)
        if m:
            mon = int(m.group(1))
            return f'{HR_MONTHS[mon - 1]} 19{m.group(2)}' if 1 <= mon <= 12 else ''
        m = re.fullmatch(r'(?:19)?(4[1-5])', c)
        if m:
            return f'19{m.group(1)}'
        m = re.fullmatch(rf'([{L}]+)\.?[\s.-]*(?:19)?(4[1-5])', c.lower())
        if m:
            word, year = m.group(1), f'19{m.group(2)}'
            mon = next((n for stem, n in HR_MONTH_STEMS if word.startswith(stem)), None)
            if mon:
                return f'{HR_MONTHS[mon - 1]} {year}'
            season = next((s for stem, s in HR_SEASONS if word.startswith(stem)), None)
            return f'{season} {year}' if season else year if word == 'pro' else ''
        return ''

    # ── locative/genitive -> nominative, only when the result is a known place ──
    _WORD_RULES = [
        ('ima', 'i'), ('ama', 'e'), ('iji', 'ija'), ('ci', 'ka'), ('ci', 'ca'), ('zi', 'ga'), ('si', 'ha'), ('u', ''), ('u', 'o'), ('u', 'a'),
        ('ju', 'j'), ('ju', 'je'), ('om', 'o'), ('em', 'e'), ('i', 'a'), ('i', 'e'), ('oj', 'a'), ('oj', 'o'), ('om', 'i'), ('om', ''), ('em', 'i'),
        ('eg', 'i'), ('og', 'i'), ('og', 'o'), ('e', 'a'), ('a', ''), ('a', 'o'), ('a', 'e'), ('a', 'i'), ('ova', 'ovi'), ('eva', 'evi'), ('aca', 'ci'),
        ('ije', 'ija'), ('ske', 'ska'), ('ke', 'ka'), ('cu', 'ec'), ('cu', 'ac'), ('ca', 'ac'), ('ca', 'ec'), ('ga', 'g'), ('ka', 'ak'), ('e', 'i'), ('ih', 'i'), ('i', 'o'),
        ('aka', 'ci'), ('ra', 'ar'), ('ru', 'ar'),                                # "u Zadru" = Zadar
        ('pcu', 'bac'), ('pca', 'bac'), ('ocu', 'olac'), ('oca', 'olac'),          # "u Šapcu" = Šabac, "u Stocu" = Stolac
    ]

    # Endings the rules above lack (2026-10-27): a neuter in -e after a soft consonant ("u Užicu" Užice, "u Jajcu"
    # Jajce, "na Tjentištu" Tjentište, "u Goraždu" Goražde), a dropped a ("u Čačku" Čačak, "u Ripnju" Ripanj, "kod
    # Kaknja" Kakanj, "u Grblju" Grbalj, "u Metku" Medak) and Varoš ("kod Nove Varoši"). Not -ći to -ć: "Peći" is a
    # village's own name too (near Ključ, Bosansko Grahovo), and so are the plurals "Vranići", "Drinići".
    # The vote counts the genitives the records stored ("kod Užica", "kod Kaknja"), so without them "u Užicu" was Užica
    # (87 against Užice's 580). A reading they give replaces one of the rules above only where the vote counts it twice
    # as often ("u Križu" stays Križ, Križe 48 to 38)
    _STRONG_RULES = [
        ('cu', 'ce'), ('ću', 'će'), ('ču', 'če'), ('đu', 'đe'), ('šu', 'še'), ('štu', 'šte'), ('šću', 'šće'), ('ždu', 'žde'),
        ('ku', 'ak'), ('tku', 'dak'), ('tka', 'dak'), ('nju', 'anj'), ('nja', 'anj'), ('lju', 'alj'), ('lja', 'alj'), ('oši', 'oš'),
    ]
    # Used only where no other rule finds a place, for a place the vote counts five times: a neuter in -e after
    # another consonant ("u Velikom Laolu" Veliko Laole; "u Dunavu" stays Dunav, "u Mostu" Most) and a neuter plural
    # ("u Pljevljima" Pljevlja, "u Koritima" Korita; "u Karlovcima" stays Karlovci, the vote's Karlovca being
    # Karlovac's genitive, and "u Mravićima" Mravići)
    _WEAK_RULES = [('u', 'e'), ('ima', 'a')]

    def _variants(self, word: str, rules=None) -> list[str]:
        """The word and its nominatives by the rules, in the rules' order: _known keeps the first of two forms the
        corpus knows equally often ("u Jezdini": Jezdina before Jezdine), where a set's order changed from run to run"""
        out = {word: None}
        for suf, rep in rules or self._WORD_RULES:
            if word.endswith(suf) and len(word) - len(suf) >= 2:
                out.setdefault(word[:-len(suf)] + rep, None)
        return list(out)

    def _known(self, phrase: str, locative: bool = False) -> str | None:
        """locative: the phrase follows "u" ("u Gradačcu"), so a form read earlier as printed may be in the corpus
        too; a nominative far more common than it wins."""
        words = phrase.split()
        if not words or len(words) > 4:
            return None
        if phrase == 'Pljevalja':
            return 'Pljevlja'                                             # "kod Pljevalja": no rule below makes it that
        n0 = self.places.get(phrase, 0)
        if n0 and not locative:
            return phrase                                                 # already a known nominative
        old = self._vote(phrase, words, n0, locative, self._WORD_RULES)
        ends = tuple(s for s, _ in self._STRONG_RULES + self._WEAK_RULES)
        if not any(w.endswith(ends) for w in words):
            return old
        table = case_table()
        if phrase in table['kept']:
            return old                                                    # read against its entries and left as printed
        plain = old is None or old == phrase
        new = self._vote(phrase, words, n0, locative, self._WORD_RULES + self._STRONG_RULES)
        if new != old and not (new and self.places.get(new, 0) >= 3
                               and (plain or self.places.get(new, 0) >= 2 * self.places.get(old, 0))):
            new = old
        if new is None or new == phrase:
            weak = self._vote(phrase, words, n0, locative, self._WORD_RULES + self._STRONG_RULES + self._WEAK_RULES)
            if weak and weak != phrase and self.places.get(weak, 0) >= 5:
                new = weak
        if new != old and table['forms'].get(phrase, new) != new:
            return old                                                    # the table reads it otherwise: "u Brocu" Brodac
        return new

    def _vote(self, phrase: str, words: list, n0: int, locative: bool, rules) -> str | None:
        best = None
        for combo in product(*(self._variants(w, rules) for w in words)):
            cand = ' '.join(combo)
            n = self.places.get(cand, 0)
            if cand != phrase and n and (best is None or n > best[0]):
                best = (n, cand)
        if n0 and not (best and best[0] >= (max(5, n0 / 2) if locative else 3 * n0)):
            if locative and not best and len(words[-1]) >= 7 and re.search(r'(?:ima|ama)$', words[-1]):
                return None                     # "u Mucalovićima": a plural's locative that a record kept, not a nominative
            return phrase
        return best[1] if best else None

    def nominative(self, clause: str, keep: bool = False, locative: bool = False) -> str:
        """'na Sutjesci' -> 'Sutjeska'; 'u selu Grabovo kod Vukovara' -> 'Grabovo, Vukovar'; unknown -> as printed
        (keep=True: unknown parts stay as they are, the known ones are still converted; locative=True: the clause
        followed "u", its first part is in the locative)."""
        bracket = re.match(r'^(.*\S)\s*(\([^()]*\))$', clause)
        if bracket:                                                       # "Gornjem Zirovcu (Dvor na Uni)": its municipality stays
            return f'{self.nominative(bracket.group(1), keep, locative)} {bracket.group(2)}'
        parts = [p for p in re.split(r',\s*|\s+-\s+|\s+(?=kod\s|pri\s)', clause) if p.strip()]
        names, bare = [], []
        for p in parts:
            prep = re.match(rf'^{PREP}\s+', p.strip())
            p = re.sub(rf'^{PREP}\s+', '', p.strip())
            p = re.sub(r'^(?:selu|selo|s\.)\s+', '', p)
            bare.append(not prep or prep.group(0).strip() in ('s.', 'selo', 'u mestu', 'u mjestu'))
            known = self._known(p, locative=(locative and not names) or not bare[-1])   # after u/kod/na: inflected
            if not known:
                if keep or bare[-1]:
                    names.append(p)                                       # printed in the nominative already: "s. Nijemci, Vinkovci"
                    continue
                return clause
            names.append(known)
        return ', '.join(dict.fromkeys(names)) if names else clause

    # ── rank / unit ──────────────────────────────────────────
    @staticmethod
    def ranks(text: str) -> str:
        found = []
        # "borac-ranjenik", "Borac-telefonista", "borac-puškomitraljezac": two words, the second a duty or none
        text = re.sub(rf'\b([Bb]or(?:ac|ka))-(?=[{L}])', r'\1, ', text)
        for m in RANK_RE.finditer(text):
            r = m.group(1).lower().replace('polit. ', 'politički ').replace('skoj-a', 'SKOJ-a')
            r = re.sub(r'\bpolitkomesar(a?)\b', r'političkog komesar\1' if False else r'politički komesar\1', r)
            r = r.replace('zamjenik politički komesara', 'zamjenik političkog komesara').replace(
                'zamenik politički komesara', 'zamenik političkog komesara').replace(
                'pomoćnik politički komesara', 'pomoćnik političkog komesara')
            r = re.sub(r'^st\.\s?vodnik$', 'stariji vodnik', re.sub(r'^ml\.\s?vodnik$', 'mlađi vodnik', r))   # "st.vodnik"
            # "komandant 2. bataljona", "delegat prvog voda": the number is the unit's, not the duty's; the scan's "ćete"
            r = re.sub(rf'\s(?:\d{{1,2}}|[ivx]{{1,4}})\.?\s(?={_UNITS_GEN}\b)', ' ', r)
            r = re.sub(r'\b(?:prvog|drugog|trećeg|četvrtog|\d\.)\s(?=voda$)', '', r).replace('ćete', 'čete')
            if r not in found:
                found.append(r)
        # a specific function makes the generic "borac" redundant; "politički komesar" is covered by "politički komesar brigade"
        if len(found) > 1 and 'borac' in found:
            found.remove('borac')
        found = [r for r in found if not any(o != r and o.startswith(r + ' ') for o in found)]
        return ', '.join(found[:3])

    @staticmethod
    def unit_text(t: str) -> str:
        """The printed forms of a sub-unit number, made regular for UNIT_RE"""
        # glued to the word before it: "u 3. četi2. bataljona", "u 1. četiZ. bataljona" (4. srpska; Z is the Cyrillic З
        # the text layer reads for the digit 3 there)
        t = re.sub(rf'(?<=[{L}])(?=(?:\d{{1,2}}|Z)\.\s?(?:bataljon|bat\.|čet[aeiu]\b))', ' ', t)
        t = re.sub(r'(?<=\b(?:18|19)\d\d[.,])(?=\d{1,2}\.\s?(?:bataljon|bat\.|čet[aeiu]\b))', ' ', t)   # "1944.1. četa"
        t = re.sub(r'(?<![\w.])Z(?=\.\s?(?:bataljon|bat\.|čet[aeiu]\b))', '3', t)
        # a battalion number printed without its dot or with an epithet in brackets: "1 bat", "1944,1 bataljon",
        # "4 (ruskog) bataljona" (7. vojvođanska's 4th battalion was the Russian one)
        t = re.sub(rf'(?<![\w.])(\d{{1,2}})\.?\s?(?:\([{L}]+\)\s?)?(?=(?:bataljon|bat\b))', r'\1. ', t)
        # a comma after the Roman numeral: "u brigadi od januara 1944, VI, bataljon"
        t = re.sub(r'(?<![\w.])([IVX]{1,4}),\s?(?=bataljon)', r'\1 ', t)
        return t

    # A numbered company or battalion named for its district: "borac 1. zlatiborske čete" (Užički odred),
    # "3. kordunaškog bataljona"
    NAMED_UNIT_RE = re.compile(rf'(?<![\w.])(\d{{1,2}})\.\s?([{L}]+?(?:sk|čk|šk|ck))(?:a|e|oj|u|i|og|oga|om|ome)\s+'
                               rf'(čet[aeiu]|bataljon[au]?)\b')

    @staticmethod
    def unit(text: str) -> str:
        # 2. dalmatinska: "U NOV od 1941. u Kamešničkoj četi ... U 2. dalm. brigadi od ...": the units before the brigade
        t = re.split(r'\b(?:u NOV|U NOV)\s+od\b', text)[0] if re.search(r'\bu 2\. dalm', text, re.I) else text
        t = Extractor.unit_text(t)
        units = [p for p in Extractor.numbered_units(t).split(', ') if p]
        # A company or battalion named for its district, for a level the numbers above leave empty
        # ("2. bataljon ... u 5. mitraljeskom bataljonu" stays the 2nd)
        named = Extractor.NAMED_UNIT_RE.search(t)
        # not another brigade's battalion: "upućen ... u 5. ruski bataljon 5. crnogorske prolet. brigade"
        if named and not re.match(r'\s+\d{1,2}\.\s+[\w.]+\s+(?:[\w.]+\s+)?brigad', t[named.end():]):
            num, stem, kind = named.groups()
            battalion = not kind.startswith('čet')
            label = f"{num}. {stem.lower()}{'i bataljon' if battalion else 'a četa'}"
            if not any(('bataljon' in p) if battalion else re.match(r'\d+\.\s(?:\S+\s)?četa$', p) for p in units):
                units = units + [label] if battalion else [label] + units
        return ', '.join(units)

    @staticmethod
    def numbered_units(t: str) -> str:
        parts, seen = [], set()
        for rx, fmt in SPECIAL_UNITS:
            m = rx.search(t)
            if m:
                val = fmt.format(m.group(1).lower()) if '{}' in fmt else fmt
                parts.append(val)
                seen.add('bataljon' if 'bataljon' in val else 'četa')
        order = {'vod': 0, 'desetina': 0, 'četa': 1, 'bataljon': 2}
        found = {}
        for m in UNIT_RE.finditer(t):
            num, kind = m.group(1), m.group(2).lower().rstrip('.')
            kind = {'č': 'četa', 'čete': 'četa', 'četi': 'četa', 'bat': 'bataljon', 'batalj': 'bataljon', 'bataljona': 'bataljon', 'bataljonu': 'bataljon',
                    'desetine': 'desetina', 'voda': 'vod', 'vodu': 'vod'}.get(kind, kind)
            if kind in found or kind in seen:
                continue
            if re.fullmatch(r'[IVX]{1,4}', num.upper()) and kind != 'bataljon':
                continue
            found[kind] = f'{num} {kind}' if not num.endswith('.') or kind != 'bataljon' or True else f'{num} {kind}'
        units = [found[k] for k in sorted(found, key=lambda k: order[k])]
        return ', '.join(units + parts)

    def extract(self, info: str, code: int, duty_first: bool = False, read: bool = False) -> dict:
        """read: an entry of a parser's unit that is read all the same (READ_IN_PARSER_UNITS)"""
        if code in PARSER_FIELDS and not read:
            return {}
        text = NICK_PREFIX.sub('', info or '').strip()
        text = re.sub(r'\s*\((?:općina [^)]*|ČSSR)\)$', '', text)          # 17. slavonska: section the soldier was listed under
        text = same_year(re.sub(r'\s+', ' ', text))
        if not text or len(text) < 3:
            return {}
        # a list's span of years, an end of it often lost, and nothing else ("Kanižarica —1944", "Sela, 1927—", the
        # Slovene lists of the fallen, whose parser reads only a whole span)
        span = OPEN_SPAN_RE.fullmatch(text)
        if span and (span['born'] or span['died']):
            out = {}
            if span['place']:
                out['birth_place'] = span['place'].strip(' ,.')
            if span['died']:
                out['death_date'] = span['died']
            return out
        # a dash between a village and its municipality, or between the villages of one heading (Hrvatsko zagorje's
        # "rođen 1917. u Kostel Bregu—Pregrada", the Karlovac lists' "Pavlovac—Vrebac—Zavode, općina Medak: 1904,
        # Vrebac"): a comma, so the village is read in the nominative and the entry's own village wins
        # (after a preposition the scan's dash is nothing, "u — Staniseljićima"; in a town's name a hyphen, "Kotor—Varoš")
        group_heading = re.match(rf'[^:;.]*[{L}]\s*—\s*[{U}][^:;.]*:\s', text) is not None
        text = re.sub(rf'(?<=[{L}])\s*—\s*(?=[{U}])', lambda m: dash_as(text, m), text)
        # a month the scan read with a capital inside it: "krajem oKtobra 1944"
        text = re.sub(rf'\b[{L}]+[{U}][{L}]*\b', lambda m: m.group(0).lower() if m.group(0).lower() in MONTH_SET else m.group(0), text)
        text = re.sub(rf'\bSI\.(?=\s?[{U}])', 'Sl.', text)                   # "kod SI. Broda": Sl(avonskog), the l read as I
        if code == 96:
            return self.table_22_division(text)
        place_re, converted_only = None, False
        if code == 101:
            # 12. hercegovačka: "iznad Ivanice-Dubrovnik", "u Vilusima-Crna Gora": the village, then its municipality
            text = re.sub(rf'(?<=[{L}])-(?=[{U}])', ', ', text)
            text = re.sub(r'\bčet\^', 'čete', text)                         # "Zamjenik komandira čet^."
        if code == 103:
            # 6. dalmatinska's text layer reads the digit 2 as Ž: "kod Livna Ž9. XII 1943", "za Mostar 1Ž. II 1945"
            text = re.sub(r'(?<!\w)[\dŽ]*Ž[\dŽ]*(?=\.)', lambda m: m.group(0).replace('Ž', '2'), text)
            # and its Roman months I and II as 1 and 11: "za Smoković 5. 1 1944", "kod Mostara 22. 11 1945"
            text = re.sub(r'(?<=\d\.\s)1{1,3}(?=\s(?:18|19)\d\d)', lambda m: 'I' * len(m.group(0)), text)
            text = re.sub(rf'(?<=[{L}])\s*—\s*(?=[{U}])', ', ', text)           # "kod Livna— Dragnić"
            place_re = PLACE_103
            converted_only = True
        if code == 50:
            text = re.sub(r'\bpog\.', 'poginuo', text)                    # 12. dalmatinska's abbreviation
            # its day and month without a year ("poginuo 27. 4. kod Klane"; the parser dated it by the heading)
            text = re.sub(r'\b(poginu[ol]a?|umr[ol]a?)\s+\d{1,2}[.,]\s*\d{1,2}\.(?!\s*19)\s*', r'\1 ', text)
        if code == 22:
            # 7. vojvođanska abbreviates its fallen, which the reader passed over until 2026-12-14 (678 men, 436 of them
            # with no death of their own on the card): "pog. 7.03.1945, Bolman.", "pog, 20.01.1945, Adolfovac."
            text = re.sub(r'\bpog\s*[.,]\s*', 'poginuo ', text)
            text = re.sub(r',\s*7\.\s?VUB(?:/P)?\.?$', '', text)          # "pog. 7.03.1945, Bolman, 7. VUB/P.": the brigade
            text = re.sub(r'\bŠvap\.\s+(?=Bazij)', 'Švapsko ', text)        # "Švap. Bazije", in full in ten other entries
            # a date before the death is the day he joined: "Gospođinci, 24.10.1944, borac, pog. u borbi", "Čurug, borac,
            # 20.10.1944, pog. na virovitičkom mostobranu" (the bridgehead was in February 1945)
            text = re.sub(rf'(^|,)\s*\d{{1,2}}\.\s?\d{{1,2}}\.?\s?194\d\s*,(?=\s*(?:[{L}][^,;.]*,\s*)?poginuo\b)', r'\1', text)
            # the place after a full stop or a semicolon: "pog. 27.03.1945. Bolman.", "pog. 20.01.1945; Bazije."
            text = re.sub(rf'(\bpoginuo\s(?:\d{{1,2}}\.\s?){{2}}194\d)[.;]\s+(?=[{U}])', r'\1, ', text)
        if code == 10:
            # the brigade's roster (zbornik, knj. 3) abbreviates "rođ.", which the OCR also reads "rod."
            text = re.sub(r'^-?ro[dđ]\.,?\s*', 'rođen ', text)
        if code == 35:
            # "Borci 32. divizije NOVJ": "r. 1923, s. Kloštar, Ivanić Grad, Hrvat, ..." (the roster has names only)
            text = re.sub(r'^r\.\s*(?=1[89]\d\d)', 'rođen ', text)
            # and "S. Stari Pavijani, Bjelovar, Hrvat, ...": its S. is selo
            text = re.sub(rf'^S\.\s+(?=[{U}])', '', text)
        if code == 58:
            # Kalnički odred: "r. 1922; Martinišće, Zabok; u KPO od lipnja 1943." or "iz Luke Ludbreške, Ludbreg."
            text = re.sub(r'^(?:dr\.;\s*)?r\.\s*(?=1[89]\d\d)', 'rođen ', text)
            # "poginuo u Šemovcu (Varaždin)": the municipality in brackets
            text = re.sub(r'\b((?:u|kod|na)\s+[A-ZČĆŽŠĐ][\w ]*?)\s*\(([A-ZČĆŽŠĐ][\w ]*)\)', r'\1, \2', text)
        if code == 53:
            # 11. dalmatinska: the duty, then "r. 18. 3. 1924, Kulen Vakuf, Bihać, zemljoradnik, ..."
            text = re.sub(r'(^|[\s,])r\.\s*(?=\d)', r'\1rođen ', text, count=1)
            # "Poginuo u borbi s Nijemcima za Ston, 17. 10. 1944.": where he fell follows the enemy
            text = re.sub(r'\b([Pp]oginu[ol]a?)\s+u\s+borbi\s+(?:s|sa)\s+\S+(?:\s+i\s+\S+)?\s+(?:za|kod)\s+', r'\1 kod ', text)
        if code == 56:
            # 14. srednjobosanska's survivors: "1922, Kladari (opština Prnjavor)": the municipality heading they were under
            text = re.sub(r'\s*\(opština ([^)]*)\)$', r', \1', text)
            text = re.sub(r'\b([A-ZČĆŽŠĐ][\w ]+), \1$', r'\1', text)                 # "Prnjavor, Prnjavor"
            # the fallen: "poginuo 6. maja 1945. god. Perković Han, Maglaj.": the place follows the date
            text = re.sub(r'\b((?:pogin|umr|nesta)\w*\s+(?:\d{1,2}\.\s*\w+\s+)?1[89]\d\d\.?\s*(?:god\.|godine)?)\s+'
                          r'(?=[A-ZČĆŽŠĐ])', r'\1 kod ', text)
        if code == 57:
            # 3. vojvođanska: "poginuo 29. 4. 1944. Stupari u istočnoj Bosni": the place follows the date
            text = re.sub(r'\b((?:pogin|umr|nesta)\w*\s+(?:\d{1,2}\.\s*\d{1,2}\.\s*|\w+\s+)?1[89]\d\d\.?)\s+'
                          r'(?=[A-ZČĆŽŠĐ])', r'\1 kod ', text)
        if code == 55:
            # 17. srpska: "rođen 1924. u Pečenjevcima, Leskovac, Srbija, Srbin, ..."
            text = re.sub(r',\s*Srbija\b', '', text)
        if code == 52:
            # 18. hrvatska: "rođen 1920. godine u Gradačcu, SRBiH, Musliman. zemljoradnik": the republic is no place
            text = re.sub(r',?\s*\b(?:SR\s*-?\s*BiH|SRBiH|BiH|SR Srbija|SR Hrvatska|SR Crna Gora|SR Slovenija|SAP Vojvodina)\b', '',
                          text)
            text = re.sub(r'\b(Musliman|Srbin|Hrvat|Jugosloven)(ka|kinja|ica)?\.\s', r'\1\2, ', text)
            text = re.sub(r'^(ro[dđ]en[a]?\s+1[89]\d\d)\.?\s*godine\s+(?=u\s)', r'\1, ', text)   # "... godine u Gradačcu"
        if code == 51:
            # 3. makedonska's dates have Roman months the scan garbled ("16-1U-1945. god."); the parser reads them
            text = re.sub(r'\s+\S+-\S*-\S*\d\S*(?:\s*god\.)?', '', text)
            text = re.sub(r'\b[pl]oginuo\s+(?:kod|hod|kd)\s', 'poginuo kod ', text)
        if code == 109:
            # Mačvanski odred: the heading the entry stands under leads ("Banja Koviljača (Jadranski srez): ")
            text = re.sub(r'^[^:;]{2,80}:\s*(?:(?:zvan[ai]|dr\.)[^;]{0,60};\s*)*', '', text)
        fallen = FALLEN_LIST_RE.match(text)
        for slip, word in VERB_SLIPS:
            text = slip.sub(word, text)
        text = KIN_WHO_RE.sub(' ', KIN_DEATH_RE.sub(' ', text))
        dm = DEATH_RE.search(text) or re.search('†', text)
        life_text = text[:dm.start()] if dm else text
        out = self.life(life_text, code, group_heading)
        head = out.pop('_head', '')
        if code == 109:
            out = {k: v for k, v in out.items() if k == 'ethnicity'}       # its parser reads the birthplace and the trade
        # the next entry glued on before the first death: "... krajem rata politički komesar bolničke čete. iRCEGOVIĆ Stipe
        # ANTE, borac ..., poginuo na Zelengori": that death is the other soldier's
        if not (dm and GLUED_RE.search(text[:dm.start()])):
            out.update(self.death(self_killed(hyphen_dates(text)), place_re, converted_only))
        if code == 37 and not out.get('death_type') and 'Iz spiska poginulih boraca' in text:
            out['death_type'] = 'poginuo'       # 16. omladinska's list of its fallen "u Pokuplju i na Žumberku": 77 names alone
        if fallen and not out.get('death_type'):
            year, month = fallen.group('year') or fallen.group('died'), fallen.group('month')
            out['death_type'], out['death_date'] = 'poginuo', f'{month}.{year}' if month else year
            spot = re.sub(r'\s*[—–-]\s*', ', ', (fallen.group('place') or '').strip(' .,')).replace('_jubuša', 'Ljubuša')
            if spot and spot != 'Nepoznato':
                out['death_place'] = 'Sutjeska, Tjentište' if spot == 'Tjentište, Sutjeska' else spot
        if code == 97:
            # 34. divizija: the last column is the date of death, printed as the parser could not always read it
            date = self.date_34_division(text.split(', ')[-1])
            if date:
                out['death_date'] = date
        if code == 79 and not out.get('death_date'):
            # 19. sjevernodalmatinska: "iz Tetova, u borbi za Lužane, 5. V 1945.", a list of the fallen without a verb;
            # its parser read the day, but not where the scan had cut the year, which the texts have had since (301 men
            # whose cards had no date of death, 2026-12-14)
            day = re.match(r'iz\s.*?\b(\d{1,2})[.,-]?\s?([IVX]{1,4})[.,]?\s?(194[1-5])\b', text)
            if day:
                out['death_date'] = f'{day[1]}. {day[2]} {day[3]}'
        rank_text = (head + ' ' if head else '') + text
        if code in DUTY_BEFORE_WAR_END or duty_first:
            rank_text = re.split(r'\bkrajem rata\b', rank_text)[0]
        if code == 118:
            # 3. lička's narodni heroji: "Danas je general-major JNA" is the rank after the war
            rank_text = re.sub(r'\b(?:Danas|Sada)\s+je\b[^.]*\.', ' ', rank_text)
        rank = self.ranks(rank_text)
        if rank:
            out['rank'] = rank
        unit = self.unit(text)
        if code in BRIGADE_IN_UNIT and 'brigad' not in unit.lower():
            unit = ', '.join(p for p in (unit, brigade_named(text)) if p)
        if code == OSTALI and unit and not HIGHER_UNIT.search(unit):
            higher = higher_unit(text)
            unit = f'{unit}, {higher}' if higher else ''
        if unit:
            out['unit_detail'] = unit
        return {k: v for k, v in out.items() if v}


def load_live():
    live = live_json_files()
    return {code: (cfg['json_file'], json.loads((ROOT / 'website' / 'public' / cfg['json_file']).read_text(encoding='utf-8')))
            for code, cfg in sorted(BRIGADE_CONFIGS.items()) if cfg['json_file'] in live}


VOCABULARY_CACHE = ROOT / 'data-extraction' / '.cache' / 'vocabulary.pickle'


def vocabulary_key(brigades) -> str:
    """Everything build_extractor learns from: every record's text in the order read (outside Ostali borci also its
    occupation and places), the code of every script and parser, the places and order-of-battle tables and the site's
    list of units. Wider than the reader needs, so that no change it depends on can leave an old vocabulary in use: a
    changed script or table costs one learning run. Not ostali_cases.json, which the corrections run itself adds to
    (resolved_places.remember) and the reader never reads, and of units.ts only its data files: the run writes the
    counts there."""
    h = hashlib.sha256()
    files = sorted([*(ROOT / 'scripts').glob('*.py'), *(ROOT / 'data-extraction').glob('*.py'),
                    *(ROOT / 'data-extraction' / 'places').glob('*'), *(ROOT / 'data-extraction' / 'novj').rglob('*')])
    for f in files:
        if f.is_file() and f.name != 'ostali_cases.json':
            h.update(f.relative_to(ROOT).as_posix().encode() + b'\0' + f.read_bytes() + b'\1')
    h.update('\n'.join(sorted(live_json_files())).encode() + b'\1')
    for code, (_, d) in brigades.items():
        h.update(b'\2%d\2' % code)
        own = code not in OSTALI_CODES
        for s in d:
            h.update((s.get('additional_info') or '').encode() + b'\3')
            if own:
                h.update('\4'.join(s.get(k) or '' for k in ('occupation', 'birth_place', 'death_place')).encode() + b'\5')
    return h.hexdigest()


def build_extractor(brigades) -> Extractor:
    """The reader with the vocabulary the records teach (occupations, known places). Learning it reads every record and
    takes some three minutes, so it is kept in data-extraction/.cache/vocabulary.pickle and used again while nothing it
    is learned from has changed (vocabulary_key; 2026-11-21). The kept vocabulary is the very one learning would give:
    an Extractor holds only the occupations it was made with and the places counted to the end."""
    key = vocabulary_key(brigades)
    ex = kept_extractor(key)
    if ex is not None:
        return ex
    occupations, places = learn_vocabulary(brigades)
    # a file of this process's own, put in place in one step: sessions running at once never write into one file
    tmp = VOCABULARY_CACHE.with_name(f'vocabulary.{os.getpid()}.tmp')
    try:
        VOCABULARY_CACHE.parent.mkdir(parents=True, exist_ok=True)
        with open(tmp, 'wb') as f:
            pickle.dump({'key': key, 'occupations': occupations, 'places': places}, f, protocol=pickle.HIGHEST_PROTOCOL)
        os.replace(tmp, VOCABULARY_CACHE)
    except OSError:                             # a vocabulary not kept is learned again next time
        try:
            tmp.unlink()
        except OSError:
            pass
    return Extractor(occupations, places)


def kept_extractor(key: str):
    """The reader from the kept vocabulary if it was learned from what vocabulary_key now gives, else None."""
    try:
        with open(VOCABULARY_CACHE, 'rb') as f:
            kept = pickle.load(f)
        if kept.get('key') == key:
            return Extractor(kept['occupations'], kept['places'])
    except Exception:                           # unreadable or of another shape: learned again
        pass
    return None


def any_kept_extractor():
    """The reader from the kept vocabulary whatever it was learned from, for one record's fix (scripts/patch_record.py):
    a vocabulary a few bios old reads one record as well, and the next full run learns it anew. None if there is none."""
    try:
        with open(VOCABULARY_CACHE, 'rb') as f:
            kept = pickle.load(f)
        return Extractor(kept['occupations'], kept['places'])
    except Exception:                           # none kept yet, or of another shape
        return None


def use_kept_vocabulary(brigades) -> bool:
    """For a caller that has read the unit files already (apply_corrections): the reader is made now from the kept
    vocabulary when it is current, so the files need not be read again for it; otherwise it is learned as before, when
    first needed. True if made."""
    global _EXTRACTOR
    if _EXTRACTOR is None:
        _EXTRACTOR = kept_extractor(vocabulary_key(brigades))
    return _EXTRACTOR is not None


def learn_vocabulary(brigades) -> tuple[Counter, Counter]:
    # the units' own records teach the vocabulary; Ostali borci (122, 131-138), made of many books' OCR, would teach
    # it wrong
    # ("španski borac" for an occupation)
    all_recs = [s for code, (_, d) in brigades.items() if code not in OSTALI_CODES for s in d]
    # occupations: what follows the ethnicity in the books that print both, plus values already in the data
    occ = Counter()
    for s in all_recs:
        words = [clean_segment(w) for w in re.split(r'[,;.]\s', s.get('additional_info') or '')]
        for i, w in enumerate(words[:-1]):
            if w in ETHNIC and re.fullmatch(rf'[{L}]+(?: [{L}]+){{0,2}}', words[i + 1]):
                occ[words[i + 1]] += 1
        if s.get('occupation'):
            occ[s['occupation'].lower()] += 3
    # 'grad' is the abbreviation in "grad. tehničar" (građevinski); as an occupation it would match "St. Grad".
    # A clause after the ethnicity is no occupation: "Hrvat, rođen u s. Garčin", "živi u s. Sibinj"
    occupations = Counter({w: n for w, n in occ.items() if n >= 2 and not RANK_RE.fullmatch(w) and w not in ('u', 'i', 'borac', 'grad', 'rođ', 'rod')
                           and not re.match(r'(?:rođen|živ|pogin|umr|nesta|ubijen|stri?jeljan|streljan|ranjen|zarobljen)\w*\b', w)
                           and not UNIT_RE.search(w) and not any(rx.search(w) for rx, _ in SPECIAL_UNITS)})
    occupations = plausible_occupations(occupations)
    # known places (nominative): existing birth/death places, then birthplaces the extractor itself reads
    places = Counter()
    for s in all_recs:
        for f in ('birth_place', 'death_place'):
            for p in re.split(r',\s*', s.get(f) or ''):
                if p and re.match(rf'^[{U}]', p):
                    places[p] += 1
    ex = Extractor(occupations, places)
    for code, (_, d) in brigades.items():
        for s in d:
            info = NICK_PREFIX.sub('', s.get('additional_info') or '')
            if re.search(r'\bro[dđ]en[a]?\s+(?:\S+\s+){0,2}u\s+(?!s\.|selu)', info[:50]):   # "rođen 1923. godine u"
                continue                                                  # "rođen u Donjem Lapcu" is a locative, not a place name
            lf = ex.life(info, code)
            bp = '' if lf.get('_heading') else lf.get('birth_place', '')
            for p in re.split(r',\s*', bp):
                if p and re.match(rf'^[{U}][{L}]', p) and '(' not in p:
                    places[p] += 1
    for extra in ('Sutjeska', 'Zelengora', 'Neretva', 'Romanija', 'Majevica', 'Kozara', 'Grmeč', 'Srem', 'Bosna', 'Slavonija',
                  'Hercegovina', 'Lika', 'Kordun', 'Banija', 'Dalmacija', 'Crna Gora', 'Sandžak', 'Istra', 'Italija', 'Nemačka', 'Njemačka',
                  'Mađarska', 'Austrija', 'Albanija', 'Grčka', 'Bugarska', 'Rumunija'):
        places[extra] += 5
    for wrong, right in LOCATIVE_PLACES.items():                          # their votes go to the place they are
        places[right] += places.pop(wrong, 0)
    return occupations, places


_EXTRACTOR = None


def get_extractor() -> Extractor:
    global _EXTRACTOR
    if _EXTRACTOR is None:
        _EXTRACTOR = build_extractor(load_live())
    return _EXTRACTOR


def brigade_of(soldier: dict) -> int:
    return int(soldier['soldier_id'][:4])


def forget_stale(soldier: dict, old_info: str, keep=()) -> None:
    """additional_info was rewritten: drop the structured values that had been read from the old text
    (values set by hand differ from what the extractor reads, so they stay)."""
    from standardize_fields import standard    # the fields are stored in one form (dates in numbers, ...)
    code = brigade_of(soldier)
    old = get_extractor().extract(old_info, code, read=not parser_set(code, soldier))
    for f in FIELDS:
        if f not in keep and soldier.get(f) and soldier[f] in (old.get(f), standard(f, old.get(f))):
            del soldier[f]
    # "po osvoboditvi" read from the old text is stored as death_after_war
    if 'death_date' not in keep and soldier.get('death_after_war') and old.get('death_date') \
            and standard('death_date', old['death_date']) is None:
        del soldier['death_after_war']


# "Partizanke Pete proleterske crnogorske brigade" (the Poreklo library): long bios that also tell how her brothers,
# father or husband died ("brat Radisav, koji je poginuo na Kablenoj glavi"); only a death in her own words is hers
PARTIZANKE = '00005897'
RELATIVE = re.compile(r'\b(?:brat|brata|bratom|braća|braće|sestr[aeiu]|sestrom|otac|oca|ocem|majk[aeu]|majkom|muž|muža|mužem'
                      r'|sin|sina|sinom|sinovi|sinova|kći|kćer|kćerk[aeu]|kćeri|djeca|djece|roditelji|roditelja'
                      r'|članovi|člana porodice|saborc[ai]|saborci|drugovi|drugarice)\b', re.I)
MASCULINE_DEATH = re.compile(r'\b(?:poginu[oli]|poginuše|umr[oli]|umriješe|stri?jeljan[i]?|ubijen[i]?|nesta[oli])\b', re.I)
FEMININE_DEATH = re.compile(r'\b(?:poginula|umrla|stri?jeljana|ubijena|nestala)\b', re.I)


def her_own_deaths(info: str) -> str:
    """The bio without the sentences about other people's deaths: a death verb in the masculine or plural, or one
    beside a relative or comrade"""
    keep = []
    for sent in re.split(r'(?<=[.!?])\s+', info):
        if (MASCULINE_DEATH.search(sent) and not FEMININE_DEATH.search(sent)) or \
                ((MASCULINE_DEATH.search(sent) or FEMININE_DEATH.search(sent)) and RELATIVE.search(sent)):
            continue
        keep.append(sent)
    return ' '.join(keep)


# Membership of SKOJ and the party (the field `party`, 2026-10-25): "član KPJ od 1941", "čl. SKOJ-a", "član MK KPJ",
# "član Partije", "primljen u KPJ 1942", "skojevac", "sekretar partijske ćelije", and a second one joined on ("član
# SKOJ-a od 1941, a KPJ od 1944", "SKOJ-a i KPJ", "Član SKOJ-a od 1932. KPJ od 1940."); stored "SKOJ 1941, KPJ 1944"
_ORG = r'(?P<org>SKOJ(?:-?[aue])?|KPJ|KPH|KPS|KP(?![\w-])|[Pp]artij[eiu])(?![\w])'
_COMMITTEE = (r'(?:(?:MK|KK|OK|PK|CK|SK|MBK|RK|biroa|mjesnog|mesnog|sreskog|kotarskog|okružnog|oblasnog|pokrajinskog|'
              r'komiteta|ćelije|partijske|aktiva|Centralnog|Pokrajinskog|Okružnog|Oblasnog|Sreskog|Kotarskog|Mjesnog|Mesnog|'
              r'Komiteta)\s+){0,4}')
MEMBER_RES = [re.compile(rf'\b(?:[ČčCc]lan(?:ica)?|čl\.|[Čč]lanom)\s+{_COMMITTEE}{_ORG}'),
               re.compile(rf'\b(?:primljen\w*|ušao|ušla|stupio|stupila|pristupi\w*)\s+u\s+{_ORG}'),
               re.compile(rf'\bsekretar\w*\s+(?:\w+\s+){{0,3}}?(?:ćelije\s+|aktiva\s+)?{_ORG}'),
               re.compile(r'\b(?P<skojevac>[Ss]kojev(?:ac|ka))\b'),
               re.compile(r'\bsekretar\w*\s+partijske\s+ćelije\b(?P<cell>)')]
# another membership joined on to the one before: ", a KPJ od 1944", " i KPJ", ". KPJ od 1940"
MEMBER_MORE_RE = re.compile(rf'^(?:,?\s*a\s+(?:i\s+)?(?:član\w*\s+)?|\s+i\s+(?:član\w*\s+)?|\.\s+|,\s+){_ORG}')
# the year it began, in the same clause: "od 1941", "od decembra 1943", "početkom 1945", "1941."
MEMBER_YEAR_RE = re.compile(r'^(?:-?[aue])?\s*(?:od\s+|iz\s+)?(?:(?:početkom|krajem|sredinom|polovinom|jeseni|jesen|proljeća|'
                            r'proleća|leta|ljeta|u)\s+)?(?:\d{1,2}\.\s*(?:\d{1,2}\.|[IVX]{1,4}\.?)?\s*)?(?:[a-zčćžšđ]+\s+)?'
                            r'(?P<y>1[89]\d\d)\b')
# not a member: a candidate, one expelled, a sympathizer, or a relative's membership ("brat Radisav, član KPJ")
MEMBER_NOT_RE = re.compile(r'\b(?:kandidat\w*|predlo[žz]en\w*|nije|isključ\w*|simpatiz\w*|saradni\w*)\b', re.I)
# (not "medicinska sestra", a nurse, nor the village Žena Glava on Vis)
MEMBER_KIN_RE = re.compile(r'\b(?:[Bb]rat|(?<!medicinska\s)[Ss]estra|[Oo]tac|[Mm]ajka|[Mm]už|[Ss]uprug|[Ss]upruga|[Žž]ena(?!\s+Glava)|'
                           r'[Ss]in|[Kk]ći|[Kk]ćerka|[Dd]jed|[Dd]eda|[Ss]tric|[Uu]jak)\b')


def read_party(text: str) -> dict:
    """{'SKOJ': '1941', 'KPJ': ''}: the memberships an entry gives, with the year each began where it says"""
    out = {}

    def org_of(m):
        o = m.group('org') if 'org' in m.groupdict() and m.group('org') else ''
        if m.groupdict().get('skojevac'):
            return 'SKOJ'
        if m.groupdict().get('cell') is not None and not o:
            return 'KPJ'
        return 'SKOJ' if o.upper().startswith('SKOJ') else ('KPJ' if o in ('KP', 'Partije', 'Partiji', 'Partiju', 'partije',
                                                                           'partiji', 'partiju') else o)

    def add(org, rest):
        y = MEMBER_YEAR_RE.match(rest)
        year = y.group('y') if y else ''
        if year and not 1900 <= int(year) <= 1945:
            return False                    # a membership after the war ("član KPJ od 1948") is no wartime one
        if org not in out or (year and not out[org]):
            out[org] = year
        return True

    for m in sorted((m for rx in MEMBER_RES for m in rx.finditer(text)), key=lambda m: m.start()):
        sentence = re.split(rf'(?<=[\w)])\.\s(?=[{U}]|$)|;', text[max(0, m.start() - 120):m.start()])[-1]
        if MEMBER_NOT_RE.search(re.split(r'[.;,]', sentence)[-1]) or MEMBER_KIN_RE.search(sentence):
            continue
        org = org_of(m)
        if not org or not add(org, text[m.end():m.end() + 30]):
            continue
        # memberships joined on: ", a KPJ od 1944", " i KPJ"
        at = m.end()
        y = MEMBER_YEAR_RE.match(text[at:at + 30])
        at = at + (y.end() if y else 0)
        while True:
            more = MEMBER_MORE_RE.match(text[at:at + 40])
            if not more:
                break
            o = more.group('org')
            o = 'SKOJ' if o.upper().startswith('SKOJ') else ('KPJ' if o in ('KP',) or o.lower().startswith('partij') else o)
            add(o, text[at + more.end():at + more.end() + 30])
            y = MEMBER_YEAR_RE.match(text[at + more.end():at + more.end() + 30])
            at = at + more.end() + (y.end() if y else 0)
    return out


def party_value(orgs: dict) -> str:
    """'SKOJ 1941, KPJ 1944': SKOJ first, each with the year it began where the entries say"""
    order = sorted(orgs, key=lambda o: (o != 'SKOJ', o))
    return ', '.join(f'{o} {orgs[o]}'.strip() for o in order)


def another_year(a, b) -> bool:
    """Two dates of death two years apart or more, one of them in the war: not one death told otherwise. A year off is as
    often a misprint of the same fall, with the place right, and a man's death long after the war happened where he lived."""
    ya, yb = (re.search(r'(?<!\d)1[89]\d\d(?!\d)', str(x or '')) for x in (a, b))
    if not (ya and yb):
        return False
    ya, yb = int(ya.group(0)), int(yb.group(0))
    return abs(ya - yb) >= 2 and min(ya, yb) <= 1945


def date_rank(v: str):
    """(year, month, how exact) of a date of death as read: 3 the day, 2 the month, 1 the year alone (month None); None
    without a year or for a date no rule reads ("krajem 1942": standardize_fields.date_form leaves it as printed)"""
    from standardize_fields import date_form
    d = date_form(v or '')
    m = re.fullmatch(r'(?:(\d\d)(?:[-/]\d\d)?\.)?(\d\d)\.(\d{4})', d)
    if m:
        return int(m[3]), int(m[2]), 3 if m[1] else 2
    return (int(d), None, 1) if re.fullmatch(r'1[89]\d\d', d) else None


def finer_same_year(a: str, b: str) -> bool:
    """b in a's year (and month, where a gives one) and more exact (2026-11-20, the lead's Bogdanović Stevana Dušan of
    122): his own entry's "u Trnovcu kod Gospića 1943." gives way to another book's "Poginuo 16. juna 1943." (no other
    version: the same year); "06.1943" to "16.06.1943", never to "16.08.1943\""""
    ra, rb = date_rank(a), date_rank(b)
    return bool(ra and rb and ra[0] == rb[0] and ra[1] in (None, rb[1]) and rb[2] > ra[2])


# the scan's garble in a place read from a biography, mostly the Lovćenski odred's Cyrillic read as Latin: a stray sign
# ("u Don>oj Trepči", "u Tuzli&", "Žž U logoru ..."), a capital inside a word ("kod NikIha", "u BeograAV", "TpHoBa"), a
# word in capitals ("KOD Srebrenika", "u ARVZRU"), a lone full stop ("u okolini Loznice . dlo", "Ex ., Mateševo", "Mapra . u Peći" for
# "marta"), a figure, a capital letter or two cut off a word ("u J abukama"), a letter or two after a full stop at the
# end ("u Starom Baru. ži"), a stray apostrophe ("u Hezepu kod ' Osnabrika")
SCAN_GARBLE_RE = re.compile(r'[^\w\s,.()\'’\-–—/]|\s\.|\b\w*[a-zčćžšđ][A-ZČĆŽŠĐ]\w*|\b[A-ZČĆŽŠĐ]{2,}\b|\d|'
                            r'\b[A-ZČĆŽŠĐ][a-zčćžšđ]?\s[a-zčćžšđ]{3,}|\.\s*\w{1,2}$|\s[\'’]\s')
# the scan's garble, told narrowly, in the place of the book that gives the day (read_all's day_place; 00-TEAM LEAD on
# board 67, 2026-11-26: "Don't throw out an odd but possible name"): a figure inside a word ("1Pipačnu kod Nikšića"), a
# sign no word has ("Or^h - Piva", "u Tuzli&"), a capital after a small letter ("kod NikIha")
DAY_GARBLE_RE = re.compile(r'\d[^\W\d_]|[^\W\d_]\d|[^\w\s,.()\'’\-–—/]|[a-zčćžšđ][A-ZČĆŽŠĐ]')
# the small words of a place that name no part of it, in counting which of two forms of one place says more
PLACE_PREPS ={'u', 'v', 'na', 'kod', 'pri', 'iz', 'od', 'do', 's', 'selo', 'selu', 'sela', 'blizu', 'kraj', 'izmedu',
               'okolini', 'okolina', 'podrucju', 'i'}


def own_place_first(own: str, column: str, date: str, own_date: str, unit: str = 'ostali-borci.json',
                    day: bool = False) -> bool:
    """Borci drugih jedinica: the place of death his own entries give (own, the reader's) before the census's or a
    column book's (column, from_columns; 2026-11-20, Sekulić Mane Miloš's "u Žumberku" over the census's "Bosiljevo
    slove"), unless it says less: a region or a land where the column names a place ("Bosna" for Tuzla, "Lika" for
    Plješevica, "Sremski front" for Irig; a mountain or a battle is often closer than the census's municipality,
    "Petrova gora" for Vojnić, and stays), a reading the scan garbled (SCAN_GARBLE_RE), or a place that goes with a death
    of another year than the date the record keeps (date). Two forms of one place (a word in common): his entries' only
    where it says more and the map knows it ("Mokronoge, Priboj" for Priboj, "Jadovnik, Sjenica"), or mends a column
    the map can't place ("Preboj": Prijeboj, "Bos krupa"); else the column's, in the census's one form and on the map
    ("Šumane, Pljevlja", not "Pljevlja"; "Luštica", not "Luštici"; "Kanjski Most", not "na Kanjskom mostu"). His
    entries' too where his place is that of the book that gives the day (day, read_all's) and the map knows neither
    form, unless his is in a case after a preposition (board 36's order; board 67: Jovanović Steva Novak's "u Kučima" of
    15. 10. 1944, not the Spomenica's "Koći Kuči"). (A village his entries name before the column's town was taken for
    a while too, record_sources.names_more, while the census's place off the map gave way to a column book's town in
    Borci drugih jedinica; once it no longer did, board 67's second answer, that only swapped 281 clean places for his
    entries' phrases, some of them garbled, "na Leperiću Lješanskoj pahiji", and was taken out.)"""
    from record_sources import (REGIONS, fold, place_words, points_of, says_more,           # (it imports this
                                region as loose_region, words_match)                       # module: not at the top)

    def forms(x):                   # a region's word in its cases: "Srijemu", "sremskom frontu", "Crnoj Gori", "Lici"
        return {x, x + 'u', x + 'a', x + 'om', x + 'e', x + 'i'} | {x[:-1] + e for e in ('i', 'e', 'u', 'om', 'oj', 'og', 'em')}

    def region(v):
        words = place_words(v)
        return any(len(r.split()) == len(words) and all(w in forms(x) for w, x in zip(words, r.split())) for r in REGIONS)
    ya, yb = (re.search(r'(?<!\d)1[89]\d\d(?!\d)', x or '') for x in (date, own_date))
    if ya and yb and ya.group(0) != yb.group(0):
        return False
    # (the column's region read loosely, as record_sources does: the census's "Sremski font" is the front too)
    if (region(own) and not loose_region(place_words(column))) or SCAN_GARBLE_RE.search(own):
        return False
    if words_match(place_words(own), place_words(column)):
        def named(v):
            return [w for w in re.findall(r'[a-z]+', fold(v)) if w not in PLACE_PREPS]
        mine, theirs = bool(points_of(own, unit)), bool(points_of(column, unit))
        def prep(v):            # ("y": the scan's Latin y for у)
            return bool(set(re.findall(r'[a-z]+', fold(v))) & {'u', 'v', 'y', 'na', 'kod', 'pri', 'blizu', 'kraj', 'izmedu'})
        # the day's book's place, but not where the column's form says more of the same place ("Brčeli Virpazar",
        # "Jakopovac, Bilogora": a municipality added), nor a phrase of his bio taken for a place ("Protiv muslimanske
        # ustaške milicije y Koritima")
        if day and not mine and not theirs and not prep(own) and len(own.split()) <= 4 and not says_more(column, own):
            return True
        a, b = named(own), named(column)
        # (as many words: the fuller spelling, "Bosanska Krupa" for "Bos krupa", "Donja Kupčina" for the census's cut
        # "Donja kupčin"; not the same words in a case after a preposition, "u Krtolima" for Krtoli, "kod Tounja")
        fuller = len(a) == len(b) and len(''.join(a)) > len(''.join(b)) and not (prep(own) and not prep(column))
        return mine and (not theirs or len(a) > len(b) or fuller)
    return True


def read_code(s: dict, code: int) -> int:
    """The rules a record's entries are read by: a man Borci drugih jedinica gave his unit (former_ids, 2026-11-20) is
    read as one of its records, his entries being its books' and none of the unit's own (the 34. divizija's column of
    dates, the Druga proleterska's fields set by its parser)"""
    return OSTALI if s.get('former_ids') else code


def unit_on_its_page(unit: str, code: int) -> str:
    """A moved man's "U jedinici" row on his unit's page: the sub-unit alone where the page is his brigade or odred
    ("2. bataljon, 3. brigada 6. divizije" on the 3. lička's is 2. bataljon), the brigade kept where it is his division
    ("2. bataljon, 1. brigada 8. divizije" on the 8. kordunaška's is 2. bataljon, 1. brigada)"""
    import unit_named
    sub, _, higher = unit.rpartition(', ')
    if not sub:
        return ''
    if code in unit_named.division_codes():
        m = re.match(r'(\d{1,2}\.\s+\S*\s*brigada)', higher)
        return f'{sub}, {m.group(1)}' if m else sub
    return sub


def read_all(ex: Extractor, s: dict, code: int, told: dict | None = None) -> dict:
    """The fields the soldier's bio gives, then those only the entries of other books merged into the record
    (other_sources) give. told, where given, gets 'day': True where the place of death is the one the book that gives
    the day gives, or one place with it (own_place_first)"""
    unit_code, code = code, read_code(s, code)
    got, village, orgs = {}, '', {}
    day_place = {}          # a death's day -> the place the first entry that gives that day gives, unspoilt by the scan
    # another unit's entries: its own fields; a book across units (a hero's portrait): read by no rule here
    entries = [s] + [o for o in s.get('other_sources', ()) if not o.get('unit_file') and not o.get('ref_book')]
    for e in entries:
        info = e.get('additional_info', '')
        if CENSUS in (e.get('source_url') or ''):
            continue                # the 1964 census: build_ostali_borci.py sets its fields from the entry's own
        if PARTIZANKE in (e.get('source_url') or ''):
            info = her_own_deaths(info)
        for org, year in read_party(info).items():            # each book's memberships together
            if org not in orgs or (year and not orgs[org]):
                orgs[org] = year
        sutjeska = (e.get('pdf_file') or '').startswith('borci-sutjeske')          # the duty at the battle comes first
        fields = ex.extract(info, code, duty_first=sutjeska, read=not parser_set(code, e))
        from_heading = fields.pop('_heading', False)
        for k, v in fields.items():
            if k == 'death_place' and PARTIZANKE in (e.get('source_url') or ''):
                continue            # the bios tell the death in a story: "poginula Plana", "Tako se ugasio ..." are no places
            if k != 'rank' and e.get('pdf_file') in NAME_LISTS | ROSTERS:
                continue            # a list's heading is no birthplace: only the duty after a name is read
            if k == 'birth_place' and own_name(v, s):
                continue            # the name the entry opens with: another of his entries may still name the place
            if k == 'birth_place' and e.get('pdf_file') in AREA_HEADINGS:
                continue            # the heading names the list's area, not his village
            if k == 'birth_place' and from_heading:
                village = village or v          # the village of a list's heading: where no entry says where he was born
                continue
            if k == 'death_place' and another_year(got.get('death_date'), fields.get('death_date')):
                continue            # that book's place goes with its own death ("Umro 1962" is not "Poginuo 1942, na Kupresu")
            if k == 'death_date' and finer_same_year(got.get('death_date'), v):
                got[k] = v          # the day another book gives in the year the first one gives alone
                continue
            got.setdefault(k, v)
        day, spot = fields.get('death_date') or '', fields.get('death_place') or ''
        if (spot and (date_rank(day) or (0, 0, 0))[2] == 3 and day not in day_place
                and PARTIZANKE not in (e.get('source_url') or '') and e.get('pdf_file') not in NAME_LISTS | ROSTERS):
            tidy = tidy_death_place(fix_place(tidy_death_place(spot) or spot))
            if tidy and not DAY_GARBLE_RE.search(tidy) and not re.search(r'\s,', tidy):    # (a reading cut short:
                day_place[day] = spot                                                       # "na Neretvi (Konjic) , u")
        if e.get('pdf_file') in ROSTERS:
            head = re.match(r'([^:;]{3,40}):', info)          # the unit the roster lists him under
            if head and not head.group(1).startswith('Ne zna se'):
                got.setdefault('unit_detail', head.group(1).strip())
    if got.get('death_date') in day_place:
        # the book that gives the day gives the place too (board 36's order; board 67): Bulajić Jovanova Desanka's
        # "23. maja 1942. ... u Šipačno, Nikšić" (Vilusi's book), not the Nikšić list's "poginuo 1942, Šibenik" beside it;
        # where the two name one place, the form that says more ("Ostrvica, Dimića kraj" for "Ostrvica"; Bogdanović
        # Stevana Dušan's own "u Trnovcu kod Gospića", not the other book's "Trnavac")
        from record_sources import place_words, says_more, words_match       # (it imports this module)
        spot, here = day_place[got['death_date']], got.get('death_place') or ''
        if not (here and words_match(place_words(here), place_words(spot)) and not says_more(spot, here)):
            got['death_place'] = spot
        if told is not None:
            told['day'] = True
    if village and not got.get('birth_place'):
        got['birth_place'] = village
    if s.get('born_in') and not got.get('birth_place'):
        # Borci drugih jedinica: what its book's parser read (build_ostali_borci.py)
        got['birth_place'] = born_in_form(s['born_in'], ' '.join(e.get('additional_info', '') for e in entries))
        if not got['birth_place']:
            del got['birth_place']
    if orgs:
        got['party'] = party_value(orgs)
    if got.get('death_place'):
        # cut first too: "u Prijepolju u jurišu na most" is read as Prijepolje only without what follows it
        got['death_place'] = tidy_death_place(fix_place(tidy_death_place(got['death_place']) or got['death_place']))
        if not got['death_place']:
            del got['death_place']
    if got.get('birth_place'):
        got['birth_place'] = clean_birthplace(got['birth_place'])
        if not got['birth_place'] or own_name(got['birth_place'], s):
            del got['birth_place']
    if unit_code != code and got.get('unit_detail'):
        got['unit_detail'] = unit_on_its_page(got['unit_detail'], unit_code)
        if not got['unit_detail']:
            del got['unit_detail']
    return got


def plausible_place(v: str) -> bool:
    """A value that reads as a place: no sentence of the bio, the scan's marks or a capital inside a word"""
    if not v or len(v) > 48 or re.search(r"[^\w ,.()'’-]|\d|[Ѐ-ӿ]", v) or re.search(rf'[{L}][{U}]|\.\s+[{L}]|\s[{L}]$', v):
        return False
    if re.search(r'\b(?:Kao|Zbog|Radnik|Zemljoradnik|Radnici|Stenta)\b', v) or len(v.split(',')[0].split(' (')[0]) < 3:
        return False
    return all(len(re.sub(r'\([^()]*\)', '', part).split()) <= 4 for part in v.split(','))


def born_in_form(value: str, text: str = '') -> str:
    """A book's born_in as a record's birthplace: its parser kept it for the matcher, as the entry prints it, so in a case
    where it follows a preposition there ("rođen 1913. u Jablanici", "u selu Crna Vlast, Otočac, Hrvatska"), and as
    printed where it is a heading's or a column's ("Žitorađe, Vladičin Han", "Dolovi, Zagora")"""
    v = re.sub(r'\s+', ' ', value or '').strip(' ,.')
    selo = re.match(r'^(?:u\s+)?(?:selu|mestu|mjestu|s\.)\s+(?=[A-ZČĆŽŠĐ])', v)
    v = v[selo.end():] if selo else v
    if re.search(r'srezu?\b|opštin|općin', v):
        return ''
    parts = [p.strip() for p in v.split(',')]
    if not selo and re.search(rf'\b(?:u|na|iz|u\s+selu|u\s+s\.|selu)\s+{re.escape(parts[0])}', text or ''):
        parts[0] = get_extractor().nominative(parts[0], keep=True, locative=True)
    out = []
    for p in parts:
        if p and p not in out and not REPUBLIC_PART.fullmatch(p):
            out.append(p)
    v = re.sub(r'\s*\((?:nema|nije|ili|ne zna|otac|sin|žena|sada|verovatno)[^()]*\)', '', ', '.join(out))
    from standardize_fields import birth_place_form                  # the table of places read by hand; standardize runs before a lent value
    v = birth_place_form(v) if plausible_place(v) else ''
    return v or ''


BLANKED: dict[str, set] = {}    # soldier_id -> fields a review answer left empty on purpose (apply_corrections.py)


def fill(soldiers: list[dict]) -> int:
    """Fill empty structured fields in place; returns how many records gained a field."""
    ex, n = get_extractor(), 0
    for s in soldiers:
        new = {k: v for k, v in read_all(ex, s, brigade_of(s)).items()
               if not s.get(k) and k not in BLANKED.get(s.get('soldier_id'), ()) and k not in (s.get('manual_fields') or ())}
        s.pop('born_in', None)
        if new:
            s.update(new)
            n += 1
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--apply', action='store_true', help='write the brigade JSON files')
    ap.add_argument('--sample', type=int, default=6, help='samples to print per brigade (dry run)')
    ap.add_argument('--brigade', type=int, nargs='+', help='only these brigade codes (122 and the units its men went to)')
    args = ap.parse_args()

    brigades = load_live()
    ex = build_extractor(brigades)
    random.seed(1)
    total = Counter()
    for code, (fname, d) in brigades.items():
        if args.brigade and code not in args.brigade:
            continue
        filled, samples, touched = Counter(), [], 0
        for s in d:
            told = {}
            got = read_all(ex, s, code, told)
            # Ostali borci: a death the builder took from the census's or a column book's table (from_columns) yields
            # to the man's own biography ("Strijeljana od četnika 1942." is streljan; "poginuo 9. juna 1943." the day)
            cols = set(s.get('from_columns') or ())
            new = {k: v for k, v in got.items() if not s.get(k) or (k in cols and v != s[k] and (
                k != 'death_date' or len(re.findall(r'\d+|[a-zčćžšđ]{3,}', v)) >= len(re.findall(r'\d+|[a-zčćžšđ]{3,}', s[k]))))}
            # a field set by hand (manual_fields: scripts/patch_record.py) is never read otherwise, nor filled once blanked
            for k in s.get('manual_fields') or ():
                new.pop(k, None)
            # and the place, where it says no less than the column's (own_place_first): the census's shows after "ili"
            # where the two lie apart (record_sources.variants)
            if 'death_place' in cols and s.get('death_place') and new.get('death_place') and not own_place_first(
                    new['death_place'], s['death_place'], new.get('death_date', s.get('death_date')), got.get('death_date'),
                    BRIGADE_CONFIGS[code]['json_file'], told.get('day', False)):
                del new['death_place']
            if args.apply:
                s.pop('born_in', None)
            if new:
                touched += 1
                filled.update(new.keys())
                samples.append((s['additional_info'], new))
                if args.apply:
                    s.update(new)
        with_any = sum(1 for s in d if any(s.get(f) for f in FIELDS)) if args.apply else None
        total.update(filled)
        print(f"{BRIGADE_CONFIGS[code]['name'][:28]:28s} {len(d):6d} records, {touched:6d} gain fields  {dict(filled)}")
        if not args.apply:
            for info, new in random.sample(samples, min(args.sample, len(samples))):
                print(f'     {info[:120]!r}\n        -> {new}')
        if args.apply and touched:
            write_text(ROOT / 'website' / 'public' / fname, json.dumps(d, ensure_ascii=False, indent=2))
    print('TOTAL', dict(total))
    if not args.apply:
        print('\nDry run. Use --apply to write.')


if __name__ == '__main__':
    main()
