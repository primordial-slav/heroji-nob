"""
The union of bank, insurance, trade and industry clerks of Yugoslavia (BOTIČ) and its fallen: a book across units from
the Poreklo library (doc 00002715; Ašković, Radmilović, Petrović, Institut za savremenu istoriju, Belgrade 1971). Its index of names gives a short life to the union's members, "uglavnom
za one koji su pali u NOB-u" (scans 604-619, book p. 555-570), and after it stands a roll of the fallen whom the text does
not name, by branch: Belgrade, Zagreb, Novi Sad (scans 619-625, book p. 570-576; book page = scan page minus 49). The roll
opens: "U borbi za slobodu i za vlast radnog naroda u toku drugog svetskog rata dali su svoje živote i mnogi članovi
BOTIČ-a, koji nisu pomenuti u tekstu ove knjige, a manji broj pao je i kao žrtva fašizma."

The two lists are typed here from the library's text (its slips mended: "Nov-o'vić", "10-goru" for logoru, "Dorđe" for
Đorđe), each with what the entry says of him:

  b  a fighter: a detachment, "u NOR-u", "u NOB-u", "kao partizan", "kao borac", or a death in a fight;
  a  an activist: shot, hanged or killed "zbog aktivnog rada u NOP-u", "kao član KPJ", as a party worker; and of the roll,
     which is a roll of those who died in the struggle, the men shot at the Banjica, in Rakov Potok, hanged in 1943-1945;
  p  a participant, where the roll gives only a killing and not why;
  r  a reference only: a death in a camp or with nothing said of it. Some of the roll's dead were victims, the book says,
     and it does not say which, so such an entry has no record of its own.
Out: the survivors of the index; Milan Štern ("kao žrtva fašizma") and the Štern with no given name; Vojislav Vasiljević,
who fell in the war of April 1941.

Output: data-extraction/poreklo/botic-entries.json. IDs 9213 + the list (0 the index, 1 Belgrade, 2 Zagreb, 3 Novi Sad) +
the place in it, five digits.
Usage: python data-extraction/parse_botic.py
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

BOOK, PREFIX, OFFSET = 'botic', '9213', 49
TITLE = 'Savez bankarskih, osiguravajućih, trgovačkih i industrijskih činovnika Jugoslavije (BOTIČ) 1902–1941'

INDEX = """
604a|Adžija, dr Božidar, narodni heroj; rođen 24. XII 1890. u Drnišu; partijski radnik; streljan 9. VII 1941. u Zagrebu.
604a|Aleksić, Jovan; rođen 14. V 1918. u Dolovu (kod Pančeva), streljan avgusta 1941. u Beogradu kao član KPJ.
604a|Antić, Vukašin; rođen 21. X 1909. u Vranju, streljan 17. VII 1941. u Beogradu kao član KPJ.
604b|Aronović, Rea; rođena 28. VIII 1918. u Nišu, ubijena od četnika na Biokovu kao učesnik NOB-a.
605b|Baruh, I. Isidor, narodni heroj; rođen 23. IV 1910. u Beogradu, poginuo u NOB-u 19. VIII 1941. na Drežničkoj Gradini kod Titovog Užica.
605a|Batić, Slavko; rođen 1905. u Trstu, obešen 26. VIII 1944. u Krušljevu Selu kraj Zagreba kao ilegalac.
605a|Bem, Livija; obešena krajem 1941. u Novom Sadu kao pripadnik NOP-a.
605a|Budak, Divko, narodni heroj; rođen 1897. u Karlobagu; partijski radnik; posle bekstva iz logora Kerestinec uhvaćen u borbi kod sela Obrež i streljan 17. VII 1941. u Zagrebu.
606a|Buha, Vasilije; streljan u Beogradu (na Banjici) kao partijski funkcioner.
606b|Cegledi, dr Rudolf; rođen 31. VII 1910. u Karlovcu, poginuo 8. X 1941. na Venčacu kao borac Kosmajskog odreda.
606b|Cegledi, Vukosava, rođ. Oljača; rođena 23. X 1916. u Žepču, zaklana od strane četnika u Brajićima 5. XI 1941. kao borac Kosmajskog odreda.
606b|Demajo, Naftali; rođen 6. VII 1906. u Beogradu, poginuo u NOB-u 1941. kod Ralje.
607a|Domani, Rudolf; rođen 1908. u Sl. Orahovici, streljan kao partijski ilegalac u Rakovom Potoku avgusta 1941.
607a|Drakulić, Velimir; rođen 19. I 1898. u Novoj Kršlji (srez Slunj), ubijen kao ilegalni partijski radnik krajem 1943. u Ljubljani.
607b|Drinković, Nikola; rođen 23. IV 1906. u Jelsi (na Hvaru), umro kao borac Narodnooslobodilačke vojske Jugoslavije 30. IV 1944. u Splitu od tifusa.
607b|Engel, Slavko; rođen 1916. u Jajcu; partijski radnik; poginuo u NOR-u 1942. u Olovu.
608b|Gleđa, Branko; rođen 1. II 1918. u Špikadi, poginuo u NOR-u 27. XI 1943. u Sremu.
608a|Grković, Dušan; rođen 11. II 1901. u Mostaćima (kod Trebinja); partijski radnik; posle bekstva iz logora Kerestinec uhvaćen u borbi i streljan 17. VII 1941. u Zagrebu.
609a|Hajligštajn, Nada; rođena 1911. u Zagrebu; partijski radnik; izvršila samoubistvo u zatvoru ustaške policije 7. VIII 1941. u Zagrebu.
609a|Iršić, Konrad, narodni heroj; partijski radnik; rođen 17. IX 1910. u Straži (kod Slovenjgradeca), poginuo 12. XII 1941. u Mariboru.
609a|Janković, Vojislav; rođen 16. IX 1916. u Šidu, streljan 19. II 1943. u Beogradu (na Banjici) zbog aktivnog rada u NOP-u.
609a|Jevtić, Predrag – Dragan, narodni heroj; rođen 1913. u Gornjem Milanovcu, poginuo kao partijski radnik 31. VII 1943. u Selu Šumberku u Sloveniji.
610a|Jovanović, Milan – Lane; rođen 16. II 1915. u Negotinu, streljan 15. VIII 1941. u Skeli (kod Obrenovca) zbog aktivnog rada u NOP-u.
610a|Jovanović, M. Olga; rođena 14. XII 1914. u Barama (kod Danilovgrada), streljana 14. V 1943. u Beogradu (na Banjici) zbog aktivnog rada u NOP-u.
610b|Karaklajić, Dragutin; rođen 17. IX 1915. u Lazarevcu, poginuo u NOR-u 4. XII 1943. u Prijepolju.
610a|Kavurić, Stjepan; rođen 1905. u Zagrebu; partijski radnik; ubijen 7. VII 1942. u Staroj Gradiški.
610a|Keršovani, Otokar; rođen 1902. u Trstu; partijski radnik; streljan 9. VII 1941. u Zagrebu.
610a|Klajn, Mihailo; rođen 24. VIII 1912. u Daruvaru; partijski radnik; streljan oktobra 1941. u Osijeku.
610a|Kovačić, Zvonko; rođen 1912. u Zagrebu; partijski radnik; umoren glađu početkom 1942. u logoru u Staroj Gradiški.
611a|Krstanović, dr Oton; rođen 22. X 1899, streljan kao poznati komunista 28. VII 1941. u Beogradu (na Banjici).
611a|Kršul, Olga; rođena 20. VII 1915. u Otocima (kod Bosanske Krupe), streljana 14. V 1943. u Beogradu (na Banjici) zbog aktivnog rada u NOP-u.
611a|Lazić, Budimir; rođen 9. VIII 1914. u Beogradu, streljan 25. XII 1942. u Beogradu (na Banjici) zbog aktivnog rada u NOP-u.
612a|Malivuk, Zagorka, narodni heroj; rođena 27. III 1919. u Vršcu, streljana 7. VII 1942. u Beogradu (na Banjici) kao kurir Pokrajinskog komiteta Srbije.
612a|Marentić, Ivan; rođen 24. IV 1910. u Klivlendu (SAD), streljan 1942. u Sloveniji zbog aktivnog rada u NOP-u.
612a|Marinković, Ivo; narodni heroj; rođen 13. XII 1905. u Sutivanu (na Braču); član CK KPH; ubijen početkom 1943. u Zagrebu.
612a|Markovac, dr Pavao; rođen 1903. u Zagrebu; posle bekstva iz logora Kerestinec uhvaćen posle borbe kod Stupničke šume i streljan 17. VII 1941. u Zagrebu.
612b|Melamed, Alfred; rođen maja 1905. u Beogradu, streljan 1941. u logoru Jasenovac kao partizan.
613b|Milutinović, Ivan; narodni heroj; rođen 27. IX 1901. u Cerovicama (kod Titograda); član CK KPJ; poginuo 23. X 1944. prilikom prelaska Dunava između Pančeva i Beograda.
613p|Mudradžija, Mojmir; rođen 1907. u Skradinu, ubijen 15. IV 1945. u logoru Jasenovac kao učesnik NOB-a.
613b|Novović, Bogdan; rođen 1906. u Cecunima (kod Andrijevice), poginuo septembra 1943. u borbi kod Klis-Grla u Dalmaciji.
614a|Pajić, Todor; rođen 31. I 1895. u Silbašu (kod Bačke Palanke), streljan 7. V 1943. u Beogradu (na Banjici) kao poznati komunista.
614b|Perić, Vladimir – Valter, narodni heroj; rođen 15. XII 1919. u Prijepolju, poginuo 5. IV 1945. u borbi za oslobođenje Sarajeva.
615a|Rado, Ernest; rođen 27. V 1917. u Sarajevu; partijski radnik; posle bekstva iz logora Kerestinec uhvaćen i streljan 17. VII 1941. u Zagrebu.
615r|Ranković, Mihailo; rođen 15. II 1909. u Takovu (kod Uba); poginuo u aprilu 1945. u koncentracionom logoru Mauthauzen (Nemačka).
616a|Samardžić, Dušan; rođen 27. II 1899. u Kokorini (kod Nevesinja); posle bekstva iz logora Kerestinec poginuo u borbi kod sela Obrež 14. VII 1941.
616a|Savić, Slobodanka (Danka); rođena 20. III 1914. u Svilajncu, streljana 7. VI 1943. u Beogradu (na Banjici) zbog aktivnog rada u NOP-u.
616b|Stepanović, Života; rođen 1911. u Malom Požarevcu; zaklan od strane četnika 1943. u okolini Nove Varoši kao partizan.
617a|Strugar, Andrija; rođen 22. XII 1917. u Deprantu (SAD), streljan krajem jula 1941. u Beogradu (na Banjici) zbog aktivnog rada u NOP-u.
617a|Strugar, Joko; rođen 31. V 1913. u Ceklinu (Rijeka Crnojevića), streljan 20. X 1942. u Beogradu (na Banjici) zbog aktivnog rada u NOP-u.
617a|Svjetličić, Zvonimir (Zvonko); rođen 1901. u Jurišićima (kod Pule); partijski radnik; umoren glađu krajem marta ili početkom aprila 1942. u logoru Stara Gradiška.
617a|Špoljar, Josip; rođen 1914. u Zagrebu; streljan 11. IX 1941. u Rakovom Potoku zbog aktivnog rada u NOP-u.
617a|Šućov, Dušan; obešen krajem 1941. u Novom Sadu zbog aktivnog rada u NOP-u.
617b|Tomović, Budimir; narodni heroj; rođen 21. IX 1914. na Cetinju, poginuo 18. III 1942. na Crkvinama (kod Kolašina).
618b|Tripković, Miodrag; rođen 8. II 1910. u Svetozarevu, poginuo 28. IX 1942. na Majevici kao partizan.
618b|Vranješević, Radojka (Rada); narodni heroj; rođena 1918. u Glogovcu (kod Prnjavora, u BiH), poginula 25. V 1944. u Drvaru.
619a|Vujisić, Mojsije; rođen 29. VI 1909. u Lipovskoj Bistrici (kod Kolašina), poginuo 13. V 1943. u Kraljskim Barama (između Andrijevice i Mateševa) prilikom pokušaja bekstva iz kolone zatvorenika.
619a|Vulelija, Berislav; rođen 1913. u Zagrebu; partijski radnik; poginuo 14. VII 1941. prilikom bekstva iz logora Kerestinec.
619a|Vulić, Božin; rođen 1916. u Laništu (kod Svetozareva), streljan 5. III 1942. u Beogradu (na Banjici) zbog aktivnog rada u NOP-u.
619a|Živanović, Vladimir; premlaćen u zatvoru 1941. u Novom Sadu.
619b|Žižić, Tomaš; narodni heroj; rođen 14. II 1909. u Poljima (kod Kolašina), poginuo 1. VIII 1942. u Trnovu (kod Mrkonjićgrada).
"""
BEOGRAD = """
620r|Anđel, Josif; rođen 11. I 1910. u Skoplju, streljan.
620a|Arsenijević, Dobrila; rođena 24. III 1919. u Ritopeku (kod Grocke), streljana 7. IX 1944. u Beogradu (na Banjici).
620p|Ažman, Janez; rođen 16. V 1903. u Kranju, ubijen 10. X 1943. u Vrčinu (kod Beograda).
620b|Barjaktarević, Haso; rođen 15. VII 1913. u Malom Selu (kod Plava), poginuo krajem 1944. na Bosutu.
620a|Bauer, Miroslav; rođen 23. VI 1917. u Osijeku, streljan 16. IX 1941. u Osijeku.
620a|Benković, Josip; rođen 1. XI 1906. u Zadru, streljan februara 1943. u Beogradu (na Banjici).
620r|Božić, Josip; rođen 14. XII 1917. u Trstu.
620b|Bracanović, Aleksandar – Alidži; rođen 19. III 1913. u Dubrovniku, poginuo 23. IX 1944. u Božidarevcu (blizu Beograda).
620a|Brkić, inž. Stevan; rođen 10. XII 1914. u Kragujevcu, streljan 17. XII 1941. u Beogradu (na Banjici).
620a|Ćirić, Katica; rođena 26. VIII 1915. u Sinsinatiju (SAD), streljana 14. V 1943. u Beogradu (na Banjici).
620a|Delić, Vojin; rođen 2. VIII 1914. u Borkovićima (kod Šavnika), streljan 16. III 1943. u Kosovskoj Mitrovici.
620a|Delmaš, Ratislav; rođen 1914. u Valjevu, izvršio samoubistvo 1943. u Beogradu (opkoljen od agenata Specijalne policije).
620a|Dokić, Vera; rođena 1. II 1916. u Čačku, streljana 14. V 1943. u Beogradu (na Banjici).
620a|Đorđević, Predrag – Peđa; rođen 4. V 1920. u Beogradu, ubijen 13. III 1942. u Specijalnoj policiji u Beogradu.
620r|Filipović, Ratko.
620r|Habuš, Andrija; rođen 17. IX 1913. u Svetoj Mariji (Hrvatska).
621a|Ikonomidis, Teofil; rođen 3. I 1918. u Kumanovu, streljan 1942. u Beogradu.
621r|Iljčenko, Aleksandar.
621a|Isailović, Dobrivoje; rođen 14. VIII 1914. u Leunovu (kod Mavrova), streljan 25. XII 1942. u Beogradu (na Banjici).
621a|Ivanović, Vasilije; rođen 14. IV 1908. u Dimitrovgradu, umro 29. IX 1942. u bolnici u Beogradu od rane dobijene pri pokušaju bekstva ispred agenata Specijalne policije.
621a|Janićijević, Vera; rođena 28. IX 1915. u Sumrakovcu (kod Boljevca), streljana 25. V 1943. u Beogradu (na Banjici).
621a|Janković, Marko; rođen 29. X 1919. u Gostilju (kod Kosjerića), streljan 11. IV 1942. u Beogradu (na Banjici).
621b|Jevtović, Milanka; rođena 1917. u Mrčajevcima (kod Čačka), poginula 5. VII 1944. u Velereči (kod Gornjeg Milanovca).
621a|Jovanović, Mira – Jaza; rođena 4. I 1917, streljana 11. IX 1944. u Beogradu (na Banjici).
621a|Jovanović, T. Olga; rođena 7. XII 1911. u Topoli, streljana 14. V 1943. u Beogradu (na Banjici).
621b|Jovanović, Pavle; rođen 26. III 1908. u Beogradu, poginuo 1944. u Drugovcu (kod Smedereva).
621a|Kočović, Lazar; rođen 28. XI 1902. u Pošćenju (kod Šavnika), streljan 16. IX 1943. u Beogradu (na Banjici).
621p|Kontić, Radomir; rođen 1916. u Poviji (kod Nikšića), zaklan 19. VII 1944. u okolini Beograda od strane četnika.
621b|Kostovski, Sedek; rođen u Leunovu (kod Mavrova), poginuo 1941. u Titovom Užicu.
621b|Lazarević, Robert; rođen 11. II 1904. u Zvorniku, poginuo jula 1943. na Sutjesci.
621b|Lekić, Dimitrije; rođen 19. II 1919. u Kraljima (kod Andrijevice), poginuo 12. VII 1943. na Baškom brdu – Medin do (kod Andrijevice).
621r|Lopičić, Blažo; rođen 1910. u Gornjem Ceklinu (kod Cetinja), umro aprila 1942. u zarobljeništvu u Nemačkoj.
621r|Lukač, Andrija; rođen 17. I 1918. u Titelu.
621a|Maričić, Ž. Radoje; rođen 18. II 1913. u Ropočevu (kod Sopota), streljan 27. XI 1941. u Valjevu.
621r|Melamed-Čelebi, Rahela; rođena 15. IV 1904. u Zemunu, streljana 1941. u logoru Stara Gradiška.
621b|Milivojević, Radmila; rođena 24. XI 1918. u Nišu, poginula 28. I 1945. kod Šapca.
621b|Milinković, Đorđe; rođen 9. X 1913. u Forelu (SAD), poginuo januara 1945. u Tovarniku.
621a|Mrčarica, Vojin; rođen 15. III 1915. u Piperskoj Stijeni (kod Titograda), streljan 5. III 1942. u Beogradu.
622a|Nastasović, Nikola; rođen 22. VIII 1913. u Sipiću (kod Kragujevca), izvršio samoubistvo bombom (opkoljen od strane ljotićevaca) 16. III 1943. u Đurđevu (kod Rače Kragujevačke).
622a|Nikolajev, Većeslav; rođen 3. I 1917. u Lenjingradu, streljan 20. VIII 1942. u Beogradu (na Banjici).
622b|Ogrizak, Gustaf; rođen 12. XI 1910. u Puli, poginuo krajem 1944. u Sloveniji.
622r|Oljača, Olga; streljana.
622a|Parezanović, Miroljub; rođen 9. I 1920. u Osijeku, streljan 8. VI 1944. u Beogradu (na Banjici).
622r|Pregelj, Viktor.
622a|Rajković, Milena; rođena 10. III 1915. u Leskovcu, streljana 9. III 1942. u Beogradu (na Banjici).
622a|Ratknić, Petar; rođen 1917. u Tomićima (Crmnica), umro od batinjanja u noći 14/15. VIII 1942. u Specijalnoj policiji u Beogradu.
622r|Savić, Borivoje; rođen 13. VI 1912. u Njujorku (SAD), umro u logoru na Banjici.
622a|Simić, Lazar; rođen 26. III 1909. u Beogradu, streljan 1942. u Beogradu (na Banjici).
622b|Skenderac, Vojislav; rođen 29. VI 1918. u Staroj Pazovi, poginuo 11. V 1945. kod Čazme.
622a|Srzentić, Ljubica; rođena 6. III 1909. u Ulcinju, streljana 16. IX 1941. u Beogradu (na Banjici).
622a|Stojanović, Miša; rođen 4. VI 1920. u Berlinu, streljan 4. VII 1942. u Beogradu (na Banjici).
622a|Šuvaković, Milica; rođena 1911. u Zemunu, streljana 15. XII 1942. u Nišu.
622a|Todorović, Dragoslav – Cine; rođen 5. VI 1914. u Jagodini (Svetozarevu), streljan 15. VIII 1941. u Skeli (kod Obrenovca).
622b|Veličković, Srećko – Stevan; rođen 17. II 1919. u Gradištu (kod Pirota), poginuo 1945. na Sremskom frontu.
622a|Vrbica, Cvetko; rođen 5. VIII 1915. u Titogradu, streljan 9. III 1942. u Beogradu (na Banjici).
622b|Vujošević, Ivan; rođen 1896. u Kučima (kod Titograda), poginuo aprila 1944. u Piperima.
622a|Vukičević, Ratomir – Era; rođen 6. VIII 1914. u Glumaču (kod Nove Varoši), streljan 12. VI 1944. u Beogradu (na Banjici).
"""
ZAGREB = """
622b|Albahari, Salomon; rođen 1915. u Sarajevu, poginuo 1943. u Bosni.
623r|Bahun, Tomo; rođen 1921. u Zagrebu, ubijen 1943. u logoru Jasenovac.
623r|Bijelić, Ratko; rođen 1896. u Mokrinju, ubijen 14. I 1944. u logoru Stara Gradiška.
623r|Bolf, Dragutin; rođen 1915. u Gorskom kotaru, ubijen 1942. u logoru Jasenovac.
623r|Bošković, Magda; rođena 1914. u Osijeku, ubijena 1942. u logoru Jasenovac.
623a|Čolović, Petar; rođen 1904. u Konavlima, streljan 9. III 1942. u Beogradu (na Banjici).
623r|Dojč, Greta; rođena 1918. u Zagrebu.
623b|Drezga, Davor; rođen 1907. u Šibeniku, poginuo krajem 1943. na Plješevici.
623r|Engel, Josip; rođen 1908. u Zemunu, ubijen krajem 1941. u logoru Jasenovac.
623p|Ević, Bogdan; rođen 1912. u Zagrebu, streljan 14. IV 1941. u Novom Sadu.
623a|Fabijanić, Vera; rođena 1918. u Oklaju, obešena 30. XII 1944. u Krušljevu Selu.
623r|Fišer, Ada; rođena 1900. u Bakru, ubijena 1941. u Lici.
623a|Fuks, Oto; rođen 1911. u Zagrebu, obešen 30. XII 1944. u Krušljevu Selu.
623p|Đurček, Ljubica; ubijena 1942. u Našicama.
623a|Glasenhard, Marija; rođena 1906. u Jastrebarskom, obešena 10. II 1945. u Brezovici.
623r|Golubić, Vinko.
623p|Gros, Bernard; rođen 1908. u Kukujevcima (kod Šida), streljan 1942. u Beogradu.
623p|Gros, Slavica; rođena 1915. u Beogradu, streljana 25. IV 1942. u Beogradu.
623a|Habulin, Marija; rođena 1910. u Poznanovcu, streljana 11. IX 1941. u Rakovom Potoku.
623b|Herbert, Enci; poginuo u NOB-u.
623r|Hercog, Mila; rođena 1915. u Budimpešti, ubijena 1941. u Jadovnom.
623p|Horvat, Đuro; rođen 1913. u Garešnici, ubijen aprila 1945.
623a|Hotko, Dragica; rođena 1916. u Zagrebu, streljana 11. IX 1941. u Rakovom Potoku.
623p|Iveković, Ivica; rođen 1921. u Zagrebu, ubijen 4. IV 1942. u Zagrebu.
623b|Jančić, Bogdan; poginuo 21. V 1942. u Gomirju.
623r|Janković, Žarko; rođen 1909. u Pakracu, obešen oktobra 1944. u logoru Jasenovac.
623p|Kabiljo, Cadik; rođen 1918. u Sanskom Mostu, ubijen krajem 1941. u Zagrebu.
623p|Kalođera, Kruna; rođena 1917. u Blatu (na Korčuli), ubijena 1944. u Vinkovcima.
623r|Kocijan, Nada; rođena 1920. u Zagrebu, ubijena 1942. u logoru Stara Gradiška.
623r|Kocković-Jesenski, Marija; rođena 1911. u Moslavini, ubijena 1945. prilikom pokušaja bekstva iz logora Jasenovac.
624a|Kraus, Sigismund; rođen 1910. u Sarajevu, streljan 9. VII 1941. u Zagrebu.
624a|Krčmarek, Franjo; rođen 1912. u Čakovcu, obešen 30. XII 1944. u Krušljevu Selu.
624r|Kron, Alma.
624r|Lebl, Bela.
624b|Levnaić, Josip; poginuo 1943.
624r|Marić, Ferdo.
624b|Marinić, Krsto; rođen 1913, ubijen kao partizan.
624b|Marko, Josip; poginuo 1945. u okolini Zagreba.
624b|Markovac, Alisa; poginula 1943. u Dalmaciji.
624b|Marušić, Ivica; rođen 1912. u Grahovu, poginuo 3. IX 1942. u Bosanskom Petrovcu.
624p|Mušnjak, Marko; rođen 1913. u Donjem Velemeriću (kod Vojnića), ubijen 1941. u Zagrebu.
624r|Pardo, Nisim; rođen 1896. u Sarajevu.
624p|Pataki, Marica; rođena 1915. u Zagrebu, ubijena 9. IV 1945. u Lepoglavi.
624r|Pik, Herman; ubijen u logoru Jasenovac.
624p|Polak, Leo; rođen 1906. u Ogulinu, streljan 5. VIII 1941. u Zagrebu.
624p|Polak, Vera; rođena 1905. u Zagrebu, streljana krajem 1941. u Zagrebu.
624p|Polak, Zlata; rođena 1901. u Križu (kod Čazme), streljana krajem 1941. u Zagrebu.
624a|Račić, Tomislav; rođen 1912. u Lovincu, obešen 1944. u Zagrebu.
624a|Radovinović, Slavko; rođen 1899. u Splitu, streljan 7. XI 1944. u Zagrebu.
624a|Rajhercer, Radovan; rođen 1910. u Bjelovaru, obešen 20. XII 1943. u Zagrebu.
624r|Rozenberger, Anica.
624r|Rozenberger, Zlata.
624r|Rozenberger, Slava.
624a|Saulik, Josip; rođen 1896. u Zagrebu, obešen 10. II 1945. u Remetincu.
624r|Singer, Ljubo; rođen 1913, ubijen 1941.
624r|Stihović, Nikola; rođen 1901. u Premanturi (kod Pule).
624p|Šenštajn, Vladimir; rođen 1909. u Zagrebu, streljan 1941. u Zagrebu.
624b|Šimunov-Švarc, Vili; rođen 1912. u Ogulinu, poginuo 20. V 1944. u Drvaru.
624p|Šonjara, Vinko; rođen 1914. u Komiži (na Visu), streljan 1941. u Zagrebu.
624r|Šovari, Hugo; rođen 1897. u Novoj Bukovici, ubijen 1944. u logoru Aušvic (Nemačka).
624b|Švabenic, Jelka; rođena 1919. u Osijeku, poginula 1942. na Majevici.
624a|Truta, Nikola; rođen 1910. u Zlarinu, obešen 20. XII 1943. u Zagrebu.
624a|Tučkorić, Vikica; rođena 1912. u Drvaru, obešena 28. X 1944. u Svetoj Nedelji.
625a|Turković, Aleksandar – Šandor; rođen 1909. u Somboru, streljan 17. VII 1941. u Zagrebu.
625a|Vajdner, Stjepan; rođen 1901. u Ribnici, obešen 17. II 1945. u Vrapču (kod Zagreba).
625a|Vajs, Egon; rođen 1915. u Berlinu, streljan septembra 1941. u Rakovom Potoku.
625b|Vernić, Vuk; rođen 1911. u Bihaću, poginuo 1943. na Sutjesci.
625r|Verthajm, Desanka; rođena 1913. u Grubišnom Polju.
625a|Zalković, Božidar; rođen 1907. u Zagrebu, umro 4. II 1945. u policiji u Zagrebu, od posledica mučenja.
625r|Zgombić, Lujo; rođen 1910. u Driveniku, ubijen 1944. u logoru Jasenovac.
"""
NOVI_SAD = """
625p|Bajić, Branko; ubijen 1942.
625p|Bešlin, Đorđe; ubijen 1941.
"""
LISTS = [(0, 'Registar imena', INDEX), (1, 'Poginuli članovi Beogradske podružnice', BEOGRAD),
         (2, 'Poginuli članovi Zagrebačke podružnice', ZAGREB), (3, 'Poginuli članovi Novosadske podružnice', NOVI_SAD)]

# the same people in other books, read pair by pair (2026-12-14): the entry's number -> the other books' entries. The
# Zagreb branch has a plaque of its own (9208087, the bank on Trg J. Vlahovića), which spells some names after the German:
# Deutsch, Fischer, Gjurček, "Herbert Engl", "Drezad", "Hušnjak", "Kogijan". Those in a unit have references in
# corrections.json
SAME = {
    '000001': '9209000001 9002000004 9001000003', '000003': '9124000002', '000004': '9061000354',
    '000006': '9208087002', '000007': '9061000547', '000008': '9209000083 9002000156 9001000137 9208087006',
    '000010': '9061000773', '000012': '9124000011 9061000947 9025039382', '000013': '9209000141',
    '000015': '9025004272 9025004271', '000016': '9208050023', '000017': '9025003189',
    '000018': '9209000231 9003000206', '000019': '9211003006 9208087024', '000020': '9002000388 9001000351',
    '000024': '9035003899', '000026': '9208046001', '000027': '9209000312', '000028': '9061002232',
    '000029': '9208050056', '000032': '9124000021', '000033': '9001000581 9002000642', '000035': '9001000598',
    '000036': '9209000433 9061002886 9208050069', '000037': '9061002905', '000039': '9208087049',
    '000042': '9113000299 9002000893 9001000809 9187130038', '000043': '9209000544', '000045': '9003000601 9208087059',
    '000047': '9025005809', '000048': '9124000045 9035017720', '000049': '9124000046 9035017740', '000050': '9208086009',
    '000051': '9209000652 9208050109', '000053': '9004000031 9035014935 9035017777 9002001184 9001001071 9023006852',
    '000054': '9025006349', '000055': '9002001240', '000056': '9090000111 9035005342', '000057': '9206004410',
    '100005': '9061000513', '100006': '9035015636', '100016': '9021003069', '100017': '9184053161', '100019': '9124000014',
    '100023': '9124000016 9025005687', '100026': '9025003261', '100028': '9035007829', '100029': '9025011705',
    '100031': '9035000282 9025002406', '100032': '9035016968', '100033': '9124000023', '100034': '9025005124',
    '100035': '9061002909', '100038': '9035014481', '100039': '9124000032', '100041': '9025005224', '100046': '9035001216',
    '100049': '9124000042', '100050': '9035003376 9035015595', '100053': '9124000047', '100054': '9025003756',
    '100056': '9160000048 9035013802', '100057': '9017000103 9025006763',
    '200001': '9061000134', '200004': '9208087004', '200005': '9061000696', '200006': '9208087007', '200007': '9208087008',
    '200008': '9021058054 9208087010', '200009': '9061001066', '200010': '9208074003', '200011': '9208087014',
    '200012': '9061001257 9208087015', '200013': '9061001371 9208087016', '200014': '9208087017', '200015': '9208087018',
    '200016': '9208087019', '200017': '9061001578', '200018': '9208087022', '200019': '9036000462 9208087023',
    '200020': '9208087025', '200021': '9061001721', '200022': '9208087027', '200023': '9208050041',
    '200024': '9021059335 9208056005', '200025': '9021059137 9208087030', '200026': '9208087031', '200027': '9061001939',
    '200028': '9208087033', '200029': '9208087036', '200030': '9208087037', '200031': '9209000363 9208087039',
    '200032': '9208087040', '200033': '9208087041', '200035': '9208087042', '200036': '9208087043', '200037': '9021004098',
    '200038': '9208087045', '200039': '9208087046', '200041': '9209000468 9208087050', '200042': '9208087051',
    '200043': '9208050122', '200044': '9208087053', '200045': '9209000518 9061003411 9208087054',
    '200046': '9209000519 9208087055', '200047': '9209000520 9208087056', '200054': '9208087060', '200055': '9208056007',
    '200056': '9208087063', '200058': '9021058905 9208087065', '200059': '9209000618', '200060': '9208087066',
    '200061': '9061004117', '200062': '9206004154', '200063': '9208107001', '200064': '9209000684', '200065': '9208046008',
    '200066': '9209000728 9061004286 9208074002', '200069': '9208046013',
}

ROMAN = {m: i for i, m in enumerate('I II III IV V VI VII VIII IX X XI XII'.split(), 1)}
WORDS = {'januara': 1, 'februara': 2, 'marta': 3, 'aprila': 4, 'aprilu': 4, 'maja': 5, 'juna': 6, 'jula': 7, 'avgusta': 8,
         'septembra': 9, 'oktobra': 10, 'novembra': 11, 'decembra': 12}
DATE = r'(?:(\d{1,2})\. ([IVX]+) |(?:krajem |početkom |u )?([a-z]+) |krajem |početkom )?(1[89]\d\d)'
KINDS = [('streljan', 'streljan'), ('obešen', 'obešen'), ('zaklan', 'ubijen'), ('ubijen', 'ubijen'), ('umoren', 'umro'),
         ('umro', 'umro'), ('premlaćen', 'ubijen'), ('izvrši(?:o|la) samoubistvo', 'umro'), ('poginu', 'poginuo')]
# the places as the lives print them, in the nominative: the village first, then what it is near
PLACES = dict(x.split('=') for x in """
Bakru=Bakar|Barama (Danilovgrada)=Bare, Danilovgrad|Beogradu=Beograd|Berlinu=Berlin|Bihaću=Bihać|Bjelovaru=Bjelovar
Blatu (Korčuli)=Blato, Korčula|Borkovićima (Šavnika)=Borkovići, Šavnik|Budimpešti=Budimpešta|Cecunima (Andrijevice)=Cecune, Andrijevica
Ceklinu (Rijeka Crnojevića)=Ceklin, Rijeka Crnojevića|Cerovicama (Titograda)=Cerovice, Titograd|Cetinju=Cetinje|Daruvaru=Daruvar
Deprantu (SAD)=Deprant, SAD|Dimitrovgradu=Dimitrovgrad|Dolovu (Pančeva)=Dolovo, Pančevo|Donjem Velemeriću (Vojnića)=Donji Velemerić, Vojnić
Driveniku=Drivenik|Drnišu=Drniš|Drvaru=Drvar|Dubrovniku=Dubrovnik|Forelu (SAD)=Forel, SAD|Garešnici=Garešnica
Glogovcu (Prnjavora, u BiH)=Glogovac, Prnjavor|Glumaču (Nove Varoši)=Glumač, Nova Varoš|Gornjem Ceklinu (Cetinja)=Gornji Ceklin, Cetinje
Gornjem Milanovcu=Gornji Milanovac|Gorskom kotaru=Gorski kotar|Gostilju (Kosjerića)=Gostilje, Kosjerić|Gradištu (Pirota)=Gradište, Pirot
Grahovu=Grahovo|Grubišnom Polju=Grubišno Polje|Jagodini (Svetozarevu)=Jagodina|Jajcu=Jajce|Jastrebarskom=Jastrebarsko
Jelsi (Hvaru)=Jelsa, Hvar|Jurišićima (Pule)=Jurišići, Pula|Karlobagu=Karlobag|Karlovcu=Karlovac|Klivlendu (SAD)=Klivlend, SAD
Kokorini (Nevesinja)=Kokorina, Nevesinje|Komiži (Visu)=Komiža, Vis|Konavlima=Konavle|Kragujevcu=Kragujevac
Kraljima (Andrijevice)=Kralje, Andrijevica|Kranju=Kranj|Križu (Čazme)=Križ, Čazma|Kukujevcima (Šida)=Kukujevci, Šid|Kumanovu=Kumanovo
Kučima (Titograda)=Kuči, Titograd|Laništu (Svetozareva)=Lanište, Svetozarevo|Lazarevcu=Lazarevac|Lenjingradu=Lenjingrad|Leskovcu=Leskovac
Leunovu (Mavrova)=Leunovo, Mavrovo|Lipovskoj Bistrici (Kolašina)=Lipovska Bistrica, Kolašin|Lovincu=Lovinac|Malom Požarevcu=Mali Požarevac
Malom Selu (Plava)=Malo Selo, Plav|Mokrinju=Mokrinj|Moslavini=Moslavina|Mostaćima (Trebinja)=Mostaći, Trebinje
Mrčajevcima (Čačka)=Mrčajevci, Čačak|Negotinu=Negotin|Nišu=Niš|Njujorku (SAD)=Njujork, SAD|Novoj Bukovici=Nova Bukovica
Novoj Kršlji (Slunj)=Nova Kršlja, Slunj|Ogulinu=Ogulin|Oklaju=Oklaj|Osijeku=Osijek|Otocima (Bosanske Krupe)=Otoka, Bosanska Krupa|Pakracu=Pakrac
Piperskoj Stijeni (Titograda)=Piperska Stijena, Titograd|Poljima (Kolašina)=Polja, Kolašin|Poviji (Nikšića)=Povija, Nikšić
Poznanovcu=Poznanovec|Pošćenju (Šavnika)=Pošćenje, Šavnik|Premanturi (Pule)=Premantura, Pula|Prijepolju=Prijepolje|Puli=Pula
Ribnici=Ribnica|Ritopeku (Grocke)=Ritopek, Grocka|Ropočevu (Sopota)=Ropočevo, Sopot|Sanskom Mostu=Sanski Most|Sarajevu=Sarajevo
Silbašu (Bačke Palanke)=Silbaš, Bačka Palanka|Sinsinatiju (SAD)=Sinsinati, SAD|Sipiću (Kragujevca)=Sipić, Kragujevac|Skoplju=Skoplje
Skradinu=Skradin|Sl. Orahovici=Slavonska Orahovica|Somboru=Sombor|Splitu=Split|Staroj Pazovi=Stara Pazova
Straži (Slovenjgradeca)=Straža, Slovenj Gradec|Sumrakovcu (Boljevca)=Sumrakovac, Boljevac|Sutivanu (Braču)=Sutivan, Brač
Svetoj Mariji (Hrvatska)=Sveta Marija|Svetozarevu=Svetozarevo|Svilajncu=Svilajnac|Takovu (Uba)=Takovo, Ub|Titelu=Titel|Titogradu=Titograd
Tomićima (Crmnica)=Tomići, Crmnica|Topoli=Topola|Trstu=Trst|Ulcinju=Ulcinj|Valjevu=Valjevo|Vranju=Vranje|Vršcu=Vršac|Zadru=Zadar
Zagrebu=Zagreb|Zemunu=Zemun|Zlarinu=Zlarin|Zvorniku=Zvornik|Čakovcu=Čakovec|Čačku=Čačak|Šibeniku=Šibenik|Šidu=Šid|Špikadi=Špikada|Žepču=Žepče
Banjici=Banjica, Beograd|Baškom brdu=Baško brdo, Andrijevica|Beogradu (Banjici)=Banjica, Beograd|Biokovu=Biokovo
Bosanskom Petrovcu=Bosanski Petrovac|Bosni=Bosna|Bosutu=Bosut|Božidarevcu (Beograda)=Božidarevac, Beograd|Brajićima=Brajići
Brezovici=Brezovica|Crkvinama (Kolašina)=Crkvine, Kolašin|Dalmaciji=Dalmacija|Drežničkoj Gradini=Drežnička Gradina, Užice
Drugovcu (Smedereva)=Drugovac, Smederevo|Gomirju=Gomirje|Jadovnom=Jadovno|Klis-Grla=Klis-Grlo|Kosovskoj Mitrovici=Kosovska Mitrovica
Kraljskim Barama=Kraljske Bare|Krušljevu Selu=Krušljevo Selo|Lepoglavi=Lepoglava|Lici=Lika|Ljubljani=Ljubljana|Majevici=Majevica
Mariboru=Maribor|Našicama=Našice|Nemačkoj=Nemačka|Novom Sadu=Novi Sad|Obrež=Obrež|Olovu=Olovo|Piperima=Piperi|Plješevici=Plješevica
Rakovom Potoku=Rakov Potok|Ralje=Ralja|Remetincu=Remetinec|Selu Šumberku=Šumberk|Skeli (Obrenovca)=Skela, Obrenovac|Sloveniji=Slovenija
Sremskom frontu=Sremski front|Sremu=Srem|Staroj Gradiški=Stara Gradiška|Sutjesci=Sutjeska|Svetoj Nedelji=Sveta Nedelja
Titovom Užicu=Užice|Tovarniku=Tovarnik|Trnovu (Mrkonjićgrada)=Trnovo, Mrkonjić Grad|Velereči (Gornjeg Milanovca)=Velereč, Gornji Milanovac
Venčacu=Venčac|Vinkovcima=Vinkovci|Vrapču (Zagreba)=Vrapče, Zagreb|Vrčinu (Beograda)=Vrčin, Beograd|Čazme=Čazma|Đurđevu (Rače Kragujevačke)=Đurđevo, Rača Kragujevačka|Šapca=Šabac
""".strip().replace('\n', '|').split('|'))
NOT_PLACE = re.compile(r'\b(?:NOB-u|NOR-u|zatvoru|bolnici|borbi|logoru|policiji|Specijalnoj|koncentracionom|noći|okolini|aprilu)\b')


def date_of(text: str) -> tuple[str, str]:
    m = re.search(DATE, text)
    if not m:
        return '', ''
    day, roman, word, year = m.groups()
    if day and roman in ROMAN:
        return year, f'{year}-{ROMAN[roman]:02d}-{int(day):02d}'
    return year, f'{year}-{WORDS[word]:02d}' if word in WORDS else ''


def place_of(text: str) -> str:
    """"u Rakovom Potoku zbog aktivnog rada" -> "Rakovom Potoku": a capitalised place after u, na or kod, its bracket with it."""
    for m in re.finditer(r'(?:\b(?:u|na|kod)(?: selu| sela)? )((?:Sl\. )?[A-ZČĆŽŠĐ][\w-]*(?: [A-ZČĆŽŠĐ][\w-]*)*'
                         r'(?: kotaru| frontu| brdu| – Medin do)?)(?: \(([^)]*)\))?', text):
        if NOT_PLACE.search(m[1]):
            continue
        near = re.sub(r'^(?:kod|na|u|blizu|srez|između) ', '', m[2] or '')
        place = m[1] + (f' ({near})' if near and not near.startswith('Andrijevice i') else '')
        return PLACES[place]
    return ''


def entry(no: int, code: int, title: str, scan: int, kind: str, line: str, book: dict) -> dict:
    head, _, life = line.partition(';')
    life = life.strip()
    hero = 'narodni heroj' in line
    head = head.replace(', narodni heroj', '')
    maiden = re.search(r', rođ\. (\w+)', head)
    head = re.sub(r', rođ\. \w+|(?<=, )(?:dr|inž\.) ', '', head).rstrip('.')
    last, _, given = head.partition(', ')
    nick = re.search(r' – (.+)$| \((.+)\)$', given)
    if nick:
        given, nick = given[:nick.start()], nick[1] or nick[2]
    father = re.match(r'([A-ZČĆŽŠĐ]\.) ', given)
    if father:
        given = given[father.end():]
    birth = re.search(r'rođena? (?:(?:\d{1,2}\. [IVX]+|maja) )?1[89]\d\d', life)
    by, bd = date_of(birth[0]) if birth else ('', '')
    born_in = ''
    m = re.search(r'rođena? (?:[^;,(]*?1[89]\d\d\.?)? ?((?:u|na) [^;,(]+(?:\([^)]*\))?)', life)
    if m:
        born_in = place_of(m[1])
    death, dy, dd, place, typ = '', '', '', '', ''
    hits = [(x.start(), t) for k, t in KINDS for x in [re.search(rf'\b{k}', life)] if x]
    camp = re.search(r'logoru? (?:u )?(Jasenovac|Star(?:a|oj) Gradiš?ki?a?|Mauthauzen|Aušvic)', life)
    if hits:
        at, typ = min(hits)
        if 'uhvaćen' in life:
            at, typ = next((p, t) for p, t in hits if t == 'streljan')
        death = life[at:]
        dy, dd = date_of(re.sub(r'noći 14/', '', death))
        place = ('Stara Gradiška' if camp[1].startswith('Star') else camp[1]) if camp else \
            place_of(re.sub(r'\(opkoljen[^)]*\)', '', death))
    woman = bool(re.search(r'rođena|[lj]ana\b|obešena|ubijena|poginula', life))
    e = {'soldier_id': f'{PREFIX}{code}{no:05d}', 'name': ' '.join(x for x in (last, father and father[1], given) if x)
         + (f', {nick}' if nick else ''),
         'last_name': last, 'also': [maiden[1]] if maiden else [], 'first_name': given, 'nick': nick or '',
         'fathers_name': '', 'birth_year': by, 'birth_date': bd, 'born_in': born_in, 'death_year': dy, 'death_date': dd,
         'death_place': place, 'death_type': typ, 'survived': False, 'units': [],
         'additional_info': line if line.endswith('.') else line + '.', 'list': title, 'book_title': TITLE,
         'source_url': viewer_url(book, scan), 'source_page': scan - OFFSET}
    if woman:
        e['woman'] = True
    if e['soldier_id'][4:] in SAME:
        e['same_as'] = SAME[e['soldier_id'][4:]].split()
    if hero:
        e['hero'] = True
    if kind == 'a':
        e['role'] = 'activist'
    elif kind == 'p':
        e['role'] = 'participant'
    elif kind == 'r':
        e['reference_only'] = 'unstated'
    return {k: v for k, v in e.items() if v not in ('', None) or k in ('fathers_name', 'nick', 'birth_year', 'born_in')}


def main():
    book = load(f'{BOOK}.json')
    out = []
    for code, title, text in LISTS:
        for no, row in enumerate(text.strip().split('\n'), 1):
            at, line = row.split('|', 1)
            out.append(entry(no, code, title, int(at[:3]), at[3], line, book))
    (HERE / 'poreklo' / f'{BOOK}-entries.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    count = {k: sum((e.get('role') or ('only' if e.get('reference_only') else 'fighter')) == k for e in out)
             for k in ('fighter', 'activist', 'participant', 'only')}
    print(len(out), 'entries', count)
    if '--list' in sys.argv:
        for e in out:
            print(e['soldier_id'][4:], e['name'], '|', e.get('birth_date') or e['birth_year'], e['born_in'], '|',
                  e.get('death_type', '-'), e.get('death_date') or e.get('death_year', ''), e.get('death_place', ''))


if __name__ == '__main__':
    main()
