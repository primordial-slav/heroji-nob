"""
*Грабовица у Дробњаку и породице у њој* (Todor Janjić; Poreklo library, docs 00009740 and 00006845, two copies of one
book), a book across units. Its chapter on the war of 1941-1945 tells of every fighter of the village, by family (Janjić,
Janković, Lasica; book pp. 123-131), each named by the father: "Vojislav Šćepanov, pomagao NOP, bio borac Omladinskog
bataljona Durmitorskog partizanskog odreda ... Poginuo maja iste godine, na Večerinovcu kod Polja Kolašinskih." It closes:
"U NOR-u je ukupno učestvovalo 50 boraca, od kojih je 14 poginulo." Pp. 132-133 name the first village committee and the
SKOJ; p. 73 adds two Lasicas of families that had moved away, holders of the Partizanska spomenica 1941.

Typed here from the second copy's text (2026-12-14), in Latin letters, the scan's slips mended. The parser of 2026-11-21
read the first copy by its paragraphs: it missed the heading of the Lasicas (five stood under Janković) and ten
paragraphs, whose people ran into the entry before. The numbers of its 47 entries are kept; the others follow from 48.

Kinds: b a fighter; a an activist (the committee, the delegate to the ZAVNO, the SKOJ); p a participant: Marijan Janković
and his son Petrašin, shot by the Italians at Pljevlja, under the heading of those who took part.
Out, by the site's rules (deserters and those who went over to the enemy): Dragutin Đorđijev Janković (34 of the first
reading), who gave himself up to the Chetniks in May 1942 and joined their shock battalion; Savo Božov and Boško Boškov
Janković, who left their brigades in 1944 and hid to the end of the war. In: Momčilo Miletin (taken prisoner by the
Chetniks, half a year in their prison, then conscripted), Čedomir Miletin and Jovan Jankov (conscripted by them, came
back to us and fought), Radoš Jovanov and Milisav Đurkov (gone from one brigade, fought on in another).

Output: data-extraction/poreklo/grabovica-entries.json (IDs 9128 + the number of the row, six digits).
Usage: python data-extraction/parse_grabovica.py [--list]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from poreklo_text import load, viewer_url  # noqa: E402

BOOK, PREFIX = 'grabovica', '9128'
TITLE = 'Grabovica u Drobnjaku i porodice u njoj'
HEADS = {'Janjić': 'Iz porodice Janjić, učestvovali u NOB-u: ', 'Janković': 'Iz porodice Janković: ', 'Lasica': 'Iz porodice Lasica: '}

# number | scan, book page | kind | family, father, given name | units | death: kind, date, place | the book's words
ROWS = """
1|137,123|b|Janjić, Milan, Milovan||poginuo, 1941-12-01, Pljevlja|Milovan Milanov, predratni komunista od 1936, prvi sekretar organizacije KPJ u Drobnjaku, organizator julskog ustanka 1941, prvi komandant mjesta u oslobođenom Šavniku. Poginuo u Pljevaljskoj bici 1. decembra 1941. kao borac Crnogorskog združenog odreda.
2|137,123|b|Janjić, Jovan, Jevrem|Durmitorski odred|poginuo, 1942-04-16, Sinjajevina|Jevrem Jovanov, član KPJ od početka 1942, učesnik 13-tojulskog ustanka, u oslobođenju Šavnika i u Pljevaljskoj bici. Od početka 1942. godine borac Durmitorskog partizanskog odreda na sinjajevinskom sektoru. Poginuo 16. aprila 1942. na Sinjajevini.
3|137,123|b|Janjić, Milić, Danica|Durmitorski odred; 4. proleterska|poginuo, 1943-06, Zelengora|Danica Milićeva, grabovička „orleanka“, član SKOJ-a od ljeta 1941. Učesnica u 13-tojulskom ustanku, oslobođenju Šavnika i u Pljevaljskoj bici. Borac Durmitorskog odreda i Četvrte crnogorske proleterske brigade, od formiranja juna 1942. godine. Učestvovala je u svim borbama koje je ova brigada vodila. Poginula juna 1943. na Zelengori. Bila član KPJ od 1942. Vidoje Žarković ovako je opisao njenu pogibiju, prilikom njemačkog bombardovanja Mrežice: „Nekoliko koraka dalje pala je naša bolničarka dvadesetogodišnja Danica Janjić. … Krv je nemilice isticala, a hirurga u blizini nije bilo. Danica je na naše oči umrla.“
4|138,124|b|Janjić, Šćepan, Vojislav|Durmitorski odred|poginuo, 1942-05, Večerinovac, Polja Kolašinska|Vojislav Šćepanov, pomagao NOP, bio borac Omladinskog bataljona Durmitorskog partizanskog odreda od njegovog formiranja početkom aprila 1942. i bio hrabar borac. Poginuo maja iste godine, na Večerinovcu kod Polja Kolašinskih.
5|138,124|b|Janjić, Šćepan, Momir|Durmitorski odred; 6. crnogorska||Momir Šćepanov, učesnik u 13-tojulskom ustanku, u oslobođenju Šavnika i u Pljevaljskoj bici. Bio borac Bataljona „Vojvoda Momčilo“ u Istočnoj Bosni i na sinjajevinskom sektoru 1942. do povlačenja partizanskih snaga u Bosnu. Borac Šeste crnogorske brigade od njenog formiranja novembra 1943. Bio borac i četni rukovodilac. U NOR-u bio zamjenik komandira i komandir čete (str. 51).
6|138,124|a|Janjić, Milovan, Milan|||Milan Milovanov, učesnik balkanskih i Prvog svjetskog rata. U Drugom svjetskom ratu pripadao NOP-u sa čitavom porodicom. Tri sina i kćer bili u partizanskim jedinicama, a on bio odbornik u selu. Dva sina izgubio u NOR-u.
7|138,124|a|Janjić, Milosav, Mrdelja|||Mrdelja Milosavljev, učesnik dva svjetska rata. Solunski dobrovoljac. U Drugom svjetskom ratu sa svom porodicom pripadao NOP-u. Bio odbornik mjesnog NO odbora. Tri sina su mu bila u partizanskim jedinicama.
8|138,124|b|Janjić, Mrdelja, Milivoje|4. proleterska; 6. crnogorska; eskadrila||Milivoje Mrdeljin, učesnik u 13-tojulskom ustanku i u oslobođenju Žabljaka 20. jula 1941. i u Pljevaljskoj bici. Član SKOJ-a od ljeta 1941, a KPJ od 1943. godine. Za vrijeme četničke vladavine aktivno radio za NOP. Od septembra 1943. borac Četvrte proleterske brigade, a potom borac Šeste crnogorske brigade. Krajem novembra 1944. godine upućen u Ratno vazduhoplovstvo na dužnost komesara eskadrile.
9|138,124|b|Janjić, Milosav, Mijajlo|||Mijajlo Milosavljev, kao 60-godišnjak i borac u Balkanskom i Prvom svjetskom ratu učestvovao u oslobođenju Šavnika 22. jula 1941. Bio odbornik mjesnog NO odbora i aktivno pomagao NOP tokom čitavog rata.
10|139,125|b|Janjić, Mijajlo, Todor|Durmitorski odred; 7. crnogorska||Todor Mijajlov, član SKOJ-a od novembra 1941. godine, član KPJ od početka 1944. godine. Do polaska u partizanske jedinice aktivno radio i pomagao NOP. Od kraja septembra 1943. bio borac Posadne čete Komande mjesta u Šavniku, a odmah potom borac 2. bataljona Durmitorskog odreda. Od formiranja Sedme crnogorske omladinske brigade, krajem decembra 1943. godine, bio borac, politički delegat voda i komesar čete.
11|139,125|b|Janjić, Jovan, Boško|Durmitorski odred||Boško Jovanov, učesnik u 13-tojulskom ustanku u oslobođenju Šavnika. Bio borac u bataljonima Durmitorskog odreda u zimu 1942. u Sandžaku i na Sinjajevini, odakle je vraćen kući zbog iscrpljenosti. U toku četničke vladavine pomagao NOP. U drugoj polovini 1944. bio borac Durmitorskog odreda, a po njegovom rasformiranju radio pri Komandi mjesta u Šavniku.
12|139,125|b|Janjić, Novak, Joksim|Durmitorski odred; 6. crnogorska||Joksim Novakov, učesnik u 13-tojulskom ustanku, u oslobođenju Šavnika i u Pljevaljskoj bici. Bio borac bataljona „Vojvoda Momčilo“ u Istočnoj Bosni u zimu 1942. i borac Šeste crnogorske brigade i Primorske grupe od početka 1944. do završetka rata.
13|139,125|b|Janjić, Milan, Zorka|Durmitorski odred||Zorka Milanova, član SKOJ-a od kraja 1941. i borac Durmitorskog odreda na sinjajevinskom sektoru do povlačenja partizanskih snaga u Bosnu krajem maja 1942. U Petoj neprijateljskoj ofanzivi zarobljena na Sutjesci. U toku rata aktivno pomagala NOP.
14|139,125|b|Janjić, Jovan, Jovanka|Durmitorski odred||Jovanka Jovanova, član SKOJ-a od početka 1942. Bila borac Durmitorskog odreda na sinjajevinskom sektoru u proljeće 1942. do povlačenja partizanskih snaga u Bosnu krajem maja 1942. Tokom rata aktivno radila za NOP i pomagala borce u ilegali na terenu.
15|139,125|b|Janjić, Milovan, Milorad|||Milorad Milovanov, član SKOJ-a od kraja 1941. U toku rata za vrijeme četničke vladavine aktivno radio za NOP. Od početka oktobra 1943. godine borac Posadne čete pri Komandi mjesta u Šavniku i u terenskim jedinicama na terenu sreza šavničkog. Krajem rata i 1945. bio komandir milicije u Bijeloj kod Šavnika.
16|140,126|b|Janjić, Jovan, Ljubo|Durmitorski odred; 2. dalmatinska; 6. crnogorska||Ljubo Jovanov, član SKOJ-a od kraja 1943, a član KPJ od 1944. Od novembra 1943. bio kurir u štabu Durmitorskog odreda. U zimu 1944. upućen u popunu Druge dalmatinske brigade, koju je napustio i prešao u Šestu crnogorsku brigadu u ljeto 1944. Novembra 1944. teško ranjen kod Danilovgrada, RVI.
17|140,126|b|Janjić, Mrdelja, Dušan|||Dušan Mrdeljin, borac NOR-a, od kraja 1943. bio borac posadne čete u Šavniku i kurir u Sreskom NO odboru. Član SKOJ-a od 1943, a član KPJ od 1944. godine.
18|140,126|b|Janjić, Mrdelja, Radosav|7. crnogorska||Radosav Mrdeljin, član SKOJ-a od kraja 1943, a član KPJ od 1944. Bio borac Sedme crnogorske omladinske brigade od njenog formiranja do završetka rata. Aktivno pomogao NOP.
19|140,126|b|Janjić, Đurko, Dragić|Durmitorski odred||Dragić Đurkov, učesnik u 13-tojulskom ustanku i oslobođenju Šavnika 22. jula 1941. Učestvovao u Pljevaljskoj bici. U zimu 1942. bio borac u jedinicama Durmitorskog odreda. U toku rata aktivno pomagao NOP.
20|140,126|b|Janjić, Obrad, Filip|Durmitorski odred||Filip Obradov, učesnik u 13-tojulskom ustanku 1941, u oslobođenju Šavnika i u Pljevaljskoj bici 1. decembra 1941. Bio borac bataljona „Vojvoda Momčilo“ Durmitorskog odreda od početka januara do maja 1942. u Istočnoj Bosni. U toku NOR-a aktivno pomagao NOP. Bio odbornik seoskog NO odbora.
21|140,126|b|Janjić, Mijajlo, Janko|6. crnogorska||Janko Mijajlov, član SKOJ-a od jeseni 1943, borac u Posadnoj četi Komande mjesta u Šavniku. Aktivno radio za NOP. Od ljeta 1944. borac Šeste crnogorske brigade do novembra iste godine, kada je teško ranjen kod Danilovgrada, RVI.
22|140,126|b|Janjić, Živko, Radojica|Durmitorski odred; 9. crnogorska|poginuo, 1944-05, Kuči|Radojica Živkov, omladinac, borac Posadne čete komande mjesta u Žabljaku u proljeće 1943, kada je teško ranjen od bombardovanja. U jesen 1943. nalazio se u 2. bataljonu Durmitorskog odreda. Bio borac Devete crnogorske brigade od njenog formiranja 1. aprila 1944. do kraja maja iste godine, kada je hrabro poginuo štiteći povlačenje svoje jedinice u Kučima. U Monografiji 9. crnogorske brigade je zapisano da je grupa boraca, među kojima i Radojica Janjić, „hrabro se borila, zadržavala juriše neprijatelja, ne uzmičući ni koraka i poginuli služeći primjerom kako se treba boriti“.
23|141,127|b|Janjić, Živko, Milosava|Durmitorski odred||Milosava Živkova, član SKOJ-a od kraja 1941. Borac Durmitorskog odreda na sinjajevinskom sektoru od početka aprila do kraja maja 1942. Aktivno pomagala NOP.
24|141,127|b|Janjić, Simeun, Petko|Durmitorski odred||Petko Simeunov, učesnik u borbi za oslobođenje Šavnika jula 1941. i borac Durmitorskog odreda od početka septembra do polovine oktobra 1944, kada je odred rasformiran i vraćeni stariji ljudi na teren.
25|141,127|b|Janjić, Novak, Vaso|9. crnogorska||Vaso Novakov, odbornik mjesnog NO odbora od početka 1942. i borac Devete crnogorske brigade od ljeta 1944. do kraja rata. U prvom Mjesnom narodnooslobodilačkom odboru, januara 1942, predsjednik (str. 132).
26|141,127|b|Janjić, Luka, Miladin|Durmitorski odred||Miladin Lukin, aktivno sarađivao i pomagao NOP u toku čitavog rata, posebno u davanju hrane partizanskim borcima u ilegali za vrijeme četničke vladavine. Bio je delegat na Drugom zasijedanju ZAVNO-a Crne Gore, jula 1944. u Kolašinu. Borac Durmitorskog odreda od početka septembra do polovine oktobra 1944, kada je odred rasformiran i stariji ljudi vraćeni kućama.
27|141,127|b|Janjić, Šćepan, Vlajko|6. crnogorska||Vlajko Šćepanov, član SKOJ-a. Bio borac Šeste crnogorske brigade od ljeta 1944. do završetka rata. Teško ranjen kod Danilovgrada, novembra 1944. Ratni je vojni invalid.
28|141,127|b|Janjić, Miladin, Božidar|6. crnogorska|poginuo, 1944-11, Danilovgrad|Božidar Miladinov, omladinac, borac Šeste crnogorske brigade od ljeta 1944. do novembra iste godine, kada je poginuo kod Danilovgrada.
29|141,127|b|Janjić, Đurko, Milisav|7. crnogorska; 9. crnogorska||Milisav Đurkov, učesnik u Pljevaljskoj bici decembra 1941. Borac Sedme omladinske crnogorske brigade od decembra 1943. do kraja avgusta 1944, kada je nestao. Kasnije stupio u Devetu crnogorsku brigadu do završetka rata.
30|142,128|b|Janjić, Milan, Danilo||umro, 1945,|Danilo Milanov, član SKOJ-a, borac Dopunskog bataljona od jeseni 1944, razbolio se i umro u proljeće 1945. godine.
31|142,128|b|Janković, Mileta, Momčilo|Durmitorski odred|umro, 1990, Australija|Momčilo Miletin, učesnik 13-tojulskog ustanka u oslobođenju Šavnika i Pljevaljskoj bici. Od početka 1942. borac Durmitorskog odreda na sinjajevinskom sektoru, do polovine aprila iste godine, kada je u borbi sa četnicima zarobljen i sproveden u četnički zatvor u Kolašin, u kome je proveo oko pola godine. Bio je kandidat za člana Komunističke partije ili njen član. Po izlasku iz zatvora mobilisan u četnički jurišni bataljon Pavla Đurišića. Učestvovao je u bici na Neretvi i poslije njihovog razbijanja povlačio se do Kolašina, gdje je razoružan od Njemaca i interniran u Njemačku. Poslije Drugog svjetskog rata prešao u Englesku, a zatim u Australiju, gdje je umro 1990. godine.
32|142,128|b|Janković, Mileta, Čedomir|Durmitorski odred; 4. proleterska|poginuo, , Jadovnik|Čedomir Miletin, borac bataljona „Vojvoda Momčilo“ Durmitorskog odreda od početka 1942. do kraja maja iste godine. U jesen 1942. mobilisan od četnika u jurišni bataljon Pavla Đurišića. Poslije njihovog razbijanja na Neretvi razoružan u Kolašinu i interniran. Ubrzo je oslobođen kao maloljetan i došao kući. Početkom novembra 1943. godine stupio u Četvrtu proletersku brigadu, gdje je ispoljio veliku hrabrost. Poginuo na Jadovniku – Zapadna Srbija od njemačkog bombardovanja.
33|142,128|b|Janković, Božo, Milivoje||poginuo, 1941-12-01, Pljevlja|Milivoje Božov, kao aktivni narednik BJV pristupio NOP-u u ljeto 1941. Učestvovao u Pljevaljskoj bici 1. decembra 1941. godine. U borbi je pokazao izuzetnu hrabrost na teškom mitraljezu. U toj borbi je poginuo.
35|143,129|b|Janković, Staniša, Uroš|Durmitorski odred||Uroš Stanišin, bio borac Durmitorskog odreda u zimu 1942. na sinjajevinskom sektoru, do ranjavanja, kada je vraćen kući. Ranjen u zimu 1942. na Sinjajevini od četnika (str. 64).
36|143,129|b|Janković, Jovan, Radoš|8. crnogorska; 5. proleterska||Radoš Jovanov, bio borac Osme crnogorske brigade od njenog formiranja početkom februara 1944. do maja iste godine, kada je nestao, a zatim borac Pete proleterske brigade do ranjavanja. Ranjen na Taršu kod Danilovgrada 1944. od Njemaca (str. 64).
37|143,129|b|Janković, Malin, Maksim|||Maksim Malinov, bio je jedan od starijih boraca u Pljevaljskoj bici. Učesnik je balkanskih i Prvog svjetskog rata.
38|143,129|b|Janković, Maksim, Đana|Durmitorski odred||Đana Maksimova, bila borac Durmitorskog odreda na sinjajevinskom sektoru od početka aprila do kraja maja 1942. godine.
39|143,129|a|Janković, Marko, Milorad||umro, 1942,|Milorad Markov, član SKOJ-a od početka 1942. godine. Kao skojevac aktivno je radio i pomagao NOP. U zimu 1942. se razbolio i umro kao pripadnik NOP-a.
40|144,130|b|Janković, Filip, Vojin||poginuo, 1941-12-01, Pljevlja|Vojin Filipov, od ustaničkih dana 1941. bio aktivan saradnik NOP-a u Pljevljima. Poginuo u Pljevaljskoj bici 1. decembra 1941. godine.
41|144,130|p|Janković, Vidoje, Marijan||streljan, 1941-12, Pljevlja|Marijan Vidojev i njegov sin Petrašin strijeljani od Italijana u Pljevljima decembra 1941.
42|144,130|b|Janković, Neđeljko, Slavko||poginuo, , Južna Srbija|Slavko Neđeljkov, poginuo u južnoj Srbiji kao borac NOR-a.
43|144,130|a|Lasica, Dimitrije, Janko|||Janko Dimitrijev, u toku čitavog NOR-a aktivno pomagao pokret sa čitavom porodicom. Sarađivao sa partizanskim borcima u ilegali. Bio je delegat na Prvom i Drugom zasijedanju ZAVNO-a Crne Gore novembra 1943. i jula 1944. godine u Kolašinu.
44|144,130|b|Lasica, Janko, Jovan|Durmitorski odred; 4. proleterska; 5. proleterska||Jovan Jankov, član SKOJ-a od ljeta 1941. godine, član Komunističke partije od 1943. Učestvovao je u 13-julskom ustanku u oslobođenju Šavnika i Pljevaljskoj bici. Od početka 1942. godine bio je borac samostalne čete Durmitorskog odreda, koja je dejstvovala na području Pljevalja i Čajniča, a zatim na sinjajevinskom sektoru, do povlačenja partizanskih snaga za Bosnu. Vratio se na teren i jedno vrijeme bio u ilegali, a zatim se prijavio i legalizovao. U toku četničke vladavine aktivno radio za NOP. U zimu 1943. mobilisan u četnike. Prebjegao u proleterske brigade na Neretvi, u Četvrtu proletersku brigadu. Vratio se sa Sutjeske u Grabovicu, zbog iscrpljenosti. U septembru 1943. stupio u Posadnu četu Komande mjesta, zatim u 3. bataljon Durmitorskog odreda, koji je otišao u popunu Pete proleterske brigade u decembru 1943. godine, u kojoj je ostao do kraja rata, kao komandir čete. Odlikovan sa dva Ordena za hrabrost i Ordenom zasluga za narod (str. 76).
45|144,130|b|Lasica, Janko, Dušan|Durmitorski odred|poginuo, 1942, Polja Kolašinska|Dušan Jankov, član SKOJ-a od kraja 1941. godine. Od početka 1942. godine bio borac Durmitorskog odreda na sinjajevinskom sektoru. Početkom proljeća iste godine poginuo na Poljima Kolašinskim.
46|145,131|b|Lasica, Janko, Miljan|||Miljan Jankov, član SKOJ-a od kraja 1941. godine i sekretar omladinske organizacije u selu. U toku rata bio u Opštinskom rukovodstvu SKOJ-a i omladine i aktivno radio za NOP. Poslije povlačenja partizanskih snaga u Bosnu jedno vrijeme bio u ilegali, a kasnije se legalizovao. U ljeto 1944. godine bio je u terenskim jedinicama komesar posadne čete i milicije u Grahovu.
47|145,131|b|Lasica, Vilotije, Marijan|||Marijan Vilotijev, bio odbornik prvog Mjesnog NO u selu i aktivno pomagao NOP. Od kraja 1944. godine do završetka rata bio borac artiljerijske brigade Drugog udarnog korpusa.
48|141,127|b|Janjić, Milić, Ljubica|Durmitorski odred||Ljubica Milićeva, omladinka, borac Omladinskog bataljona Durmitorskog odreda u proljeće 1942. do povlačenja partizanskih jedinica u Bosnu. Kasnije je bila član SKOJ-a.
49|141,127|b|Janjić, Dragić, Gojko|2. proleterska|poginuo, 1944-09, Užička Požega|Gojko Dragićev, omladinac, borac Dopunskog bataljona i Druge proleterske brigade od ljeta 1944. do kraja septembra iste godine, kada je poginuo kod Užičke Požege.
50|142,128|b|Janković, Mileta, Jovan|2. proleterska|poginuo, 1944, Užička Požega|Jovan Miletin, stupio u Dopunski bataljon Drugog udarnog korpusa u ljeto 1944, a zatim u Drugu proletersku brigadu. Poginuo septembra ili oktobra 1944. kod Užičke Požege.
51|143,129|b|Janković, Jovo, Zajo|Durmitorski odred||Zajo Jovov, kratko vrijeme u jesen 1944. bio borac Durmitorskog odreda do njegovog reformiranja polovinom oktobra 1944.
52|144,130|p|Janković, Marijan, Petrašin||streljan, 1941-12, Pljevlja|Marijan Vidojev i njegov sin Petrašin strijeljani od Italijana u Pljevljima decembra 1941.
53|144,130|b|Janković, , Dragomir||poginuo, ,|Dragomir i Vukašin poginuli kao borci NOR-a.
54|144,130|b|Janković, , Vukašin||poginuo, ,|Dragomir i Vukašin poginuli kao borci NOR-a.
55|145,131|b|Lasica, Vilotije, Radovan|Durmitorski odred; 8. crnogorska|poginuo, 1944-05, Brodarevo|Radovan Vilotijev, član SKOJ-a od ljeta 1941, a početkom 1942. postao član Komunističke partije. Učesnik je u 13-tojulskom ustanku i u oslobođenju Šavnika 22. jula 1941. godine. Učestvovao u Pljevaljskoj bici, a od početka 1942. do kraja maja iste godine bio borac Durmitorskog odreda. Od početka februara 1944. bio borac Osme crnogorske brigade. Poginuo u maju iste godine kod Brodareva.
56|145,131|b|Lasica, Vilotije, Lazar|Durmitorski odred||Lazar Vilotijev, bio borac Durmitorskog odreda u zimu 1942. na sinjajevinskom sektoru. U jesen 1944. stupio u artiljerijsku brigadu Drugog udarnog korpusa do završetka rata.
57|83,73|b|Lasica, Mile, Dušan|||Dušan, sin Milov, nosilac je „Partizanske spomenice 1941“. Bio je kapetan u avijaciji. Hapšen je po liniji IB-a. Dušan Milov Lasica, ispod Ljubišnje, bio kapetan u vazduhoplovstvu i komandant avio-puka u Nišu (str. 76).
58|83,73|b|Lasica, Božo, Vasilije|||Njegov sin Vasilije nosilac je „Partizanske spomenice 1941“ i bio je major JNA. Hapšen je po liniji IB-a. Vasilije Božov, iz Jabučine kod Bijelog Polja, bio major JNA i na visokim vojnim funkcijama (str. 76).
59|146,132|a|Janković, , Vasilija|||U prvi Mjesni narodnooslobodilački odbor u Grabovici, obrazovan januara 1942. godine, izabrani su: Vaso Janjić, predsjednik, Milan i Mijajlo Janjić, Marijan Lasica i Vasilija Janković.
60|147,133|a|Janjić, , Simo|||Aktivnost omladinske organizacije: Početkom 1942. primljeni su u SKOJ: Janjić Jovanka i Simo, Janković Milorad, Krstinja i Milenka.
61|147,133|a|Janković, , Krstinja|||Aktivnost omladinske organizacije: Početkom 1942. primljeni su u SKOJ: Janjić Jovanka i Simo, Janković Milorad, Krstinja i Milenka.
62|147,133|a|Janković, , Milenka|||Aktivnost omladinske organizacije: Početkom 1942. primljeni su u SKOJ: Janjić Jovanka i Simo, Janković Milorad, Krstinja i Milenka.
"""
CODES = {'2. dalmatinska': 7, '7. crnogorska': 28, '8. crnogorska': 38, '2. proleterska': 39, '4. proleterska': 40,
         '5. proleterska': 41, '6. crnogorska': 106}   # the units on the site (the builder compares entries by the code)
BORN = {'Vasilije': 'Jabučina, Bijelo Polje', 'Dušan Mile': 'Ljubišnja, Pljevlja'}
# the same people in other books, read pair by pair (2026-12-14); those in a unit have references in corrections.json
SAME = {'000001': '9023005955', '000002': '9023005541', '000004': '9023005958',
        '000022': '9023005959', '000028': '9023005953', '000030': '9023005954',
        '000032': '9023005962', '000033': '9023005960', '000040': '9023005961',
        '000041': '9035011808', '000045': '9023005963', '000049': '9023005952',
        '000050': '9023005818', '000052': '9035011806 9023005235'}


def main():
    book = load(f'{BOOK}.json')
    out = []
    for row in ROWS.strip().split('\n'):
        no, at, kind, name, units, death, text = row.split('|')
        no = int(no)
        scan, page = map(int, at.split(','))
        last, father, given = [x.strip() for x in name.split(',')]
        typ, day, place = ([x.strip() for x in death.split(',', 2)] + ['', '', ''])[:3] if death else ('', '', '')
        e = {'soldier_id': f'{PREFIX}{no:06d}', 'name': ' '.join(x for x in (last, father, given) if x), 'last_name': last,
             'also': [], 'first_name': given, 'nick': '', 'fathers_name': father, 'birth_year': '',
             'born_in': BORN.get(f'{given} {father}', BORN.get(given, 'Grabovica, Šavnik')),
             'death_year': day[:4], 'survived': not typ and kind == 'b',
             'units': sorted(CODES[u.strip()] for u in units.split(';') if u.strip() in CODES),
             'additional_info': (HEADS[last] if 137 <= scan <= 145 else '') + text, 'list': 'Grabovica u NOR-u 1941–1945.',
             'book_title': TITLE, 'source_url': viewer_url(book, scan), 'source_page': page}
        if len(day) > 4:
            e['death_date'] = day
        if typ:
            e['death_type'] = typ
        if place:
            e['death_place'] = place
        if kind != 'b':
            e['role'] = {'a': 'activist', 'p': 'participant'}[kind]
        if given in ('Danica', 'Zorka', 'Jovanka', 'Milosava', 'Ljubica', 'Đana', 'Vasilija', 'Krstinja', 'Milenka'):
            e['woman'] = True
        if e['soldier_id'][4:] in SAME:
            e['same_as'] = SAME[e['soldier_id'][4:]].split()
        out.append(e)
    assert len({e['soldier_id'] for e in out}) == len(out)
    (HERE / 'poreklo' / f'{BOOK}-entries.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    roles = [e.get('role', 'fighter') for e in out]
    print(len(out), 'entries', {r: roles.count(r) for r in sorted(set(roles))}, 'fallen', sum(bool(e.get('death_type')) for e in out))
    if '--list' in sys.argv:
        for e in out:
            print(e['soldier_id'][4:], e['name'], '|', e['born_in'], '|', '; '.join(e['units']), '|', e.get('death_type', ''),
                  e.get('death_date') or e['death_year'], e.get('death_place', ''))


if __name__ == '__main__':
    main()
