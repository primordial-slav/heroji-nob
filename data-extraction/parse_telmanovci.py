"""
The German partisan company "Ernest Telman" (Slavonia, August 1943 - November 1944), from Nail Redžić, Telmanovci, zapisi o
njemačkoj partizanskoj četi »Ernest Telman« (NIU Narodna armija, Beograd 1984; znaci.org 00001/127.pdf, the site's PDF
website/public/pdfs/telmanovci.pdf): the unit 173, and a book across units.

The company was formed on 15 August 1943 in Slatinski Drenovac by the staff of the 2. (later 6.) korpus of Slavonia's
Germans and of men who had left the Wehrmacht; it fought with the Podravski odred, the 18. slavonska and the 25. brodska
brigada, and was dissolved on 14 November 1944. More than a hundred passed through it and, the book says, one in ten
survived. The book prints no roll: it tells their story and names them as it goes, so each entry here is our short account
of one person in the book's words, typed with the page open (2026-12-14), boxed at the paragraph that names him (until that
evening at the name alone: the card showed four words of the story).

  list 1   the company's own people: fighters, commanders, nurses. Since the company has a page of its own (the user,
           2026-12-14) they are the unit's records (brigade code 173, 0173 + the place in the list: a row added later
           goes to the end), with the fields set here by hand (PARSER_FIELDS of the field extractor);
  list 2   their families and those of other units the book tells something of: entries of a book across units.

Out are those the book knows by a given name or a byname alone (Irma, Gerd, Kurt, Karlo, Franc, Cuncika), the corps'
commanders it only mentions, and the author's informants.

Who of list 2 is in another book of the site or in a unit, read by hand the same day, is in SAME and in the corrections; who
of the company is (the 1964 census knows Beta Štumberger's fate, which the author looked for in vain), in the corrections:
links to the records of the brigades they came from or went to, references of the books across units.

Output: website/public/ernst-telman-soldiers.json (list 1), then the pipeline for unit 173;
        data-extraction/znaci/telmanovci-entries.json (list 2; IDs 9212 + the list, three digits, and the place in it, three).
Usage: python data-extraction/parse_telmanovci.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pdfplumber  # noqa: E402
from _parser_scaffold import _record  # noqa: E402
from parse_boj_belokranjcev import Page, boxed  # noqa: E402

BOOK = 'telmanovci'
PDF = HERE.parent / 'website' / 'public' / 'pdfs' / f'{BOOK}.pdf'
OUT = HERE / 'znaci' / f'{BOOK}-entries.json'
PREFIX = '9212'
UNIT, UNIT_FILE = '0173', HERE.parent / 'website' / 'public' / 'ernst-telman-soldiers.json'
AROUND_LIST = 2
LIST = 'Uz njemačku partizansku četu „Ernest Telman“'

# page | the name as the page has it, where the box goes | surname, given name, byname | role | born: year, place |
# death: type, day or month or year, place | the account
# (the company's accounts: the duty, trade, people, party and platoon of each are in DUTIES)
COMPANY = """
10|Johan Ivan Muker|Muker, Johan, Deda||1889, Daruvar||prvi politički komesar čete, po godinama najstariji u njoj. Rođen 1889. godine u Daruvaru. U Beču je završio višu zanatsku školu i postao član Socijaldemokratske partije; hapšen dvadeset puta. U Osamnaestoj slavonskoj brigadi bio je komesar čete kad je pozvan na dogovor o formiranju njemačke čete. Krajem 1943. upućen u Glavni štab Hrvatske, gdje je postao politički komesar grupe avijatičara, s kojom je prešao u Italiju i Egipat.
10|Rudolf Vaupotiš|Vaupotiš, Rudolf, ||,||prvi komandir čete, od septembra 1943. zamjenik komandira. Teže ranjen 12. februara 1944. u selu Vrhovci Gradski i upućen u partizansku bolnicu, gdje je, izgleda, ostao do kraja rata. Prvih godina poslije rata bio je u Zagrebu na liječenju.
10|Jozef Kirhner|Kirhner, Jozef, ||,||prvi zamjenik komandira čete, zatim komandir prvog voda.
12|Adam Štajnbrikner|Štajnbrikner, Adam, Žan||,||zamjenik komesara i sekretar partijske ćelije čete, a od avgusta 1944. njen politički komesar do rasformiranja u novembru 1944. Preživio rat i ostao da živi u Slavoniji.
12|Johan Mašah|Mašah, Johan, ||,||komandir voda deset mjeseci, zatim komandir čete (1944). Poslije oslobođenja živio u Bedekovčini kraj Zagreba.
12|Jozef Tot|Tot, Jozef, ||,||politički delegat voda u prvoj komandi čete.
8|Andreas Somer|Somer, Andreas, ||,||stari borac, jedan od sedmorice koji su se u Štabu korpusa dogovorili o formiranju čete. O njemu se više ne zna.
8|Jozef Bot|Bot, Jozef, ||,||stari borac, jedan od sedmorice koji su se u Štabu korpusa dogovorili o formiranju čete. S Vaupotišem je vodio taktičke vježbe novih boraca.
8|Johan Flec|Flec, Johan, ||,||stari borac, jedan od sedmorice koji su se u Štabu korpusa dogovorili o formiranju čete.
8|Johan Kaucman|Kaucman, Johan, Ivan||,||iz Slavonskog Broda, jedan od sedmorice koji su se u Štabu korpusa dogovorili o formiranju čete. U partizanima od prve polovine 1943, radio u vojno-tehničkoj radionici na Papuku. Otac Ota i Ervina Kaucmana, koji su obojica bili komesari čete.
30|Oto je u predratnim|Kaucman, Oto, ||, Slavonski Brod|poginuo, 1943-11-28, Novi Miljevci, Podravska Slatina|politički komesar čete. Metalostrugar u tvornici vagona u Slavonskom Brodu, sindikalista i skojevac. U partizane otišao početkom marta 1943, u Osamnaestu brigadu, gdje je bio politički delegat voda i sekretar bataljonskog biroa SKOJ-a. Poginuo 28. novembra 1943. u borbi s tenkovima kod ceste Našice – Podravska Slatina: poveo je veći dio čete preko Vojlovice i ostao na njenoj obali da ga štiti. Imao je dvadeset godina.
44|Ervin Kaucman|Kaucman, Ervin, ||, Slavonski Brod|poginuo, 1944-02-12, Gradski Vrhovci, Slavonska Požega|politički komesar čete poslije brata Ota. Mašinski tehničar, skojevac, radio u Zagrebu. U partizanima od 1943. Poginuo 12. februara 1944. u selu Vrhovci Gradski, kad je granata pogodila kuću u kojoj je bila komanda čete.
12|Emilija|Majer, Emilija, Ema||, Sijekovac, Bosanski Brod|poginuo, 1943-11-28, Novi Miljevci, Podravska Slatina|bolničarka čete, pletilja, skojevka od 1939, zatim član KPJ. U partizane otišla u prvoj polovini 1943. i završila sanitetski kurs; bolničarka Prvog bataljona Diljskog odreda, istakla se u spasavanju ranjenih kod sela Sikirevaca. Poginula 28. novembra 1943. na cesti Našice – Podravska Slatina, u borbi s tenkovima, i sahranjena na seoskom groblju nedaleko od Donje Motičine.
18|Hilda Majer|Majer, Hilda, ||1924, Sijekovac, Bosanski Brod|poginuo, 1944, Grabarje|krojačica, skojevka, borac Diljskog odreda, zatim čete „Ernest Telman“. Poginula u ljeto 1944. nedaleko od sela Grabarja: izletjela je iz zaklona i iz stojećeg stava pucala na neprijateljskog mitraljesca, pozivajući drugove da udare jače. Imala je tek dvadeset godina.
18|Barica Bertreger|Bertreger, Barica, ||, Novi Sad||u četu „Ernest Telman“ došla sa sestrama Majer iz Diljskog odreda, avgusta 1943. O njoj se više ne zna.
13|Beta Štumberger|Štumberger, Beta, ||, Slavonski Brod||studentkinja filozofije iz Slavonskog Broda, sekretar skojevske grupe čete. S Ervinom Kaucmanom uređivala prve zidne novine. Pisac o njoj poslije novembra 1943. nije našao ni traga ni glasa.
17|Hans Ivan Pihler|Pihler, Hans, Ivan||, Nova Topola, Bosanska Gradiška|umro, 1981-04-06, Beograd|komandir čete od septembra 1943. do kraja januara 1944. Ugostiteljski radnik, živio u Prijedoru i Jajcu. Španski borac u bataljonu „Đuro Đaković“ 129. brigade, zatočen u logorima Girs i Verne u Francuskoj. Prije čete oficir za vezu štaba Drugog korpusa, kasnije u drugim slavonskim jedinicama i šef šifrantskog odjeljenja Treće armije, major. Poslije rata direktor hotela „Moskva“ u Beogradu, gdje je umro 6. aprila 1981.
21|Fridrih Jung|Jung, Fridrih, Fric||,||politički delegat voda, zatim politički komesar čete do avgusta 1944. Zidar i gimnazijalac iz Vukovara, član KPJ od 1938. Pozvan u Vermaht, stupio u partizane 3. februara 1943. u Moslavini, borac Druge moslavačke brigade. Poslije bolesti politički komesar Građevinske sekcije i Specijalne čete Papučko-krndijskog područja, pa u Okružnom NOO Našice.
25|Klausa Levea|Leve, Klaus, ||, Berlin||puškomitraljezac, od avgusta 1944. zamjenik komesara čete. Vojnik Vermahta, krajem septembra 1943. prebjegao u partizane iz Knina s Adamom Kenigom, pa iz Dalmacije upućen u četu. Prvi orden zaslužio u borbama za Podravsku Slatinu. Od novembra 1944. u Štabu Šestog korpusa, potporučnik. Vratio se u Berlin 1946. i bio deset godina u Staljinovim logorima, kasnije rehabilitovan. Redovno je dolazio na skupove boraca Brodske brigade.
25|Adama Keniga|Kenig, Adam, ||,|poginuo,,|pomoćnik puškomitraljesca, Nijemac iz Njemačke. U Vermahtu osuđen na deset godina teške tamnice jer je poljskom zarobljeniku pokušao dati parče hljeba, pa poslat u prve borbene linije. Krajem septembra 1943. prebjegao u partizane iz Knina s Klausom Leveom. Poginuo u četi „Ernest Telman“.
10|Jozef Markoč|Markoč, Jozef, ||, Crnac, Donji Miholjac||poljoprivrednik iz sela Crnca. U partizane otišao u ljeto 1943. s grupom svojih seljana i bio u Podravskom odredu. S lakoćom je iznosio ranjenike, i bez nosila. Ranjen 18. decembra 1943. u napadu na Gorjane: sam je previo ranu i ostao u borbi.
9|Johan Andelfinger|Andelfinger, Johan, ||, Orahovica||politički komesar čete u proljeće 1944. Radnik ciglane iz Slavonske Orahovice, član Partije, prvoborac i jedan od organizatora ustanka u svom mjestu. Od 1941. ostavljen kao obavještajac, s bratom držao mlin i pilanu i slao hljeb partizanima; kad su ga ustaše sredinom jula 1942. došle uhapsiti, skočio je kroz prozor i otišao u NOV.
14|Antun Sulc|Šulc, Antun, ||,||u četu stupio sa šesnaest godina, sredinom oktobra 1943, kad su partizani razoružali njemački radni logor Josipovac-Kravice kod Osijeka. Poslije rata oficir JNA, živio u Zagrebu.
15|Đuro Kop|Kop, Đuro, ||,|poginuo, 1943-11-28, Novi Miljevci, Podravska Slatina|u četu stupio sredinom oktobra 1943. iz razoružanog njemačkog radnog logora Josipovac-Kravice. Poginuo 28. novembra 1943. kod ceste Našice – Podravska Slatina, sa sedamnaest godina.
15|Stjepan Špicer|Špicer, Stjepan, ||,||u četu stupio sredinom oktobra 1943. iz razoružanog njemačkog radnog logora Josipovac-Kravice.
15|Vlado Hibner|Hibner, Vlado, ||,||u četu stupio sredinom oktobra 1943. iz razoružanog njemačkog radnog logora Josipovac-Kravice.
15|Stevih|Stevih,, ||,||u četu stupio sredinom oktobra 1943. iz razoružanog njemačkog radnog logora Josipovac-Kravice. Ime mu nije utvrđeno.
26|Vilhelm Spicer|Špicer, Vilhelm, Vili||, Gorjani|poginuo, 1943-10, Mikleuš|poslije petnaest mjeseci u Vermahtu nije se vratio s odsustva, nego je posljednjeg dana avgusta 1943. otišao u partizane i donio puškomitraljez. Poginuo u drugoj polovini oktobra 1943, u ustaškoj zasjedi kod sela Mikleuša.
28|malom Mileru|Miler,, ||,|umro od rana, 1943-11-03, Hum Varoš|pomoćnik puškomitraljesca, zvali su ga mali Miler. Ranjen 1. novembra 1943. u borbi s ustašama kod pruge Podravska Slatina – Našice, raspršavajuće zrno raznijelo mu je koljeno. Umro poslije dva dana u Hum Varoši.
31|Rudolf Kaufman|Kaufman, Rudolf, ||, Osijek|poginuo, 1943-11, Ćeralije|radnik iz Osijeka, prije rata član URS-ovih sindikata. Mobilisan 1941. u Vermaht; iskoristio prvo odsustvo i otišao u partizane. Poginuo početkom novembra 1943. kod sela Ćeralije.
33|Branko Getliher|Getliher, Branko, ||, Sirač|poginuo, 1943-11-28, Novi Miljevci, Podravska Slatina|dvadesetogodišnjak iz Sirača, u četi oko mjesec dana. Poginuo 28. novembra 1943. s cijelim prvim odjeljenjem drugog voda, opkoljenim na livadi kraj ceste Našice – Podravska Slatina.
35|Hinko Šmid|Šmid, Hinko, ||, Slavonski Brod|poginuo, 1943-11-28, Novi Miljevci, Podravska Slatina|metalostrugar iz Slavonskog Broda, drug iz djetinjstva komesara Ota Kaucmana. Poginuo 28. novembra 1943. na obali rječice Vojlovice, u borbi s tenkovima.
36|Kata Vejnović|Vejnović, Kata, ||,|poginuo, 1943-11-28, Novi Miljevci, Podravska Slatina|poginula 28. novembra 1943. kod ceste Našice – Podravska Slatina, u borbi s tenkovima, i sahranjena s bolničarkom Emilijom Majer na seoskom groblju nedaleko od Donje Motičine.
36|Stjepan Tiler|Tiler, Stjepan, ||,|poginuo, 1943-11-28, Novi Miljevci, Podravska Slatina|bivši borac Diljskog odreda, pola godine ranije izbjegao ustaškoj kami. Poginuo 28. novembra 1943. kod ceste Našice – Podravska Slatina, u borbi s tenkovima.
38|Đuro Lasinger|Lasinger, Đuro, ||,||odličan strijelac: u napadu na Đakovo u decembru 1943. gađao je ulične sijalice da borci priđu u mraku. Kasnije u artiljerijskom divizionu Šestog korpusa.
38|Johan Šlarb|Šlarb, Johan, ||,|poginuo, 1943-12, Đakovo|jedan od najboljih strijelaca u četi. Poginuo sredinom decembra 1943. u napadu na Đakovo.
38|Vilhelm Jung|Jung, Vilhelm, ||,||politički delegat voda. Ranjen sredinom decembra 1943. u napadu na Đakovo i upućen u partizansku bolnicu na Papuku.
40|Marijan Augustinčić|Augustinčić, Marijan, ||, Koritna, Đakovo|poginuo, 1944-03, Lukavac, Podravska Slatina|u četu došao krajem decembra 1943. Poginuo u martu 1944. pred selom Lukavcem, u patroli koja je išla pred četom.
40|Pavle Delipura|Delipura, Pavle, ||,|poginuo, 1944-03, Lukavac, Podravska Slatina|Italijan porijeklom iz Tirola, najbolji izviđač čete, poznat po sluhu. U četu došao krajem decembra 1943. Poginuo u martu 1944. pred selom Lukavcem, na čelu patrole.
43|Stevo Petković|Petković, Stevo, ||,||komandir čete od kraja januara 1944, do tada zamjenik komandira čete u Osamnaestoj brigadi. Lakše ranjen 12. februara 1944. u selu Vrhovci Gradski. Poslije rata oficir JNA, živio u Beogradu.
43|Herman Štok|Štok, Herman, ||,|poginuo, 1944-02-12, Gradski Vrhovci, Slavonska Požega|politički delegat. Poginuo 12. februara 1944. u selu Vrhovci Gradski, od granate.
43|Ervin Kantazan|Kantazan, Ervin, ||, Bukovica, Podravska Slatina|poginuo, 1944-02-12, Gradski Vrhovci, Slavonska Požega|iz sela Bukovice. Poginuo 12. februara 1944. u selu Vrhovci Gradski, od granate.
43|Tavrih|Tavrih,, ||, Ugljevik|poginuo, 1944-02-12, Gradski Vrhovci, Slavonska Požega|borac iz sela Ugljevika, ime mu nije poznato. Poginuo 12. februara 1944. u selu Vrhovci Gradski, od granate.
43|Šulc|Šulc,, ||, Ugljevik|poginuo, 1944-02-12, Gradski Vrhovci, Slavonska Požega|borac iz sela Ugljevika, ime mu nije poznato. Poginuo 12. februara 1944. u selu Vrhovci Gradski, od granate.
43|Stjepan Tot|Tot, Stjepan, ||, Dobrović, Podravska Slatina|poginuo, 1944-02-12, Gradski Vrhovci, Slavonska Požega|Mađar iz sela Dobrovića. Poginuo 12. februara 1944. u selu Vrhovci Gradski, od granate.
43|Svetozar Đurišić|Đurišić, Svetozar, ||,|poginuo, 1944-02-12, Gradski Vrhovci, Slavonska Požega|poginuo 12. februara 1944. u selu Vrhovci Gradski, od granate.
43|Mile Jovanović|Jovanović, Mile, ||, Donja Bukovica, Podravska Slatina||iz sela Donje Bukovice. Lakše ranjen 12. februara 1944. u selu Vrhovci Gradski.
44|Ante Magic|Magić, Ante, ||,||zamjenik komesara čete, od članova komande jedini nepovrijeđen u selu Vrhovci Gradski 12. februara 1944.
50|Vaso Vukmanović|Vukmanović, Vaso, ||,||u proljeće 1944. s komesarom Johanom Andelfingerom vodio četu „Ernest Telman“.
51|Blagoje Zabrdac|Zabrdac, Blagoje, ||,||komandir drugog voda čete u borbama za Podravsku Slatinu, aprila 1944. Poslije rata oficir JNA, živio u Beogradu.
60|Miler Stjepan|Miler, Stjepan, ||,||iz Ratne dopisne službe Našice–Valpovo, krajem juna 1944. upućen u četu „Ernest Telman“.
60|Ringel Frantu|Ringel, Franta, ||,||iz Ratne dopisne službe Našice–Valpovo, krajem juna 1944. upućen u četu „Ernest Telman“.
73|Georg Volk|Volk, Georg, ||,||pisac je o njemu znao samo ime.
73|Supek|Supek,, ||,||pisac je o njemu znao samo prezime.
73|Seltshofer|Seltshofer,, ||,||pisac je o njemu znao samo prezime.
73|Gertruda|Hartman, Gertruda, ||,||poslije rata se s Francom Hartmanom odselila u Austriju.
73|Franc Hartman|Hartman, Franc, ||,||poslije rata se s Gertrudom Hartman odselio u Austriju.
73|Vilhelmu Mileru|Miler, Vilhelm, ||,||desetar u prvim danima čete.
73|Hajnrihu Šmitu|Šmit, Hajnrih, ||,||desetar u prvim danima čete.
74|Švajger|Švajger,, ||, Kutjevo||iz Kutjeva. Zna se samo da je preživio rat.
74|Tiler|Tiler,, ||, Kutjevo||iz Kutjeva. Zna se samo da je preživio rat.
"""
AROUND = """
46|Helena Kaucman|Kaucman, Helena, ||,||iz Slavonskog Broda, partizanska bolničarka na Psunju od prve polovine 1943. Majka Ota i Ervina Kaucmana, komesara čete „Ernest Telman“; o njima je napisala pjesmu.
67|Adela Majer|Majer, Adela, ||,||iz Slavonskog Broda i Sijekovca kod Bosanskog Broda, u pokretu od 1937, u partizanima od prve polovine 1943. Radila u partizanskoj krojačkoj radionici na Papuku i šila po deset košulja na dan. Majka Emilije i Hilde Majer. Jedina iz porodice preživjela rat i ostala u Sijekovcu do smrti.
64|Samuel Majer|Majer, Samuel, |activist|, Ilijaš, Sarajevo|ubijen, 1942-02-05, Jasenovac|mašinbravar u tvornici vagona u Slavonskom Brodu, sindikalni povjerenik i organizator štrajka 1922, delegat na Četvrtom kongresu KPJ u Drezdenu 1928. Deset godina robije u Lepoglavi i Sremskoj Mitrovici. Uhapšen u Slavonskom Brodu 23. decembra 1941, ubijen u logoru Jasenovac 5. februara 1942. Otac Emilije i Hilde Majer.
11|Najstariji Ivan|Muker, Ivan, ||,|poginuo, 1942-03-12, Smederevska Palanka|najstariji sin Johana Mukera, prvog komesara čete „Ernest Telman“. Član KP od 1938, u ustanku od prvog dana. Poginuo na čelu Kosmajskog odreda 12. marta 1942. u Smederevskoj Palanci. Narodni heroj.
12|Avgust|Muker, Avgust, Gustika|activist|,|poginuo, 1942,|sin Johana Mukera, prvog komesara čete „Ernest Telman“, i brat narodnog heroja Ivana Mukera. Skojevac, djelovao u Zemunu pod imenom Gustika. Poginuo nekoliko mjeseci poslije brata, 1942; pravo ime mu neprijatelj nikad nije saznao.
20|Lujza Pihler|Pihler, Lujza, Borka Demić||,||sestra Hansa Pihlera, komandira čete „Ernest Telman“. Borila se u Španiji, zatim u partizanima u Jugoslaviji. Kraj rata dočekala u Beogradu kao major Jugoslovenske armije.
9|Franjom|Andelfinger, Franjo, |activist|,||iz Slavonske Orahovice. U jesen 1941. s bratom Johanom uzeo u zakup mali mlin i pilanu: danju su radili na pilani, a noću mljeli žito za hljeb partizanima.
9|Ivan Mesić|Mesić, Ivan, Ivica||, Orahovica|ubijen, 1942-07, Predrijevo|iz Slavonske Orahovice, član Partije. Sredinom jula 1942. otišao s još tri druga u podravska sela da pale vršaće mašine, da okupator ne otme žito. Izdani su i ubijeni u selu Predrijevu.
10|Josipa Mesića|Mesić, Josip, ||, Orahovica||iz Slavonske Orahovice. U partizane otišao sredinom jula 1942, noć prije nego što su ustaše došle da ga uhapse.
10|Pavu Jovanovića|Jovanović, Pavo, ||,||prvoborac iz okoline Donjeg Miholjca. U ljeto 1943. poveo grupu seljana iz Crnca u partizane.
22|Dragu Vidmarića|Vidmarić, Drago, |activist|,||radio u bolnici u Vukovaru, zatim u Zagrebu. Početkom 1943. preko svojih veza odveo Fridriha Junga iz Zagreba na slobodnu teritoriju u Moslavini.
29|Ivan Konte|Konte, Ivan, ||,||kapetan, od 24. decembra 1943. komandant grupe avijatičara u Glavnom štabu Hrvatske u Otočcu, s kojom je preko Dugog otoka i Visa prešao u Italiju i Egipat.
33|Branko Levnajić|Levnajić, Branko, ||,|poginuo, 1943-11-28, Novi Miljevci, Podravska Slatina|komandant bataljona Osamnaeste slavonske brigade. Poginuo 28. novembra 1943. kod ceste Našice – Podravska Slatina, na čelu tridesetorice boraca koji su štitili povlačenje ostalih pred tenkovima. Izginuli su svi.
35|Jovana Marinkovića|Marinković, Jovan, Ivo||,||komandant Osamnaeste slavonske brigade. U borbi s tenkovima 28. novembra 1943. pokušavao je da pomogne četi „Ernest Telman“ i spasao se u posljednji čas. Narodni heroj.
35|Veno Biskup|Biškup, Petar, Veno||,||ranjen 28. novembra 1943. u borbi s tenkovima kod ceste Našice – Podravska Slatina. Narodni heroj.
51|Slavica Bravec|Bravec, Slavica, ||,||borac Brodske brigade. U napadu na bunkere u Podravskoj Slatini, aprila 1944, istakla se među najhrabrijima.
51|Vinko Vargaš|Vargaš, Vinko, ||,||borac Brodske brigade. U napadu na bunkere u Podravskoj Slatini, aprila 1944, istakao se među najhrabrijima.
51|Miloš jVlilinković Kurjak|Milinković, Miloš, Kurjak||,||borac Brodske brigade. U napadu na bunkere u Podravskoj Slatini, aprila 1944, istakao se među najhrabrijima.
51|Milan Petković|Petković, Milan, ||,||borac Brodske brigade. U napadu na bunkere u Podravskoj Slatini, aprila 1944, istakao se među najhrabrijima.
59|Jakob Štok|Štok, Jakob, ||,||Nijemac iz Slavonije, u Glavnom uredu ratne dopisne službe za Slavoniju u junu 1944. Komanda čete „Ernest Telman“ tražila je da joj ga upute.
59|Antun Acinger|Acinger, Antun, ||,||Nijemac iz Slavonije, upravnik partizanske pilane u selu Kamenskom u junu 1944. Komanda čete „Ernest Telman“ tražila je da joj ga upute.
59|Franc Handiah|Handiah, Franc, ||,||Nijemac iz Slavonije, na partizanskoj pošti u selu Zvečevu u junu 1944. Komanda čete „Ernest Telman“ tražila je da joj ga upute.
59|Štajninger|Štajninger,, ||,||Nijemac iz Slavonije, precizni mehaničar u Vojno-tehničkoj radionici za područje Nova Gradiška u junu 1944. Komanda čete „Ernest Telman“ tražila je da joj ga upute.
60|Đuro Fon|Fon, Đuro, ||,|poginuo, 1944-11, Zvornik|iz Ratne dopisne službe Našice–Valpovo. Krajem juna 1944. upućen u četu „Ernest Telman“, ali se radije vratio u svoju staru jedinicu i s njom u oktobru učestvovao u oslobođenju Beograda. Poginuo mjesec dana kasnije u Bosni, nedaleko od Zvornika.
62|Branka Skorupana|Skorupan, Branko, ||,||početkom 1945. ranjenik u partizanskoj bolnici na Papuku, smješten s teško ranjenim desetarom čete „Ernest Telman“, s kojim je ranije bio u istoj jedinici.
"""
# the place in COMPANY | duty | trade | people | party | platoon: what the account says, "borac" where it names no duty; none
# for those of whom the author knew the name alone
DUTIES = """
1|politički komesar čete
2|komandir čete
3|zamjenik komandira čete|||| 1. vod
4|politički komesar čete|||KPJ
5|komandir čete
6|politički delegat voda
7|borac
8|borac
9|borac
10|borac
11|politički komesar čete|metalostrugar||SKOJ
12|politički komesar čete|mašinski tehničar||SKOJ
13|bolničarka|pletilja||KPJ
14|borac|krojačica||SKOJ
15|borac
16|borac|studentkinja||SKOJ
17|komandir čete|ugostiteljski radnik
18|politički komesar čete|zidar||KPJ
19|zamjenik komesara čete||Nijemac
20|borac||Nijemac
21|borac|zemljoradnik
22|politički komesar čete|radnik||KPJ
23|borac
24|borac
25|borac
26|borac
27|borac
28|borac
29|borac
30|borac|radnik
31|borac|||| 2. vod
32|borac|metalostrugar
33|borac
34|borac
35|borac
36|borac
37|politički delegat voda
38|borac
39|izviđač||Italijan
40|komandir čete
41|politički delegat
42|borac
43|borac
44|borac
45|borac||Mađar
46|borac
47|borac
48|zamjenik komesara čete
49|
50|komandir voda|||| 2. vod
51|borac
52|borac
53|
54|
55|
56|
57|
58|desetar
59|desetar
60|borac
61|borac
"""
SAME: dict[str, str | list[str]] = {
    'Majer Adela': '9061002824', 'Majer Samuel': '9061002838', 'Muker Ivan': '9002000796', 'Mesić Ivan': '9021027582',
    'Levnajić Branko': '9064000653', 'Marinković Jovan': '9002000659', 'Biškup Petar': '9002000084',
}


MOST_LINES = 12     # of a long paragraph: from two lines over the name


def paragraph(words: list[dict], box: tuple) -> tuple:
    """The box of the paragraph that holds this name: from the indented line over it to the next one, or to a gap (a caption,
    the page's end)"""
    lines: list[list[dict]] = []
    for w in sorted(words, key=lambda w: w['bottom']):
        if lines and abs(w['bottom'] - lines[-1][0]['bottom']) < 4:
            lines[-1].append(w)
        else:
            lines.append([w])
    left = [min(w['x0'] for w in l) for l in lines]
    foot = [max(w['bottom'] for w in l) for l in lines]
    margin = sorted(left)[len(left) // 2]
    at = min(range(len(lines)), key=lambda i: abs(foot[i] - box[3] + 1))
    right = [max(w['x1'] for w in l) for l in lines]
    edge = sorted(right)[len(right) // 2]
    opens = [x - margin >= 9 and abs((x - margin) - (edge - y)) > 12 for x, y in zip(left, right)]     # a line as short at its end is a caption's, centred
    a = b = at
    while a and not opens[a] and foot[a] - foot[a - 1] < 12:
        a -= 1
    while b + 1 < len(lines) and not opens[b + 1] and foot[b + 1] - foot[b] < 12:
        b += 1
    if b - a >= MOST_LINES:
        a = max(a, min(at - 2, b - MOST_LINES + 1))
        b = min(b, a + MOST_LINES - 1)
    held = [w for l in lines[a:b + 1] for w in l]
    return (min(w['x0'] for w in held) - 2, min(w['top'] for w in held) - 2, max(w['x1'] for w in held) + 2, max(w['bottom'] for w in held) + 2)


def rows(table: str, pages: dict, pdf) -> list[tuple]:
    """(place, page, the boxes of the name, surname, given name, byname, role, birth year, birthplace, the death, the account)"""
    out = []
    for k, row in enumerate(table.strip().split('\n'), 1):
        page, shown, who, role, born, died, text = row.split('|')
        last, given, nick = (x.strip() for x in who.split(','))
        year, _, place = (x.strip() for x in born.partition(','))
        n = int(page)
        if n not in pages:
            pages[n] = Page(pdf.pages[n - 1])
        rects = pages[n].anywhere(shown)
        assert rects, (n, shown)
        rects = [paragraph(pages[n].words, rects[0])]
        fate = {}
        if died:
            kind, when, where = (x.strip() for x in died.split(',', 2))
            fate = {'death_type': kind, 'death_year': when[:4], 'when': when, 'death_place': where}
        out.append((k, n, rects, last, given, nick, role, year, place, fate, text))
    return out


def company(people: list[tuple]) -> list[dict]:
    duties = {int(c[0]): [x.strip() for x in c[1:]] + [''] * (6 - len(c)) for c in (l.split('|') for l in DUTIES.strip().split('\n'))}
    assert sorted(duties) == [p[0] for p in people]
    out = []
    for k, n, rects, last, given, nick, _role, year, place, fate, text in people:
        duty, trade, nation, party, platoon = duties[k]
        # the text opens with the byname ("zvani Žan; ..."), the birth year and place where the account doesn't say them
        s = _record(last, given, '', (f'zvani {nick}; ' if nick else '') + text)
        s['birth_year'] = year
        day = '.'.join(reversed(fate.get('when', '').split('-'))) if fate else ''
        s.update({f: v for f, v in (('birth_place', place), ('ethnicity', nation), ('occupation', trade), ('rank', duty),
                                    ('unit_detail', platoon), ('party', party), ('death_type', fate.get('death_type')),
                                    ('death_date', day), ('death_place', fate.get('death_place'))) if v})
        boxed(s, n, rects)
        s['pdf_file'] = f'{BOOK}.pdf'
        s['soldier_id'] = f'{UNIT}{k:06d}'
        out.append(s)
    return out


def around(people: list[tuple]) -> list[dict]:
    out = []
    for k, n, rects, last, given, nick, role, year, place, fate, text in people:
        e = {'soldier_id': f'{PREFIX}{AROUND_LIST:03d}{k:03d}', 'name': f'{last} {given}'.strip(), 'last_name': last, 'also': [],
             'first_name': given, 'nick': nick, 'fathers_name': '', 'birth_year': year, 'born_in': place, 'death_year': '',
             'units': [], 'list': LIST, 'additional_info': f'{LIST}: {text}'}
        if role:
            e['role'] = role
        if fate:
            when = fate['when']
            e.update(death_type=fate['death_type'], death_year=fate['death_year'], **({'death_date': when} if '-' in when else {}),
                     death_place=fate['death_place'])
        if e['name'] in SAME:
            e['same_as'] = SAME[e['name']]
        out.append(boxed(e, n, rects))
        out[-1]['pdf_file'] = f'{BOOK}.pdf'
    return out


def main() -> None:
    with pdfplumber.open(PDF) as pdf:
        pages: dict[int, Page] = {}
        own, others = company(rows(COMPANY, pages, pdf)), around(rows(AROUND, pages, pdf))
    ids, names = [e['soldier_id'] for e in own + others], {e['name'] for e in others}
    assert len(ids) == len(set(ids)) and not set(SAME) - names, set(SAME) - names
    UNIT_FILE.write_text(json.dumps(own, ensure_ascii=False, indent=2), encoding='utf-8')
    OUT.write_text(json.dumps(others, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f"the company: {len(own)} people, {sum('death_type' in s for s in own)} with their death; around it {len(others)}: "
          f"{sum('role' not in e for e in others)} fighters, {sum('role' in e for e in others)} activists, "
          f"{sum('same_as' in e for e in others)} in another book")


if __name__ == '__main__':
    main()
