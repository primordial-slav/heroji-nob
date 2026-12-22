"""
*Znamenite ličnosti na ulicama Beograda* (Dušan Pavlović, Narodna knjiga – Alfa, Beograd 1998; Poreklo library, doc
00007956), a book across units: the people Belgrade's streets are named after, by street, Belgrade first and then Zemun,
Batajnica, Surčin, Borča, Krnjača, Železnik, Žarkovo, Rakovica, Resnik ("STREET'S NAME / SURNAME Given name, trade (place,
year of birth – place, year of death). Life."; book page = scan page minus 2). 1,301 entries, from saints and poets to
football players; the rows below are the 508 people of the war of 1941-1945, chosen and typed by hand from the library's
text (2026-12-14). The book tells of its heroes (200 or so, all on the site already, most with a fuller life) and of
Belgrade's own dead whom few books name: the party's and the SKOJ's people shot at the Banjica and in Jajinci, and the
fighters of Zemun's and Surčin's villages.

Kinds: h a narodni heroj, b a fighter, a an activist, p a participant where the book says no more than that he took part;
r a reference only, where nothing says he did (Mila Dimić, the actress; a man "fallen as a victim of the terror").
Out: the dead before 1941, the war of April 1941, Spain's dead (Blagoje Parović), prisoners of war, the Allies' generals,
the party's men of the years before the war alone, and those known for what they did after it. Sloboda Trajković and Zaga Malivuk have two
streets each and one row.

The scan's text is rough, so each entry's opening is set from the row (the surname and the given name, and the brackets with
the years where they were misread), its life is read back by the site's words (_village_books.read_cyr) with the slips of
SLIPS mended, and it is cut at a sentence after LIMIT
letters, a hero's after HERO_LIMIT: the writers' lives list their works, and the heroes have their own books on the site.

Output: data-extraction/poreklo/ulice-beograda-entries.json. IDs 9214 + the scan page (3 digits), the street's place on it
(2) and the person's place in the street (1).
Usage: python data-extraction/parse_ulice_beograda.py [--list]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _village_books as V  # noqa: E402
from poreklo_text import load, viewer_url  # noqa: E402

BOOK, PREFIX, OFFSET = 'ulice-beograda', '9214', 2
LIMIT, HERO_LIMIT = 650, 300
TITLE = 'Znamenite ličnosti na ulicama Beograda'
TYPES = {'p': 'poginuo', 's': 'streljan', 'u': 'ubijen', 'o': 'obešen', 'm': 'umro', 'n': 'nestao'}

# scan page.street on it[.person] | kind | surname | given name | byname | born | where | died | where | how (- lived on, ? not said)
ROWS = """
21.1|a|Cesarec|August||1893||1941||u
21.4|h|Sekulić|Bajo||1913|Sekulići, Danilovgrad|1942|Crkvine kod Kolašina|p
25.3|h|Čukić|Bogoljub||1914|Tutin|1943||p
26.1|h|Marković|Bora||1907|Zabrežje|1941||p
27.1|h|Vukmirović|Bora||1912||1943||s
28.1|h|Palkovljević|Boško|Pinki|1920|Manđelos|1942||p
28.3|h|Vrebalov|Boško|Bora|1912|Melenci, Zrenjanin|1943||u
29.1|a|Jeremić|Božo||||||?
29.2|h|Adžija|Božidar||1890|Drniš|1941|Zagreb|s
29.3|h|Stojanović|Božidar|Drenički|1914|Medveđa|||p
29.6|h|Baruh|Isidor||1911|Beograd|1941-08-29|Drežnička Gradina|p
29.6.1|b|Baruh|Bora||1911|Beograd|1942-07-07|Jajinci|s
29.6.2|a|Baruh|Josif|Jože|1913|Beograd|1941|Užice|
30.2|h|Jerković|Dušan||1914|Ogar, Sremska Mitrovica|1941-11-29|Kadinjača|p
31.2|a|Kovač|Konstantin|Kokan|1924|Višegrad|1942-04-11|Banjica|s
31.2.1|b|Kovač|Dobrivoje||1926|Beograd|1943|Orašac|
31.2.2|b|Kovač|Vasilije||1921-09-28|Sarajevo|1944-11-23|Beograd|m
31.4|b|Marinković|Miroslav|||Beograd|1941-11-30|Zlatibor|p
31.4.1|b|Marinković|Andrija|||Beograd|1943|Piva|p
32.4|h|Srnić|Dragoslav|Padobranac||Draginje, Šabac|1941||p
32.4.1|b|Srnić|Mihajlo|Mića|||||p
32.4.2|b|Srnić|Momčilo|Miša|||||p
32.4.3|b|Srnić|Dušan||||||p
32.5|b|Todorović|Nikola||1916||1943|Sutjeska|p
32.5.1|b|Todorović|Aleksandar||1922||1942||p
32.5.2|b|Todorović|Stevan||1924||1942||p
33.2|a|Bulat|Branko||1918|Vrginmost|1942|Jajinci|s
33.4|h|Đonović|Branko||1916|Tomići, Bar|1944|Beograd|
33.5|h|Krsmanović|Branko||1915|Donja Mutnica, Paraćin|1941|Kosmaj|p
47.3|b|Minderović|Čedomir||1912||||-
48.1|h|Vajner|Slaviša|Čiča Romanijski|1903|Novi Vinodol|1942||
50.3|h|Bojović|Danilo||1909|Kuti, Nikšić|1943||p
51.2|h|Pajić|David||1911||1941||u
53.5|h|Koturović|Dimitrije||1911|Ub|1944|Marselj|p
55.3|a|Isailović|Dobrivoje||1914||1942|Banjica|s
60.1|a|Ivković|Milutin|||Beograd|1943|Banjica|s
60.2|a|Zečević|Milutin||1910-12-01|Bare, Andrijevica|1941-08-15|Skela|s
60.3|b|Miljanić|Niko||1892||||-
60.6|a|Ilić-Obradović|Zora||1910-09-23|Minesota (SAD)|1944-09-11|Beograd|
60.7|h|Pavlović|Dragan||1908|Beograd|1942|Pjenovac|p
61.1|h|Končar|Dragica||1915|Jošan, Titova Korenica|1942||m
61.2|h|Pravica|Dragica||1919|Mostaći, Trebinje|1942||p
62.4|a|Bogdanović|Dušan|||Lika|1944|Beograd|s
62.5|b|Branković|Dušan||1921|Beograd|1941-10-07|Lipovačka šuma|p
62.6|h|Dugalić|Dušan||1910|Lazarevac|1942|Donji Vakuf|p
63.3|b|Puća|Dušan||1922|Sremska Mitrovica|||-
64.3|h|Vojvodić|Đoka||1914|Građani, Cetinje|||p
65.1|b|Andrejević-Kun|Đorđe||1904||||-
65.2|b|Jovanović|Đorđe||1909||1943||p
66.3|b|Aleksić|Dragoljub|||Gornji Jelovac|1944-10-16|Beograd|p
66.3.1|b|Aleksić|Đuja||||1944-10-16|Beograd|p
66.4|h|Dinić|Đurđelina|Đuka|1913|Leskovac|1943|Jajinci|s
67.2.1|a|Mađarčić|Đura||1922|Živkovića Kosa|1942-08-11|Banjica|s
69.2|h|Strugar|Đuro||1912|Gornji Ceklin, Cetinje|1941|Beograd|s
72.1|h|Kljajić|Filip|Fića|1913|Tremušnjak, Petrinja|1943|Zvornik|p
72.4|h|Rozman|Franc|Stane|1912||1944|Črnomelj|
72.5|h|Kluz|Franjo||1913|Jošik, Bosanska Dubica|1944|Omiš|p
72.5.1|h|Ogulinac|Franjo|Seljo|1904|Žabno, Sisak|1942||
75.1|b|Mahin|Fjodor||1882|Irkutsk|||-
77.1|b|Zgonjanin|Žarko||1916|Gornja Dragotinja, Prijedor|||-
87.3|h|Milutinović|Ivan||1901|Cerovica, Podgorica|1944|Beograd|p
87.5|b|Devčić|Ivica||||1944||p
87.7|h|Lisjak|Janko||1914|Donja Stubica|1943|Beograd|
90.1|h|Ćetković|Jelena||1916|Cetinje||Beograd|s
91.2|h|Rakovac|Joakim||1914|Baderna|1945||p
93.3|b|Popović|Jovan||1905|Kikinda|||-
97.3|a|Miletić|Miodrag||1894|Niš|1944|Jajinci|s
99.1|a|Lukač|Šandor|Karlo|1914-05-09|Titel|1942-03-14|Beograd|u
104.1|a|Kovač|Konstantin|Kokan|1924-05-07|Višegrad|1942|Beograd|s
107.1|b|Racin|Kosta||1908||1943||p
114.2|h|Bajić|Krsto||1920|Berane|1944|Zlatibor|p
115.3|b|Avramović|Lazar||1907||1942|Ivanča|p
118.3|h|Ribar|Ivo|Lola|1916||1943||p
118.6.1|h|Milovanović|Miodrag|Lune|1921|Užice|1944||p
119.2|b|Vučković|Ljubo||1915||||-
120.4|h|Šercer|Ljubomir||1915||1941||s
120.5|b|Jovanović|Ljubiša||1908||||-
121.1|h|Ivković|Ljubomir|Šuca|1910|Dučina|||-
122.2|h|Bušatlija|Mahmut||1919||1941||p
122.3|h|Ibrahimović|Mahmut|Mašo|1922|Bjelaj, Bosanski Petrovac|1944-10-17|Ripanj|p
125.2|a|Gregoran|Marijana|||Međimurje|1942|Banjica|s
125.5|h|Orešković|Marko|Krntija|1895||1941||u
127.1|a|Vidaković|Mate||||1941-08-15|Skela|s
130.5|h|Đurić|Mihailo|||Dobrinja|1942|Vrpolje|p
131.4|a|Kovačević|Mijo||1915|Split|1942|Beograd|u
132.1|a|Ilić|Mihajlo|Mika||Beograd|1944|Banjica|s
133.2|b|Petrović|Miladin|Morž|1920||1943-12-18||s
133.3|h|Popović|Miladin||1910||1945||u
133.4|h|Blagojević|Milan||1905||1941||u
134.1|h|Ilić|Milan|Čiča|1886|Gornja Trešnjevica|1942|Pjenovac|p
134.2|h|Kuč|Milan||1906||1943||p
134.4|a|Premasunac|Milan||1919||1941-09-08|Miloševo|s
135.1|h|Raspopović|Milan||1915|Podgorica|1942||p
135.2|h|Stanivuković|Milan||1912|Nova Gradiška|1944||p
136.1|a|Tankosić|Milan|||Kućinci|1943|Misača, Aranđelovac|u
136.2|r|Dimić|Mila||||1942|Banjica|m
136.5|a|Miljojković|Milica|Plava|1925|Kragujevac|1942-09-06|Beograd|u
136.7|a|Marinović|Milić||1917||1942-08-11|Jajinci|s
136.7.1|h|Rakić|Milić|Mirko Mića|1912|Valjevo|1943|Jastrebac|p
137.1|h|Kušić|Milinko||1912|Ivanjica|1943||p
137.2|h|Dakić|Milisav||1912||1943|Vrhovine|p
137.5|h|Pavlović|Miloje||1887||1941||s
138.1|h|Bondžulić|Milorad||1919|Užice|1943|Krivaja|p
138.5|h|Petrović|Milorad||1903|Obrenovac|1942||
139.2|h|Umjenović|Milorad||1922|Banja Luka|1943|Prijepolje|p
139.3|h|Vlajić|Milosav||1921|Mladenovac|1943||p
139.4|h|Matijević|Miloš|Mrša|1902|Kestenovac|1941|Beograd|
141.1|a|Marković|Milovan||1918|Podgorica|1943-06-07|Beograd|s
141.3|h|Šaranović|Milovan||1913|Danilovgrad|1943||p
141.5|a|Blagojević|Milutin||||1944|Banjica|s
142.3|h|Popara|Miroslav|Miro|1913||1942||s
142.4|h|Acev|Mirče||1915|Prilep|1943||p
142.6|h|Poštić|Mirko||1913|Perna|1942||p
143.1|h|Tomić|Mirko||1904|Parcane, Kruševac|1942|Beograd|u
143.4|r|Jovanović|Mihailo||1886||1944|Crkvenac|u
144.4|h|Bakić|Mitar||1908|Borislavci, Podgorica|||-
145.2|b|Mitrić|Mladen||1921|Čuklić, Šipovo|1943|Turbe, Travnik|p
145.3|h|Stojanović|Mladen||1896|Prijedor|1942||u
147.1|h|Stanojlović|Momčilo|Moma|1916|Kragujevac|1943|Sutjeska|p
147.2|h|Pijade|Moša||1890|Beograd|||-
148.1|h|Naumović|Nada||1922|Kragujevac|1941||s
152.2|h|Đurković|Nikola||1908|Risan|1943||p
152.4|h|Miljanović|Nikola||1914|Karaula, Ličani|1944||p
152.5|h|Sovilj|Nikola|Nina|1919|Gubavčevo Polje, Gospić|1944||p
153.4|a|Strineka|Nikola||1916-09-18|Donji Javoranj|1942-08-11|Beograd|s
153.5|b|Vučeta|Nikola||1913|Crnaja, Cazin|||-
158.1|h|Prica|Ognjen||1899||1941||s
158.2|a|Alkalaj|Olga||1907-03-26|Beograd|1942-03-15||s
158.3|a|Jovanović|Olga||1911|Topola|1943|Banjica|s
159.4|a|Keršovani|Otokar||1902||1941||s
161.4|h|Đukić|Pane|Limar|1922|Kopljuh, Bosanski Petrovac|||-
164.4|h|Pap|Pavle|Šiljo|1914|Perlez, Zrenjanin|1941||s
165.3|h|Ćetković|Petar||1907||1943||p
166.4|h|Drapšin|Petar||1914||||-
167.1|a|Gvojić|Petar||1915-03-06|Dugo Selo|1942-03-31|Beograd|p
170.1|h|Leković|Petar||1893||1942||p
170.3|h|Mećava|Petar||1913|Slabinja, Sisak|1944|Travnik|p
170.6|h|Škundrić|Petar||1917|Gornja Sanica|1941|Budimlić Japra|p
171.2|b|Jovanović|Ratko||1912||1944|Teslić|p
171.4|b|Karamatijević|Prvoslav|Pivo|1912|Nova Varoš|||-
171.6|b|Križanić|Petar|Pjer|1890|Glina|||-
172.5|a|Trajković|Miroslav||1916-05-24|Trstenik|1942-05-09|Beograd|s
172.5.1|a|Trajković|Sloboda||1918-10-27|Vrnjačka Banja|1942-05-09|Beograd|s
172.5.2|a|Trajković|Vera||1920-04-06|Trstenik|1942-05-09|Beograd|s
172.5.3|a|Trajković|Svetolik||1881|Jagodina|1942-05-09|Beograd|s
172.5.4|a|Trajković|Milena||1891|Jagodina|1942-05-09|Beograd|s
176.2|h|Končar|Rade||1911||1942||s
176.4|h|Vranješević|Rada||1918|Rekavice, Banja Luka|1944|Drvar|u
177.1|a|Milanović|Radmila|Šnajder|1916|Beograd|1944|Banjica|s
177.2|a|Rajković-Miljković|Radmila||1919|Belica|1944-09-11|Beograd|s
177.3|h|Dakić|Radoje|Brko|1911||||-
178.1|h|Lakić|Radojka||1917||1941||s
179.1|a|Simić|Radovan|Ciga|1924-06-08|Miloševac|1942-04-27|Banjica|m
180.1|h|Vujović|Ratko|Čoče|1916||||-
180.5|h|Burdžović|Rifat|Tršo|1915||1942||p
181.2|h|Čolaković|Rodoljub||1900||||-
184.2|a|Jovanović|Ruža||1904|Bajmok|1943-05-14|Banjica|s
185.3|h|Mašković|Savo||1914|Morača|1944|Srem|p
187.2|b|Jeftić|Selimir||1903|Šabac|1941|Bela Reka|p
188.3|b|Milošević|Sima||1896||1943||p
190.2|h|Rodić|Slavko||1918||||-
190.3|h|Vuksanović|Slavoljub||1922||1943||p
190.4|h|Penezić|Slobodan|Krcun|1918||||-
191.1|h|Princip|Slobodan|Seljo|1914||1942||m
191.2|a|Savić-Stefanović|Slobodanka|Dajka|1914-06-20|Svilajnac|1943-06-07|Beograd|s
192.1|h|Mladenović|Sreten|Mika|1916||1942||p
192.3|h|Sremčević|Stanislav|Crni|1919|Kragujevac|1943|Beograd|
192.4|h|Opsenica|Stanko|Staniša|1907|Korenica|1943|Gračac|p
192.5|h|Paunović|Stanko|Veljko|1907||1942||
193.6|b|Brakus|Stevan||||1942||p
194.1|h|Dukić|Stevan||1921|Rogoz, Gradište|1942|Zemun|o
194.2|h|Đorđević|Stevan|Novak|1919|Radičevo, Zaječar|1943||p
196.1|h|Opačić|Stevan||1923||1943||p
199.2|h|Filipović|Stjepan|Stevo|1916|Opuzen|1942|Valjevo|o
201.2|h|Pindžur|Strahil|Straško|1915|Vataša, Kavadarci|1943|Skoplje|
201.5|a|Jovanović|Svemir|Brka|1914|Ljubinje|1942-03-09|Beograd|s
201.6|b|Popović|Sveta||||||?
206.1|a|Pajić|Svetozar||1914|Tekija, Negotin|1943|Jajinci|s
206.2|b|Kulenović|Skender||1910|Bosanski Petrovac|||-
209.4|a|Višnjevac|Tihomir|||Gacko|1941||s
210.2|a|Lukić|Todor||1915|Stari Bečej|1942|Beograd|u
211.3|h|Tomšič|Tone||1910||1942||s
212.2|h|Stamenković|Trajko||1909||1942|Banjica|s
215.1|a|Kraus|Leonita||1881|Pišćanovec, Novi Marof|1943|Jajinci|s
218.1.1|h|Đurović|Vasilije|Žarki|1920|Grlić, Danilovgrad|1944|Crveni krst, Niš|s
219.1|h|Gaćeša|Vasilije|||Vlahović, Sisak|1942||p
220.3|a|Kosanović|Velizar||1899|Beograd|1941||s
220.4|h|Stanković|Velizar|Veca Korčagin|1922|Gotovuša, Pljevlja|1942|Samar, Ribarska Banja|p
221.1|h|Dugošević|Veljko||1910|Ruma|1941||p
221.2|h|Lukić|Veljko|Kurjak|1917|Donja Bukovica, Bijeljina|1944|Drinsko Polje|p
221.4|h|Vučetić|Milica|Mica Trepuša|1920|Ježevica, Čačak|1942||
221.4.1|h|Masleša|Veselin||1906|Banja Luka|1943|Sutjeska|p
222.1|a|Marković|Vidak||1914|Bratonožići, Podgorica|1941|Beograd|s
225.1|a|Kovač|Vjekoslav||1914|Ičići, Opatija|1941|Skela|s
225.2|b|Zečević|Vladimir||1903||||-
225.4|a|Popović|Vladeta|Pinecki|1911|Svrljig|||s
226.3.1|h|Radovanović|Vladimir||1903|Rečice, Užice|1943|Prozor|p
226.4|h|Tomanović|Vladimir||1907|Velimlje, Nikšić|1943|Javorak|p
228.1|a|Vučković|Vojislav||1910|Pirot|1942|Beograd|u
237.1|h|Mitrović|Vukica||1913||1941||s
237.2|h|Malivuk|Zaga||1919|Vršac|1942||s
237.4|h|Čelar|Zdravko||1917|Rašenovac, Bihać|1942|Jošavka|p
240.2|h|Vuković|Žarko|Pucar|1911|Memići, Zvornik|1943||p
240.3|h|Zrenjanin|Žarko||1902||1942||p
240.4|h|Jovanović|Živorad|Žikica Španac|1914||1942||p
242.2|h|Popivoda|Blažo||1911|Njeguši, Cetinje|1944-10-13|Beograd|p
246.1|h|Lekić|Danilo|Španac|1913||||-
246.3|b|Georgijević|Dimitrije|Starik|1892|Kovin|||-
247.1|b|Ribar|Ivan||1881||||-
247.2|a|Borecki|Todor|Toša|1903|Bačka Palanka|1942|Beograd|
247.3|h|Jevtić|Dragan||1913|Gornji Milanovac|1943|Slovenija|p
249.1|b|Mujezinović|Ismet||1907|Tuzla|||-
249.2|h|Marković|Ivan|Irac||Doboj|1942|Majevica|p
251.1|b|Malnarić|Milan||1906|Sveti Križ|1945|Valpovo|
252.4|b|Popović|Milentije||1913||||-
253.2|a|Golubić|Mustafa||1891||1941||s
256.3|h|Sadik|Ramiz|Baća|1915|Peć|1943|Prizren|s
256.4|a|Vuković|Anđelka|||Bežanija|||m
256.4.1|a|Vuković|Ljubica|||Bežanija|||m
256.5|h|Šlander|Slavko||1909|Prebold|1941|Maribor|s
258.1|h|Đurović|Vasilija|Vako|1915|Momišići|1943|Zelengora|p
259.2|b|Nazor|Vladimir||1876|Postira, Brač|||-
259.3|h|Popović|Vladimir||1914||||-
260.1|h|Vujošević|Zarija||1903|Mataguži, Podgorica|1943|Konjic|p
261.1|a|Divnić|Božica||1924|Novi Banovci|1942|Vukovar|u
261.2|b|Abafi|Branko||1923|Zemun|1945||p
261.2.1|b|Abafi|Janko||1925||1943|Bosna|m
261.3|b|Fogl|Silvester||1910||1942|Jastrebac|p
261.3.1|b|Fogl|Janko||1913||1943|Jasenovac|u
261.4|b|Plećaš|Branko||1920||1943|Prijepolje|p
262.1|a|Ležajić|Desa||1920|Zemun|1943-07-07|Jajinci|s
262.2|h|Rakić|Dragan||1914|Široka Kula, Gospić|||-
263.1|h|Vukasović|Dušan|Diogen|1909|Petrovčić, Zemun|1945|Osijek|p
263.3|h|Đapić|Đuro||1920|Bitelić, Sinj|1943||p
263.4|a|Jakšić-Nikezić|Emilija|Cuca|1924|Beograd|||-
264.2|b|Kovačić|Ivan|Goran|1913|Lukovdol|1943|Vrbnica|u
264.2.1|a|Rogulić|Ilija|Rajko|1911||1943|Zagreb|s
265.2|a|Kuburović|Jakub||1918||1942||
265.3|h|Čmelik|Janko|||Stara Pazova|1942|Sremska Mitrovica|s
265.4|a|Šener|Josip||1898||||-
266.1|a|Stojsavljević|Jovan||1915|Beograd|1941|Jajinci|s
266.2|a|Trajković|Jovan||1907|Leskovac|1942-09-08|Sremska Mitrovica|s
266.3|a|Šburla|Josip|Joza|1922|Makarska|1942|Zemun|m
267.1|b|Dragićević|Kosta|Crni|1920|Zemun|1942|Sremski Karlovci|u
267.3|a|Mamuzić|Lazar||1913|Surčin|1941|Jajinci|s
268.1|h|Savatić|Lazar||1914|Ruma|||-
268.3|h|Bursać|Marija|||Kamenica|1943|Prkosi|p
268.4|h|Radaković|Milutin|Mića|1915|Jošani, Korenica|1941||p
269.1|b|Vukša|Mihajlo||1910||1943||
269.2|h|Egić|Milan||1913|Brezičani, Prijedor|1943|Kotor Varoš|p
269.3|b|Stepanović|Milan|Matroz|1922|Ogar|||-
269.4|b|Uzelac|Milan|Šuca|1914||1944||p
269.5|h|Verkić|Milenko||1912||1942|Majevica|p
269.5.1|a|Šuvaković|Milica||1911|Pakrac|1942|Bubanj, Niš|s
270.1|h|Mamić|Miloš||1918||1942||p
270.2|a|Radivojević|Momčilo|Sremac|1914||1942|Sremska Mitrovica|m
270.3|h|Dimić|Nada||1923|Divoselo, Gospić|1942|Stara Gradiška|u
270.5|a|Ribarić|Nikola||1925|Zemun|1944|Stara Gradiška|
271.3|a|Serafimović|Petar|Uča|1918|Bežanija|1942|Jasenovac|m
272.2|h|Burić|Savo||1915||||-
272.3|h|Kovačević|Sava||||1943||p
273.1|a|Mihić|Sava||1917|Crnuća, Hercegovina|1942|Zemun|m
273.2|a|Milovanović|Jelena||1925||1944|Stara Gradiška|u
273.2.1|a|Milovanović|Milena||1927||1944|Stara Gradiška|u
273.3|a|Kuburović|Jovanka||1920||1942|Jasenovac|u
273.3.1|a|Kuburović|Vera||1922||1942|Jasenovac|u
273.3.2|a|Kuburović|Nada||1924||1942|Zagreb|s
273.4|h|Šolaja|Simo|Simela|1905||1942||p
273.5|h|Marinković|Sonja||1916|Straževica|1941|Zrenjanin|s
274.1|h|Jovanović|Stevan||1916|Zrenjanin|1941|Pančevo|
274.2|b|Papić|Svetozar||1924|Bileća|||-
275.4|a|Dimitrijević|Vera||1915||1944-04|Jasenovac|s
276.1|h|Bubanj|Viktor||1918||||-
276.2|h|Obradović|Vlada|Kameni|1920|Ašanja|1944|Šimanovci|p
277.1|b|Habuš|Andrija||1915|Sveta Marija|1942||p
277.2|h|Matić|Anka|Grozda|1918|Irig|1944|Zabrežje|
277.3|a|Klemenčić|Anton|Tonika|1896||1941||
278.1|a|Albahari|Beža||||1942||
278.1.1|a|Krnješevac|Sava||1921||1942|Sremska Mitrovica|s
278.1.2|a|Krnješevac|Slavko||1923||1942|Sremska Mitrovica|s
278.2|b|Burger|Oto||||1941|Srbija|p
278.2.1|b|Burger|Đurđa||||1941||u
278.3|b|Devald|Aleksandar|Šaca|1923|Zemun|1941|Miličinica|u
278.3.1|a|Devald|Toma||||||-
278.3.2|a|Devald|Tereza||||||?
278.3.3|a|Galib|Đura|||Zemun|1943|Beograd|p
279.1|a|Krč|Franjo||1917|Slovenija|1944||m
279.2|b|Živković|Ljubomir|Španac|1917-09-17|Crveni Breg, Bela Palanka|1941||p
279.4|h|Milanović|Marko||1919|Dicmo, Sinj|1944|Grabovac|p
279.5|b|Ljubinković|Negovan|Jovica|1915|Šimanovci|1943||p
280.1|h|Petrov|Olga||1920||1942||s
280.2|b|Zarić|Pavle|King|1918|Novi Karlovci|1942-08|Fruška gora|p
280.3|h|Kosorić|Pero||1918||||-
280.5|b|Bogner|Siniša||1924|Zemun|1944|Bijeljina|p
281.1|h|Bajić|Slobodan||1916||1943||p
281.2|b|Major|Šandor||1915|||Miloševac|
281.3|h|Popović|Tomica||1915|Donji Lapac|||-
281.4|h|Vitasović|Trivun|Trava Lebarnik|1922|Laćarak|1944-10||p
281.5|h|Đuranović|Vlajko||1924|Martinići, Danilovgrad|1944||p
282.1|a|Mesarović|Žika||1921|Zemun|1943||s
284.1|a|Neštinac|Branko||1914|Batajnica|1943|Zemun|s
284.1.1|a|Neštinac|Đoka||1915|Batajnica|1942|Vukovar|s
284.1.2|a|Neštinac|Slavko||1921|Batajnica|1942|Vukovar|s
284.2|a|Obreški|Đoka||1918||1944|Aušvic|u
284.2.1|a|Obreški|Žarko||1891||1943|Aušvic|s
284.2.2|a|Obreški|Vladimir||1913||1943|Goveđi brod, Dunav|u
284.3|b|Radišić|Momir||1924||1944|Bosna|p
284.3.1|b|Radišić|Dragoljub||1922||1945||p
285.1|h|Rukavina|Ante||1922|Žegar, Bihać|1943-02-04|Vijačani, Prnjavor|p
285.1.1|h|Rukavina|Ivan||1912-01-26|Gospić|||-
285.2|b|Savić|Bora||1924||1943|Irig|p
285.2.1|b|Savić|Milorad||1925||1943||p
285.2.2|b|Savić|Žika||1927|Batajnica|1944|Pančevo|p
285.2.3|b|Savić|Aleksandar|Aca|1926||1944|Tuzla|p
285.2.4|b|Savić|Stevan||1916||1944|Novi Banovci|p
285.3|b|Smiljanić|Ilija|Šandor|1923||1943||p
285.3.1|b|Smiljanić|Milorad|Golub|1925||1943||p
286.1|b|Uzelac|Nikola||1923|Batajnica|1944||p
286.1.1|b|Uzelac|Radovan||1924||1944||u
286.2|h|Petrović|Stevan|Brile|1921|Stejanovci, Sremska Mitrovica|1943-08-09|Rakovac|p
286.3|h|Lazarov|Dimitrije|Raša|1926||1943||p
286.4|a|Pavelić|Zvonimir||||||-
286.5|a|Savin|Vitomir|Hasan|1910|Putinci|1942|Batajnica|u
286.5.1|b|Delnegra|Ivan|Englez|1919|Batajnica|1943|Iriški venac|p
287.4|h|Peričin|Marko|Kamenjar|1912||||-
287.5|b|Golubović|Svetislav|Mitraljeta|1917||1942|Fruška gora|p
287.6|b|Dubajić|Natalija||1925||1943||m
287.7|h|Demonja|Nikola||1919||1944||p
289.1|b|Tišma|Stanko||1914|Ivoševci, Knin|1943|Ostrovica, Ravni kotari|p
289.2|b|Dubajić|Stevan||1906|Batajnica|1942|Deč|p
289.3|b|Ranković|Vasilije|Baća|1921|Batajnica|||p
289.4|h|Miščević|Vera||1925||1944||p
289.5|a|Zeman|Jozef||1890|Čehoslovačka|1944|Aušvic|u
289.6|a|Bokun|Žarko||1908|Batajnica|1943|Zemun|u
290.1|b|Marković|Žika|Kurjak|1925|Batajnica|1943|Bosna|p
291.1|b|Kolešan|Ivan|Iva Munja||||Baranja|m
291.1.1|b|Kolešan|Branislav|||||Bosna|n
291.2|b|Nikolić|Dimitrije|||Surčin|1944|Trnava|m
291.2.1|b|Nikolić|Krsta|||Surčin|1944|Trnava|m
291.3|b|Novaković|Stanko||1925|Surčin|1943|Kupinovo|p
291.3.1|b|Novaković|Ilija||1918|Surčin|||?
291.3.2|r|Novaković|Pera||1923|Surčin|1943|Petrovčić|u
291.4|b|Puhalović|Svetislav||1923|Surčin||Sarajevo|p
291.4.1|b|Puhalović|Stevan||1925|||Italija|
291.4.2|b|Puhalović|Žarko|||||Bosna|p
291.4.3|b|Puhalović|Relja|||||Bosna|p
291.4.4|b|Puhalović|Petar|||||Bosna|p
291.5|b|Suzić|Radovan|Radičko Caka|1925|Surčin|1943||p
293.1|b|Lakočević|Milena||1921|Surčin|1944|Bosna|p
295.6|a|Andrijanović|Grga||1915|Krnjača|||u
296.1|b|Marić|Đura||1922|Krnjača|1944|Srem|p
296.1.1|b|Marić|Milan||1920|Krnjača|1944|Srem|p
296.1.2|b|Simić|Laza||1921||1943|Srem|p
296.4|a|Momirov|Branko|||Krnjača|1943|Norveška|u
297.2|h|Buha|Boško||||1943||p
298.1|h|Pavićević|Đoko||1872|Do Pješivački|||-
298.2|b|Bevk|Franc||1890|Zakojca|||-
299.2|h|Zečar|Milan||1906||1944||p
299.3|h|Jovičić|Olga|Rita|1920||1942||p
300.1|h|Tepavčević|Peko||1912||1943||p
300.3|h|Grković|Trajko||1919||1943||p
301.1|b|Joksimović|Aleksandar|Aca|1925|Žarkovo|1943-11|Travnik|p
302.3|a|Velašević|Bogdan||1918-06-06|Danilovgrad|1941-07-17|Beograd|s
302.4|a|Škerović|Slobodan||1913|Cetinje|1941-07-17|Beograd|s
302.4.1|a|Škerović|Ljubomir||||1943|Beograd|m
302.4.2|b|Škerović|Vladan||||1945|Srem|p
303.2|b|Šotra|Branko||1906|Prenj, Stolac|||-
304.1|h|Tomović|Budimir|Budo|1914||1942||
304.3|p|Sretenović|Dragoljub||1897||1942|Banjica|s
304.5|h|Kveder|Dušan||1915||||-
305.2|b|Ognjenović|Đorđe|Đoka||Žarkovo|1941-11-22|Drlupa, Sopot|p
305.3|r|Tasić|Đorđe||1892||1943||s
306.1|b|Stipić|Gojko||1924|Žarkovo|1941|Rudnik|u
306.2|b|Vitez|Grigor||1911|Kosovac|||-
306.3|b|Lakaj|Ištvan||1916|Kikinda|1941|Venčac|p
307.4|h|Mikić|Jovan|Spartak|||1944|Subotica|p
308.1|b|Ribar|Jurica||1918|Đakovo|1943|Kolašin|p
308.4|a|Mihajlović|Leposava||1912|Kragujevac|1943-05-14|Beograd|s
308.5|a|Vujošević|Leposava||1912-02-15|Pakrac|1943-05-25|Beograd|s
309.2|h|Končar|Marko|Đura|1919|Pakrac|1942|Begovača|p
309.3|b|Jerković|Mate||1915||||-
309.6|h|Mitrović|Mika|Jarac|1912|Bogatić|1941|Šabac|
310.1|h|Šarac|Milan||1917|Bjedovci, Sokolac|1943||p
310.3|a|Lelić|Milan|||Babin Potok, Otočac|1944-08-03|Beograd|s
311.1|h|Munjas|Milan||1923||1943||p
311.2|b|Jevtović|Milanka||||||p
311.3|h|Zakić|Miloje||1912||1942||p
311.4|h|Čelebić|Milovan||1912||1943||p
312.1|h|Strugar|Niko||1901||||-
313.2|b|Smiljanić|Milan||1891||||-
313.4|a|Rakonjac|Radivoje||||1945||m
313.5|p|Ružić|Rajko||||||?
313.6|h|Mitrović|Ratko||1913||1941||u
314.1|p|Resanović|Ratko||||||?
315.2|h|Matić|Stojan||1915||1942||p
315.4|h|Babović|Spasenija|Cana|1908||||-
316.2|a|Ivanović|Vasilije||||1942-09-28|Beograd|p
317.1|h|Rolović|Vladimir||1916||||-
317.2|h|Jovanović|Zdravko||1909||1943||p
317.3|a|Nastić|Živko|Baba|1881|Žarkovo|||-
319.1|a|Radojević|Borivoje|Bora|1888|Železnik|1944-06-19|Jajinci|s
319.2|b|Jelić|Dragiša||1921|Vranić, Barajevo|1943-04-10|Jabuka|p
319.2.1|b|Jelić|Milenko||1918|Vranić, Barajevo|1942|Popratno, Foča|p
319.3|a|Lukić|Pavle||1923||1944|Železnik|p
319.3.1|a|Lukić|Petar||1925||1944||p
319.4|r|Mitrović|Zoran||1911|Železnik|1942||u
319.4.1|b|Mitrović|Čedomir||1924|Železnik|1945|Srem|p
319.4.2|b|Mitrović|Tihomir||1926|Železnik|1945|Srem|p
319.5.1|h|Radović|Darinka||||1943-05-23||u
320.1|b|Dudić|Dragojlo||1887|Valjevo|1941|Zlatibor|p
320.5|b|Čalić|Ilija||1922|Železnik|1943-06-05|Sutjeska|p
320.7|a|Stojanović|Ilija|Barbut|1920||1944|Železnik|p
321.1|h|Spasojević|Luka||1916||1941||p
321.2|h|Mijalković|Milan|Čiča|1897||1941-08-18|Gradina|p
321.3|a|Praizović|Milan||1922|Železnik|1944||u
321.4|a|Ristanović|Milan||1904||1944||u
321.5|a|Čupić|Milena||1916||1944|Železnik|u
321.7|b|Nićiforović|Milovan|Mira Nićifor|1920|Železnik|1943-06-17|Renovica, Pale|p
322.1|b|Prvulović|Radoje||1923|Železnik|1943-07-05|Zvornik|p
322.2|h|Simić|Sima||1920|Rakinac|1943||p
322.3|h|Nikolajević|Siniša||1914||1943||p
322.4|p|Belić|Stevan||||||?
322.6|b|Milutinović|Svetolik||1920||1941||p
322.8|b|Stanković|Sveta|Francuz|||||-
322.8.1|a|Buša|Toma||||1944||
323.2|b|Ilić|Vladimir|Vlado|1922|Konatice, Obrenovac|1943-12||p
323.3|h|Aksentijević|Vladimir|Vlada|1916||1942||
324.1|a|Ristić|Dragoljub||1923|Vrčin|1944|Beograd|s
324.3|b|Andrejević|Jelisaveta|Aneta|1923|Beograd|1943-01|Niš|u
324.4|a|Radaković|Jovanka||1912||1941|Banjica|s
326.1|h|Jovanović|Blažo||1907||||-
326.2|b|Cvetić|Bosa||1912||||-
326.3|a|Lenad|Dragutin||1918||1941-09-16|Beograd|s
326.3.1|a|Lenad|Ljubomir||1913|Segedin|1941|Banjica|o
326.4|b|Ćopić|Branko||1915|Hašani|||-
327.2|b|Paramentić|Dimitrije||1911|Priština|||-
327.4|h|Đorđević|Dragoslav|Goša|1919||||-
327.5|h|Petrović|Dušan|Šane|1914||||-
328.2|h|Jankes|Grga||1906||||-
328.4.1|h|Nađ|Kosta||1911||||-
329.2|b|Miodragović|Milenko|Pazarac||Sandžak|1941-08|Sedobro|p
329.4|h|Kljajić|Milanka||1922||1943||p
330.1|b|Perović|Milivoje||1912||||-
330.2|b|Mijović|Miodrag|Kant|1923|Gornji Milanovac|||-
331.2|h|Purić|Nadežda||1903||1941||
331.3|b|Veljković|Petar|Pera|||1944|Banjica|s
332.1|h|Čajavec|Rudi||1911||1942||
332.2|b|Stejić|Spasoje|Baća|1904||1943|Sutjeska|p
333.1|a|Protić|Dragutin||||||-
334.2|b|Bajčetić|Vladislav||1918|Kruševac|||-
334.3|h|Đurašinović|Vojin|Kostja|1919|Daruvar|||-
337.2|a|Pejović|Fatima||||1942|Banjica|s
338.1|a|Stamenković|Leposava|Lepa|||1943-10-01|Jajinci|s
339.2|a|Bukumirović-Bogdanović|Jovanka||1910|Šetonje|1944-09-11|Banjica|u
339.2.1|a|Bukumirović|Srbijanka||1920|Šetonje|1944-09-07|Beograd|s
339.2.2|a|Bukumirović|Ružica||||||-
339.2.3|a|Bukumirović|Vidosava||||||-
340.1|h|Ćetković|Vladimir||1909||1944||p
341.2|b|Kidrič|Boris||1912||||-
342.2|a|Deler|Julija||1907|Slavonski Brod|1943-05|Batajnica|s
343.1|a|Zarić|Miladin||1880|Seča Reka, Kosjerić|||-
344.2|a|Malešević|Savo||1888|Pakrac|||-
345.1|h|Ivetić|Vojislav||1920|Prilika, Livno|1943||p
346.3|h|Marinković|Ivo||1905||1943|Zagreb|u
347.3|h|Pavlović|Ratko|Ćićko|1913||1943||p
348.1|a|Varga|Stevan|Pišta|||||p
351.1|b|Grulović|Nikola||1888||||-
353.1|h|Vojinović|Aleksandar||1922||||-
353.2|a|Jeremić|Mikivoj||1917|Pranjani|1943-03-21|Beograd|s
353.2.1|a|Jeremić|Boža||||1942-05-09|Banjica|s
353.2.2|a|Jeremić|Božidar||||1944-06-15|Banjica|s
353.3|h|Parać|Branislav|Relja|1922||1944||u
353.4|a|Petrović|Dragoslav||1923|Resnik|1944|Jajinci|s
354.2|a|Radojević|Ilija||1924|Resnik|||-
354.3|b|Madžarić|Dušan|Korčagin|1920|Živković Kosa, Karlovac||Maradik|p
354.6|a|Đurić|Milan||1922||1945|Mauthauzen|u
355.2|h|Sofijanić|Ratko||1915|Dubrava, Ivanjica|||-
355.3|a|Kanjević|Slavka||||||-
357.1|a|Dobeš|Ana||||1944||s
357.1.1|a|Dobeš|Jovan||||1944||s
357.2|h|Bošković|Milo||1911||1944-09|Jasenovac|s
357.3|h|Parenta|Nenad||1913||1941||s
357.3.1|a|Parenta|Gordana||||1943||m
357.3.2|a|Parenta|Olga||||1944|Banjica|s
357.4|b|Mauzer|Dragan||1922||1943-12-04||p
358.1|a|Rodić|Dragan||1924|Prijedor|1942-01-14|Banjica|o
358.2|a|Radovanović|Draginja||1921|Žabari, Požarevac|1943|Banjica|s
358.3|b|Petrović|Ilija||1895|Beograd|1942|Jajinci|s
358.5|a|Janković|Janko||1909|Kragujevac|1944|Beograd|
359.1|a|Gajčer|Jovan||1923|Beograd|1941|Beograd|s
359.2|a|Vojinović|Mile||1910|Gračac|1942|Dahau|
359.3|h|Bosnić|Milka||1928||1944|Drvar|u
359.4|b|Miljković|Milutin||1922|Jajinci|1945-01-20|Lukavac|p
359.5|a|Jojić|Olga||1911|Brčko|1941|Teočin|s
359.6|a|Labat|Pavle||1919|Bački Petrovac|1941|Beograd|s
359.7|b|Ostojić|Rade||1896-03-03|Žirovac|||-
360.1|a|Jović|Radmila|Malecka|1925||1942|Banjica|s
360.2|b|Marković|Radomir||1923|Beograd|1941-11-28|Kadinjača|p
360.3|b|Bosnić|Radovan|Bata|1924|Beograd|1943-06|Sutjeska|p
360.4|b|Stefanović|Risto||1886|Tuzla|||-
360.5|h|Jovanović|Sava||1926|Sirogojno|1943|Valjevo|p
360.6|h|Jović|Slobodan||1918||1944||
360.7|h|Ljubić|Stojan||1919|Vujanovo|1943|Kosančić|p
361.1|h|Radić|Vojislav|Vojo|1907||||-
361.2|a|Antić|Vukašin||1909|Vranje|1941|Beograd|s
361.3|b|Oljača-Cegledi|Vukosava||1916-10-23|Žepče|1941-11-06|Brajići|u
361.4|a|Božović|Zorka|Zorica|1925-08-13|Beograd|1941-10-17|Jajinci|s
361.5|h|Stepanović|Života||1911-05-23|Mali Požarevac|1943|Nova Varoš|p
"""
# the OCR's slips in the running text: a misread ћ or ђ, д read as л, a comma read as a full stop, a semicolon as a colon
RULES = [(r'(\)|SKOJ-a|KPJ)\. (?=[a-zčćžšđ]{4})', r'\1, '), (r'(?<=[a-zčćžšđ]), \(', ' ('), (r'(?<=[a-zčćžšđ)\d]{2})\. a(?=[a-zčćžšđ]{4})', '. A'), (r'(?i)\b[1l] (?=svetsk)', 'I '), (r'(?<![^\s(/–—-])[„“”"](?=\S)', '„'), (r'(?<=[^\s(/–—-])[„“”"]', '“'), (r'“\. (?=„)', '“, '),
         (r'([a-zčćžš]{2,})iđ(?=[aue]?m?\b)', r'\1ić'), (r"([a-zčćžš])'[BV]\b", r'\1ć'), (r'beogral(?=sk)', 'beograd'), (r'Beogral(?=sk)', 'Beograd'),
         (r'(?i)(narodno)?oslobo(?:l|d)ilačk', lambda m: m[0].replace('bolil', 'bodil')), (r'rukovol(?=st|il|eć)', 'rukovod'), (r'Aleksanl', 'Aleksand'),
         (r'oljoprivrel', 'oljoprivred'), (r'\blecu\b', 'decu'), (r'nošđu\b', 'nošću'), (r'Budimlić—Japri', 'Budimlić-Japri'),
         (r'SKOJ[–—-]a', 'SKOJ-a'), (r'(AVNOJ|ZAVNOH|NOB|NOR|NOP|BOTIČ)[–—·-]([aeu])\b', r'\1-\2'), (r'\s*[–—-]{2,}\s*', ' – '),
         (r'(\d{3}[05])[–—](?=godine)', r'\1 '), (r'(?<=[a-zčćžšđ]{4})\. (?=[a-zčćžšđ])', ', '), (r'(?<=[a-zčćžšđ)\d]): (?=[a-zčćžšđ])', '; '),
         (r'\b11 (?=svetsk)', 'II '), (r'her0j', 'heroj'), (r'\bBih\b', 'BiH'),
         (r'\b(\d{1,2})\. ?(\d{1,2})\. ?(1[89]\d\d)\b', r'\1. \2. \3'), (r'(\d{4})\.? ?(?=godin)', r'\1. ')]
# where the next street, or the page's foot, ran into the entry
END = re.compile(r"\s+[A-ZČĆŽŠĐ'!.]{3,}(?:[ ,.–-]+[A-ZČĆŽŠĐ'!.]+)* VIDI\b|\s*[·„ ]*[/_][ _—–.,]{2,}|\s+(?:g ti\.—|Znali/mile|KSENIJE ATAN|CUŠICE|BRA'ĆE KRNJ|PROTE MI|i\.M\.s|MARIJANE GREGORAN –)")
SLIPS = [
    ('polptičko-', 'političko-'), ('Španjolskp', 'Španjolski'), ('bugarske u Peć', 'Bugarske u Peć'), ('& potom', 'a potom'), ('učsnik', 'učenik'),
    ('Mangelos', 'Manđelos'), ('naRodom', 'narodom'), ('/—_—_ – _ – _—IL ', ''), ('revolugšonariog', 'revolucionarnog'), ('ofanzifi', 'ofanzivi'),
    ('Goraždaa', 'Goražda'), ('.1ugoslovenske', 'Jugoslovenske'), ('Dela; zirka pesama', 'Dela: zbirka pesama'), ('Posledlji', 'Poslednji'),
    ('posledljoj', 'poslednjoj'), ('pokretu: U NOB-u', 'pokretu. U NOB-u'), ('inženjsrm', 'inženjer,'), ('hipotekarskoj', 'hipotekarnoj'),
    ('BIo je', 'Bio je'), ('državna tim', 'državni tim'), ('akademijs;', 'akademije;'), ('ABNOJ-a', 'AVNOJ-a'), ('učetsvuje', 'učestvuje'),
    ('Crnog Gori', 'Crnoj Gori'), ('za člana reonskog komiteta Partije za Trsšnjevku', 'za člana reonskog komiteta Partije za Trešnjevku'),
    ("kao'vrsdsednš", 'kao predsednik'), ('Minista stvu', 'Ministarstvu'), ('[V čete', 'IV čete'), ('Nemcija', 'Nemcima'),
    ('tehničkogzavoda', 'tehničkog zavoda'), ('u pomenutog»!', 'u pomenutom'), ('KP]', 'KPJ'), ('Leskovačko–Vranjanski', 'leskovačko-vranjanski'),
    ('Crna Gora. aprila', 'Crna Gora. Aprila'), ('komandant voda', 'komandir voda'), ('stvranoeti', 'stvarnosti'), ('nodvrgla', 'podvrgla'),
    ('marskizma–lsnjinizma', 'marksizma-lenjinizma'), ('bio je 30 godina na robiji', 'bio je tri godine na robiji'), ('nedićeveke', 'nedićevske'),
    ('zasede.“', 'zasede.'), ('eseističko—kritičarskih', 'eseističko-kritičarskih'), ('Kal je', 'Kad je'), ('Kal bi', 'Kad bi'),
    ('kal je', 'kad je'), ("'Buja", 'Đuja'), ("'Berka", 'Kćerka'), ('raarodni', 'narodni'), ('antifašist a', 'antifašista'),
    ('geieral—iotiukovnik', 'general-potpukovnik'), ('general — lajtnant', 'general-lajtnant'), ('revolucioiar', 'revolucionar'),
    ('robnjao', 'robijao'), ('NOB-i. }', 'NOB-u.'), ('vodonnsgaž; latsrski', 'vodoinstalaterski'), ('uredioknjigu', 'uredio knjigu'),
    ('organizovnaju', 'organizovanju'), ('narodnih heroj', 'narodni heroj'), ('irišao', 'prišao'), ('Brislu', 'Briselu'), ('a1937', 'a 1937'),
    ('P svetskog', 'Prvog svetskog'), ('G.Pug.', 'Grubišno Polje,'), ('uspešan je u raciji', 'uhapšen je u raciji'), ('osloboli', 'oslobodi'),
    ('Interancionalne', 'Internacionalne'), ('komadanta', 'komandanata'), ('komadant ', 'komandant '), ('Treševice', 'Trešnjevice'),
    ('S Milano ', 'S Milanom '), ('"ćupriji', 'Ćupriji'), ('Crno Goru', 'Crnu Goru'), ('srekretar', 'sekretar'), ('ia Psunju', 'na Psunju'),
    ('operativno zone', 'operativne zone'), ('istakla.u', 'istakla u'), ('Orašački savez', 'Orašački srez'), ('Lelo „Priče', 'Delo „Priče'),
    ('„Bosićevog “Pokošenog polja"', 'Ćosićevog „Pokošenog polja“'), ('Ponorca', 'Panorca'), ('"Đorđa', 'Đorđa'),
    ('Filozofski p Pravni', 'Filozofski i Pravni'), ('di136 rektor', 'direktor'), ('istaknut p ugledan', 'istaknut i ugledan'),
    ('zamenikkomanlanta', 'zamenik komandanta'), ('„Tekstilna a.D“, U', '„Tekstilna a. d.“ u'), ('"Bonović', 'Đonović'), ("'Bonović", 'Đonović'),
    (' Bonović', ' Đonović'), ('štampariJa-', 'štamparija.'), ('ali Ciganliji', 'Adi Ciganliji'), ('ali Ciganlija', 'Ada Ciganlija'),
    ('Jastrebačko odred', 'Jastrebački odred'), ('Prvogsvetskog', 'Prvog svetskog'), ('kov-tunističke', 'komunističke'),
    ('1941). godine', '1941. godine'), ('Kosmajca i Zapadu', 'Kosmajca i Zalada'), ('~ ljotićevce', ', ljotićevce'),
    ('Naučević – Nikolić', 'Muačević-Nikolić'), ('Muačević–Nikolić', 'Muačević-Nikolić'), ('Laučević', 'Muačević'), ('Maučević', 'Muačević'),
    ('Oštedržavne', 'Opštedržavne'), ('listoima', 'listovima'), ('BOTIČU', 'BOTIČ-u'), ('CKA skoj-a', 'CK SKOJ-a'), ('skoj-a', 'SKOJ-a'),
    ('XV! srpske', 'XVI srpske'), ('g hvata', 'ga hvata, '), ('Vll PK KPJ', 'VII RK KPJ'), ('Vll RK', 'VII RK'),
    ('Podgrmečko–jelašinačkog', 'Podgrmečko-jelašinačkog'), ('všpe mesta', 'više mesta'), ('Uldj–nštrija Tucovića', 'Dimitrija Tucovića'),
    ('prvpm', 'prvim'), ('sa beogradskom žandarima', 'sa beogradskim žandarima'), ('Sotšjalpstičke', 'Socijalističke'),
    ('(komunnta)', '(komunista)'), ('dibiziji', 'diviziji'), ('Mačvn', 'Mačvi'), ('parazitelog', 'parazitolog'), ('Podofici sku', 'podoficirsku'),
    ('podofici sku', 'podoficirsku'), ('19431945', '1943–1945'),
    ('studijama tehnike u Beogradu, t–gstaknuti', 'studijama tehnike u Beogradu, istaknuti'), ('t–gstaknuti', 'istaknuti'),
    ('7,2.1942', '7. 2. 1942'), ('đemo i mi', 'ćemo i mi'), ('Drluis', 'Drnišu'), ('Reonekog', 'Reonskog'), ('Golubpća', 'Golubića'),
    ('i PALA u', 'i pala u'), ('partijiski', 'partijski'), ('reona,.a', 'reona, a'), ('irosvećššju', 'prosvećenju'),
    ('čitavoj Banjici', 'čitavoj Baniji'), ('Majsvičke', 'Majevičke'), ('godinu Dana', 'godinu dana'), ('konzervatorium', 'konzervatorijum'),
    ('ilsgalne', 'ilegalne'), ('Gestapo–a', 'Gestapoa'), ('bio ranjavanj.', 'bio ranjavan.'), ('Omasku', 'Omsku'), ('NOV],', 'NOVJ,'),
    ('NOV]', 'NOVJ'), ('crnogorsksbrigade', 'crnogorske brigade'), ('politički komesarOficirske', 'politički komesar Oficirske'),
    ('Gimnzaiju', 'gimnaziju'), ('Kapitualcija', 'Kapitulacija'), ('Operativnog rukovodstvao', 'Operativnog rukovodstva'),
    ('rezlodnarednika', 'rezervnog podnarednika'), ('kumunistima', 'komunistima'), ('Milsts Jakšića', 'Mileta Jakšića'),
    ('Filozovski', 'Filozofski'), ('1941. godine 14 postaje', '1941. godine i postaje'), ('Gsografskom', 'Geografskom'), ('za· Zemun', 'za Zemun'),
    ('·Šredera', 'Šredera'), ('1942. _godine', '1942. godine'), ('eindikalnoj', 'sindikalnoj'), ('postajekomesar', 'postaje komesar'),
    ('brigadezb,', 'brigade, 36.'), ('zverskp', 'zverski'), ('agronompju', 'agronomiju'), ('PV I/I PVO', 'PV i PVO'),
    ('POL Šotijem', 'Pol Šotijem'), ("'me· kovac", 'mehaničar, kovač'), ('Revensdrih', 'Ravensbrik'), ('organizaštje', 'organizacije'),
    ('Bijelmne', 'Bijeljine'), ('Daču', 'Deču'), ('general·pukovnik', 'general-pukovnik'), ('Martinovcnma', 'Martinićima'),
    ('policijuu', 'policiju u'), ('prebačne', 'prebačen'), ('brobama', 'borbama'), ('randik', 'radnik'), ('zapršio', 'završio'),
    ('Hpudarns', 'II udarne'), ('Nerdinskoj', 'Nerađinskoj'), ('ZvornikTuzla', 'Zvornik–Tuzla'), ('Priključpo', 'Priključio'),
    ('Cigins čete', 'Cigine čete'), ('Prisgupa', 'Pristupa'), ('Surčiia', 'Surčina'), ('drugariiom', 'drugaricom'), ('radničkp', 'radnički'),
    ('[11 vojvođansku', 'III vojvođansku'), ('g1·1mnazije', 'gimnazije'), ('irg-tstupa', 'pristupa'), ('Rogožorskn', 'Rogožarski'),
    ('Ukrsjini', 'Ukrajini'), ('sepozivu', 'se pozivu'), ('zemljoradljom', 'zemljoradnjom'), ('Stoholmu', 'Stokholmu'), ('plani_ ni', 'planini'),
    ('istruktor je', 'instruktor je'), ("B'ijelića", 'Bijelića'), ('Ž.Klemansoa', 'Ž. Klemansoa'), ('19501963', '1950–1963'),
    ('organizošpnu', 'organizovanju'), ('Šreonu', 'I reonu'), ('SKOJ·a', 'SKOJ-a'), ('aprislkog', 'aprilskog'), ('Cekinu', 'Ceklinu'),
    ('CeklinskoRiječkoj', 'ceklinsko-riječkoj'), ('19411. godine', '1941. godine'), ('194Z', '1942'), ('Bslim', 'Belim'), ('škretar', 'sekretar'),
    ('Valkanskim', 'Balkanskim'), ('irvoborac', 'prvoborac'), ('učstvovao', 'učestvovao'), ('Železnpku', 'Železniku'),
    ('organizaciji] akcija', 'organizaciji akcija'), ('organizakšjom', 'organizacijom'), ('Pokrajninskog', 'Pokrajinskog'),
    ('Ž\'komunista"', '„Komunista“'), ("'Bakomo", '„Đakomo'), ('putopiss', 'putopisac'), ('dopsinikprve', 'dopisnik Prve'),
    ('objavljuje 11 prve', 'objavljuje prve'), ('Posledlji', 'Poslednji'), ('Zgošći BiH', 'Zgošći, BiH'), ('in, je', 'on je'),
    ('izvanrenim', 'izvanrednim'), ('zadružio', 'zadužio'), ('Štofari', 'štofari'), ('jajinčko', 'jajinačko'), ('steljana', 'streljana'),
    ('elektormehaničarskog', 'elektromehaničarskog'), ('rdila', 'radila'), ('Bogoslovske–učiteljskoj', 'bogoslovsko-učiteljskoj'),
    ('kantaktu', 'kontaktu'), ('Kazanace', 'Kazanci'), ('ineternacionalnih', 'internacionalnih'), ('Komieteta', 'Komiteta'), ('20).7', '20. 7'),
    ('Odap partijski', 'Odan partijski'), ('bežp', 'beži'), ('Froškogorski', 'Fruškogorski'), ('Speštjalps', 'Specijalne'),
    ('Mathauzep', 'Mauthauzen'), ('policja', 'policija'), ('beogrradskih', 'beogradskih'), ('Leien–ičkog', 'Lepeničkog'),
    ('_v Rači kragujevšpkoj', 'u Rači Kragujevačkoj'), ('Kolubija – univerzitet', 'Kolumbija-univerzitet'), ('(I? Bajron', '„Bajron'),
    ('kartoteks', 'kartoteke'), ('beog adskih', 'beogradskih'), ('Jankovgpevom', 'Jankovićevom'), ('Pašipom', 'Pašinom'), ('post0jao', 'postojao'),
    ('sek–· ciji', 'sekciji'), ('Jaji–tncnvš', 'Jajincima'), ('lrunggvsno–poliščkim organnzacijama', 'društveno-političkim organizacijama'),
    ('skojeskog', 'skojevskog'), ('todine', 'godine'), ('goidne', 'godine'),
    ('u rudnicima Blagojev kamen i Chbeth', 'u rudniku Blagojev kamen'), ('uhašpen', 'uhapšen'), ('pripovedat1koj', 'pripovedačkoj'),
    ('Mcđu', 'Među'), ('←Batković', 'Batković'), ('Glvni', 'Glavni'), ('Nuačević—Nikolić', 'Muačević-Nikolić'), ('pritvoreiičkog', 'pritvoreničkog'),
    ('snasao', 'spasao'), ('JAZU I Anubih', 'JAZU i ANUBiH'), ('poezia se', 'poezija se'), ('orginalnim', 'originalnim'),
    ('Zbogmnogih', 'Zbog mnogih'), ('H11 vojvođan', 'III vojvođan'), ('SSR–u', 'SSSR-u'), ('slpkarske', 'slikarske'), ('SIV—a', 'SIV-a'),
    ('pesničko lelo', 'pesničko delo'), ('piključuje', 'priključuje'), ('rad auhvaćen', 'rada uhvaćen'), ('Vet.3avoda', 'Vet. zavoda'),
    (' ·),', '),'), ('omšao', 'otišao'), ('heroJ', 'heroj'), ('Amnogo', 'Mnogo'), ('Kapslan', 'Kaplan'), ('sutdirao', 'studirao'),
    ('do.1941', 'do 1941'), ('Vladi HPC."', 'Vladi NRS.'), ('Trnbuna', 'Tribuna'), ('Federacijeobjavio', 'Federacije objavio'), ('jurpša', 'juriša'),
    ('gipe.', 'gine.'), ('(1915krojački', '(1915), krojački'), ('„„Đakomo', '„Đakomo'), ('ečnike', 'rečnike'), ('sindi← kata', 'sindikata'),
    ('nanodno', 'narodno'), ('8.91942', '8. 9. 1942'), ('posavljen', 'postavljen'), ('pravno—filozofske', 'pravno-filozofske'),
    ('general—potpukovnik', 'general-potpukovnik'), ('general–lajtant', 'general-lajtnant'), ('general–major', 'general-major'),
    ('general–potpukovnik', 'general-potpukovnik'), ('istakla.u', 'istakla u'), ('Filozofski  i', 'Filozofski i'),
    ('godine „ oteran', 'godine i oteran')]
START = {'290.1': '(1925'}
# entries that hold several people, each given his own, and those too garbled to mend by rule: typed
TEXTS = dict(line.split('|', 1) for line in """
136.7.1|RAKIĆ Milić – Mirko, Mića (Valjevo, 1912 – Jastrebac, februara 1943), grafički radnik, član KPJ od 1938, politički komesar Jastrebačkog odreda, godine 1939–41. sekretar partijske organizacije, potpisao peticiju protiv ondašnjih sindikata, zbog čega je proganjan od policije. Po okupaciji zemlje 1941. godine bio viša partijska veza za jedinicu grafičara, koju je vodio Radiša Timotić, jula meseca bio jedan od učesnika spasavanja Aleksandra Rankovića iz Vidinske bolnice, poginuo kao komesar odreda, februara 1943. godine na Jastrepcu. Narodni heroj.
29.6|BARUH Isidor, inženjer, narodni heroj (Beograd, 1911 – Drenička Gradina, 1941). U Beogradu je završio Tehnički fakultet 1938. godine. Radio je u Smederevskoj Palanci i u beogradskoj fabrici „Mikron“, odakle je otpušten zbog revolucionarnog rada. Prevodio je marksistička dela i sarađivao u izdavanju naprednih brošura. Godine 1940. osuđen je na osam meseci zatvora. Na početku ustanka bio je politički rukovodilac u Kosjeriću i u Crnogorskoj i Užičkoj partizanskoj četi. Poginuo je 29. 8. 1941. godine. Za narodnog heroja proglašen 1953. godine.
29.6.1|BARUH Bora, slikar (Beograd, 1911 – Jajinci, 1942). Pravni fakultet završio je u Beogradu, 1934. godine. Slikarstvo studirao u Parizu 1935–1938. godine. Uhapšen je 1938. i proteran u Jugoslaviju. Posle toga često hapšen i zlostavljan, a 1940. godine sproveden je u Bilećki logor. Pošto je kapitulirala Jugoslavija, odveden je u logor u Smederevu, odakle je pobegao u Šumadijski odred, zatim u Kosmajski. U oslobođenom Užicu radio je u propagandnom odeljenju. Uhvaćen je pri povratku iz Sandžaka. Streljan je u Jajincima 7. 7. 1942. godine. Kao slikar je raznovrstan, najviše je slikao pejzaže i mrtvu prirodu. Izlagao je u Parizu, Londonu, Beogradu i Zagrebu.
29.6.2|BARUH Josif – Jože, profesor (Beograd, 1913 – Užice, 1941). Završio je Filozofski fakultet u Beogradu 1938. godine. Prvi put je uhapšen 1936. godine posle krvavih demonstracija na fakultetu. Od tada je do svoje smrti hapšen dvadeset puta. Bio je istaknuti partijski radnik. Godine 1939. zaposlio se kao profesor filozofije u Petrovcu na Mlavi. Od 1941. godine radio je ilegalno u Bajinoj Bašti, gde je formirao četu u kojoj je vršio dužnost političkog komesara. Ta je četa kasnije nosila ime „Jože Baruha“. Umro je u Užicu, podlegavši ranama koje je zadobio u borbi kod Bajine Bašte.
31.2|KOVAČ Konstantin – Kokan, metalostrugar (Višegrad, 1924 – Banjica, 11. 4. 1942). Radio je u fabrici „Mikron“ u Beogradu. Aktivno je učestvovao u revolucionarnom pokretu u okupiranom Beogradu. Policija ga je pustila posle petnaest dana mučenja. Ponovo je uhapšen 5. 4. 1942. godine. Streljan je na Banjici. – Porodica Kovač je iz Hercegovine: Milan Kovač, otac poginule braće, tražeći posao došao je u Beograd; posle rata radio je u prodavnici duvana u Cetinjskoj ulici.
31.2.1|KOVAČ Dobrivoje (Beograd, 1926 – Orašac, 1943). Odlazi u partizane 1942. godine. Bio je politički komesar omladinske čete Šumadijskog odreda.
31.2.2|KOVAČ Vasilije, metalostrugar (Sarajevo, 28. 9. 1921 – Beograd, 1944). Stupio je u partizane avgusta 1944. godine u XXI srpsku diviziju, prateća četa štaba divizije. Umro je u Beogradu 23. 11. 1944. godine od zadobijenih rana.
31.4|MARINKOVIĆ Miroslav i Andrija, borci 3. kragujevačkog partizanskog bataljona 1. proleterske brigade. Miroslav je poginuo na Zlatiboru 30. novembra 1941. godine. Oba su rođena u Beogradu.
31.4.1|MARINKOVIĆ Miroslav i Andrija, borci 3. kragujevačkog partizanskog bataljona 1. proleterske brigade. Andrija je poginuo na reci Pivi (Crna Gora) u petoj neprijateljskoj ofanzivi. Oba su rođena u Beogradu.
32.4.1|SRNIĆ Mihajlo – Mića. Pored Dragoslava Srnića, narodnog heroja, najstarijeg sina u porodici iz sela Draginje kod Šapca, u NOR-u su poginula još tri brata: Mihajlo-Mića, Momčilo-Miša i Dušan.
32.4.2|SRNIĆ Momčilo – Miša. Pored Dragoslava Srnića, narodnog heroja, najstarijeg sina u porodici iz sela Draginje kod Šapca, u NOR-u su poginula još tri brata: Mihajlo-Mića, Momčilo-Miša i Dušan.
32.4.3|SRNIĆ Dušan. Pored Dragoslava Srnića, narodnog heroja, najstarijeg sina u porodici iz sela Draginje kod Šapca, u NOR-u su poginula još tri brata: Mihajlo-Mića, Momčilo-Miša i Dušan.
32.5|TODOROVIĆ Nikola (1916 – Sutjeska, 1943), borac Prve sandžačke, a zatim Prve proleterske brigade. Poginuo je kao komesar bataljona.
32.5.1|TODOROVIĆ Aleksandar (1922–1942), borac Šumadijskog partizanskog odreda, a zatim I proleterske brigade; poginuo na dužnosti komandira čete.
32.5.2|TODOROVIĆ Stevan (1924–1942), borac Šumadijskog partizanskog odreda i I proleterske brigade; komandir voda.
33.2|BULAT Branko, ptt tehničar (Vrgin Most, 1918 – Jajinci, 1942). Radio u ilegalnom pokretu u okupiranom Beogradu. Učestvovao u više akcija; u atentatu na poznate beogradske ljotićevce Radu Panorca, kafedžiju, i doktora Velimira Danilovića, lekara, i na policijske agente Đorđa Kosmajca i Obrada Zalada. Učestvovao u otmici Ivanke Muačević-Nikolić iz pritvoreničkog odeljenja Specijalne policije Opštedržavne bolnice u Beogradu. U toku martovske provale 1942. godine uhapšen. Maja 1942. godine posle mučenja u zatvoru prebačen je u Banjički logor, odakle ga odvode i streljaju u Jajincima.
66.3|ALEKSIĆ Dragoljub (Gornji Jelovac, Bosna – Beograd, 16. 10. 1944), komandant IV bataljona V kozaračke brigade. Poginuo u borbi za Beograd, na Čukarici. Kad je smrtno ranjen, pritrčala mu je sestra Đuja Aleksić, takođe prvoborac, da mu previje rane, i ona je poginula pored njega.
66.3.1|ALEKSIĆ Đuja, prvoborac. Njen brat Dragoljub Aleksić iz Gornjeg Jelovca, komandant IV bataljona V kozaračke brigade, poginuo je u borbi za Beograd, na Čukarici, 16. 10. 1944. Kad je smrtno ranjen, pritrčala mu je da mu previje rane, i ona je poginula pored njega.
172.5|TRAJKOVIĆ Miroslav (Trstenik, 24. 5. 1916 – Beograd, 9. 5. 1942), apotekar iz Beograda, Kneza Pavla Prvog. Uhapšen od Gestapoa 1. 2. 1942. godine. Streljan u Beogradu 9. 5. 1942. – Porodica Trajković je od početka rata neobično radila za NOR u Beogradu. Apoteka Trajković (nalazila se na današnjem Trgu Republike) bila je tokom 1941. godine jedan od osnovnih centara za snabdevanje Užičke republike i partizanskih odreda u Srbiji lekovima i sanitetskim materijalom. Otkrivši veze snabdevanja, Gestapo je uhapsio vlasnike, Svetolika i sina mu Miroslava (člana SKOJ-a), a zatim i ostale članove porodice. Svi su stradali 9. maja 1942. godine u vozilu „dušegupka“ na putu za Jajince.
172.5.1|TRAJKOVIĆ Sloboda (Vrnjačka Banja, 27. 10. 1918 – Beograd, 9. 5. 1942), student filozofije, uhapšena od Gestapoa 7. 2. 1942. godine, streljana 9. 5. 1942. godine. – Porodica Trajković je od početka rata neobično radila za NOR u Beogradu. Njena apoteka snabdevala je 1941. godine Užičku republiku i partizanske odrede u Srbiji lekovima. U zasedu postavljenu u apoteci kurir Ive Lole Ribara ubacio je pismo za Slobodu, Lolinu verenicu. Uhapsili su je u Vrnjačkoj Banji. Svih pet članova porodice stradalo je 9. maja 1942. godine u vozilu „dušegupka“ na putu za Jajince.
172.5.2|TRAJKOVIĆ Vera (Trstenik, 6. 4. 1920 – Beograd, 9. 5. 1942), apotekar iz Beograda, uhapšena od Gestapoa 6. 2. 1942. godine, streljana u Beogradu 9. 5. 1942. godine. – Porodica Trajković je od početka rata neobično radila za NOR u Beogradu. Njena apoteka snabdevala je 1941. godine Užičku republiku i partizanske odrede u Srbiji lekovima i sanitetskim materijalom. Svih pet članova porodice stradalo je 9. maja 1942. godine u vozilu „dušegupka“ na putu za Jajince.
172.5.3|TRAJKOVIĆ Svetolik (Jagodina, 1881 – Banjica, 9. 5. 1942), apotekar. – Porodica Trajković je od početka rata neobično radila za NOR u Beogradu. Njena apoteka na današnjem Trgu Republike snabdevala je 1941. godine Užičku republiku i partizanske odrede u Srbiji lekovima i sanitetskim materijalom. Svih pet članova porodice stradalo je 9. maja 1942. godine u vozilu „dušegupka“ na putu za Jajince.
172.5.4|TRAJKOVIĆ Milena (Jagodina, 1891 – Banjica, 9. 5. 1942), domaćica. – Porodica Trajković je od početka rata neobično radila za NOR u Beogradu. Njena apoteka na današnjem Trgu Republike snabdevala je 1941. godine Užičku republiku i partizanske odrede u Srbiji lekovima i sanitetskim materijalom. Svih pet članova porodice stradalo je 9. maja 1942. godine u vozilu „dušegupka“ na putu za Jajince.
221.4|VUČETIĆ Milica – Mica Trepuša (Ježevica, Čačak, 1920–1942). Osnovnu školu završila je u Ježevici, a gimnaziju u Čačku. Po završetku učiteljske škole u Kragujevcu 1939. godine postaje član SKOJ-a i član KPJ. Godine 1941. postaje sekretar SK SKOJ-a za srez Trnavski. Član je OK KPJ i sekretar okružne konferencije SKOJ-a, a zatim postaje sekretar novoformiranog partijskog rukovodstva za srez Dragačevski. Da ne bi pala u ruke četnicima na putu Čačak–Gornji Milanovac, ispaljuje sebi metak u glavu. Za narodnog heroja proglašena je 1953. godine.
221.4.1|MASLEŠA Veselin (1906–1943), politički radnik i publicist iz Banja Luke. Postao član SKOJ-a; studirao prava u Zagrebu, zatim ekonomske, sociološke i političke nauke u Nemačkoj i Francuskoj; iz Pariza proteran zbog političkog rada. U NOB od 1941. godine na raznim političkim zadacima, na izdavanju „Borbe“, „Vojno-političkog pregleda“ i „Narodnog oslobođenja“; 1942. godine postao član Izvršnog odbora AVNOJ-a. Poginuo na Sutjesci. Narodni heroj.
256.4|VUKOVIĆ Anđelka. Sestre Vuković (Anđelka i Ljubica) su rođene u Bežaniji i u ratnom vihoru, kao mlade devojke, uključuju se u ilegalni rad. Kao skojevke zajedno i hrabro izvršavaju sve ilegalne zadatke. Prenosile su kurirske poruke, oružje i ostali ilegalni materijal. Anđelka Vuković je bila i član Odbora AFŽ-a u Bežaniji koji je formiran početkom 1943. godine. U jednoj provali bivaju uhapšene i odvedene u ustaški zatvor. Izdržale su sve strahote mučenja u zatvorima i logorima, a da pritom nisu odale ni jednog člana ilegalne organizacije. Ostale su negde u fašističkim mučilištima bez pomena mesta.
256.4.1|VUKOVIĆ Ljubica. Sestre Vuković (Anđelka i Ljubica) su rođene u Bežaniji i u ratnom vihoru, kao mlade devojke, uključuju se u ilegalni rad. Kao skojevke zajedno i hrabro izvršavaju sve ilegalne zadatke. Prenosile su kurirske poruke, oružje i ostali ilegalni materijal. U jednoj provali bivaju uhapšene i odvedene u ustaški zatvor. Izdržale su sve strahote mučenja u zatvorima i logorima, a da pritom nisu odale ni jednog člana ilegalne organizacije. Ostale su negde u fašističkim mučilištima bez pomena mesta.
261.2|ABAFI Branko (Zemun, 1923–1945), učenik srednje škole. Član SKOJ-a postao je pre rata. Zbog pripadnosti naprednom pokretu bio je isključen iz svih škola u državi. Tri puta je hapšen za vreme rata. Početkom 1943. godine odlazi u partizane u Srbiju. Poginuo je 1945. godine od četničke zasede kao komesar bataljona. – U njihovoj kući održano je savetovanje Sremskog komiteta SKOJ-a za Zemun 1941. godine.
261.2.1|ABAFI Janko (1925–1944), učenik srednje škole; bio je aktivni skojevac; početkom 1943. godine primljen je u članstvo KPJ. Za vreme V neprijateljske ofanzive umro je od tifusa u Bosni. U njihovoj kući održano je savetovanje Sremskog komiteta SKOJ-a za Zemun 1941. godine.
261.3|FOGL Silvester (1910–1942), radnik, rođen u Ruščuku, Bugarska, Zemunac, istaknuti partijski i sindikalni radnik, član KPJ, član SK KPJ u Zemunu. Otišao u partizane i poginuo na Jastrepcu 1942. godine.
261.3.1|FOGL Janko (1913–1943), metalac, mašinbravar, radio na šlepu na Dunavu. Član KPJ, ubijen kao partizan u Jasenovcu 1943. godine.
273.2|MILOVANOVIĆ Jelena (1925–1944) i Milena (1927–1944) pripadale su skojevskoj grupi u Zemunu. Još pre Drugog svetskog rata aktivno su radile u radničkom pokretu. U januaru 1944. godine uhapšene su i odvedene u logor u Staru Gradišku, gde su na zverski način ubijene.
273.2.1|MILOVANOVIĆ Milena (1927–1944) i Jelena (1925–1944) pripadale su skojevskoj grupi u Zemunu. Još pre Drugog svetskog rata aktivno su radile u radničkom pokretu. U januaru 1944. godine uhapšene su i odvedene u logor u Staru Gradišku, gde su na zverski način ubijene.
273.3|KUBUROVIĆ Jovanka (supruga Jakuba Kuburovića, 1920–1942), Vera (1922–1942), Nada (1924–1942). Sve tri su bile omladinski aktivisti. Iste 1942. godine u Jasenovcu su ubijene Jovanka i Vera.
273.3.1|KUBUROVIĆ Vera (1922–1942), Jovanka (supruga Jakuba Kuburovića, 1920–1942), Nada (1924–1942). Sve tri su bile omladinski aktivisti. Iste 1942. godine u Jasenovcu su ubijene Jovanka i Vera.
273.3.2|KUBUROVIĆ Nada (1924–1942), Jovanka (supruga Jakuba Kuburovića, 1920–1942), Vera (1922–1942). Sve tri su bile omladinski aktivisti. Nadu je kao člana reonskog rukovodstva SKOJ-a uhapsila ustaška policija, suđeno joj je u Zagrebu i u Zagrebu je i streljana. Iste 1942. godine u Jasenovcu su ubijene i njene dve sestre Jovanka i Vera.
278.2|BURGER Oto i Đurđa, zemunski revolucionari. Doselili su se pre rata iz Zagreba. Oto je bio metalski radnik i sekretar partijske organizacije u Franctalu. Posle okupacije otišao je u partizane i poginuo prilikom povlačenja partizanske jedinice iz Srbije 1941. godine.
278.2.1|BURGER Đurđa i Oto, zemunski revolucionari. Doselili su se pre rata iz Zagreba. Oto je bio metalski radnik, a Đurđa tekstilna radnica. Đurđu su 1941. godine zaklali četnici kao bolničarku.
278.3|DEVALD Aleksandar – Šaca, Folksdojčer, rođen u Zemunu 1923. godine. Završio 4 razreda osnovne i 3 razreda zanatske škole. Član SKOJ-a od 1940. godine. Roditelji dugogodišnji aktivisti u radničkom pokretu u Zemunu. Aleksandar napušta Zemun i priključuje se Valjevskom partizanskom odredu. Kao ranjenika na lečenju u bataljonskoj bolnici, koja se nalazila u Miličinici, četnici ga zarobljavaju i ubijaju decembra 1941. godine.
278.3.1|DEVALD Toma, brat Aleksandra Devalda iz Zemuna, član SKOJ-a od 1939, a KPJ od 1941. godine. Nosilac „Spomenice 1941“. Roditelji su radili u partizanskoj krojačkoj radionici u Ogaru, gde su ih hitlerovci zarobili, i obešeni su na Sajmištu.
278.3.2|DEVALD Tereza, sestra Aleksandra Devalda iz Zemuna, hapšena i bila u logoru na Banjici, a posle je odvedena u logor Ravensbrik.
278.3.3|GALIB Đura, zemunski komunista i ilegalac, poginuo u Beogradu, u sukobu sa policijom 1943. godine.
284.1|NEŠTINAC Branko (1914–1943), osnovnu školu završio u Batajnici, gde je i rođen. Rad za NOP počeo je 1942. godine. Aktivno je radio u pokretu otpora, a 1943. streljan je u Zemunu kao politički krivac.
284.1.1|NEŠTINAC Đoka (1915–1942), zemljoradnik, osnovnu školu završio u Batajnici. Rad za NOP počeo je 1942. godine. Uhapšen i optužen i odveden u Vukovar, gde je i streljan.
284.1.2|NEŠTINAC Slavko (1921–1942), osnovnu školu završava u Batajnici. Rad za NOP počeo je 1941. godine. Uhapšen je od ustaša 1942, odveden u Vukovar i streljan kao politički krivac.
284.2|OBREŠKI Đoka (1918–1944), zemljoradnik. U blokadi Batajnice, 23. jula 1943. godine uhvaćen je i oteran u logor „Sajmište“, a kasnije je prebačen u logor smrti Aušvic, gde je 1944. godine ubijen.
284.2.1|OBREŠKI Žarko (1891–1943), radnik. Među prvima se uključuje u NOP; član partije postaje 1941. godine. U njegovoj kući održavani su sastanci sa aktivistima NOB. Izabran je za prvog predsednika narodne vlasti u mestu 1942. godine. Uhapšen je u blokadi Batajnice, odveden u logor Aušvic i streljan.
284.2.2|OBREŠKI Vladimir (1913–1943), opštinski službenik. U NOB se uključuje 1942. godine. Uhapšen je od policije u Zemunu, strašno mučen i ubijen na Dunavu – Goveđi brod.
284.3|RADIŠIĆ Momir (1924–1944), zemljoradnik. Kao aktivni saradnik NOB stupa u partizane 1943. godine i u borbama u Bosni gine.
284.3.1|RADIŠIĆ Dragoljub (1922–1945), zemljoradnik. Kao saradnik NOR stupa u partizane 1943. godine. U borbama protiv neprijatelja gine 1945. godine.
285.2|SAVIĆ Bora (1924–1943), elektroinstalater. Za NOR sarađuje odmah posle okupacije. Član SKOJ-a postao je 1942. godine; stupa u NOV 1942. u I sremski odred, Posavska četa, a kasnije u III vojvođansku brigadu. Poginuo je u napadu na Irig 1943. godine.
285.2.1|SAVIĆ Milorad (1925–1943). Prišao NOR-u 1942. godine, a u partizane je stupio 1943. godine. Poginuo je u Bosni u borbi protiv neprijatelja.
285.2.2|SAVIĆ Žika (1927–1944), zemljoradnik; rođen u Batajnici. U NOP stupa 1944. godine. Gine u borbama kod Pančeva.
285.2.3|SAVIĆ Aleksandar – Aca (1926–1944), radi za NOP od 1942; član SKOJ-a. U partizane stupa 1943. u I vojvođansku brigadu. U borbi s Nemcima i ustašama gine kod Tuzle.
285.2.4|SAVIĆ Stevan (1916–1944), radi za NOP kao kurir; gine u Novim Banovcima na dužnosti kurira.
285.3|SMILJANIĆ Ilija – Šandor (1923–1943), električar. Rukovodilac omladinske organizacije, član SKOJ-a od 1941. godine. Odlazi u NOV u Podunavski odred u 2. četu. Ističe se borbenošću u jednoj akciji na pruzi Platičevo–Klenak. U borbi sa ustašama gine, zajedno sa mlađim bratom Miloradom.
285.3.1|SMILJANIĆ Milorad – Golub (1925–1943), zajedno sa bratom Ilijom prilazi omladinskom pokretu; član SKOJ-a. Pristupio je NOB-u 1943. godine kao borac Posavskog partizanskog odreda. Maja 1943. godine primljen je za pomoćnika komesara 2. čete jurišnog bataljona I sremskog odreda. Na dužnosti pomoćnika političkog komesara gine na pruzi Platičevo–Klenak sa bratom Ilijom.
286.1|UZELAC Nikola (1923–1944), osnovnu školu završio je u Batajnici, gde je i rođen. NOP-u pristupa 1941. godine. U NOB odlazi 1944. godine. Poginuo na frontu.
286.1.1|UZELAC Radovan (1924–1944), zemljoradnik. Počeo je rad za NOP 1942. godine. Stupio u partizane 1943. godine. Uhvaćen i tučen do smrti.
291.1|KOLEŠAN Ivan – Iva, zvani Munja, trgovački pomoćnik. U NOB odlazi u leto 1943. godine na ratište u Bosnu. Februara 1945. godine teško je ranjen u borbi kod mesta Bolman, prenet je u bolnicu u mesto Buvas-Roža, gde je i umro od zadobijenih rana. Odlikovan medaljom za hrabrost kao potporučnik po činu. Bio borac 12. vojvođanske diverzantske brigade.
291.1.1|KOLEŠAN Branislav odlazi 1943. godine u NOP, nestaje – gine u vihoru rata u Bosni.
291.2|NIKOLIĆ Dimitrije i Krsta, rodom su iz Surčina. U partizane stupaju krajem 1942. godine. Kao hrabri i odvažni borci umiru od zadobijenih rana u VII ofanzivi u mestu Trnava 1944. godine.
291.2.1|NIKOLIĆ Krsta i Dimitrije, rodom su iz Surčina. U partizane stupaju krajem 1942. godine. Kao hrabri i odvažni borci umiru od zadobijenih rana u VII ofanzivi u mestu Trnava 1944. godine.
291.3|NOVAKOVIĆ Stanko (Surčin, 1925 – Kupinovo, 1943), učesnik rata od 1942. godine, gine u Kupinovu u borbi sa Nemcima.
291.3.1|NOVAKOVIĆ Ilija, rođen 1918. godine u Surčinu, zajedno sa bratom Stankom odlazi u partizane. 1942. godine na ratištu u Bosni.
291.3.2|NOVAKOVIĆ Pera, rođen u Surčinu 1923. godine, ustaše su ga zaklale u Petrovčiću 1943. godine.
291.4|PUHALOVIĆ Svetislav, rođen u Surčinu 1923. godine. U NOB odlazi 1941. godine, učestvuje u borbama u Boljevcima i okolnim mestima, iz Boljevaca odlazi u Bosnu i gine u borbi za Sarajevo.
291.4.1|PUHALOVIĆ Stevan, rođen 1925. godine, kao ranjenik odlazi u Italiju iz koje se nije vratio.
291.4.2|PUHALOVIĆ Žarko, Relja i Petar, braća od stričeva Svetislavu i Stevanu, kao borci NOR-a izginuli u Bosni.
291.4.3|PUHALOVIĆ Relja, Žarko i Petar, braća od stričeva Svetislavu i Stevanu, kao borci NOR-a izginuli u Bosni.
291.4.4|PUHALOVIĆ Petar, Žarko i Relja, braća od stričeva Svetislavu i Stevanu, kao borci NOR-a izginuli u Bosni.
296.1|MARIĆ Đura (1922–1944), rođen u Krnjači, grafički radnik, član SKOJ-a, ilegalac, stupio u NOVJ 1944. godine i poginuo sa bratom Milanom na Sremskom frontu 1944. godine.
296.1.1|MARIĆ Milan (1920–1944), rođen u Krnjači, grafički radnik, član SKOJ-a, ilegalac, stupio u NOVJ 1944. godine i poginuo na Sremskom frontu.
296.1.2|SIMIĆ Đure Laza (1921–1943), stupio u NOV avgusta 1943. godine, poginuo u jesen iste godine u Sremu.
302.4|ŠKEROVIĆ Nikole Slobodan (Cetinje, 1913 – Beograd, 17. 7. 1941), student, član SKPJ, član rukovodstva SKOJ-a za Beograd, član privremenog rukovodstva SKOJ-a za Srbiju, formiranog februara 1934. godine. Uhapšen 27. juna kao član Pokrajinskog odbora Narodne pomoći, streljan u raciji 17. 7. 1941. godine.
302.4.1|ŠKEROVIĆ Ljubomir, maturant Beogradske gimnazije. Podlegao mučenju u zatvoru Gestapoa i Specijalne policije 1943. godine.
302.4.2|ŠKEROVIĆ Vladan, student medicine, poginuo na Sremskom frontu 1945. godine.
319.2|JELIĆ Dragiša (Vranić, Barajevo, 1921 – selo Jabuka, kod Goražda), metalski radnik, prvoborac, član KPJ od 1941. godine. Bio borac 6. beogradskog bataljona 1. proleterske brigade. Poginuo 10. 4. 1943. godine.
319.2.1|JELIĆ Milenko (Vranić, Barajevo, 1918 – Popratno, Foča, 1942), metalski radnik, prvoborac, član KPJ od 1941. godine. Poginuo 14. 2. 1942. godine kao borac 6. beogradskog bataljona 1. proleterske brigade.
319.3|LUKIĆ Pavle (1923–1944), saradnik i simpatizer NOP. Poginuo u borbi sa četnicima u Železniku 1944. godine. Na Zadružnom domu u Železniku postavljena je ploča braći Lukića.
319.3.1|LUKIĆ Petar (1925–1944), saradnik i simpatizer NOP. Poginuo u borbi sa četnicima 1944. godine. Na Zadružnom domu u Železniku postavljena je ploča braći Lukića.
319.4|MITROVIĆ Zoran (Železnik, 1911 – Železnik, 1942), pao kao žrtva fašističkog terora. Otpravnik vozova u Hrvatskoj.
319.4.1|MITROVIĆ Čedomir (Železnik, 1924 – Sremski front, 1945).
319.4.2|MITROVIĆ Tihomir (Železnik, 1926 – Sremski front, 1945).
322.8|STANKOVIĆ Sveta – Francuz, nosilac Partizanske spomenice. Posle 1941. godine žitelj Železnika, posle Drugog svetskog rata obavljao više važnijih poslova sve do Rezolucije Informbiroa. Umro je u Železniku.
322.8.1|BUŠA Toma (?–1944), saradnik i simpatizer NOP-a. Vlasnik mlina u Železniku. Poginuo u sukobu sa četnicima 1944. godine.
326.3|LENAD (Dragutina) Dragutin (1918 – Beograd, 1941), firmopisac, član KPJ, član VI RK KPJ, boravio u Beogradu, Vojvode Brane 10. Streljan 16. 9. 1941. godine. – Dragutin i Ljubomir, oba članovi I reonskog komiteta, učestvovali u više sabotaža u Beogradu, zapalili garažu Forda u Grobljanskoj ulici.
326.3.1|LENAD Dragutina Ljubomir (Segedin, 1913 – 1941), firmopisac, boravio u Beogradu, Vojvode Brane 10. Uhapšen od UGB 22. 9. 1941. godine, obešen u logoru od Gestapoa 1941. godine. – Dragutin i Ljubomir, oba članovi I reonskog komiteta, učestvovali u više sabotaža u Beogradu, zapalili garažu Forda u Grobljanskoj ulici.
339.2|BUKUMIROVIĆ-BOGDANOVIĆ Milića Jovanka (Šetonja, 1910 – Beograd, 11. 9. 1944), stručna učiteljica, član KPJ, izvidnica kuririma PK KPJ za Srbiju, streljana 11. 9. 1944. u Beogradu, u hodniku logora. Sestre Bukumirović su bile kurirke i na vezi Pokrajinskog komiteta KPJ za Srbiju. Sve sestre su uhapšene i upućene u logor, odakle je puštena samo Vidosava, a pred oslobođenje Beograda Ružica, dok je Srbijanka streljana, a Jovanka ubijena.
339.2.1|BUKUMIROVIĆ Milića Srbijanka (Šetonja, 20. 8. 1920 – Beograd, 1944), student, član KPJ, radila od 1942. godine u tehnici PK KPJ za Srbiju, streljana 7. 9. 1944. godine u Beogradu, na Jevrejskom groblju. Sestre Bukumirović su bile kurirke i na vezi Pokrajinskog komiteta KPJ za Srbiju.
339.2.2|BUKUMIROVIĆ Ružica. Sestre Bukumirović: Jovanka, Srbijanka, Ružica i Vidosava. Bile su kurirke i na vezi Pokrajinskog komiteta KPJ za Srbiju. Sve sestre su uhapšene i upućene u logor, odakle je puštena samo Vidosava, a pred oslobođenje Beograda Ružica.
339.2.3|BUKUMIROVIĆ Vidosava. Sestre Bukumirović: Jovanka, Srbijanka, Ružica i Vidosava. Bile su kurirke i na vezi Pokrajinskog komiteta KPJ za Srbiju. Sve sestre su uhapšene i upućene u logor, odakle je puštena samo Vidosava, a pred oslobođenje Beograda Ružica.
353.2|JEREMIĆ Mikivoj (Pranjani, 1917 – Beograd, 1943), bravar. Bio u logoru od 20. 7. 1942. godine, odveden od SS. Streljan 21. 3. 1943. godine u Beogradu.
353.2.1|JEREMIĆ Boža, učestvovao u organizovanju pokreta na Kosmaju 1941. godine. Bio u logoru na Banjici, streljan 9. 5. 1942. godine.
353.2.2|JEREMIĆ Božidar, telegrafista. Bio u logoru na Banjici od 1. 3. 1944, streljan 15. 6. 1944. godine.
357.1|DOBEŠ Ana, pripadnica ilegalnog pokreta u Beogradu. Za vreme okupacije (1941–44) radila je za NOP. Njena kuća u Ulici Stevana Prvovenčanog bila je jedan od punktova, odakle je neko vreme rukovođeno akcijama otpora u Beogradu. Ana i njen suprug Jovan uhapšeni su juna 1944. godine i streljani.
357.1.1|DOBEŠ Jovan, suprug Ane Dobeš, pripadnice ilegalnog pokreta u Beogradu. Njihova kuća u Ulici Stevana Prvovenčanog bila je jedan od punktova, odakle je neko vreme rukovođeno akcijama otpora u Beogradu. Uhapšeni su juna 1944. godine i streljani.
357.3|PARENTA Nenad (1913–1941), lekar, gimnaziju i Medicinski fakultet završava u Beogradu. Godine 1934. primljen je u SKOJ, a 1938. u KPJ. Sa grupom lekara izdaje knjigu „Narodno zdravlje u Sovjetskom Savezu“. 1940. izabran je za sekretara Reonskog komiteta KPJ. Po okupaciji sa roditeljima i tri sestre radi na pripremi za oružanu borbu. Radi na prihvatanju nekoliko stotina zarobljenih vojnika iz nemačkih logora. Organizuje izbavljenje Aleksandra Rankovića iz zatvorske bolnice u Vidinskoj ulici. Hapsi ga 1941. Specijalna policija, odvode ga na jedno od gubilišta, gde ga streljaju. Narodni heroj.
357.3.1|PARENTA Gordana, sestra Nenada Parente, lekara i narodnog heroja; član KPJ, uhapšena je 1943. godine, umire od zadobijenih rana.
357.3.2|PARENTA Olga, najstarija sestra Nenada Parente, lekara i narodnog heroja; uhapšena je 1943. i streljana na Banjici 1944. godine.
29.2|ADŽIJA Božidar, doktor pravnih nauka, narodni heroj (Drniš, Dalmacija, 1890 – Zagreb, 1941). Studirao je u Pragu. Od 1935. godine je član KPJ. Sarađivao je s mnogim naprednim listovima i časopisima („Pregled“, „Odjek“, „Ilegalni politički vjesnik“ itd.). Bio je dopisnik i raznih čeških, italijanskih i nemačkih listova; kao predsednik inicijativnog odbora Jedinstvene radničke stranke Hrvatske radio je na okupljanju naprednih opozicionih grupacija u Narodni front.
60.6|ILIĆ-OBRADOVIĆ Zora (Minesota, SAD, 23. 9. 1910 – Beograd, 11. 9. 1944), doktor prava, član KPJ, član III RK KPJ za Beograd, godine 1935. uhapšena u partijskoj provali, godine 1941. u osnivačkom odboru Zadruge mladih devojaka, član Uprave zadruge, član partijske organizacije Poreske uprave. Po okupaciji član partijske organizacije katastarskog odeljenja, godine 1942. posle martovske provale dobila je zadatak da okupi članstvo III reona, sekretar Sreskog komiteta KPJ za Kraljevo. Uhapšena u Kraljevu 1943. godine i streljana u logoru na Banjici 11. 9. 1944. godine.
142.6|POŠTIĆ Mirko (Perna, Hrvatska, 1913–1942), podoficir. Pokušao je 1936. godine da ode kao dobrovoljac u Španiju, zbog toga je osuđen od vojnog suda na 14 meseci zatvora. Kada su ustaše izvršile pokolj Srba u Poljanima 1941. godine, Poštić je na masovnom skupu pozvao narod na ustanak. Bio je komandir Radaljske čete, a zatim komandant Tušilovačkog bataljona. Za narodnog heroja proglašen je 1944. godine.
171.6|KRIŽANIĆ Petar – Pjer (Glina, 1890 – Beograd, 1962), slikar i grafičar, jedan od tvoraca savremene jugoslovenske karikature. Rođen u Glini kod Siska; završivši u Zagrebu Obrtnu školu, počeo studije na Privremenoj višoj školi za umjetnost i umjetni obrt, ali iz političkih razloga prekinuo; sarađivao u satiričnom listu „Koprive“; u Beogradu od 1922, a od 1923. godine u „Politici“; učestvovao je u osnivanju „Ježa“. Za vreme rata u Mostaru, od 1944. godine u NOB, umro je u Beogradu. Mape: Naše muke, Kuku Todore i Protiv fašizma.
199.2|FILIPOVIĆ Stjepan – Stevo (Opuzen, 1916 – Valjevo, 1942), politički radnik, rodom iz Opuzena, Hrvatska; od 1932. godine učio električarski i bravarski zanat u Kragujevcu; u revolucionarnom pokretu od 1937. godine; član KPJ od 1940; po zadatku Partije radio u Kragujevcu i Valjevu; borac Valjevskog odreda, komandir čete Tamnavsko-kolubarskog odreda i komandant bataljona. Zarobili su ga Nemci 24. 2. 1942. godine i posle 3 meseca, 22. maja obešen je u Valjevu; sa omčom oko vrata pozvao je narod Srbije u dalju borbu. Narodni heroj. Spomenik mu je podignut u Valjevu.
270.5|RIBARIĆ Nikola (Zemun, 1925 – Stara Gradiška, 1944). Završio je preciznu mehaniku u „Teleoptiku“ u Zemunu. Rukovodio je skojevskom organizacijom u preduzeću, zatim u aktivu kod Kule. Godine 1943. postao je član Gradskog komiteta SKOJ-a Zemuna. Učestvovao u brojnim akcijama protiv neprijatelja. Septembra meseca 1943. godine odveden je sa celom porodicom u logor na Sajmištu, interniran u Staru Gradišku, gde su ga ustaše ubile.
307.4|MIKIĆ Jovan – Spartak (1914–1944), asistent Ekonomsko-komercijalne visoke škole u Beogradu, publicist, član atletske reprezentacije Jugoslavije; jugoslovenski rekorder u troskoku (1936, Zagreb) i petoboju (1937, Pariz). Prvak Balkana u skoku uvis (1935, Istanbul) i troskoku (1937, Bukurešt). Poginuo oktobra 1944. godine pri oslobađanju Subotice kao komandant Subotičkog partizanskog odreda. Dela: Agrarna reforma i kolonizacija u severnim krajevima Jugoslavije i Ketleov srednji čovek.
265.4|ŠENER Josip (1898–1971), krojač, socijalista pre I svetskog rata; bio je delegat na osnivačkom kongresu KPJ 1919. godine. Između dva rata delovao kao član KPJ. U njegovoj kući bio je jedan od punktova za snabdevanje štrajkača aeronautičkih radnika. Nosilac „Spomenice 1941“. Hapšen i odveden na Sajmište 1944. godine, odakle je pušten. Porodica Šener živela je u Tošinom bunaru. Umro u Zemunu.
194.1|DUKIĆ Stevan (Rogoz, Gradište, 1921 – Zemun, 1942), radnik; radio je u Beogradu kao tekstilni radnik. Godine 1941. bio je član Reonskog komiteta, a zatim član OK za Beograd. Učestvovao u akcijama beogradskih ilegalaca, od PK KP za Srbiju upućen u Zemun, gde je postao sekretar Sreskog komiteta.
67.2.1|MAĐARČIĆ Josipa Đura (Živkovića Kosa, 1922 – Banjica, Beograd, 11. 8. 1942), metalski radnik, član KPJ, udarnik, učestvovao u atentatu na Kosmajca i Zalada. Pre rata prišao naprednom radničkom pokretu. Pitomac Privrednika. Godine 1941/42. postaje član SKOJ-a, zatim sekretar skojevskog aktiva i član partijske organizacije koju su vodili Dragi Dinić i Stevan Jovičić. Bio je član udarne grupe i učestvovao u više atentata. Odveden 9. 5. 1942. godine od UGB, streljan na Banjici 11. 8. 1942. godine.
72.5.1|OGULINAC Franjo – Seljo, obućar (Žabno, Sisak, 1904–1942). Zbog revolucionarnog rada više puta hapšen, a 1935. godine prelazi u ilegalnost, a zatim odlazi u SSSR. Iz SSSR-a 1936. godine odlazi u Španiju i bori se dve godine protiv fašizma. Posle propasti Španske Republike pobegao je iz logora u Francuskoj. Priključuje se partizanima na početku rata. Postao je operativni oficir Glavnog štaba NOV Hrvatske, a 1942. godine postavljen je za komandanta 2. operativne zone u Žumberku. Proglašen je za narodnog heroja 1945. godine.
118.6.1|MILOVANOVIĆ Miodrag – Lune (Užice, 1921–1944), đak, narodni heroj. U partizane je stupio 1941. godine. Istakavši se hrabrošću postao je komandant 2. proleterske brigade. Učestvovao u borbama na Livnu, Mostaru, Sutjesci i dr. Na 1. kongresu omladine izabran za člana CO USAOJ-a. Poginuo 1944. godine pri pokušaju prodora partizana u Srbiju.
218.1.1|ĐUROVIĆ Vasilije – Žarki (Grlić, Danilovgrad, 1920 – konc. logor Crveni krst, Niš, 1944), gimnazijalac. Avgusta 1941. godine učestvovao je u formiranju Topličkog odreda. Zbog hrabrosti i organizacionih sposobnosti postavljen prvo za komandira čete, zatim komandanta bataljona, komandanta odreda i komandanta 9. srpske brigade. Zarobljen je 19. maja u sukobu sa Nemcima na Niškoj čuki i streljan u koncentracionom logoru „Crveni krst“ kod Niša. Narodni heroj.
226.3.1|RADOVANOVIĆ Vladimir (Rečice kod Užica, 1903 – Prozor, 1943), zemljoradnik. Izučio je stolarski zanat. U jesen 1941. stupio u Užički partizanski odred. Ubrzo je postao vodnik. Istakao se kao bombaš i puškomitraljezac u borbama za Kupres, Jajce, Mrkonjić-Grad, Grahovo i Livno. U borbama za odbranu Prozora (1943) poginuo je kao proslavljeni bombaš. Za narodnog heroja proglašen je 1945. godine.
264.2.1|ROGULIĆ Ilija – Rajko (1911–1943), zanatlija. Radio u „Zmaju“ i „Ikarusu“ u Zemunu. Član KPJ od 1941. godine, kada je izabran za člana prvog Odbora narodnooslobodilačkog fronta za Zemun. Posle otkrivanja partijske ćelije, ustaše su otkrili i Rogulića. U proleće 1943. godine nedaleko od Živanče kod Boljevaca i Progara neprijatelj ga hvata i sprovodi u zatvor. Posle mučenja od ustaša streljan je 1943. godine u Zagrebu.
269.5.1|ŠUVAKOVIĆ Milica (Pakrac, 1911 – Bubanj kod Niša, 1942). Odrasla i živela u Zemunu. Predratni je komunista; bila je urednik lista „Žena danas“, koji je izlazio pod rukovodstvom partije. U njenom stanu nalazila se ilegalna štamparija. Učestvovala je u organizovanju ustanka u Srbiji. Uhvaćena u jednoj raciji u Nišu. Herojski se držala pred policijom. Streljana u Bubnju kod Niša 1942. godine.
278.1.1|KRNJEŠEVAC Sava (1921–1942), Slavko (1923–1942), rođeni u siromašnoj porodici, obojica su završili srednju školu. Jedan je bio privatni činovnik, a drugi zubarski tehničar. Posle okupacije prilaze oslobodilačkom pokretu i postaju skojevci. Njihova kuća bila je na raspolaganju zemunskim ilegalcima. Učestvovali su u akcijama sečenja bandera, pisanju parola i rasturanju letaka. Obojica su uhapšeni avgusta 1942. godine u velikoj provali, a ubrzo streljani u Sremskoj Mitrovici.
278.1.2|KRNJEŠEVAC Slavko (1923–1942), Sava (1921–1942), rođeni u siromašnoj porodici, obojica su završili srednju školu. Jedan je bio privatni činovnik, a drugi zubarski tehničar. Posle okupacije prilaze oslobodilačkom pokretu i postaju skojevci. Njihova kuća bila je na raspolaganju zemunskim ilegalcima. Učestvovali su u akcijama sečenja bandera, pisanju parola i rasturanju letaka. Obojica su uhapšeni avgusta 1942. godine u velikoj provali, a ubrzo streljani u Sremskoj Mitrovici.
285.1|RUKAVINA Ivana Ante (Žegar, Bihać, 1922 – Vijačani, kod Prnjavora, 4. 2. 1943), obućarski radnik. Član KPJ od septembra 1940. godine. U NOB stupio 1941. godine. Narodni heroj.
285.1.1|RUKAVINA Ivana Ivan (Otočac, Gospić, 26. 1. 1912), student medicine. Član KPJ od 1935. godine. U NOB stupio 1941. godine. General-pukovnik JNA. Narodni heroj.
286.5.1|DELNEGRA Ivan – Englez (1919–1943), mesar; rođen u Batajnici. Sarađuje sa NOR-om od 1941. godine; otišao je u partizane 1942. godine i kao borac NOR-a poginuo na Iriškom vencu.
319.5.1|RADOVIĆ Darinka, legendarna partizanska majka-jatak. Od 1942. godine zajedno sa ćerkama pružala u svom domu utočište partizanima. U noći 23. maja 1943. godine četnici su tražili od Darinke i njenih kćeri da im otkriju zemunicu. Da bi iznudili priznanje zaklali su mlađu ćerku, zatim i stariju, najzad i Darinku, ne iznudivši priznanje. Ovaj događaj obrađen je u literaturi o NOB-u i dramatizovan. Narodni heroj.
328.4.1|NAĐ Kosta (1911), general armije JNA; potiče iz siromašne vojvođanske porodice; zbog komunističke delatnosti u Zagrebu proganjan 1933–36. godine, uhapšen i osuđen na dve godine zatvora; po nalogu partije otišao u Španiju, gde je bio borac, vodnik, komandir čete i komandant bataljona; u NOV od 1941; bio je član Glavnog štaba BiH, komandant Operativnog štaba za Bosansku krajinu, komandant I bosanskog korpusa, komandant Glavnog štaba Vojvodine, komandant 3. armije. Narodni heroj.
""".strip().split('\n'))
ALSO: dict[str, list[str]] = {'326.3': ['Lenard'], '326.3.1': ['Lenard']}
# the father: as printed after the surname (nothing where the typed text has him), in the nominative
FATHERS = {
    '32.4': ('Nikole', 'Nikola'), '64.3': ('Pavla', 'Pavle'), '99.1': ('Andrije', 'Andrija'), '134.4': ('Rada', 'Rade'),
    '141.1': ('Veliše', 'Veliša'), '153.4': ('Ilije', 'Ilija'), '177.2': ('Milana', 'Milan'), '179.1': ('Ljubomira', 'Ljubomir'),
    '194.2': ('Jovana', 'Jovan'), '201.5': ('Petra', 'Petar'), '222.1': ('Veliše', 'Veliša'), '247.2': ('Nikole', 'Nikola'),
    '277.2': ('Jovana', 'Jovan'), '279.2': ('Nikole', 'Nikola'), '286.2': ('Bože', 'Boža'), '290.1': ('(Lazar)', 'Lazar'),
    '302.3': ('Boška', 'Boško'), '308.4': ('Konstantina', 'Konstantin'), '310.3': ('Budimira', 'Budimir'), '358.1': ('Save', 'Sava'),
    '360.2': ('Dušana', 'Dušan'), '361.4': ('Gojka', 'Gojko'), '361.5': ('Milutina', 'Milutin'), '296.1.2': ('', 'Đura'), '302.4': ('', 'Nikola'),
    '326.3': ('', 'Dragutin'), '326.3.1': ('', 'Dragutin'), '339.2': ('', 'Milić'), '339.2.1': ('', 'Milić'), '67.2.1': ('', 'Josip'),
    '285.1': ('', 'Ivan'), '285.1.1': ('', 'Ivan'), '31.2': ('', 'Milan'), '31.2.1': ('', 'Milan'), '31.2.2': ('', 'Milan'),
    '172.5': ('', 'Svetolik'), '172.5.1': ('', 'Svetolik'), '172.5.2': ('', 'Svetolik'), '32.4.1': ('', 'Nikola'), '32.4.2': ('', 'Nikola'),
    '32.4.3': ('', 'Nikola'), '339.2.2': ('', 'Milić'), '339.2.3': ('', 'Milić'), '302.4.1': ('', 'Nikola'), '302.4.2': ('', 'Nikola'),
    '158.2': ('', 'Jakov'),}
WOMEN_NAMES = set('''
Ana Anka Anđelka Bosa Božica Darinka Desa Dragica Draginja Emilija Fatima Gordana Jelena Jelisaveta Jovanka Julija
Leonita Leposava Ljubica Marija Marijana Mila Milanka Milena Milica Milka Nada Nadežda Natalija Olga Rada Radmila
Radojka Ruža Ružica Slavka Sloboda Slobodanka Sonja Spasenija Srbijanka Tereza Vera Vidosava Vukica Vukosava Zaga Zora
Zorka Đuja Đurđa Đurđelina
'''.split())
# Konstantin Kovač Kokan has two streets' entries
SAME = dict(x.split('=') for x in """
21.1=9209000090 21.4=9002001037 27.1=9004000010 28.1=9002000860 29.2=9213000001 29.3=9101000004 29.6.1=9025004736 31.2.2=9025006515 31.4=9025014312
31.4.1=9025014311 32.4.3=9025004644 32.5.2=9025006729 33.4=9004000021 33.5=9001000522 48.1=9085000044 50.3=9081000005 51.2=9002000854 53.5=9025006513
55.3=9213100019 60.1=9057000070 60.2=9057000210 61.1=9002000524 61.2=9004000019 62.6=9016002703 66.4=9001000211 69.2=9004000017 72.4=9001000930
72.5.1=9002000833 87.7=9002000614 90.1=9112000196 91.2=9002000995 118.3=9002001009 120.4=9002001124 121.1=9002000396 122.2=9001000150 125.5=9004000003
133.3=9001000850 133.4=9001000077 134.2=9002000578 135.1=9002000998 135.2=9002001074 137.5=9001000792 139.4=9004000018 141.3=9002001114 142.3=9002000921
142.4=9002000002 142.6=9001000857 143.1=9001001070 145.3=9002001091 148.1=9002000806 152.2=9081000008 152.4=9001000687 158.1=9209000534 158.2=9061000184
158.3=9213100025 159.4=9213000027 164.4=9001000780 166.4=9002000254 170.6=9001001029 176.2=9008000808 176.4=9002001240 177.3=9002000217 178.1=9001000536
190.2=9002001014 191.1=9001000866 191.2=9213000046 192.3=9001000966 192.5=9002000869 194.1=9002000269 194.2=9002000287 201.2=9001000824 211.3=9002001185
212.2=9004000028 219.1=9002000327 220.3=9057000094 220.4=9002001077 237.1=9002000775 237.2=9213000033 240.2=9001001157 240.3=9004000012 240.4=9004000001
249.2=9001000607 256.3=9004000009 256.5=9002001139 259.3=9002000938 260.1=9160000004 261.2.1=9025039310 265.3=9002000195 267.1=9025039394 268.1=9002001034
268.3=9004000014 268.4=9002000963 269.5=9001001101 270.3=9002000233 273.4=9001001032 273.5=9002000660 274.1=9001000411 276.1=9001000134 277.1=9213100016
277.3=9025039480 279.5=9027005497 280.1=9002000898 281.1=9002000039 281.2=9025039522 284.1.1=9025039180 284.1.2=9025039181 284.3=9025039203 285.1.1=9001000933
285.2=9025039214 285.2.3=9025039217 285.2.4=9025039216 285.3.1=9025039221 286.2=9027006494 286.3=9002000601 286.5=9025039666 286.5.1=9025039128
287.4=9002000890 287.5=9025039142 289.2=9025039134 289.3=9025039208 291.1=9025030910 291.1.1=9025030929 291.2=9025030925 291.3.1=9025030927 291.4=9025030934
291.4.1=9025030625 291.4.2=9025030933 291.4.3=9025030932 293.1=9025030912 299.2=9125000010 300.1=9002001165 300.3=9002000354 302.3=9035003571 302.4=9035015004
302.4.1=9035004726 304.1=9213000053 304.3=9057000175 304.5=9001000533 307.4=9025003424 309.2=9002000525 311.2=9213100023 316.2=9213100020 319.5.1=9001000898
320.1=9025034801 321.1=9002001060 324.4=9016002588 326.1=9002000442 326.4=9005001398 327.5=9002000902 328.2=9002000407 328.4.1=9001000731 331.2=9001000874
332.1=9004000015 340.1=9001000183 341.2=9002000500 346.3=9213000035 353.3=9001000786 357.2=9002000125 357.3=9057000139 357.4=9025003417 359.3=9002000122
359.4=9025005875 359.5=9025004297 360.6=9004000020 361.2=9213000003 361.3=9213000011 361.5=9213000047 104.1=9214031020
""".split())


def streets(book: dict) -> dict[str, str]:
    """{scan.n: the entry's text in Cyrillic}: a heading is a short line in capitals with a stroke, set at the margin"""
    out, cur = {}, None
    for p in sorted(map(int, book['pages'])):
        lines = book['pages'][str(p)]
        xs = sorted(w[1] for w in lines if len(w[0]) > 40)
        if not xs:
            continue
        body, n = xs[len(xs) // 2], 0
        for w in lines:
            t = w[0].strip()
            if w is lines[0] and len(t) < 45:        # the running head
                continue
            head = t.split('/')[0]
            up, low = sum(c.isupper() for c in head), sum(c.islower() for c in head)
            if '/' in t and up >= 4 and up > 2 * low and w[1] < body - 150:
                n += 1
                cur = f'{p}.{n}'
                out[cur] = t
            elif cur:
                joined = re.search(r'[а-яђјљњћџ][-–—~·]$', out[cur])
                out[cur] = re.sub(r'[-–—~·]$', '', out[cur]) + t if joined else out[cur] + ' ' + t
    return out


def mend(t: str) -> str:
    for a, b in RULES:
        t = re.sub(a, b, t)
    for a, b in SLIPS:
        t = t.replace(a, b)
    return re.sub(r'\s+', ' ', t).strip()


def cut(t: str, limit: int) -> str:
    """the text to the end of the sentence that passes limit"""
    t = END.split(t)[0]
    if len(t) <= limit + 80:
        return t
    for m in re.finditer(r'[.;](?= [A-ZČĆŽŠĐ„])', t):
        if m.start() >= limit and not re.search(r'\b(?:br|dr|sv|tzv|[A-ZČĆŽŠĐ]|\d+)$', t[:m.start()]):
            return t[:m.start()] + '.'
    return t


def day(d: str) -> str:
    return '. '.join(str(int(x)) for x in reversed(d.split('-'))) if '-' in d else d


def brackets(old: str, row: list[str]) -> str:
    """The book's brackets, "(Kuti, Nikšić, 1909-1943)", from the row; the year a survivor died in from the book"""
    born, born_in, died, died_in, how = row
    if how == '-':
        y = [x for x in re.findall(r'19[4-9]\d', old) if x != born[:4]]
        died = y[-1] if y else ''
        m = re.search(r'[–—-]\s*([A-ZČĆŽŠĐ][a-zčćžšđ]+(?: [A-ZČĆŽŠĐ][a-zčćžšđ]+)?)[, .]', old) if y else None
        died_in = m[1] if m else ''
    a, b = ', '.join(x for x in (born_in, day(born)) if x), ', '.join(x for x in (died_in, day(died)) if x)
    if a and b:
        return f'({a}–{b})' if not died_in and not (born_in and '-' in died) else f'({a} – {b})'
    return f'({a or "– " + b})' if a or b else ''


def life(key: str, row: list[str], raw: str) -> str:
    """The entry as the site shows it: the typed opening, then the book's text after the name"""
    last, given, nick = row[1:4]
    if key in TEXTS:
        return TEXTS[key]
    t = mend(V.read_cyr(raw).split('/', 1)[1])
    at = START.get(key)
    if at:
        i = t.find(at)
    else:
        m = re.search(r'[(,.:;]', t)
        i = m.start() if m else 0
        if t[i] in '.:;':
            t = t[:i] + ',' + t[i + 1:]
    rest = re.sub(rf'^[,–-]\s*(?:{"|".join(map(re.escape, filter(None, [nick, given, f"{given}-{nick}"])))})\s*(?=[(,–])', '', t[i:]).lstrip()
    m = re.search(r'\([^()]*(?:\([^()]*\)[^()]*)?\)+', rest[:230])
    if m and m.start() < 120 and re.search(r'\d{3}', m[0]):
        rest = rest[:m.start()] + brackets(m[0], row[4:]) + rest[m.end():]
        if rest[:1] not in '(,':
            rest = ' ' + rest
    open_ = ' '.join(filter(None, [last.upper(), FATHERS.get(key, ('', ''))[0], given])) + (f' – {nick}' if nick else '')
    return cut(re.sub(r' ([.,;])', r'\1', open_ + ('' if rest[0] in ',.' else ' ') + rest.strip()), HERO_LIMIT if row[0] == 'h' else LIMIT)


def main():
    V.corpus()
    book = load(f'{BOOK}.json')
    text = streets(book)
    out = []
    for row in ROWS.strip().split('\n'):
        key, kind, last, given, nick, born, born_in, died, died_in, how = row.split('|')
        scan, street, person = (key.split('.') + ['0'])[:3]
        words = life(key, row.split('|')[1:], text[f'{scan}.{street}'])
        e = {'soldier_id': f'{PREFIX}{int(scan):03d}{int(street):02d}{person}', 'name': f'{last} {given}' + (f', {nick}' if nick else ''),
             'last_name': last, 'also': ALSO.get(key, []), 'first_name': given, 'nick': nick, 'fathers_name': FATHERS.get(key, ('', ''))[1],
             'birth_year': born[:4], 'birth_date': born if len(born) == 10 else '', 'born_in': born_in,
             'death_year': died[:4], 'death_date': died if len(died) == 10 else '', 'death_place': died_in,
             'death_type': TYPES.get(how, ''), 'survived': how == '-', 'units': [], 'additional_info': words,
             'list': TITLE, 'book_title': TITLE, 'source_url': viewer_url(book, int(scan)), 'source_page': int(scan) - OFFSET}
        if given in WOMEN_NAMES:
            e['woman'] = True
        if key in SAME:
            e['same_as'] = SAME[key].split()
        if kind == 'h':
            e['hero'] = True
        elif kind == 'a':
            e['role'] = 'activist'
        elif kind == 'p':
            e['role'] = 'participant'
        elif kind == 'r':
            e['reference_only'] = 'unstated'
        out.append({k: v for k, v in e.items() if v not in ('', None, []) or k in ('fathers_name', 'nick', 'birth_year', 'born_in', 'also')})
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
