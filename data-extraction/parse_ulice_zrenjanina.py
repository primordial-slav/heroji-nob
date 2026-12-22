"""
*Nazivi ulica grada Zrenjanina* (Petar Subić, Art-Projekt, Zrenjanin 2013, an electronic edition; Poreklo library, doc
00005965), a book across units: what each street of Zrenjanin (Veliki Bečkerek, Petrovgrad) is named after, the people
first ("Ulica BORE MIKINA / Mikin Bora — Marko (1909-1942), narodni heroj. Rođen je u Melencima ..."), in Latin letters, each
life closed by the numbers of its sources. The rows below are the people of the war of 1941-1945, chosen by hand from the
library's text (2026-12-14): the town's own partisans, its SKOJ and party people, shot at Bagljaš, Melenci, Kumane,
Dragutinovo and Novo Miloševo in 1941-1943, whom few books name, and the narodni heroji, most of them on the site already.
The edition has no printed page numbers the text layer keeps, so a page here is the scan's.

Kinds: h a narodni heroj; b a fighter (an odred or a brigade, or the armed diversions of summer 1941: the railway bridge
of 25 June); a an activist; p a participant where the book says no more; r a reference only (János Siveri, a prewar party
man held in camps from 1942).
Out: Filip Filipović, killed in Moscow in 1938; Đura Jakšić and the rest of the writers and rulers; Milan Tepić (1991).
PEOPLE holds those the streets named after the Petrovgrad odred, the 13th Vojvodina brigade and the meeting of 6 May 1941
name with a duty, and those the lives of others name with a fate; their texts are typed, in the book's words.

A hero's life is cut at a sentence after HERO_LIMIT letters, as in parse_ulice_beograda.py; of a longer life of the others the
opening and the last sentences are kept, where the birth and the death are, with [...] between them (ends).

Output: data-extraction/poreklo/ulice-zrenjanina-entries.json. IDs 9215 + the scan page (3 digits), the street's place on it
(2) and the person's place in the street (1).
Usage: python data-extraction/parse_ulice_zrenjanina.py [--list]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from poreklo_text import load, viewer_url  # noqa: E402

BOOK, PREFIX = 'ulice-zrenjanina', '9215'
LIMIT, OPENING_LIMIT, HERO_LIMIT = 650, 480, 300
TITLE = 'Nazivi ulica grada Zrenjanina'
TYPES = {'p': 'poginuo', 's': 'streljan', 'u': 'ubijen', 'o': 'obešen', 'm': 'umro'}
VB = 'Veliki Bečkerek (Zrenjanin)'

# scan page | the name that opens the life, as the text layer has it | kind | surname | given name | byname | born | where | died |
# where | how (- lived on, ? not said)
ROWS = """
11|Ranković Anđa|h|Ranković|Anđa||1909|Izbište, Vršac|1942-06-11|Gat, Gacko|p
12|Janjušević Obren|h|Janjušević|Obren|Artem|1923|Ozrinići, Nikšić|1944||?
13|Cesarec August|a|Cesarec|August||1893|Zagreb|1941||?
17|Teodosin Bogdan|a|Teodosin|Bogdan||1907|Kumane|1941-08-06||p
18|Mikin Bora|h|Mikin|Bora|Marko|1909|Melenci|1942-11-26|Aradac|u
19|Buha Boško|h|Buha|Boško||1923|Nova Gradina, Virovitica|1943|Jabuka, Pljevlja|p
20|Mijatov Boško|a|Mijatov|Boško||1909|Elemir|1942|Elemir|p
21|Čopić Branko|b|Ćopić|Branko||1915|Hašani, Bosanska Krupa|1984||-
24|Surla Branko|h|Surla|Branko||1922|Vrtoče, Bosanski Petrovac|1944-04-23|Mionica|p
29|Živkov Cveta|a|Živkov|Cveta||1909|Melenci|1943|Bagljaš, Zrenjanin|s
31|Paić Dane|a|Paić|Dane||1912||1941||p
35|Degi Jožef|b|Degi|Jožef||1923|Mužlja|1944|Baranja|p
35|Desančić Poučki|a|Desančić|Poučki||1911|Elemir|1942|Dragutinovo|s
37|Dimović Dimitrije|a|Dimović|Dimitrije||1909|Struga|1943|Bela Crkva|s
40|Pravica Dragica|h|Pravica|Dragica||1919|Bjelača, Trebinje|1942-06-27||s
41|Kirčanski Dragomir|b|Kirčanski|Dragomir|Draga|1915|VB|1941|Kumane|s
47|Mijatov Laza|a|Mijatov|Laza||1909|Elemir|1942|Zrenjanin|s
47|Predić Mihajlo|a|Predić|Mihajlo|Mišika|1918|Rudna|1941|Bagljaš, Zrenjanin|s
49|Stojanović Mladen|h|Stojanović|Mladen||1896|Prijedor|1942|Jošavka|u
58|Fejaš Klara|a|Fejaš|Klara||1921|Budimpešta|1943|Bačka Palanka|p
60|Kluz Franjo|h|Kluz|Franjo||1912||1944-09-14|Omiš|p
63|Palkovljević Boško|h|Palkovljević|Boško|Pinki|1920|Manđelos, Sremska Mitrovica|1942||p
66|Aćin Ivan|b|Aćin|Ivan||1924|VB|1945||p
67|Kovačić Ivan|b|Kovačić|Ivan|Goran|1913|Lukovdol|1943||u
69|Milutinović Ivan|h|Milutinović|Ivan||1901||1944|Dunav|p
71|Ribar Ivo|h|Ribar|Ivo|Lola|1916|Zagreb|1943-11-27|Glamočko polje|p
77|Popović Jovan|b|Popović|Jovan||1905|Kikinda|1952|Beograd|-
78|Trajković Jovan|b|Trajković|Jovan|Cvikeraš|1907|Pančevo|1942|Morović|p
79|Dobrosavljev Jovanka|a|Dobrosavljev|Jovanka|Mica|1922|Mokrin|1941||s
83|Keseg Lazar|a|Keseg|Lazar||1904|Mužlja|1942||s
83|Kiš Erne|a|Kiš|Erne||1909|Suza, Baranja|1941-10-04|Segedin|o
84|Kiš Ferenc|b|Kiš|Ferenc||1905|Nova Bukovica|1945-03-20|Drava|p
86|Kolarov Vladimir|b|Kolarov|Vladimir|Koča|1914|Melenci|1941|Bošnjakov salaš, Zrenjanin|s
91|Racin Kosta|b|Racin|Kosta|Kočo|1908|Veles|1943||p
92|Turkulj Kosta|a|Turkulj|Kosta||1917|VB|1941|Kumane|s
96|Kurunci Ileš|a|Kurunci|Ileš||1896|Mužlja|1971||-
97|Nikin Lazar|a|Nikin|Lazar|Laza|1919|Aradac|1941|Bagljaš, Zrenjanin|s
98|Grujić Ljubomir|b|Grujić|Ljubomir|Ljuba|1921|VB|1942|Dragutinovo|s
99|Ratajski Ljuba|a|Ratajski|Ljuba||1921||1941|Melenci|s
100|Odađžić Ljubica|h|Odadžić|Ljubica||1914|Kumane|1942|Pančevo|s
100|Vukov Ljubinka|a|Vukov|Ljubinka||1919|VB|1941|Melenci|s
103|Kulić Marko|h|Kulić|Marko||1914|Grahovo, Šavnik|1941||u
104|Orešković Marko|h|Orešković|Marko|Krntija|1895|Široka Kula, Gospić|1941||u
106|Radovančev Milan|b|Radovančev|Milan||1895|VB|1943||s
107|Stanivuković Milan|h|Stanivuković|Milan||1912|Klenik, Okučani|1944||p
108|Bojanić Milenko|b|Bojanić|Milenko||1924||1987||-
108|Popović Milentije|b|Popović|Milentije||1913||1971||-
109|Krunić Mileta|a|Krunić|Mileta||1922|VB|1942|Novo Miloševo|s
111|Toškov Milivoj|b|Toškov|Milivoj||1895||1943||?
114|Subotin Milutin|a|Subotin|Milutin||1920|Elemir|1942||s
116|Dorđević Dimitrije|b|Đorđević|Dimitrije|Mita|1915|Aradac|1941|Zrenjanin|p
117|Milivanov Dimitrije|a|Milovanov|Dimitrije|Mita|1913|Perlez|1941|Melenci|s
119|Dimić Nada|h|Dimić|Nada||1923|Divoselo, Gospić|1942|Stara Gradiška|u
119|Barnić Nedeljko|h|Barnić|Nedeljko|Žarki|1922|Melenci|1944|Kumane|u
125|Petrov Olga|h|Petrov|Olga||1920|Baranda, Pančevo|1942|Jajinci|s
126|Ubavić Olga|a|Ubavić|Olga||1919|VB|1942|Zrenjanin|s
127|Pap Pavle|h|Pap|Pavle|Šilja|1914|Perlez|1941|Skradin|s
130|Drapšin Petar|h|Drapšin|Petar||1914|Turija, Bečej|1945||?
131|Kovalić Petar|b|Kovalić|Petar||1923|VB|1942||s
132|Mećava Petar|h|Mećava|Petar||1913|Živaja, Kostajnica|1944|Travnik|p
133|Petrovački Ljubomir|a|Petrovački|Ljubomir||1897||1941|Bagljaš, Zrenjanin|s
133|Petrovački Ljubomir|a|Petrovački|Žika||1921||1944|Šumica, Zrenjanin|s
135|Sredojev Proka|a|Sredojev|Proka||1921|Kikinda|1941|Melenci|p
138|Končar Rade|h|Končar|Rade||1911|Končarev Kraj, Korenica|1942||s
138|Trnić Radovan|h|Trnić|Radovan|Rada i Popa|1912|Mokrin|1941-08|Simićev salaš, Kikinda|p
140|Dimović Radojka|a|Dimović|Radojka||1914|VB|1943|Zrenjanin|s
141|Rakočević Rajko|a|Rakočević|Rajko||1915||1944|Jabuka, Pančevo|s
142|Pavlović Ratko|h|Pavlović|Ratko|Ćićko|1913|Berilje, Prokuplje|1943||p
143|Reves Antal|a|Reves|Antal||1894|Mužlja|1942|Zrenjanin|s
145|Sulman Ruža|a|Šulman|Ruža||1917|VB|1941|Bošnjakov salaš, Zrenjanin|u
146|Kovačević Sava|h|Kovačević|Sava||1906|Nudo, Grahovo|1943|Sutjeska|p
148|Seleši Barbara|a|Seleši|Barbara|Boriška|1909|VB|1942|Perlez|s
149|Servo Mihalj|h|Servo|Mihalj||1900|VB|1941|Banjica|s
151|Janoš Siveri|r|Siveri|Janoš|Apo|1895|Mužlja|1963||-
153|Munćan Slavko|h|Munćan|Slavko|Saša|1910|Kruščica, Bela Crkva|1941|Vršac|?
154|Rodić Slavko|h|Rodić|Slavko||1918|Sredice, Ključ|1949|Beograd|-
155|Penezić Slobodan|h|Penezić|Slobodan|Krcun|1918||1965||-
156|Marinković Sofija|h|Marinković|Sofija|Sonja|1916|Straževica, Pakrac|1941-07||s
157|Stejić Spasoje|b|Stejić|Spasoje|Baća|1904||1943|Sutjeska|p
157|Mošorinski Stana|a|Mošorinski|Stana||1902|Melenci|1942|Pančevo|s
163|Jovanović Stevan|h|Jovanović|Stevan|Stevica|1916|VB|1941||u
168|Šerfezi|a|Šerfezi|Đura||1921|VB|1942|Dragutinovo|s
173|Tot Ištvan|a|Tot|Ištvan||1907|Mužlja|1943||u
173|Kalauzović Uroš|b|Kalauzović|Uroš|Lala|1910|Grgurevci, Sremska Mitrovica|1945|Potoci, Mostar|p
176|Stojin Velimir|b|Stojin|Velimir||1921|Stilton, SAD|1942-01|Novo Miloševo|s
178|Vlahović Veljko|h|Vlahović|Veljko||1914|Trmanje, Kolašin|1975||-
179|Čebzanin Veselin|a|Čebzanin|Veselin||1923||1942-01|Novo Miloševo|s
179|Masleša Veselin|h|Masleša|Veselin||1906||1943|Sutjeska|p
182|Cvetkov Vladimir|b|Cvetkov|Vladimir||1916|VB|1942-01-09|Dragutinovo|s
182|Rolović Vladimir|h|Rolović|Vladimir|Vlado|1916|Brčele, Bar|1971||-
192|Čelar Zdravko|h|Čelar|Zdravko||1917|Rašinovac, Bosanski Petrovac|1942-06|Rakovac, Srbac|s
194|Nićetin Zoran|a|Nićetin|Zoran||1917|VB|1941|Melenci|s
195|Milankov Žarko|b|Milankov|Žarko|Baća|1896|Kumane|1942|Kumane|p
195|Turinski Žarko|b|Turinski|Žarko|Arsa|1913|VB|1943-01||?
196|Zrenjanin Žarko|h|Zrenjanin|Žarko|Uča|1902|Izbište, Vršac|1942-11-04|Pavliš, Vršac|p
197|Grujin Živojin|b|Grujin|Živojin|Žika|1922|VB|1942||p
"""

# scan page | kind | surname | given name | byname | died | where | how | the book's words
PEOPLE = """
138|b|Terzin|Uglješa||1941-08|Simićev salaš, Kikinda|p|Komandant Kikindskog partizanskog odreda. Početkom avgusta 1941. logor odreda je otkriven na Simićevom salašu i opkoljen. Štiteći proboj boraca iz obruča, pao je zajedno s komesarom Radovanom Trnićem Popom i nekoliko drugova.
145|a|Aldan|Tiberije||1941|Bošnjakov salaš, Zrenjanin|u|Ubijen na Bošnjakovom salašu 1941. zajedno sa Ružom Šulman, Kočom Kolarovim, Stojanom Arsenovim i Šandorom Frankom.
145|a|Arsenov|Stojan||1941|Bošnjakov salaš, Zrenjanin|u|Ubijen na Bošnjakovom salašu 1941. zajedno sa Ružom Šulman, Kočom Kolarovim, Tiberijem Aldanom i Šandorom Frankom.
145|a|Frank|Šandor||1941|Bošnjakov salaš, Zrenjanin|u|Ubijen na Bošnjakovom salašu 1941. zajedno sa Ružom Šulman, Kočom Kolarovim, Tiberijem Aldanom i Stojanom Arsenovim.
229|b|Jovanov|Miloš||||?|Komandant Petrovgradskog partizanskog odreda od njegovog osnivanja u julu 1941, a od kraja jula komandant Stajićevsko-petrovgradskog odreda.
229|b|Sečenji|Janoš||||?|Zamenik komandanta Petrovgradskog partizanskog odreda od njegovog osnivanja u julu 1941, zatim politički komesar Stajićevsko-petrovgradskog odreda.
229|b|Toškov|Toma||||?|Politički komesar Petrovgradskog partizanskog odreda od njegovog osnivanja u julu 1941.
229|b|Hercog|Franja||||?|Politički komesar Petrovgradskog partizanskog odreda u julu 1941, posle Tome Toškova.
229|b|Senji|Mihalj||||?|Zamenik političkog komesara Petrovgradskog partizanskog odreda u julu 1941.
230|b|Filipčev|Milojko|Fića|||?|Politički komesar Stajićevsko-petrovgradskog odreda 1941, posle Janoša Sečenjija. Član Štaba banatske operativne zone; od 14. oktobra 1944. komesar 13. vojvođanske brigade.
230|b|Solarov|Velislav||||?|Komandant Petrovgradskog odreda, koji je ponovo formiran septembra 1944. od delova Petog banatskog partizanskog odreda i sredinom meseca ušao u 13. vojvođansku brigadu.
230|b|Markušev|Svetislav||||?|Komesar Petrovgradskog odreda, koji je ponovo formiran septembra 1944. od delova Petog banatskog partizanskog odreda i sredinom meseca ušao u 13. vojvođansku brigadu.
240|a|Purešević|Ratko||||?|Govorio je, sa Mišom Predićem, na smotri petrovgradskih skojevaca u Šumici 6. maja 1941, pred oko 200 omladinaca: KPJ je jedina snaga u zemlji koja se priprema za oružanu borbu protiv okupatora i skojevci moraju da budu prvi u borbi.
241|b|Tanurdžić|Marko|Šiptar|||?|Komandant Štaba banatske operativne zone; proglasio je 14. oktobra 1944. kod Kikinde osnivanje 13. vojvođanske brigade i primio dužnost njenog komandanta.
241|b|Peričin|Živan|Jole|||?|Član Štaba banatske operativne zone; od 14. oktobra 1944. načelnik štaba 13. vojvođanske brigade.
241|b|Čolić|Stevan|Marko|||?|Član Štaba banatske operativne zone; od 14. oktobra 1944. obaveštajni oficir 13. vojvođanske brigade.
"""
# a surname other books print otherwise
ALSO = {'Đorđević Dimitrije': ['Dorđević'], 'Fejaš Klara': ['Feješ'], 'Siveri Janoš': ['Siveri'], 'Servo Mihalj': ['Mihalj'],
        'Kiš Erne': ['Kiš'], 'Odadžić Ljubica': ['Odadžić'], 'Nićetin Zoran': ['Ničetin'], 'Tanurdžić Marko': ['Tanjurdžić']}
WOMEN = {'Anđa', 'Klara', 'Dragica', 'Jovanka', 'Ljubica', 'Ljubinka', 'Nada', 'Olga', 'Radojka', 'Ruža', 'Barbara', 'Sofija', 'Stana'}
# the text layer's slips: letters it spaced out or misread
SLIPS = [line.split('>') for line in """
fašističko g teror>fašističkog teror
faističkog>fašističkog
uk oje>u koje
nj emu>njemu
nj en>njen
strelj ana>streljana
streljen >streljan 
zemlj orad>zemljorad
industrij sko>industrijsko
zanatlij sku>zanatlijsku
mitralj ez>mitraljez
partij ske>partijske
partij sko>partijsko
dej stvo>dejstvo
voj ske>vojske
voj sku>vojsku
učitelj sk>učiteljsk
ustanikana>ustanika na
uistanka>ustanka
skojevaea>skojevaca
Veliklog>Velikog
Večkereku>Bečkereku
Bačkerek>Bečkerek
SK] U>SKJ. U
SK] >KPJ 
ubzo >ubrzo 
ravolucionar>revolucionar
kniževnik>književnik
Specij alnu>Specijalnu
Mesno g>Mesnog
Kosmaj ski>Kosmajski
proteklao>protekao
partizamski>partizanski
najistaknutijiu>najistaknutiji
šrtva>žrtva
svemi Banat>severni Banat
itebej skih>itebejskih
omladinać>omladinac
Ј oš>Još
Ј>J
ј>j
А>A
а>a
е>e
0 maloj>O maloj
organiziovao>organizovao
om neu strašivošću>om neustrašivošću
proćišća>pročišća
Sibenik>Šibenik
umnožavanj e>umnožavanje
Bo rac>Borac
neprijatelj evim>neprijateljevim
neprij atelju>neprijatelju
antifašističku se opredelio borbu. za Posle>antifašističku borbu. Posle
obučarski>obućarski
 (nemačka operacija “Ек/aгe")>
 (nemačka operacija “Ек/аге")>
 и velikoj> i velikoj
SKOJ-aje>SKOJ-a je
SKOJ –aje>SKOJ-a je
, itu poginuo>, i tu poginuo
Tmićem>Trnićem
llindenski>Ilindenski
kniževno-istorij ske>književno-istorijske
Krtrika>Kritika
zanatlij sk>zanatlijsk
cetinj ska gimnazije>cetinjske gimnazije
svoj om>svojom
Revolucionbarni>Revolucionarni
revolucionatnoj>revolucionarnoj
Aleksandrovačkokarađorđevački>Aleksandrovačko-karađorđevački
Aleksandrovačko–karađ>Aleksandrovačko-karađ
zanatskoindustrijsku>zanatsko-industrijsku
aktiviskinja>aktivistkinja
održavajući stalnu veza>održavajući stalnu vezu
Okružnog komiuteta>Okružnog komiteta
""".strip('\n').split('\n') if '>' in line]
RULES = [(r'(?<=[a-zčćžšđ]) ?[–-]a(?= |\.|,|;)', '-a'), (r'\bSKOJ ?[–-] ?(a|u|om)\b', r'SKOJ-\1'), (r'\bNOB ?[–-] ?(a|u|om)\b', r'NOB-\1'),
         (r'(\d)\. ?godinei\b', r'\1. godine i'), (r'\b(KPJ|NOVJ)(?= [A-ZČĆŽŠĐ][a-zčćžšđ])', r'\1.'), (r'(\d{4}\. godine)(?= [A-ZČĆŽŠĐ][a-zčćžšđ]+ )', r'\1.'),
         (r'(?<=[a-zčćžšđ])(?<!tzv)(?<!itd)(?<!\bdr)(?<!\bsl)\.(?= [a-zčćžšđ])', ''), (r'(?<= [iu])\.(?= [a-zčćžšđ])', ''), (r'\s+([.,;])', r'\1'), (r'\.\s*,', ','),
         (r'\s*\(\d+(?:, ?\d+)*\)\s*$', ''), (r'\s*\(\d+(?:, ?\d+)*\)(?= |$)', ''), (r',(?=[^\s\d])', ', '), (r'\s+', ' ')]


def streets(book: dict) -> dict[str, tuple[str, str]]:
    """{scan.n: (heading, text)} of every street"""
    out, cur = {}, None
    for p in sorted(map(int, book['pages'])):
        n = 0
        if str(p - 1) not in book['pages']:  # the copy holds only the pages read: no life runs over a gap
            cur = None
        for w in book['pages'][str(p)]:
            t = w[0].strip()
            if t == 'LITERATURA':
                cur = None
            if re.match(r'(?:Ulica|Trg|Bulevar|Obala) ', t) and len(t) < 60 and re.search(r'[A-ZČĆŽŠĐ]{2}', t):
                n += 1
                cur = f'{p}.{n}'
                out[cur] = [t, '']
            elif cur:
                b = out[cur][1]
                out[cur][1] = re.sub(r'[-–—]$', '', b) + t if re.search(r'[a-zčćžšđ][-–—]$', b) and t[:1].islower() else (b + ' ' + t).strip()
    return out


def mend(t: str) -> str:
    for a, b in SLIPS:
        t = t.replace(a, b)
    for a, b in RULES:
        t = re.sub(a, b, t)
    return t.strip() + ('' if t.rstrip()[-1:] in '.!?»”' else '.')


def cut(t: str, limit: int) -> str:
    """the text to the end of the sentence that passes limit"""
    if len(t) <= limit + 80:
        return t
    for m in re.finditer(r'[.;](?= [A-ZČĆŽŠĐ„«])', t):
        if m.start() >= limit and not re.search(r'\b(?:br|dr|sv|tzv|[A-ZČĆŽŠĐ]|\d+)$', t[:m.start()]):
            return t[:m.start()] + '.'
    return t


def ends(t: str) -> str:
    """a longer life's opening sentences and its last ones, where his war and death are, with [...] between them"""
    if len(t) <= LIMIT + 80:
        return t
    stops = [m.start() + 1 for m in re.finditer(r'\.(?= [A-ZČĆŽŠĐ„«])', t) if not re.search(r'\b(?:br|dr|sv|tzv|[A-ZČĆŽŠĐ]|\d+)$', t[:m.start()])]
    a = next(i for i in stops if i >= 180)
    b = next(i for i in reversed(stops) if len(t) - i >= 330)
    return t if b <= a else t[:a] + ' […]' + t[b:]


def life(row: list[str], text: str) -> str:
    """The entry as the site shows it: the name set from the row, then the book's text from the years on"""
    kind, last, given, nick = row[2:6]
    t = mend(text)
    i = t.index('(')
    scan = int(row[0])
    if scan in SEMICOLONS:
        t = t.replace('; ', ', ')
        i = t.index('(')
    if kind != 'h' and f'{last} {given}' not in OPENING:
        return ends(head(last, given, nick, t[i:]))
    return cut(head(last, given, nick, t[i:]), HERO_LIMIT if kind == 'h' else OPENING_LIMIT)


def head(last: str, given: str, nick: str, t: str) -> str:
    return (f'{last} {given}' + (f' – {nick}' if nick else '') + ' ' + re.sub(r'^\((\d{4}) ?[–—-] ?(\d{4})\);?', r'(\1–\2)', t).replace(') ,', '),').replace(') književnik', '), književnik'))


# writers and politicians whose last lines are about their work, not the war: their opening is kept, to OPENING_LIMIT
OPENING = {'Cesarec August', 'Ćopić Branko', 'Kovačić Ivan', 'Popović Jovan', 'Racin Kosta', 'Bojanić Milenko', 'Popović Milentije'}
# pages whose text layer has semicolons for commas
SEMICOLONS = {17, 91}

TEXTS = {
    'Kurunci Ileš': 'Kurunci Ileš (1896–1971), revolucionar, antifašista. Rođen je u Mužlji. Bio je učesnik Oktobarske revolucije 1917. godine. Vratio se u '
    'Mužlju 1921. godine. Između dva svetska rata bio je član SKOJ-a i KPJ. U ratu se opredelio za Narodnooslobodilački pokret i antifašističku borbu. Posle '
    'oslobođenja aktivno je radio u organima nove vlasti u svom rodnom mestu. Nosilac je Lenjinovog ordena i više jugoslovenskih odlikovanja.',
    'Petrovački Ljubomir': 'Petrovački Ljubomir (1897–1941), revolucionar, žrtva fašističkog terora, otac Žike Petrovačkog. Završio je građansku školu u Velikom '
    'Bečkereku i poštansku školu u Novom Sadu; zaposlio se u bečkerečkoj pošti kao pismonoša. Primljen je u KPJ, a kao šef telegrafske službe otkrio je 18. juna '
    '1941. zločinačku nameru okupatora i sprečio veća hapšenja i ubijanja rodoljuba. Streljan je na Bagljašu.',
    'Petrovački Žika': 'Petrovački Žika (1921–1944), revolucionar, žrtva fašističkog terora, sin Ljubomira Petrovačkog. Pohađao je državnu realnu gimnaziju u gradu '
    'na Begeju i maturirao 1941. godine. Kao član SKOJ-a uhapšen je 1943. godine i streljan u Šumici 1944. godine.',
}
# the same person in another book's entry (read side by side, 2026-12-14); those on a unit's record are references in corrections.json
SAME: dict[str, str] = dict(x.split('=') for x in """
9215011010=9002000997 9215012020=9002000418 9215013010=9214021010 9215017010=9027003411 9215018010=9002000730 9215020010=9027011102
9215021020=9214326040 9215024010=9002001106 9215040020=9002000942 9215047010=9057000115 9215049010=9214145030 9215058010=9061001149
9215063010=9214028010 9215071010=9214118030 9215078010=9027011265 9215083010=9027011171 9215091010=9214107010 9215100010=9002000832
9215103010=9002000584 9215104010=9214125050 9215107010=9214135020 9215111010=9027003335 9215116020=9027011048 9215119010=9214270030
9215119020=9002000056 9215125010=9214280010 9215127010=9214164040 9215130010=9214166040 9215138010=9214176020 9215138020=9002001193
9215145010=9061004112 9215148020=9061003745 9215149010=9002001043 9215153010=9002000797 9215154010=9214190020 9215156010=9214273050
9215163010=9214274010 9215173010=9027011172 9215178010=9001001106 9215195010=9027003388 9215195020=9027011268 9215196010=9002001303
9215138090=9027002406 9215145092=9061001334 9215229093=9061001719
""".split())


def main():
    book = load(f'{BOOK}.json')
    text = streets(book)
    out, taken = [], {}

    def entry(scan, street, kind, last, given, nick, born, born_in, died, died_in, how, words):
        key = f'{int(scan):03d}{street:02d}'
        person = taken[key] = taken.get(key, -1) + 1
        born_in = VB if born_in == 'VB' else born_in
        name = f'{last} {given}'
        e = {'soldier_id': f'{PREFIX}{key}{person}', 'name': name + (f', {nick}' if nick else ''), 'last_name': last, 'also': ALSO.get(name, []),
             'first_name': given, 'nick': nick, 'fathers_name': '', 'birth_year': born[:4], 'born_in': born_in, 'death_year': died[:4],
             'death_date': died if len(died) == 10 else '', 'death_place': died_in, 'death_type': TYPES.get(how, ''), 'survived': how == '-',
             'additional_info': words, 'list': TITLE, 'book_title': TITLE, 'source_url': viewer_url(book, int(scan)),
             'source_page': int(scan)}
        if given in WOMEN:
            e['woman'] = True
        if e['soldier_id'] in SAME:
            e['same_as'] = [SAME[e['soldier_id']]]
        if kind == 'h':
            e['hero'] = True
        elif kind == 'r':
            e['reference_only'] = 'unstated'
        elif kind in 'ap':
            e['role'] = {'a': 'activist', 'p': 'participant'}[kind]
        out.append({k: v for k, v in e.items() if v not in ('', None, []) or k in ('fathers_name', 'nick', 'birth_year', 'born_in', 'also')})

    for line in ROWS.strip().split('\n'):
        row = line.split('|')
        scan, start, kind, last, given, nick, born, born_in, died, died_in, how = row
        key = [k for k, (h, t) in text.items() if k.split('.')[0] == scan and t.startswith(start)]
        assert len(key) == 1, (line, key)
        words = TEXTS.get(f'{last} {given}') or life(row, text[key[0]][1])
        entry(scan, int(key[0].split('.')[1]), kind, last, given, nick, born, born_in, '' if how == '-' and not died else died, died_in, how, words)
    for line in PEOPLE.strip().split('\n'):
        scan, kind, last, given, nick, died, died_in, how, words = line.split('|')
        entry(scan, 9, kind, last, given, nick, '', '', died, died_in, how, f'{last} {given}' + (f' – {nick}' if nick else '') + f': {words[0].lower()}{words[1:]}')
    assert len({e['soldier_id'] for e in out}) == len(out)
    (HERE / 'poreklo' / f'{BOOK}-entries.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    count = {k: sum((e.get('role') or ('hero' if e.get('hero') else 'only' if e.get('reference_only') else 'fighter')) == k for e in out)
             for k in ('hero', 'fighter', 'activist', 'participant', 'only')}
    print(len(out), 'entries', count)
    if '--list' in sys.argv:
        for e in out:
            print(e['soldier_id'][4:], '|', e['additional_info'])


if __name__ == '__main__':
    main()
