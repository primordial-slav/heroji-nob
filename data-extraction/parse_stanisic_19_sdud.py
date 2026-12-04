"""
*Borci 19. severnodalmatinske udarne divizije i učesnici NOR-a sa područja SO Obrovac nastanjeni u Stanišiću*
(Stanišić 1982, the 19. divizija's section of the veterans' association of Stanišić; doc 00009191 of the Poreklo
library, board 64), a book across units: the colonists from Bukovica and the Sinjska krajina living in Stanišić, each
under a number with a SUBNOR questionnaire and most with a short biography. Its index (scans 19-27, "Sadržaj") gives
all 132, in groups:

    1-14 Peta brigada 19. divizije, 15-47 Šesta, 48-58 Sedma, 59-64 Četrnaesta, 65-69 its prištabske jedinice;
    70-92 participants of the Obrovac municipality in the rear and the komande mesta; 93-96 holders of the Spomenica
    1941 of the Sinjska krajina; 97-120 fighters of the 2. dalmatinska proleterska; 121-132 women of the Sinjska krajina

    "1. Bjedov (Marka) Nikola    Stanišić, Zagrebačka 12"        surname, the father in the genitive, the given name
    "3. Čalić r. Mrđelja Krstina"                                  a woman's maiden name
    "29. Komozec (Luke) Momir    Poginuo 5. XI 1944"               fell; "umro 16. VI 1978 u Stanišiću" after the war

The memorial board's captions (scans 13-17: "Ispod imena i prezimena prve brojke su godina rođenja, a druge učešće u
NOR-u") give 54 of the division's men their birth date, the day they joined the NOR and their duty:

    "BJEDOV M. NIKOLA / 19.XII.1914 - 1.I.1942 / borac I. Bat. V. brigade"

The scan's text layer garbles the index, the captions and the questionnaires (typed answers on a printed form), so
the index and the captions are typed here from the page images (fetched 2026-12-04, `E:/Projects/poreklo-crawl/
images/stanisic/`), in Latin as printed; a blotted typewriter "o" that reads as "e" at a word's end (Marke, Vlade,
Đure) is the "o" the captions print (Marko, Vlado, Đuro). The book prints "Komozec" throughout (the village
"Komozeci"); the name is Komazec, kept in `also`. Birthplaces only where a questionnaire's answer or a biography's
first sentence reads clearly, in the scan's text or the page images (BORN_IN, 82 people); the questionnaires whose
faint typed answers the 1-bit scan erased are left to the reader (each entry links the index page). Street addresses
(1982) are left out.

An entry's text is its group's heading as printed (no colon after it, so that scripts/unit_named.py reads the unit:
the 19. divizija, 79, for the brigades' men, whose brigades are not on the site but the 6. dalmatinska, which the
reader can't tell from a "6. brigada" of the division; the 2. dalmatinska, 7), a woman's maiden name, the board's
caption with its legend ("rođen 19. XII 1914, u NOR-u od 1. I 1942, borac I. bat. V. brigade") and a death; never the
name, which the field reader would take for a birthplace. The participants of the rear and the komande mesta (70-92)
and the women of the Sinjska krajina (121-132) are role 'participant': the book tells no more of each.

Output: data-extraction/poreklo/stanisic-19-sdud-entries.json (IDs 9188 + the book's number, 6 digits).
Usage: python data-extraction/parse_stanisic_19_sdud.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'scripts'))
from safe_write import write_text  # noqa: E402

OUT = HERE / 'poreklo' / 'stanisic-19-sdud-entries.json'
PREFIX = '9188'
DOC = '433a0cb0-27de-488c-affd-e7199fd64b4e/00000001/00000001/00009191'
TITLE = ('Borci 19. severnodalmatinske udarne divizije i učesnici NOR-a sa područja SO Obrovac nastanjeni u '
         'Stanišiću')

# the groups of the index: (first, last, heading as printed, units on the site, role)
GROUPS = [
    (1, 14, 'Peta brigada 19. Severodalmatinske udarne divizije', [79], None),
    (15, 47, 'Šesta brigada 19. Severodalmatinske udarne divizije', [79], None),
    (48, 58, 'Sedma brigada 19. Severodalmatinske udarne divizije', [79], None),
    (59, 64, 'Četrnaesta brigada 19. Severodalmatinske udarne divizije', [79], None),
    (65, 69, 'Prištabske jedinice 19. Severodalmatinske udarne divizije', [79], None),
    (70, 92, 'Učesnici NOB-a sa područja SO Obrovac koji su se za vreme NOR-a nalazili u pozadini i komandi mesta',
     [], 'participant'),
    (93, 96, 'Nosioci Spomenice 1941 sa područja Sinjske krajine', [], None),
    (97, 120, 'Borci Druge dalmatinske proleterske udarne brigade', [7], None),
    (121, 132, 'Žene Sinjske krajine učesnici NOB-a', [], 'participant'),
]
# the index page each number is on (scan pages)
INDEX_PAGES = [(1, 19), (33, 21), (65, 23), (93, 25), (127, 27)]

# the index as typed: number | surname | maiden name | father (genitive, as printed) | given name | death as printed
# (a death after the war too; empty for the living of 1982)
ROWS = '''
1|Bjedov||Marka|Nikola|
2|Brkljača||Stipana|Ante|
3|Čalić|Mrđelja||Krstina|
4|Dubajić||Dušana|Đuro|
5|Drča||Dušana|Sretko|
6|Erceg||Bože|Jovan|
7|Jovičić||Nikole|Luka|
8|Lalić||Tanasije|Mile|
9|Lokas||Filipa|Marko|
10|Matijević||Luke|Stevan|
11|Odović||Vase|Anđa|
12|Opačić||Rade|Rade|
13|Šekuljica||Ilije|Marko|
14|Šekuljica||Nikole|Jelka|
15|Amula||Bare|Ante|
16|Badža||Đure|Petar|
17|Badža||Filipa|Lazar|
18|Bačković||Danice|Vlado|
19|Berber||Dragutina|Mirko|
20|Buljević||Luke|Simo|
21|Buljević||Luke|Bogdan|
22|Buljević||Save|Nikola|
23|Buljević||Petra|Mirko|
24|Crnomarković|Pelajić||Zdenka|
25|Čavlin||Danila|Danilo|
26|Dopuđ||Aćima|Stevan|
27|Komozec||Damjana|Uroš|
28|Komozec||Stevana|Stojan|
29|Komozec||Luke|Momir|poginuo 5. XI 1944
30|Kuridža||Todora|Vojin|poginuo 15. V 1944
31|Kuridža||Todora|Petar|
32|Lazinica||Bože|Nikola|
33|Milić||Laze|Mijat|
34|Milanko||Mijata|Mile|
35|Mlinar||Bogdana|Gojko|
36|Mlinar||Bogdana|Čedomir|
37|Mlinar||Bogdana|Milenko|
38|Pucar||Andrije|Darinka|
39|Radmilović||Tome|Đuro|
40|Radmilović||Tome|Špiro|
41|Simić||Nikole|Đuro|
42|Simić||Save|Đuro|
43|Večerina||Save|Dmitar|
44|Večerina||Save|Jovan|
45|Večerina||Laze|Nikola|poginuo 18. III 1944
46|Vitaz||Jovana|Ljubomir|
47|Šimprega||Prokopa|Nikola|
48|Banić||Jandrije|Janko|poginuo 16. VI 1944. u Lici
49|Brajković||Nikole|Jere|
50|Čavlin||Stevana|Sretko|
51|Čalić||Đerosima|Rajko|umro 16. VI 1978. u Stanišiću
52|Drča||Mate|Todor|
53|Ikač||Save|Bogdan|
54|Milić||Trivuna|Dušan|umro 7. maja 1980. u Stanišiću
55|Oluić||Gligorije|Stevan|umro 3. VII 1976. u Stanišiću
56|Stipanov||Frane|Stipe|
57|Torbica||Krste|Nikola|
58|Vujko||Tome|Rajko|
59|Gagić||Đure|Stevan|
60|Gnjidić||Nikole|Nikola|umro 24. VI 1978. u Stanišiću
61|Matijević||Laze|Petar|
62|Martić||Petra|Milka|
63|Sakić||Stojana|Nikola|
64|Šarić||Ilije|Rajko|
65|Bara||Ante|Josip|
66|Crnokrak||Stevana|Jovan|umro 19. I 1982. u Stanišiću
67|Dapić||Luke|Marija|
68|Kovačević||Vojina|Nikola|
69|Vukanac||Petra|Petar|
70|Badža||Filipa|Radivoj|
71|Badža||Đure|Anđa|
72|Buljević|Gnjatović||Milica|
73|Čavlin|Stopa||Pera|umrla 4. VIII 1954. u Stanišiću
74|Čavlin||Danila|Dmitar|
75|Čavlin|Oluić||Sava|
76|Dragičević||Mihajla|Dušan|
77|Gagić|Šveljo||Sava|
78|Komozec||Damjana|Branko|
79|Komozec||Milana|Stana|
80|Komozec|Popović||Anica|
81|Komozec||Laze|Vukosava|
82|Knežević|Milić||Ljubica|
83|Kuridža||Todora|Boško|
84|Ogar|Simić|Stevana|Stana|
85|Paravinja||Đure|Anica|
86|Radmilović||Tome|Ilija|
87|Radmilović|Čavlin||Stana|
88|Simić||Pavla|Nikola|
89|Simić||Nikole|Mirko|
90|Savić|Milić||Todora|
91|Sekulić||Jovana|Petar|
92|Simić||Nikole|Nikola|
93|Bračulj|||Mate|
94|Bračulj||Bože|Marko|
95|Bodrožić||Tome|Todor|
96|Bulović|||Jovo|
97|Dapić||Bože|Stevan|
98|Marinković||Boška|Simo|
99|Maksimović||Miloša|Momir|
100|Crnogorac||Miloša|Jovo|
101|Aćimović||Aćima|Anđa|
102|Marinković|Kopačević||Đuka|
103|Gnječ||Mije|Mate|
104|Oruč||Dmitra|Rade|
105|Bokun||Ilije|Luka|
106|Lalić||Save|Boško|
107|Lokas||Jerka|Nikola|
108|Marijanović||Mitra|Nikola|
109|Ergić||Špire|Špiro|
110|Vlajić||Dušana|Dušan|
111|Novaković||Đure|Dušan|
112|Opačić||Petra|Petar|
113|Bulović||Jakova|Filip|
114|Bodrožić||Koste|Joka|
115|Bogovac||Filipa|Boško|
116|Nadoveza||Tome|Nikola|
117|Bulović||Stevana|Branko|
118|Vunduk||Stevana|Stevan|
119|Pijanović||Jele|Petar|
120|Dobrijević||Špire|Boško|
121|Čavlin|Cvitkovac||Marija|
122|Bogovac|Marijanović||Marta|
123|Stojkov|Katić||Roksanda|
124|Stojanac|Stojanović||Anđa|
125|Marijanović|Katić||Stevanija|
126|Tutuš|Katić||Marta|
127|Zagorac|Marijanović||Cvita|
128|Vukasović|Katić||Marija|
129|Vuko|Gusić||Iva|
130|Bračulj|||Milica|
131|Stojanac|Jukić||Šima|
132|Lokas|Stojanivić||Bosiljka|
'''
# the book's own slips and other forms of a name (kept in `also`): the index's "Brajoković" (the caption's Brajković),
# "Dopud" (the caption's Dopuđ), "Stojanivić"
ALSO = {49: ['Brajoković'], 132: ['Stojanović']}
WOMEN = {3, 11, 14, 24, 38, 62, 67, 71, 72, 73, 75, 77, 79, 80, 81, 82, 84, 85, 87, 90, 101, 102, 114} | set(range(121, 133))

# the memorial board's captions: number -> (born, in the NOR from, duty), as printed ("1943" where the scan has a
# typed-over or impossible date: 2's "1.XIII.1943", 19's and 55's birth days written over by hand)
CAPTIONS = {
    1: ('19.XII.1914', '1.I.1942', 'borac I. bat. V. brigade'),
    2: ('10.VIII.1925', '1943', 'kurir u I. bat. V. brigade'),
    3: ('7.II.1924', '15.VII.1943', 'borac III. bat. V. brigade'),
    4: ('15.IV.1925', '1.XII.1942', 'delegat voda u II. bat. V. brigade'),
    5: ('14.II.1929', '10.VII.1943', 'kurir u III. bat. V. brigade'),
    6: ('24.III.1929', '15.XI.1943', 'kurir u IV. bat. V. brigade'),
    7: ('14.X.1912', '1.I.1942', 'borac V. bat. V. brigade'),
    10: ('22.IV.1927', '25.IV.1942', 'kurir u II. bat. V. brigade'),
    12: ('4.IV.1927', '30.V.1942', 'komandir voda u V. bat. V. brigade'),
    13: ('15.X.1919', '1.VIII.1942', 'kurir u V. brigadi'),
    14: ('12.IV.1920', '1.X.1942', 'bolničarka u II. bat. V. brigade'),
    15: ('6.VI.1914', '9.IX.1943', 'u I. bat. bolničar VI. brigade'),
    16: ('22.XI.1907', '28.II.1944', 'komandir voda u III. bat. VI. brigade'),
    18: ('30.VI.1924', '26.VI.1944', 'kurir u III. bataljonu VI. brigade'),
    19: ('1924', '15.IV.1942', 'zam. kom. čete u III. bat. VI. brigade'),
    20: ('20.XII.1909', '1.IX.1942', 'konovodac u III. bataljonu VI. brigade'),
    21: ('12.X.1915', '1.XI.1942', 'pomoć. na minobacaču u VI. brigadi'),
    22: ('15.V.1924', '1.VII.1942', 'kom. voda u III. bat. VI. brig.'),
    23: ('20.IV.1924', '6.VI.1943', 'puškomitraljezac u III. bat. VI. brigade'),
    24: ('19.III.1922', '1.XI.1942', 'bolničarka u III. bat. VI. brigade'),
    25: ('24.VI.1923', '20.XII.1941', 'sekretar SKOJ-a III. bataljona VI. brigade'),
    26: ('29.V.1922', '15.V.1942', 'komandir voda u III. bat. VI. brigade'),
    27: ('21.X.1911', '1.VI.1943', 'pom. na puškomitr. IV. bat. VI. brigade'),
    28: ('18.III.1926', '9.IX.1943', 'borac u IV. bat. IV. brigade'),
    31: ('8.VI.1921', '5.II.1942', 'desetar u III. bat. VI. brigade'),
    33: ('20.II.1923', '1.VI.1942', 'oml. rukovodilac u IV. četi IV. bat. VI. brigade'),
    34: ('7.V.1920', '1.I.1942', 'komandir čete u III. bat. VI. brigade'),
    35: ('14.XI.1922', '15.XII.1944', 'desetar u I. bat. VI. brig.'),
    38: ('20.XI.1920', '15.VII.1943', 'borac u IV. bat. VI. brigade'),
    39: ('5.V.1924', '1.IV.1942', 'koman. voda u I. bat. VI. brig.'),
    40: ('8.II.1920', '1.I.1943', 'kom. voda u II. bat. VI. brig.'),
    41: ('5.V.1921', '26.XII.1942', 'kom. voda u VI. brigadi'),
    42: ('6.V.1913', '1.XII.1942', 'borac u III. bat. VI. brigade'),
    43: ('16.X.1923', '6.VI.1943', 'delegat voda u VI. brigadi'),
    44: ('7.I.1910', '1.XI.1942', 'nišan. na teškom mitr. u III. bat. VI. brigade'),
    46: ('7.XII.1925', '5.VIII.1943', 'zam. kom. čete u IV. bat. VI. brig.'),
    49: ('15.V.1924', '13.II.1943', 'kurir u I. bat. 7. brig.'),
    51: ('23.XI.1923', '9.IX.1943', 'kom. voda u I. bat. 7. brigade'),
    52: ('10.V.1921', '13.V.1942', 'mitraljezac u 2. bat. 7. brig.'),
    53: ('12.III.1922', '5.VI.1942', 'kom. voda u 2. bat. 7. brig.'),
    54: ('16.VII.1917', '1.VIII.1943', 'desetar u 2. bat. 7. brigade'),
    55: ('1921', '7.VII.1942', 'of. OZN-e 2. bat. 7. brigade'),
    56: ('24.XII.1924', '8.VIII.1943', 'borac u I. bat. 7. brigade'),
    58: ('21.XII.1925', '7.IX.1943', 'borac 3. bat. 7. brigade'),
    60: ('20.I.1920', '11.VII.1944', 'borac II. bat. 14. brigade'),
    61: ('22.II.1911', '1.II.1942', 'puškomitr. u IV. bat. 14. brig.'),
    62: ('15.I.1926', '1.VI.1943', 'borac u 14. brigadi'),
    63: ('5.V.1910', '10.IV.1944', 'delegat voda u I. bat. 14. brig.'),
    64: ('20.IV.1926', '27.VII.1943', 'kom. voda u 2. bat. 14. brigade'),
    66: ('6.I.1923', '3.IX.1943', 'kurir u 19. diviziji'),
    68: ('19.XII.1921', '25.II.1942', 'borac pri štabu 19. SDUD'),
    69: ('10.VIII.1915', '15.X.1942', 'borac u bol. 19. divizije'),
}
# birthplaces: a questionnaire's answer ("19.III.1922, Vodice, Hrvatska"; its scan page) or a biography's first
# sentence ("Rođen sam u selu Muškovci od Luke i majke Đurđije"), the person known by the name in the questionnaire's
# first field (surname, the father in the genitive, the given name), the father, the mother or the caption's birth
# date; the 2. dalmatinska's forms (97-120) carry the index number by hand. The first 23 were read in the scan's text,
# the rest from the page images (2026-12-04): the 1-bit scan lost most strokes of the faint typed answers, so a place
# goes in only where the village reads whole (Bilišani, as the forms write it, is Bilišane; "u Ceranjama" Ceranje;
# "Ićevo- Rupe" Rupe; "Selo Hrgar kod Bihaća" Hrgar, Bihać); two struck through by the form's ruling, Ergić's (109)
# "Gaćeleze" and Bogovac's (115) "Laktac", are so printed in their records of the 2. dalmatinska (0007001541,
# 0007000553). Left empty where the village doesn't read: 5, 10, 11, 29, 47 ("?aučić, Knin"), 50, 53-55, 58 ("Velik?
# Glav?, Šibenik"), 60, 64, 68, 75, 76, 80, and those with no questionnaire found. The questionnaire of 48, whom the index prints "Banić (Jandrije) Janko", poginuo 1944, names
# "Banić (Jandrije) Marko", with the data given by "brat Banić Janko"; the entry stays as printed, the brothers' Brgud
# holds either way. Vlajić Dušan's (110) names his father Đuro, the index Dušan.
BORN_IN = {
    1: ('Mokro Polje, Knin', 31), 3: ('Vrsi, Zadar', 39), 7: ('Plavno, Knin', 53), 12: ('Plavno, Knin', 71),
    15: ('Zaton, Šibenik', 81), 18: ('Vrlika, Sinj', 92), 20: ('Muškovci, Obrovac', 97),
    21: ('Muškovci, Obrovac', 101), 22: ('Muškovci, Obrovac', 103), 23: ('Muškovci, Obrovac', 107),
    24: ('Vodice, Šibenik', 109), 25: ('Muškovci, Obrovac', 129), 27: ('Žegar, Obrovac', 141),
    31: ('Bilišane, Obrovac', 153), 34: ('Muškovci, Obrovac', 163), 35: ('Karin, Obrovac', 169),
    38: ('Plavno, Knin', 179), 46: ('Brgud, Benkovac', 205), 52: ('Parčić', 225), 62: ('Miočić', 265),
    65: ('Primošten, Šibenik', 275), 67: ('New York, SAD', 283), 94: ('Bitelić, Sinj', 356),
    # from the page images
    2: ('Raštević, Benkovac', 35), 6: ('Gornji Zemunik, Zadar', 47), 8: ('Kistanje, Knin', 55),
    9: ('Raslina, Šibenik', 59), 13: ('Ervenik, Knin', 73), 14: ('Plavno, Knin', 77),
    17: ('Bilišane, Obrovac', 89), 19: ('Bilišane, Obrovac', 93), 26: ('Kruševo, Obrovac', 135),
    28: ('Žegar, Obrovac', 143), 30: ('Bilišane, Obrovac', 149), 33: ('Žegar, Obrovac', 157),
    36: ('Karin, Obrovac', 171), 37: ('Karin, Obrovac', 175), 40: ('Žegar, Obrovac', 185),
    41: ('Muškovci, Obrovac', 189), 42: ('Muškovci, Obrovac', 193), 43: ('Muškovci, Obrovac', 195),
    44: ('Muškovci, Obrovac', 199), 45: ('Muškovci, Obrovac', 203), 48: ('Brgud, Benkovac', 213),
    49: ('Dubravica, Šibenik', 215), 56: ('Preko, Zadar', 239), 57: ('Plavno, Knin', 243),
    59: ('Ceranje, Benkovac', 253), 61: ('Ervenik, Knin', 259), 63: ('Dobropoljci, Benkovac', 267),
    70: ('Bilišane, Obrovac', 293), 72: ('Bilišane, Obrovac', 299), 73: ('Muškovci, Obrovac', 301),
    74: ('Muškovci, Obrovac', 305), 77: ('Bilišane, Obrovac', 315), 78: ('Žegar, Obrovac', 317),
    82: ('Žegar, Obrovac', 327), 84: ('Muškovci, Obrovac', 331), 86: ('Žegar, Obrovac', 335),
    87: ('Muškovci, Obrovac', 337), 88: ('Muškovci, Obrovac', 339), 89: ('Muškovci, Obrovac', 341),
    90: ('Žegar, Obrovac', 343), 91: ('Muškovci, Obrovac', 345), 93: ('Bitelić, Sinj', 353),
    97: ('Bitelić, Sinj', 368), 98: ('Plavno, Knin', 370), 99: ('Biskupija, Knin', 372),
    100: ('Polača, Knin', 374), 101: ('Glavina, Imotski', 376), 103: ('Pasičina, Ploče', 380),
    105: ('Koljane, Sinj', 384), 107: ('Raslina, Šibenik', 388), 108: ('Koljane, Sinj', 390),
    109: ('Gaćelezi, Šibenik', 392), 110: ('Hrgar, Bihać', 394), 114: ('Koljane, Sinj', 402),
    115: ('Laktac, Sinj', 404), 116: ('Rupe, Šibenik', 406),
    117: ('Bitelić, Sinj', 408), 118: ('Plavno, Knin', 410), 119: ('Nebriževac, Imotski', 412),
}
ROMAN = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6, 'VII': 7, 'VIII': 8, 'IX': 9, 'X': 10, 'XI': 11,
         'XII': 12}


def viewer_url(scan: int) -> str:
    return f'https://biblioteka.poreklo.rs/ResCarta/jsp/RcWebImageViewer.jsp?doc_id={DOC}&pg_seq={scan}'


def date_words(d: str) -> tuple[str, str]:
    """'19.XII.1914' -> ('19. XII 1914', '1914')"""
    m = re.fullmatch(r'(\d{1,2})\.([IVX]+)\.(\d{4})', d)
    if m and m.group(2) in ROMAN:
        return f'{m.group(1)}. {m.group(2)} {m.group(3)}', m.group(3)
    return d, d[-4:]


def main():
    entries = []
    for ln in ROWS.strip().splitlines():
        no, last, maiden, father, given, death = ln.split('|')
        no = int(no)
        first, end, heading, units, role = next(g for g in GROUPS if g[0] <= no <= g[1])
        woman = no in WOMEN
        # the group's heading first, with no colon after it: it names the unit (scripts/unit_named.py skips a list's
        # heading before a colon), and the name stays out of the text (the field reader would take it for a place)
        info = [heading]
        if maiden:
            info.append(f'devojačko prezime {maiden}')
        birth_year = ''
        cap = CAPTIONS.get(no)
        if cap:
            born, joined, duty = cap
            b, birth_year = date_words(born)
            j, _ = date_words(joined)
            info.append(f'{"rođena" if woman else "rođen"} {b}, u NOR-u od {j}, {duty}')
        e = {
            'soldier_id': f'{PREFIX}{no:06d}',
            'name': ' '.join(x for x in (last, father, given) if x),
            'last_name': last,
            'also': ([maiden] if maiden else []) + (['Komazec'] if last == 'Komozec' else []) + ALSO.get(no, []),
            'first_name': given,
            'nick': '',
            'fathers_name': father,
            'birth_year': birth_year,
            'born_in': BORN_IN[no][0] if no in BORN_IN else '',
            'death_year': '',
            'death_place': '',
            'survived': True,
            'units': list(units),
            'additional_info': '',
            'list': heading,
            'book_title': TITLE,
            'source_url': viewer_url(next(s for n, s in reversed(INDEX_PAGES) if no >= n)),
            'source_page': next(s for n, s in reversed(INDEX_PAGES) if no >= n),
        }
        if death:
            info.append(death)
            m = re.match(r'poginu\w+ (\d{1,2})\. ([IVX]+) (\d{4})\.?(?: u (\w+))?', death)
            if m:
                e['survived'] = False
                e['death_year'] = m.group(3)
                e['death_date'] = f'{m.group(3)}-{ROMAN[m.group(2)]:02d}-{int(m.group(1)):02d}'
                if m.group(4):
                    e['death_place'] = {'Lici': 'Lika'}.get(m.group(4), m.group(4))
                e['death_type'] = 'poginuo'
        e['additional_info'] = '; '.join(info)
        if role:
            e['role'] = role
        entries.append(e)
    write_text(OUT, json.dumps(entries, ensure_ascii=False, indent=1) + '\n')
    n_role = sum(1 for e in entries if e.get('role'))
    print(len(entries), 'entries ->', OUT.name, f'({len(entries) - n_role} fighters, {n_role} participants,',
          f'{len(CAPTIONS)} with the board\'s dates, {len(BORN_IN)} birthplaces)')


if __name__ == '__main__':
    main()
