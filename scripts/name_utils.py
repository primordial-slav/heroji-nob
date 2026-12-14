"""
Unified name normalization, parsing, and validation utilities.

Handles South Slavic naming conventions across Serbian, Croatian,
Slovenian, Bosnian, Montenegrin, and foreign names (Italian, Russian).

Usage:
    from name_utils import normalize_soldier, validate_soldier

    record = normalize_soldier(raw_record, brigade_code=1)
    issues = validate_soldier(record)
"""

import re


# ─────────────────────────────────────────────
# BRIGADE CONFIGURATION
# ─────────────────────────────────────────────

BRIGADE_CONFIGS = {
    1: {
        'name': 'Prva Proleterska',
        'json_file': 'prva-proleterska-soldiers.json',
        'language': 'sr',
        'name_format': 'merged',  # first_name often contains "FirstName FATHERSNAME"
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    2: {
        'name': 'Prva Lička Proleterska',
        'json_file': 'soldiers.json',
        'language': 'sr',
        'name_format': 'standard',  # LAST middle FIRST, additional
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    3: {
        'name': 'Druga Lička Proleterska',
        'json_file': 'druga-licka-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    4: {
        'name': 'Ljubljanska (10. SNOUB)',
        'json_file': 'ljubljanska-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',  # Lastname Firstname, year, place
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    5: {
        'name': 'Treća Proleterska (Sandžačka)',
        'json_file': 'treca-proleterska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,       # the memoir book's list of the fallen (the formation list prints initials)
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    6: {
        'name': '13. Proleterska "Rade Končar"',
        'json_file': '13-proleterska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    7: {
        'name': '2. Dalmatinska Proleterska',
        'json_file': '2-dalmatinska-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'title',
    },
    8: {
        'name': '4. Splitska Udarna',
        'json_file': '4-splitska-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    9: {
        'name': 'Prva Vojvođanska',
        'json_file': 'prva-vojvodjanska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'nominative',   # "Bogdanov (Božidar) Aleksandar": father in parens, nominative
        'original_casing': 'title',
    },
    10: {
        'name': '3. Krajiška Proleterska',
        'json_file': '3-krajiska-proleterska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',   # "LASTNAME Father's-genitive FIRSTNAME, info"
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    11: {
        'name': '4. Krajiška',
        'json_file': '4-krajiska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',   # Cyrillic: "АБАЏИЋ Етхема НАСИХ, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
        'script': 'cyrillic',
    },
    12: {
        'name': '5. Kozaračka Krajiška',
        'json_file': '5-kozaracka-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',   # "ACIMOVIC MILORAD, borac, rođen 1921..."
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_last',
    },
    13: {
        'name': '6. Krajiška',
        'json_file': '6-krajiska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    14: {
        'name': '8. Krajiška',
        'json_file': '8-krajiska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',   # "ABDIHODŽIĆ (R) ASIM, rođen 1929..."
        'has_fathers_name': True,     # father's initial in parens
        'fathers_name_form': 'initial',
        'original_casing': 'upper_last',
    },
    15: {
        'name': '1. Šumadijska',
        'json_file': '1-sumadijska-soldiers.json',
        'language': 'sr',
        'name_format': 'rich',        # multi-line biographic entries in Cyrillic
        'has_fathers_name': True,
        'fathers_name_form': 'both_parents',  # "АБАФИ Ћирила и Станиславе БРАНИСЛАВ (БРАНКО)"
        'original_casing': 'upper_last',
        'script': 'cyrillic',
    },
    16: {
        'name': '17. Slavonska Udarna',
        'json_file': '17-slavonska-soldiers.json',
        'language': 'hr',
        'name_format': 'two_column_terse',  # Two-column city-grouped: "M. BOŠKO, rođen 1914, ..."
        'has_fathers_name': True,     # middle initial with dot
        'fathers_name_form': 'initial',
        'original_casing': 'upper_last',
    },
    17: {
        'name': '18. Slavonska Udarna',
        'json_file': '18-slavonska-soldiers.json',
        'language': 'hr',
        'name_format': 'table',       # Table format: Prezime | Rođenje | Poginuo
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'title',
    },
    18: {
        'name': '2. Vojvođanska',
        'json_file': '2-vojvodjanska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # Cyrillic: "АВАКУМОВИЋ СТЕВАНА ВУКАШИН, рођен 1919..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
        'script': 'cyrillic',
    },
    19: {
        'name': '25. Srpska Divizija',
        'json_file': '25-srpska-divizija-soldiers.json',
        'language': 'sr',
        'name_format': 'numbered',    # "1. ИВАНОВИЋ АЛЕКСАНДАР, борац 3. чете..."
        'has_fathers_name': False,    # rare, mostly no father's name
        'fathers_name_form': None,
        'original_casing': 'upper_last',
        'script': 'cyrillic',
    },
    20: {
        'name': '4. Banijska',
        'json_file': '4-banijska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ADAMOVIĆ Petra JANKO, rođen 1919. u Segestinu (Dvor na Uni)"
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    21: {
        'name': '4. Srpska',
        'json_file': '4-srpska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АВРАМОВИЋ Владимира ДРАГИША, рођен 1920. Голобок, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
        'script': 'cyrillic',
    },
    22: {
        'name': '7. Vojvođanska',
        'json_file': '7-vojvodjanska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АБАДОВИЋ АНТУН, 1908, Валпово, 11.12.1944, Белишће, пог., борац 7. ВУБ."
        'has_fathers_name': True,     # a few: "СИМИЋ КОСТЕ АЛЕКСАНДАР"
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
        'script': 'cyrillic',
    },
    23: {
        'name': '19. Birčanska',
        'json_file': '19-bircanska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АВДИЋ СМАЈЕ ЈУСУФ, рођен 1911. године у Тузли, Муслиман, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
        'script': 'cyrillic',
    },
    24: {
        'name': '2. Krajiška',
        'json_file': '2-krajiska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ADAMOVIĆ Pere JANKO, rođen 1922., u Volaru, Prijedor, Srbin, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    25: {
        'name': 'Tuzlanski NOP odred',
        'json_file': 'tuzlanski-odred-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ALIHODŽIĆ Omerov ILJAZ, borac, 1923. Lukavac. U Odredu od oktobra 1943."
        'has_fathers_name': True,
        'fathers_name_form': 'possessive',    # mostly "Omerov", "Mujin"; some genitives ("Bege")
        'original_casing': 'upper_last',
    },
    26: {
        'name': 'Užički NOP odred',
        'json_file': 'uzicki-odred-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АВРАМОВИЋ Рајка СВЕТОЛИК Љубо, борац 3. рачанске чете, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
        'script': 'cyrillic',
    },
    27: {
        'name': '14. Srpska',
        'json_file': '14-srpska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АДАМОВИЋ Петра ВОЈИСЛАВ (рођен 1923. у селу Витовница, ...)"
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
        'script': 'cyrillic',
    },
    28: {
        'name': '7. Crnogorska omladinska',
        'json_file': '7-crnogorska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # a table: "AVDIĆ / Hajradina / ĆAZIM | 1926, Biševo, Rožaj | 4. bataljon | ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    29: {
        'name': '17. Majevička',
        'json_file': '17-majevicka-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ADŽIĆ (RADENKO) NEDELJKO, rođen 1927. godine u selu Drežnik, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'nominative',
        'original_casing': 'upper_last',
    },
    30: {
        'name': '25. Brodska',
        'json_file': '25-brodska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ACIMOVIĆ DRAGUTIN, rođen 1921, Badovinci, ..." / "BALENOVIĆ MIJO — borac, ..."
        'has_fathers_name': True,     # a few in the roster: "ŽIVIĆ ANTUNA MIŠO"
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    31: {
        'name': '25. Srpska brigada',
        'json_file': '25-srpska-brigada-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "KRSTIĆ P. Najdan iz Gostuše, srez nišavski, borac ..."
        'has_fathers_name': True,     # the father's initial only
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    32: {
        'name': '21. Tuzlanska',
        'json_file': '21-tuzlanska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ADEMOVIĆ ALIJIN SAJDI, borac, 1920, Valjak - Orahovica, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'possessive',    # "Alijin", "Pavlov"; a woman's father "Mustafina"
        'original_casing': 'upper_last',
    },
    33: {
        'name': '53. Srednjobosanska divizija',
        'json_file': '53-srednjobosanska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # a table: "Aksenić Ristin Stojan | 1907 Miškovci | 1. četa I batalj. 18 brig. | ..."
        'has_fathers_name': True,
        'fathers_name_form': 'possessive',    # "Ristin", "Antunov"; some genitives ("Lazara", "Mustafe")
        'original_casing': 'title',
    },
    34: {
        'name': '21. Slavonska',
        'json_file': '21-slavonska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "Aleksa J. Mato, borac 2. bataljona, rođen 1921, u Okrugljači, ..."
        'has_fathers_name': True,     # the father's initial only
        'fathers_name_form': 'genitive',
        'original_casing': 'title',
    },
    35: {
        'name': '32. Zagorska divizija',
        'json_file': '32-divizija-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # names only: "*Adamić Đure Franjo" (a star: fallen; a dash: missing)
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'title',
    },
    36: {
        'name': '1. Dalmatinska',
        'json_file': '1-dalmatinska-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # "Acalija I. Ante, rođen 1921. godine u Sinju, borac 1 bat, ..." (a web page)
        'has_fathers_name': True,     # the father's initial only
        'fathers_name_form': 'genitive',
        'original_casing': 'title',
    },
    37: {
        'name': '16. Slavonska omladinska',
        'json_file': '16-slavonska-omladinska-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # "ABRAMOVIC Pero, rođen 1903. u Rezovcu kod Virovitice, poginuo ..."
        'has_fathers_name': False,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    38: {
        'name': '8. Crnogorska',
        'json_file': '8-crnogorska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АДАМОВИЋ Владимира АЛЕКСАНДАР, рођен у Туларима, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    39: {
        'name': 'Druga proleterska',
        'json_file': 'druga-proleterska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # run-on names by place and date: "Балаћ В. Владо, Бараш С. Марко, ..."
        'has_fathers_name': True,     # the father's initial only
        'fathers_name_form': 'genitive',
        'original_casing': 'title',
    },
    40: {
        'name': '4. Proleterska',
        'json_file': '4-proleterska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # Borci Sutjeske: "AKSAMIJA Jakuba ADEM, referent saniteta brigade, rođen 1920, Rogatica, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    41: {
        'name': '5. Proleterska',
        'json_file': '5-proleterska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    42: {
        'name': '6. Istočnobosanska',
        'json_file': '6-istocnobosanska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    43: {
        'name': '10. Hercegovačka',
        'json_file': '10-hercegovacka-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    44: {
        'name': '7. Banijska',
        'json_file': '7-banijska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    45: {
        'name': '8. Banijska',
        'json_file': '8-banijska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    46: {
        'name': '3. Dalmatinska',
        'json_file': '3-dalmatinska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    47: {
        'name': '16. Banijska',
        'json_file': '16-banijska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    48: {
        'name': '7. Krajiška',
        'json_file': '7-krajiska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    49: {
        'name': '15. Majevička',
        'json_file': '15-majevicka-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    50: {
        'name': '12. Dalmatinska',
        'json_file': '12-dalmatinska-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # run on under each battle: "Jeličić Ante Matin, borac, pog. 22. 9. na položaju ..."
        'has_fathers_name': True,     # a possessive ("Matin") or genitive ("Nikole"); the parser sets the nominative
        'fathers_name_form': 'genitive',
        'original_casing': 'title',
    },
    51: {
        'name': '3. Makedonska',
        'json_file': '3-makedonska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "1. Арсов Димитриев Славко из с. Никулине, рођен 1922. год., погинуо ..."
        'has_fathers_name': True,     # a possessive (Dimitriev, Stojanov); the parser sets the nominative
        'fathers_name_form': 'possessive',
        'original_casing': 'title',
    },    52: {
        'name': '18. Hrvatska istočnobosanska',
        'json_file': '18-hrvatska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ABADŽIĆ Sime RAJKA, rođena 1923. godine u selu Jablanica, Lopare, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    53: {
        'name': '11. Dalmatinska',
        'json_file': '11-dalmatinska-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # "BANDELJ (Alojza) FRANC, desetar u 1. č. 5. bat., r. 12. 6. 1913, Zavino, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    54: {
        'name': '12. Krajiška',
        'json_file': '12-krajiska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "Андрић М. Андрија, борац, рођен 1922. у с. Бела Црква, Крупањ, погинуо ..."
        'has_fathers_name': True,     # the father's initial
        'fathers_name_form': 'initial',
        'original_casing': 'title',
    },
    55: {
        'name': '17. Srpska',
        'json_file': '17-srpska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ЦВЕТАНОВИЋ Јована Светислав, рођен 1924. у Печењевцима, Лесковац, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    56: {
        'name': '14. Srednjobosanska',
        'json_file': '14-srednjobosanska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ADŽALIĆ M. AVDO, rođen 1926, Doboj, borac ..."; "ALEKSIĆ J. NEDELJKO, 1920, Osinja;"
        'has_fathers_name': True,     # the father's initial
        'fathers_name_form': 'initial',
        'original_casing': 'upper_last',
    },
    57: {
        'name': '3. Vojvođanska',
        'json_file': '3-vojvodjanska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ВУЧЕТИЋ ЛАЗА, рођен 1925. у Сремској Митровици, ..., погинуо 29. 4. 1944. ..."
        'has_fathers_name': True,     # the father's initial, now and then
        'fathers_name_form': 'initial',
        'original_casing': 'upper_all',
    },
    58: {
        'name': 'Kalnički odred',
        'json_file': 'kalnicki-odred-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # "ČIŽIĆ ANDRIJA, Tome, r. 1923; Gornja Višnjica, Ivanec; u KPO od 1942."
        'has_fathers_name': True,     # after the given name; the parser sets the nominative
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    59: {
        'name': 'Posavsko-trebavski odred',
        'json_file': 'posavsko-trebavski-odred-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ANTIĆ Save CVIJAN, 1927, Brvnik, Srbin, zemljoradnik, u odredu od 20. 9. 1943, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    60: {
        'name': '8. Kordunaška divizija',
        'json_file': '8-kordunaska-divizija-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ADAMOVIC Jove UROŠ, 1920, Smoljanac, Korenica, stupio u NOV 15. 5. 1942, borac 3. brig. 8. div, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    61: {
        'name': 'Cankarjeva',
        'json_file': 'cankarjeva-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "Adam Jože-Ciril, 1920, Sodražica"; the fallen "Afal Jože-Branko, Stružnica 1922—1944"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    62: {
        'name': 'Gubčeva',
        'json_file': 'gubceva-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "Ambrožič Lado-Novljan, 1908, Čatež ob Savi"; the fallen "Abunar Karel, Gabrovka, 1900—1944"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    63: {
        'name': 'Dvanajsta (XII. SNOUB)',
        'json_file': 'dvanajsta-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "Ban Anton, 1925, Divača"; the fallen "Bavle Marjan, Gor. Podboršt, 1927—1945"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    64: {
        'name': 'Gradnikova',
        'json_file': 'gradnikova-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "Bufolin Zdravko-Valentin / 1927 Šempeter": the place on the next line, no commas
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    65: {
        'name': 'Zidanškova',
        'json_file': 'zidanskova-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "Ačkun Stanko, 1912, Hrastnik"; the fallen "Kvas Konrad, Koritno, Oplotnica, 1926—1944"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    66: {
        'name': 'Škofjeloški odred',
        'json_file': 'skofjeloski-odred-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "29. Benedičič Franc-Cvek": names only, numbered
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    67: {
        'name': 'Istrski odred',
        'json_file': 'istrski-odred-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "Abram Edvard, 11. 5. 1915, Dolina—Trst"; the fallen with a short bio
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    68: {
        'name': 'Zapadnodolenjski odred',
        'json_file': 'zapadnodolenjski-odred-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "Fabjan Milka-Olga, 1924, Podturn"; the fallen "Ambrož Franc-Ašev, Velike Češnjice. 1906-1943"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    69: {
        'name': 'Bračičeva',
        'json_file': 'braciceva-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "ACMAN JURIJ, * 1913, Brezje, Mozirje, kmet; † 15. 9. 1944, ..."
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_all',
    },
    70: {
        'name': 'Tomšičeva',
        'json_file': 'tomsiceva-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "Abina Jože * 1925 Log † 1944 Pohorje Resnik"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    71: {
        'name': 'Prva slovenska artilerijska',
        'json_file': '1-slovenska-artilerijska-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "Ambrožič Jože, roj. 1915 Podgrad"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    72: {
        'name': 'Artilerija 9. korpusa',
        'json_file': 'artilerija-9-korpusa-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "Ambrožič Janez, 16. 10. 1926, Jesenice"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    73: {
        'name': '19. Srpska',
        'json_file': '19-srpska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "Андрејић П. Станко, рођен 1914. у Буровцу код Петровца на Млави, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'initial',
        'original_casing': 'title',
    },
    74: {
        'name': '22. Srpska kosmajska',
        'json_file': '22-srpska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АНТИЋ Владимира БОЖИДАР, рођен јуна 1919. године у Друговцу, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    75: {
        'name': '12. Vojvođanska',
        'json_file': '12-vojvodjanska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ACANSKI Radomir iz Sombora, rođ. 1919, poginuo kod Koprivnice."
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_last',
    },
    76: {
        'name': '4. Vojvođanska',
        'json_file': '4-vojvodjanska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "Агбаба Милан, земљорадник, рођен 1918. у Карађорђеву (Банат), ..."
        'has_fathers_name': True,
        'fathers_name_form': 'nominative',
        'original_casing': 'title',
    },
    77: {
        'name': '1. Kosovsko-metohijska',
        'json_file': '1-kosovsko-metohijska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "Ajtić Predrag, rođen 1921. u Prizrenu. Srbin, student. ..."
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    78: {
        'name': '8. Vojvođanska',
        'json_file': '8-vojvodjanska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ARADACKI Pavla Milivoj, rođ. 1928, Bečej, poginuo u Crncu 21. I 1945."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    79: {
        'name': '19. Sjevernodalmatinska divizija',
        'json_file': '19-sjevernodalmatinska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ALAVANJA Ante SAVA, iz Donjeg Karina, u borbi kod Plitvičkog Leskovca, 30. III 1945."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    80: {
        'name': '21. Srpska',
        'json_file': '21-srpska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АГАЧЕВИЋ, Драгутина и Лепосаве, ЧЕДОМИР, делегат вода, рођен 17. 3. 1926. ..."
        'has_fathers_name': True,
        'fathers_name_form': 'both_parents',
        'original_casing': 'upper_all',
    },
    81: {
        'name': '14. Hercegovačka',
        'json_file': '14-hercegovacka-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "AVDALOVIĆ V. Ljubo, rođen 1925. Drežanj (Nevesinje)"
        'has_fathers_name': True,
        'fathers_name_form': 'initial',
        'original_casing': 'upper_last',
    },
    82: {
        'name': '5. Vojvođanska',
        'json_file': '5-vojvodjanska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "AĆIMOVIĆ Jove Sava, 1921, Donji Tovarnik, Ruma, nestao 26. XII 1943. ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    83: {
        'name': '6. Vojvođanska',
        'json_file': '6-vojvodjanska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ADŽIJA Živan, rođen 1925. godine, s. Idvor, opština Kovačica, poginuo ..."
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_last',
    },
    84: {
        'name': '13. Vojvođanska',
        'json_file': '13-vojvodjanska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ADAMOV ALEKSANDAR", "BABIC RADE PRPIC" (names only)
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_all',
    },
    85: {
        'name': '7. Srpska',
        'json_file': '7-srpska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АНТИЋ Станоја ЖИВОЈИН, (1909. у с. Шаркамену ...)", roster "Динчић И. Драгиша"
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    86: {
        'name': '15. Srpska',
        'json_file': '15-srpska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # roster "Авримовић Стојан В.", the fallen "ВЕЛИЧКОВИЋ Цветана ДУШАН, рођен 1908, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    87: {
        'name': '8. Srpska',
        'json_file': '8-srpska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "30.АНТИЋ /СТАНИМИРА/ ВЛАДИМИР, рођен 1924. године, Павловац, Врање; погинуо ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    88: {
        'name': '10. Srpska',
        'json_file': '10-srpska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АЛЕКСИЋ Војина ЈУЛИЈАНА, рођена 25. 5. 1925. у селу Брлог, Пирот, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    89: {
        'name': '23. Srpska',
        'json_file': '23-srpska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АЛЕКСИЋ Марка СВЕТИСЛАВ, 1922, Секурић, Рековац, земљорадник. ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    90: {
        'name': '12. Srpska',
        'json_file': '12-srpska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АНЂЕЛКОВИЋ Влајка МИХАЈЛО, 1914, Јаковљево, Власотинце, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    91: {
        'name': '20. Srpska',
        'json_file': '20-srpska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АГУШЕВИЋ Младена ВЛАДИМИР, 1906, Хум, Ниш, ковач. ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    92: {
        'name': '1. Konjička',
        'json_file': '1-konjicka-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ТЕШИЋ Марка ТИХОМИР, рођен 15. IX 1922. ...", roster "АДАМОВИЋ ЈОВАН"
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    93: {
        'name': 'Toplički NOP odred',
        'json_file': 'toplicki-odred-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АНЂЕЛКОВИЋ СТОЈАДИН ДИНЕ, 1917, ..." (surname, name, nickname); the other lists name first
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_all',
    },
    94: {
        'name': 'Karlovačka udarna',
        'json_file': 'karlovacka-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # "ANTONAC M. MATO, 1922, ..." (at formation), "BERT Janka IVAN, 1904, ..." (the fallen)
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    95: {
        'name': '14. Primorsko-goranska',
        'json_file': '14-primorsko-goranska-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # "Barac Andrije Dragutin, rođen 1. I. 1910. u s. Grižane — Crikvenica, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'title',
    },
    96: {
        'name': '22. divizija',
        'json_file': '22-divizija-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # a table: "Анђелковић С. Станоје | Нови Глог | 18. VI 1944. | Грамада"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    97: {
        'name': '34. divizija',
        'json_file': '34-divizija-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # a table: "1. ANTOLIĆ Milan | borac | KB | 1920. | Žabljak, Barilović | 1944. | D.kupčina | 06.09.44."
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_last',
    },
    98: {
        'name': '4. Sandžačka',
        'json_file': '4-sandzacka-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АГИЋ М. ЧАЗИМ, борац, рођен 1926. ..." (fallen), "АЈДАРОВИЋ (Азима) НУРО, ..." (wounded)
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    99: {
        'name': '3. Primorsko-goranska',
        'json_file': '3-primorsko-goranska-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # "ABRAMOVIĆ Jure Cvjetko, bolničar, rođen u Kuželju - Delnice, poginuo ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    100: {
        'name': '13. Hercegovačka',
        'json_file': '13-hercegovacka-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ABRAMOVIĆ (Đorđa) Milan, 1926, Celebići, Konjic, 6. 4. 1945, Blažuj, 2. bat."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    101: {
        'name': '12. Hercegovačka',
        'json_file': '12-hercegovacka-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "БРАТИЋ Р. Ђорђо, рођен 1905. год. у Брестицама. Борац. Погинуо ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    102: {
        'name': '1. Bokeljska',
        'json_file': '1-bokeljska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "21. Brehner N. Zvonimir, 1. bataljon, rođen u Dobroti — Kotor, poginuo ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'title',
    },
    103: {
        'name': '6. Dalmatinska',
        'json_file': '6-dalmatinska-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # "BABIĆ Đ. RADIŠA, iz Žegara, poginuo u borbi za Knin 30. XI 1944. god."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    104: {
        'name': 'Osječka udarna',
        'json_file': 'osjecka-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # "CUCA Rade MILAN, rođen u s. Potočani, Daruvar, poginuo 1944."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    105: {
        'name': '1. Zagorska',
        'json_file': '1-zagorska-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # a table: "ANTOLIC MILENA | 1925 | Razdrto, Tuhelj | 3. 8. 1944 Petrova gora"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_all',
    },
    106: {
        'name': '6. Crnogorska',
        'json_file': '6-crnogorska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АГРАМОВИЋ Милосава ВУКАШИН, рођен 1926. у Штедиму — Никшић, борац ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    107: {
        'name': '11. Krajiška',
        'json_file': '11-krajiska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "Hrkec J. Ivica, rod. 1920. u Bos. Dubici, ..."; the women's list: names only
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'title',
    },
    108: {
        'name': '3. Banijska',
        'json_file': '3-banijska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # names only, three columns: "Abramović Stojan"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    109: {
        'name': 'Mačvanski odred',
        'json_file': 'macvanski-odred-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # a web page: "Машановић Здравко - р. 1917, Бапска Нова, ..."
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    110: {
        'name': 'Posavski odred',
        'json_file': 'posavski-odred-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АКСЕНТИЈЕВИЋ БРАНИМИР БРАНА, рођен 1913, Грабовац, Обреновац, учитељ, ..."
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_all',
    },
    111: {
        'name': '51. divizija',
        'json_file': '51-divizija-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "1. ACEGAN VASE STEVAN, rođ. 1925, Pančevo, borac, pog. 12. 11. 1944."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    112: {
        'name': 'Vrhovni štab',
        'json_file': 'vrhovni-stab-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # Borci Sutjeske, as 40-49
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    113: {
        'name': '1. proleterska divizija',
        'json_file': '1-proleterska-divizija-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    114: {
        'name': '2. proleterska divizija',
        'json_file': '2-proleterska-divizija-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    115: {
        'name': '3. udarna divizija',
        'json_file': '3-udarna-divizija-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    116: {
        'name': '7. banijska divizija',
        'json_file': '7-banijska-divizija-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    117: {
        'name': 'Centralna bolnica',
        'json_file': 'centralna-bolnica-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    118: {
        'name': '3. Lička',
        'json_file': '3-licka-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ZORAJA N. GLISO, iz Pavlovca, ...": the father's initial only
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_all',
    },
    119: {
        'name': 'Požarevački odred',
        'json_file': 'pozarevacki-odred-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АВРАМОВИЋ ЗДРАВКО, земљорадник, из Дољашнице, рођен 1921 ..."
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_all',
    },
    120: {
        'name': '1. proleterski bataljon Hrvatske',
        'json_file': '1-proleterski-bataljon-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # "ANTIC Andrije ANDRIJA, 1914, Selce, Crikvenica. Poginuo ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    121: {
        'name': 'Prva naoružana pionirska partizanska četa',
        'json_file': 'pionirska-ceta-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # "7. Matić Ise Gojko, rođen 1929. godine u Divoselu; borac od 1. 1. 1942. ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'title',
    },
    # not a unit: the books across units' soldiers who have no record of a unit (data-extraction/build_ostali_borci.py)
    122: {
        'name': 'Ostali borci',
        'json_file': 'ostali-borci.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'title',
    },
    123: {
        'name': '1. Krajiška proleterska',
        'json_file': '1-krajiska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ADAMOVIĆ Jove BOŽO, rođen 1908. u Vranovini, Bosanski Petrovac, Srbin, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    124: {
        'name': '13. Krajiška',
        'json_file': '13-krajiska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ADAMOVIČ ĐURO iz Vranovine, Krnjeuša, Bosanski Petrovac, borac, poginuo ..."
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_all',
    },
    125: {
        'name': 'Mostarski bataljon',
        'json_file': 'mostarski-bataljon-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ALEKSANDAR M. ALAGIĆ, rođen 1923, Gospić, đak, član SKOJ-a od 1940. ..." (given name first)
        'has_fathers_name': True,
        'fathers_name_form': 'initial',
        'original_casing': 'upper_all',
    },
    126: {
        'name': 'Čačanski odred',
        'json_file': 'cacanski-odred-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "БОШКОВИЋ. Раденка БОГДАН, земљорадник, рођен 1906. у Вирову, ..." (Cyrillic)
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    127: {
        'name': '5. Srpska',
        'json_file': '5-srpska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "АКСЕНТИЈЕВИЋ Јована МИЛОЉУБ, 1914, Бољковци, Горњи Милановац, ..." (Cyrillic)
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    128: {
        'name': '18. Srpska',
        'json_file': '18-srpska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "МИЛИЋ РАДИВОЈЕ, 1918, Везичево. Погинуо марта 1945. код Градачца" (Cyrillic)
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_all',
    },
    139: {
        'name': '1. i 2. eskadrila NOVJ',
        'json_file': 'eskadrile-novj-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "BARUCA JOSIP 791326, desetar, avio-mehaničar, rođen 1922. u Koštabani ..."
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_all',
    },
    140: {
        'name': '42. vazduhoplovna divizija',
        'json_file': '42-vazduhoplovna-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "MARIČIĆ R. NIKOLA, mlađi vodnik, radio-telegrafist"
        'has_fathers_name': True,
        'fathers_name_form': 'initial',
        'original_casing': 'upper_all',
    },
    141: {
        'name': 'Šercerjeva',
        'json_file': 'sercerjeva-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "Delač Ivan-Mirko, Jakšiči pri Fari"; the fallen under the place and day they fell
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    142: {
        'name': 'Kosovelova',
        'json_file': 'kosovelova-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "Abram Marjan, rojen 5. februarja 1923, Kosovelje, umrl 29. aprila 1945, Kosovelje"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    143: {
        'name': '5. prekomorska',
        'json_file': '5-prekomorska-soldiers.json',
        'language': 'sl',
        'name_format': 'standard',    # "BAŠA FRANC, r. 26. decembra 1923 Podgraje—Ilirska Bistrica, p. 28. februarja 1945 Gospić"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_all',
    },
    144: {
        'name': '1. i 2. prekomorska',
        'json_file': '1-2-prekomorska-soldiers.json',
        'language': 'sl',
        'name_format': 'standard',    # "ADAM Anton, r. 26. 5. 1918 (Dol. Košana—Pivka), p. 26. 5. 1944 (Drvar)"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_last',
    },
    161: {
        'name': 'Treći diverzantski odred',
        'json_file': '3-diverzantski-odred-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # "BREZAK MILAN**," (names only; ** the fallen)
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_all',
    },
    162: {
        'name': 'Prvi tenkovski bataljon',
        'json_file': '1-tenkovski-bataljon-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # "65. Dokić Đuro" (names only, numbered)
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    163: {
        'name': 'Proleterski bataljon Bosanske krajine',
        'json_file': 'proleterski-bataljon-bk-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ANIC (Nikole) ĐURO, rođen 1914. Otiš-Lušci Palanka, Sanski Most. Srbin, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    164: {
        'name': 'Kozjanski odred',
        'json_file': 'kozjanski-odred-soldiers.json',
        'language': 'sl',
        'name_format': 'standard',    # a table: "ABRAM / Franc | 10. 8. 1917, Brezje | VII. 1944 | kmečki sin | ..."
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_last',
    },
    165: {
        'name': '9. srpska',
        'json_file': '9-srpska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ALEKSIĆ Vitomir Đura" (Cyrillic); the women "BABIĆ Jovičić (Sima) Jelena"
        'has_fathers_name': True,
        'fathers_name_form': 'nominative',
        'original_casing': 'upper_last',
    },
    166: {
        'name': '4. prekomorska',
        'json_file': '4-prekomorska-soldiers.json',
        'language': 'sl',
        'name_format': 'standard',    # "BOŽEGLAV DRAGO, r. 8. novembra 1914 ..."; the officers "1. ANTON CERNE-ZVONE"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_all',
    },
    167: {
        'name': 'Deveta (IX. SNOUB)',
        'json_file': 'deveta-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "Batinica Angela 1927 / Kočevje, p. 1944 Suhorje"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    168: {
        'name': 'IV pomorski obalni sektor',
        'json_file': '4-pomorski-sektor-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # "ABAZA Ivana ANTE, Prapratnica, Trogir"
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_last',
    },
    169: {
        'name': 'Novosadski odred',
        'json_file': 'novosadski-odred-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "Балаж Павел Дадо, борац Новосадског одреда, из Бачког Петровца" (Cyrillic)
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    170: {
        'name': 'Cankarjev bataljon',
        'json_file': 'cankarjev-bataljon-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "Komar Andrej, Gorje pri Bledu"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    171: {
        'name': 'Kokrški odred',
        'json_file': 'kokrski-odred-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "Bernik Stane, 1923, komandir"; "Prezelj Janko-Stane - od 27. 8. 1944 ..."
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    172: {
        'name': 'Viški dobrovoljački bataljon',
        'json_file': 'viski-bataljon-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # "Vodnik: Žaja Vicko; borci: Roki Roko, Karuza Marica, ..."
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    173: {
        'name': 'Njemačka partizanska četa „Ernest Telman“',
        'json_file': 'ernst-telman-soldiers.json',
        'language': 'hr',
        'name_format': 'standard',    # typed from the story, the fields set by hand (parse_telmanovci.py)
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    # not units either: the fallen partisans of the 1964 census (Žrtve rata 1941-1945) who have no record of a unit,
    # one part per volume of the census, a republic or province (build_ostali_borci.py, CENSUS_VOLUMES)
    **{code: {
        'name': f'Ostali borci: {name}',
        'json_file': f'ostali-borci-{slug}.json',
        'language': 'sr',
        'name_format': 'standard',
        'has_fathers_name': True,
        'fathers_name_form': 'nominative',   # "Marković (Rade) Tomo": the father in parens, nominative
        'original_casing': 'title',
    } for code, (vol, slug, name) in {
        131: ('slo', 'slovenija', 'Slovenija'), 132: ('hrv', 'hrvatska', 'Hrvatska'),
        133: ('bih', 'bih', 'Bosna i Hercegovina'), 134: ('crg', 'crna-gora', 'Crna Gora'),
        135: ('mak', 'makedonija', 'Makedonija'), 136: ('srb', 'srbija', 'Srbija'),
        137: ('kos', 'kosovo', 'Kosovo i Metohija'), 138: ('voj', 'vojvodina', 'Vojvodina'),
    }.items()},
    129: {
        'name': '4. brigada Slavonije',
        'json_file': '4-brigada-slavonije-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # a table: "ADAMOVIĆ Laze PERO | int. oficir 4. bataljona | 5. VIII 1922. Osijek | ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    145: {
        'name': '9. dalmatinska divizija',
        'json_file': '9-dalmatinska-divizija-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # names only: "ALAVANJA PAVAO Vasiljev"; the parser sets the father's nominative
        'has_fathers_name': True,
        'fathers_name_form': 'possessive',
        'original_casing': 'upper_all',
    },
    146: {
        'name': '12. Slavonska',
        'json_file': '12-slavonska-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # the women fighters: "Anđelić RUŽICA, rođena 1924. u Grahovljanima - Daruvar, ..."
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
    147: {
        'name': 'Zagrebački odred',
        'json_file': 'zagrebacki-odred-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ROČIĆ Mirka MIRKO, Dešćevec, Zagreb"; most without the father
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    148: {
        'name': 'Mosorski odred',
        'json_file': 'mosorski-odred-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # "ABRAM Mate STJEPAN, borac Mosorskog PO. Rođen 1. 7. 1915. Nova Sela, Omiš, ..."
        'has_fathers_name': True,
        'fathers_name_form': 'genitive',
        'original_casing': 'upper_all',
    },
    149: {
        'name': 'Turopoljsko-posavski odred',
        'json_file': 'turopoljsko-posavski-odred-soldiers.json',
        'language': 'sr',
        'name_format': 'standard',    # a table: "ANTOLOVIĆ STJEPAN | Čakanac | 20. VI 1944. Horvati (Žumberak)"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'upper_all',
    },
    150: {
        'name': 'Zaščitni bataljon IOOF in CK KPS',
        'json_file': 'zascitna-enota-soldiers.json',
        'language': 'sl',
        'name_format': 'slovenian',   # "Anžur Anton-Bernard, 18.11.1913, Podmolnik; 24; † 1971"
        'has_fathers_name': False,
        'fathers_name_form': None,
        'original_casing': 'title',
    },
}

# Ostali borci: the soldiers of the books across units who have no record of a unit (122), and the census's (131-138).
# Their records come and go as their men find their units: no reference, link or vocabulary is taken from them.
OSTALI_CODES = {122, *range(131, 139)}
# the census's volumes: volume -> the code of its part of Ostali borci
CENSUS_VOLUMES = {'slo': 131, 'hrv': 132, 'bih': 133, 'crg': 134, 'mak': 135, 'srb': 136, 'kos': 137, 'voj': 138}


# ─────────────────────────────────────────────
# GENITIVE → NOMINATIVE CONVERSION
# ─────────────────────────────────────────────

# Known conversions (genitive → nominative)
# Covers the most common South Slavic father's name patterns
GENITIVE_TO_NOMINATIVE = {
    # -a endings (most common genitive)
    'Lazara': 'Lazar',
    'Milorada': 'Milorad',
    'Petra': 'Petar',
    'Dmitra': 'Dmitar',
    'Marka': 'Marko',
    'Jovana': 'Jovan',
    'Milana': 'Milan',
    'Bogoljuba': 'Bogoljub',
    'Vojislava': 'Vojislav',
    'Stevana': 'Stevan',
    'Dragana': 'Dragan',
    'Dušana': 'Dušan',
    'Svetozara': 'Svetozar',
    'Bogdana': 'Bogdan',
    'Radovana': 'Radovan',
    'Živana': 'Živan',
    'Mihajla': 'Mihajlo',
    'Todora': 'Todor',
    'Nikole': 'Nikola',
    'Đorđa': 'Đorđe',
    'Luke': 'Luka',
    'Đure': 'Đuro',
    'Ilije': 'Ilija',
    'Andrije': 'Andrija',
    'Matije': 'Matija',
    'Save': 'Sava',
    'Koste': 'Kosta',
    'Voje': 'Voja',
    'Josipa': 'Josip',
    'Jakova': 'Jakov',
    'Ivana': 'Ivan',
    'Stojana': 'Stojan',
    'Miloja': 'Miloje',
    'Radoja': 'Radoje',
    'Slavka': 'Slavko',
    'Branka': 'Branko',
    'Marka': 'Marko',
    'Danka': 'Danko',
    'Ranka': 'Ranko',
    'Zdravka': 'Zdravko',
    'Mirka': 'Mirko',
    'Željka': 'Željko',
    'Rajka': 'Rajko',
    'Darka': 'Darko',
    'Milka': 'Milko',
    'Stanka': 'Stanko',
    'Blagoja': 'Blagoje',
    'Mileta': 'Milet',
    'Aleksandra': 'Aleksandar',
    'Vladimira': 'Vladimir',
    'Rada': 'Rade',
    'Vlade': 'Vlada',
    'Mitra': 'Mitar',
    'Sime': 'Sima',
    'Milije': 'Milija',
    'Tome': 'Toma',
    'Pante': 'Panta',
    'Obrada': 'Obrad',
    'Života': 'Život',
    'Vukašina': 'Vukašin',
    'Veselina': 'Veselin',
    'Ljubomira': 'Ljubomir',
    'Momčila': 'Momčilo',
    'Dragoljuba': 'Dragoljub',
    'Milovana': 'Milovan',
    'Mihaila': 'Mihailo',
    'Stanoja': 'Stanoje',
    'Miladina': 'Miladin',
    'Milisava': 'Milisav',
    'Velimira': 'Velimir',
    'Borivoja': 'Borivoje',
    'Dobrivoja': 'Dobrivoje',
    'Ljubivoja': 'Ljubivoje',
    'Milivoja': 'Milivoje',
    'Časlava': 'Časlav',
    'Tomislava': 'Tomislav',
    'Miroslava': 'Miroslav',
    'Borislava': 'Borislav',
    'Stanislava': 'Stanislav',
    'Vladislava': 'Vladislav',
    'Vidoja': 'Vidoje',
    'Sredoja': 'Sredoje',

    # -ov/-ev possessive endings (patronymic form)
    'Živanov': 'Živan',
    'Petrov': 'Petar',
    'Radovanov': 'Radovan',
    'Markov': 'Marko',
    'Jovanov': 'Jovan',
    'Milanov': 'Milan',
    'Pavlov': 'Pavle',
    'Stevanov': 'Stevan',
    'Ivanov': 'Ivan',
    'Bogdanov': 'Bogdan',
    'Vasiljev': 'Vasilije',
    'Vasilijev': 'Vasilije',
    'Dušanov': 'Dušan',
    'Lazarev': 'Lazar',
    'Tošev': 'Toše',
    'Nikolajev': 'Nikolaj',
    'Stojanov': 'Stojan',
    'Todorov': 'Todor',

    # Muslim/Bosniak patronymic -ov forms
    'Alilov': 'Alija',
    'Hasanov': 'Hasan',
    'Huseinov': 'Husein',
    'Ibrahimov': 'Ibrahim',
    'Mehmedov': 'Mehmed',
    'Mustafin': 'Mustafa',
    'Omerov': 'Omer',
    'Sulejman': 'Sulejman',
    'Salkov': 'Salko',
    'Šaćirov': 'Šaćir',
    'Arelana': 'Arelan',

    # -in possessive endings (less common)
    'Nikin': 'Nika',
    'Lukin': 'Luka',
    'Ilijin': 'Ilija',
    'Jovankin': 'Jovanka',
    'Savkin': 'Savka',
}

# Build case-insensitive lookup
_GENITIVE_LOOKUP = {k.lower(): v for k, v in GENITIVE_TO_NOMINATIVE.items()}

# Genitives of two names, the Serbian -a and the -o of Lika, Kordun, Banija, the Krajina and Montenegro (the 1964
# census: Simo 639 to Sima 31 in Croatia, Sima 95 to Simo 92 in Serbia). The normalizer leaves them as printed for
# convert_fathers_genitive.py, which picks by the unit's own given names; the table still maps them for the parsers
REGIONAL_GENITIVES = {'Sime', 'Tome', 'Save', 'Vlade'}


def genitive_to_nominative(name):
    """
    Convert a father's name from genitive/possessive to nominative form.

    Tries exact dictionary match first, then applies rule-based conversion.

    Args:
        name: Father's name, possibly in genitive case

    Returns:
        Name in nominative form (best guess), or original if no conversion found
    """
    if not name or not name.strip():
        return ''

    name = name.strip()

    # Dictionary lookup (case-insensitive)
    nominative = _GENITIVE_LOOKUP.get(name.lower())
    if nominative:
        # Preserve original capitalization style
        if name[0].isupper():
            return nominative[0].upper() + nominative[1:]
        return nominative

    # Rule-based fallbacks are INTENTIONALLY conservative.
    # It's better to keep a genitive form than to produce a wrong nominative.
    # Names not in the dictionary are returned as-is.
    # The dictionary should be expanded over time as new patterns are found.

    return name


# ─────────────────────────────────────────────
# NAME CLEANING & NORMALIZATION
# ─────────────────────────────────────────────

# South Slavic special characters for regex
_SC = 'čćžšđČĆŽŠĐ'

# Common Slavic name prefixes that should stay lowercase in title case
# (currently none - all Yugoslav names capitalize every word)


def to_title_case(name):
    """
    Convert a name to Title Case, handling South Slavic characters.

    - ALL CAPS → Title Case (KOVAČEVIĆ → Kovačević)
    - Already title/mixed → preserved
    - Single letters/initials → preserved (M. stays M.)
    - Handles đ/Đ correctly

    Args:
        name: Name string in any casing

    Returns:
        Name in Title Case
    """
    if not name or not name.strip():
        return ''

    name = name.strip()

    # Don't touch single characters or initials
    if len(name) <= 2:
        return name

    # If not all caps, assume it's already in correct form
    # (preserves "de Groot", "von Braun" if they exist)
    if not name.isupper():
        return name

    # Convert each word to Title Case
    words = name.split()
    result = []
    for word in words:
        if len(word) <= 2:
            # Keep initials as-is (M. stays M.)
            result.append(word)
        else:
            # Standard title case - first letter upper, rest lower
            result.append(word[0].upper() + word[1:].lower())
    return ' '.join(result)


def clean_name_field(name):
    """
    Clean a name field: remove artifacts, trailing punctuation, years, etc.

    Args:
        name: Raw name string

    Returns:
        Cleaned name string
    """
    if not name or name.strip() in ('', 'nan', 'None'):
        return ''

    name = name.strip()

    # the books' mark for an unknown name
    if re.fullmatch(r'N\.\s*N\.?', name):
        return 'N. N.'

    # Remove parenthetical content (partisan aliases etc.)
    # e.g., "(Adola)" → remove
    name = re.sub(r'\([^)]*\)', '', name).strip()

    # Remove trailing punctuation (periods, commas)
    name = name.rstrip('.,;:').strip()

    # Remove years that leaked into names
    name = re.sub(r'\b(18|19)\d{2}\b\.?', '', name).strip()

    # Remove text after "rođen" that leaked into name fields: the word after the name, never part of it
    # (the surnames Vodnik, Zavodnik, Povodnik, Somborac, Doborac)
    for keyword in ['rođen', 'rođena', 'poginuo', 'poginula', 'umro', 'umrla',
                     'nestao', 'nestala', 'streljan', 'padel', 'padla',
                     'borac', 'vodnik', 'komandir']:
        m = (re.search(r'(?<=[\s,;.])' + keyword + r'(?![a-zčćžšđ])', name, re.I)
             or re.match(keyword + r'(?![a-zčćžšđ])', name))                  # a field that is only "poginuo 1943"
        if m:
            name = name[:m.start()].strip()

    # Remove trailing punctuation again after keyword removal
    name = name.rstrip('.,;:').strip()

    # the scans' LJ read as UU ("UUBOMIR", "UUBISAVA": no name begins with Uu) and IJ as U ("JEROTUA", "AKSENTUA"): a reader's
    # report of 2026-11-22 put Novaković Uubivoje and Starčević Jerotua right; task 40 (2026-11-23) spreads it to every name
    name = re.sub(r'^U(?=u[a-zčćžšđ])', 'Lj', name)
    name = re.sub(r'(?<=[a-zčćžšđ]{3})tua$', 'tija', name)

    # Collapse multiple spaces
    name = ' '.join(name.split())

    return name


def split_merged_first_name(first_name, middle_name=''):
    """
    Split a first_name field that contains both first name and father's name.

    Common in Prva Proleterska where parsing produced:
        first_name = "Vittorio SALVATORE"  (FirstName FATHERSNAME)
        first_name = "Alilov DEMIR"        (FathersName FIRSTNAME)

    Detection logic:
    - If there are 2+ words and one is ALL CAPS while another isn't,
      the ALL CAPS word is likely the father's name or first name
    - In Yugoslav convention: "FathersGenitive FIRSTNAME" or "FirstName FATHERSNAME"

    Args:
        first_name: The raw first_name field
        middle_name: Existing middle_name (won't overwrite if present)

    Returns:
        (cleaned_first_name, fathers_name)
    """
    if not first_name:
        return '', middle_name

    parts = first_name.split()

    # Only try to split if there are exactly 2 parts (most common case)
    # and one is all caps while the other isn't
    if len(parts) == 2:
        p0_upper = parts[0].isupper() and len(parts[0]) > 1
        p1_upper = parts[1].isupper() and len(parts[1]) > 1
        p0_mixed = parts[0][0].isupper() and not parts[0].isupper() and len(parts[0]) > 1
        p1_mixed = parts[1][0].isupper() and not parts[1].isupper() and len(parts[1]) > 1

        if p0_mixed and p1_upper:
            # Pattern: "Vittorio SALVATORE" → first=Vittorio, father=SALVATORE
            # or: "Alilov DEMIR" → father=Alilov, first=DEMIR
            # In Yugoslav lists, the CAPS word at end is often the FIRST name
            # and the mixed-case word before it is the father's name
            # But for Italian/foreign names, pattern is different.
            # Convention in Prva Proleterska: FathersName FIRSTNAME
            fathers = parts[0] if not middle_name else middle_name
            first = parts[1]
            return first, fathers

        elif p0_upper and p1_mixed:
            # Pattern: "MARKO Petrov" → first=MARKO, father=Petrov
            first = parts[0]
            fathers = parts[1] if not middle_name else middle_name
            return first, fathers

        elif p0_upper and p1_upper:
            # Both caps: "MARKO PETAR" - can't determine, keep first as-is
            # Unless middle_name already set, just return as-is
            return first_name, middle_name

    # For 3+ parts, try to identify the split
    if len(parts) >= 3:
        # Look for pattern: mixed CAPS mixed... or mixed mixed CAPS
        caps_indices = [i for i, p in enumerate(parts) if p.isupper() and len(p) > 1]
        mixed_indices = [i for i, p in enumerate(parts)
                         if p[0].isupper() and not p.isupper() and len(p) > 1]

        if len(caps_indices) == 1 and caps_indices[0] == len(parts) - 1:
            # Last word is caps: "Alilov Ahmet DEMIR" → father=Alilov Ahmet, first=DEMIR
            first = parts[-1]
            fathers = ' '.join(parts[:-1]) if not middle_name else middle_name
            return first, fathers

    # Can't split confidently, return as-is
    return first_name, middle_name


# ─────────────────────────────────────────────
# VALIDATION
# ─────────────────────────────────────────────

# Known place names that sometimes end up in name fields
# (from the Ljubljana parsing bugs where column splitting went wrong)
_KNOWN_PLACES = {
    'ribnica', 'črnomelj', 'celje', 'maribor', 'kranj', 'kočevje',
    'ljubljana', 'novo mesto', 'trbovlje', 'ptuj', 'velenje', 'kamnik',
    'domžale', 'jesenice', 'škofja loka', 'krško', 'brežice', 'litija',
    'sevnica', 'trebnje', 'grosuplje', 'vrhnika', 'logatec', 'idrija',
    'tolmin', 'ajdovščina', 'ilirska bistrica', 'sežana', 'koper',
    'piran', 'izola', 'postojna',
}


def validate_soldier(record):
    """
    Validate a soldier record and return a list of detected issues.

    Args:
        record: Dict with soldier fields

    Returns:
        List of issue strings (empty = no issues)
    """
    issues = []
    ln = record.get('last_name', '') or ''
    fn = record.get('first_name', '') or ''
    mn = record.get('middle_name', '') or ''
    fathers = record.get('fathers_name', '') or ''

    # Missing names
    if not fn.strip():
        issues.append('missing_first_name')
    if not ln.strip():
        issues.append('missing_last_name')

    # Year leaked into name
    for field_name, val in [('last_name', ln), ('first_name', fn), ('middle_name', mn)]:
        if re.search(r'\b(18|19)\d{2}\b', val):
            issues.append(f'year_in_{field_name}')

    # Place name as surname (Ljubljanska parsing issue)
    if ln.lower().strip() in _KNOWN_PLACES:
        issues.append('place_as_last_name')

    # Merged names still in first_name (multiple words with CAPS)
    fn_parts = fn.split()
    if len(fn_parts) >= 2:
        caps_words = [p for p in fn_parts if p.isupper() and len(p) > 1]
        mixed_words = [p for p in fn_parts if p[0].isupper() and not p.isupper() and len(p) > 1]
        if caps_words and mixed_words:
            issues.append('merged_names_in_first')

    # Additional info leaked into name (keywords in name fields)
    for field_name, val in [('first_name', fn), ('last_name', ln)]:
        val_lower = val.lower()
        for kw in ['rođen', 'poginuo', 'umro', 'nestao', 'borac', 'bataljona']:
            if kw in val_lower:
                issues.append(f'info_leaked_into_{field_name}')
                break

    # Parentheses in name (usually partisan alias not stripped)
    for field_name, val in [('first_name', fn), ('last_name', ln), ('middle_name', mn)]:
        if '(' in val or ')' in val:
            issues.append(f'parentheses_in_{field_name}')

    # Single character name (probably initial, might be incomplete)
    if len(fn.strip()) == 1:
        issues.append('first_name_single_char')
    if len(ln.strip()) == 1:
        issues.append('last_name_single_char')

    return issues


# ─────────────────────────────────────────────
# MAIN NORMALIZATION
# ─────────────────────────────────────────────

def normalize_soldier(record, brigade_code):
    """
    Normalize a soldier record to standard format.

    Applies all cleaning, casing, name splitting, and genitive conversion.

    Args:
        record: Dict with raw soldier data (last_name, first_name, middle_name, etc.)
        brigade_code: Brigade code (1-4) to apply brigade-specific logic

    Returns:
        New dict with normalized fields (original record is not modified)
    """
    config = BRIGADE_CONFIGS.get(brigade_code, {})
    result = dict(record)  # shallow copy

    # --- Step 1: Clean all name fields ---
    last_name = clean_name_field(record.get('last_name', ''))
    first_name = clean_name_field(record.get('first_name', ''))
    middle_name = clean_name_field(record.get('middle_name', ''))

    # --- Step 2: Split merged first names (Prva Proleterska mainly) ---
    if config.get('name_format') == 'merged' or _has_merged_names(first_name):
        first_name, fathers_name = split_merged_first_name(first_name, middle_name)
        if fathers_name and not middle_name:
            middle_name = fathers_name
    else:
        fathers_name = middle_name

    # --- Step 3: Normalize casing → Title Case ---
    last_name = to_title_case(last_name)
    first_name = to_title_case(first_name)
    middle_name = to_title_case(middle_name)

    # --- Step 4: Convert genitive father's name to nominative ---
    fathers_name_nominative = ''
    if config.get('has_fathers_name') and middle_name:
        if config.get('fathers_name_form') == 'nominative':
            fathers_name_nominative = middle_name
        elif middle_name in REGIONAL_GENITIVES:
            # Simo or Sima, Tomo or Toma: the unit's own men decide (convert_fathers_genitive.py), not the table
            fathers_name_nominative = middle_name
        else:
            fathers_name_nominative = genitive_to_nominative(middle_name)
        if not fathers_name_nominative:
            fathers_name_nominative = middle_name
    # A father already put in the nominative (by a correction, convert_fathers_genitive.py or by hand) stays:
    # normalizing again must not undo it ("Stevo" back to the printed "Steve"). Only a father still as printed
    # (fathers_name empty or equal to middle_name) is converted.
    existing = clean_name_field(record.get('fathers_name', ''))
    if existing and middle_name and to_title_case(existing) != middle_name:
        fathers_name_nominative = existing

    # --- Step 5: Build result ---
    result['last_name'] = last_name
    result['first_name'] = first_name
    result['middle_name'] = middle_name  # keep original field (now title-cased)
    # Nominative form. Parsers that emit the father only in fathers_name (middle_name empty)
    # must not lose it here - keep theirs when middle_name gives nothing.
    result['fathers_name'] = fathers_name_nominative or clean_name_field(record.get('fathers_name', ''))

    # Update full_name
    name_parts = [last_name, middle_name, first_name]
    result['full_name'] = ' '.join(p for p in name_parts if p).strip()

    return result


def _has_merged_names(first_name):
    """Check if a first_name field likely contains merged name components."""
    if not first_name:
        return False
    parts = first_name.split()
    if len(parts) < 2:
        return False
    has_caps = any(p.isupper() and len(p) > 1 for p in parts)
    has_mixed = any(p[0].isupper() and not p.isupper() and len(p) > 1 for p in parts)
    return has_caps and has_mixed


# ─────────────────────────────────────────────
# DATE EXTRACTION (consolidated from extract_dates.py)
# ─────────────────────────────────────────────

def extract_birth_info(additional_info):
    """
    Extract birth date/year from additional_info field.

    Only extracts BIRTH dates (from start of text).
    Ignores death-related dates.

    Args:
        additional_info: The additional_info field text

    Returns:
        (date_string, birth_year) tuple - both strings, may be empty
    """
    if not additional_info or not additional_info.strip():
        return '', ''

    info = additional_info.strip()
    # Skip a leading alias clause: "zvani Maćo; 1923, ...", "ili Atanas; 3. 5. 1926, ...", "(Nikola); ..."
    info = re.sub(r'^(?:zvan[ai]?\b|ili\b|rođ\.|u jednom dokumentu|ud[ao](?:n|t)a\b|\()[^;]{0,60};\s*', '', info)

    # Only look before death keywords, as whole words: a list's title is no death ("Poginuli, strijeljani i umrli
    # borci NOR-a ...: rođen 8. oktobra 1921": "umrl" stood inside "umrli", 2026-10-28)
    m = re.search(r'\b(?:poginuo|poginula|padel|padla|nestao|nestala|umro|umrla|umrl|streljan|streljana|streljena)\b',
                  info, re.I)
    first_death_pos = m.start() if m else len(info)

    search_text = info[:first_death_pos]

    def death_date_first(match):
        """A year of the war printed first with the death verb right after it, nothing between but a comma, a full
        stop or "godine" ("20.10.1944, poginuo", "1944, poginuo"): the date of death, no birth (2026-10-28, the 05
        session's list); "1922, poginuo 1943" keeps its birth year"""
        year = re.search(r'\d{4}', match.group(1)).group(0)
        rest = search_text[match.end(1):]
        return (first_death_pos < len(info) and 1941 <= int(year) <= 1945
                and re.fullmatch(r'[\s.,;:-]*(?:god(?:ine|\.)?[\s.,]*)?', rest) is not None)

    # Pattern 1: Full date DD. MM. YYYY
    match = re.match(r'^(\d{1,2}\.\s*\d{1,2}\.\s*\d{4})', search_text)
    if match:
        if death_date_first(match):
            return '', ''
        date_str = match.group(1)
        year_match = re.search(r'\d{4}', date_str)
        year = year_match.group(0) if year_match else ''
        return date_str.strip(), year

    # Pattern 2: Year with period YYYY. Location
    match = re.match(r'^(\d{4})\.\s+\w', search_text)
    if match:
        year = match.group(1)
        return year, year

    # Pattern 3: Year with comma YYYY, Location (most common)
    match = re.match(r'^(\d{4}),', search_text)
    if match:
        if death_date_first(match):
            return '', ''
        year = match.group(1)
        return year, year

    # Pattern 4: Year with space YYYY Location
    match = re.match(r'^(\d{4})\s+[A-ZČĆŽŠĐ]', search_text)
    if match:
        year = match.group(1)
        return year, year

    # Pattern 5: "rođen(a) YYYY" embedded in text, also "Rođen 20. II 1923", "rođen 20. septembra 1921", "Rođena januara
    # 1911", and the word as the scans spell it: "roden" (Druga lička's memoir book), "roćen" (19. birčanska, 7. krajiška),
    # "rođe n", "-ođen" (its first letter lost), "rodjen", "rod.", "rojen"
    match = re.search(r'(?:[Rr]o(?:đ|dj|d|ć)e\s?n[a]?|-ođen[a]?|[Rr]od\.|[Rr]ojen[a]?)\s+(?:je\s+)?'
                      r'(?:\d{1,2}\.\s*(?:[IVX]+|\d{1,2})\.?\s*|\d{1,2}\.\s*[a-zčćžšđ]+\s+|[a-zčćžšđ]+\s+)?(\d{4})', search_text)
    if match:
        year = match.group(1)
        return year, year

    # The rest as the entries print it (2026-11-04): the word's other slips ("rođei", "roVena", "rđ.", "ro đena", a line's "đen 1894"
    # whose "ro-" was lost, "r. 1920", "r 4. 4. 1923"), a comma after it ("rođen, 1921."), a maiden name or the village first
    # ("rođena Curić 1925", "rođen u Boštri 1924"), the year alone ("1925. Poginuo"), a Roman or misread month first ("(26. IX 1926,",
    # "10. U. 1912,"), a place first ("Koritno, 1912 — padel", "Lopar 1915—1944", "Balainac, 1922"), a duty first ("desetar, 1914. Mikulići")
    for rx in (r'(?:\b[Rr]ođei|\b[Rr]oVen[a]?|\b[Rr]đ\.|\b[Rr]o\s+đen[a]?|(?<=,\s)đen[a]?|\b[Rr]ođen[a]?\s*,|\b[Rr]\.|\br)\s*(?:\d{1,2}\.\s*(?:[IVX]+|\d{1,2})\.?\s*)?(18\d\d|19[0-3]\d)\b',
               r'\b[Rr]ođen[a]?\s+[A-ZČĆŽŠĐ][a-zčćžšđ]+\s+(18\d\d|19[0-3]\d)\b',
               r'\b[Rr]ođen[a]?\s+u\s+[^,.;]{2,30}?\s+(18\d\d|19[0-3]\d)\b',
               r'^(18\d\d|19[0-3]\d)[.,]?\s*$',
               r'^\(?\d{1,2}\.\s*(?:[IVX]+|[A-Z])\.?\s*(18\d\d|19[0-3]\d)\b',
               r'^[A-ZČĆŽŠĐ][^,;:.\d]{1,28},?\s+(18\d\d|19[0-3]\d)\b(?=\s*[—–-]|\s*,|\s*$)',
               r'^(?:[^:;]{3,60}:\s*)?(?:borac|desetar|vodnik|komandir|bolničar\w*|kurir|delegat|intendant|ekonom)\b[^,;:]{0,24}[.,]\s*(18\d\d|19[0-3]\d)[.,]\s*[A-ZČĆŽŠĐ]'):
        match = re.search(rx, search_text)
        if match:
            year = match.group(1)
            return year, year

    return '', ''


def extract_birthplace(additional_info, birth_year=''):
    """
    Extract birthplace from additional_info field.

    Looks for the location text after the birth year.

    Args:
        additional_info: The additional_info field text
        birth_year: The already-extracted birth year (to skip past it)

    Returns:
        Birthplace string, may be empty
    """
    if not additional_info or not additional_info.strip():
        return ''

    info = additional_info.strip()

    # Find position after birth year
    if birth_year:
        pos = info.find(birth_year)
        if pos != -1:
            after_year = info[pos + len(birth_year):].strip()
            # Skip past separator (., ,, space)
            after_year = after_year.lstrip('.,; ').strip()

            # Take text until next comma or keyword
            stop_keywords = ['u nob', 'borac', 'vodnik', 'komandir', 'četa',
                             'bataljon', 'poginuo', 'umro', 'nestao', 'padel',
                             'zemljoradnik', 'radnik', 'đak', 'učenik', 'student',
                             'kovač', 'zidar', 'stolar', 'mehaničar', 'službenik']
            place = after_year
            for kw in stop_keywords:
                kw_pos = place.lower().find(kw)
                if kw_pos != -1:
                    place = place[:kw_pos]
            # Also stop at comma followed by non-place text
            comma_pos = place.find(',')
            if comma_pos != -1:
                # Check if text after comma looks like continuation of place
                after_comma = place[comma_pos + 1:].strip()
                if after_comma and not after_comma[0].isupper():
                    place = place[:comma_pos]

            return place.strip().rstrip('.,;: ')

    return ''
