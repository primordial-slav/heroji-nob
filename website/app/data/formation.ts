// When each unit was formed: the home page groups the units under the year and orders them by this date.
// date is 'YYYY-MM-DD', or 'YYYY-MM' / 'YYYY' when the source gives no more. Every new unit needs an entry;
// until it has one it is listed after the dated units. Where sources disagree, the unit's own book wins.

export interface Formation {
  date: string
  place?: string
  source: string // where the date comes from
  note?: string
}

// The card text, taken from the unit's book when the unit was added
const FROM_CARD = 'knjiga jedinice (opis na kartici)'

export const formation: Record<string, Formation> = {
  'uzicki-odred': {
    date: '1941-07-07', place: 'Užice (Abacija)', source: 'https://znaci.org/00001/196_2.pdf',
    note: 'Odluka OK KPJ o formiranju odreda i štab; prve čete 28. jula 1941. Isto: znaci.org odrednica.',
  },
  'prva-proleterska-brigada': { date: '1941-12-21', source: FROM_CARD },
  'druga-proleterska-brigada': {
    date: '1942-03-01', place: 'Čajniče', source: 'https://znaci.org/00001/55_6.pdf',
    note: 'Monografija: dan osnivanja Brigade 1. mart 1942, obeležavan pred hotelskom zgradom u Čajniču.',
  },
  'treca-proleterska-brigada': { date: '1942-06-05', source: FROM_CARD },
  'prva-licka-brigada': {
    date: '1942-07-08', place: 'Ilići kod vrela Mrežnice', source: 'https://znaci.org/00001/137_2.pdf',
    note: 'Knjiga: štab radi od druge polovine juna; brigada prvi put postrojena 8. jula 1942.',
  },
  '2-krajiska-brigada': { date: '1942-08-02', source: FROM_CARD },
  'druga-licka-brigada': {
    date: '1942-08-18', place: 'Laudonov gaj (Krbavsko polje)', source: 'https://znaci.org/00001/110_1.pdf',
    note: 'Neki dokumenti navode 14. ili 20. avgust; hr.wikipedia 19. avgust.',
  },
  '3-krajiska-proleterska-brigada': { date: '1942-08-22', place: 'Kamenica kod Drvara', source: FROM_CARD },
  '4-pomorski-sektor': {
    date: '1943-10-30', place: 'Hvar', source: 'https://znaci.org/00003/652.pdf',
    note: 'Pribilović, Četvrti pomorski obalni sektor Mornarice NOVJ: „Štab IV pomorskog obalnog sektora uspostavljen je, odnosno počeo je djelovati 30. oktobra 1943. u Hvaru“; do nove podele obale 10. novembra 1943. zvao se III POS (Prilog IX, str. 484).',
  },
  'ernst-telman': {
    date: '1943-08-15', place: 'Slatinski Drenovac', source: 'https://znaci.org/00001/127.pdf',
    note: 'Redžić, Telmanovci, str. 7: „Četa »Ernest Telman« formirana je 15. avgusta 1943. u selu Slatinskom Drenovcu, dijelu zvanom Đuričići, nedaleko od Podravske Slatine“; „od 14. novembra 1944. godine četa »Ernest Telman« prestala je da postoji“ (str. 63).',
  },
  'viski-bataljon': {
    date: '1944-01', place: 'Vis', source: 'https://znaci.org/00003/804.pdf',
    note: 'Huljić, Vis 1941-1945, str. 539: „Viški dobrovoljački bataljon formiran je siječnja 1944. god. radi pojačanja obrambenih snaga na otoku. Rasformiran je koncem travnja 1944. godine“.',
  },
  'kokrski-odred': {
    date: '1942-06-18', place: 'Kališče pod Storžičem', source: 'https://znaci.org/00003/1046.pdf',
    note: 'Jan, Kokrški odred I, str. 234: „Odlok o ustanovitvi Kokrškega odreda je bil torej dokončno realiziran 18. junija 1942 na Kališču“; drugi Kokrški odred „je bil sestavljen 27. avgusta 1944. leta, in sicer v Dragi pri Begunjah“ (II, str. 146).',
  },
  'cankarjev-bataljon': {
    date: '1941-08-05', place: 'Vodiška planina (Jelovica)', source: 'https://znaci.org/00003/1080.pdf',
    note: 'Jan, Cankarjev bataljon in dražgoška bitka, str. 11 i 16: bataljon je „ustanovljen sredi vročega poletja: 5. avgusta 1941“, na Vodiški planini iz Jeseniške in Jelovške čete.',
  },
  'novosadski-odred': {
    date: '1944-08-28', place: 'Palenkašev salaš kod Bačkog Petrovca', source: 'https://znaci.org/00003/2851.pdf',
    note: 'Sanader, Novosadski partizanski odred - dva puta rođen, str. 10 i 56-57: odred iz 1941. ponovo je „formiran u avgustu 1944. godine na Palenkašovom salašu kod Bačkog Petrovca“, po naredbi broj 3 štaba Bačkobaranjske operativne zone od 28. avgusta 1944.',
  },
  'deveta-brigada': {
    date: '1943-09-14', place: 'Zdenska vas', source: 'https://znaci.org/00003/2849.pdf',
    note: 'Kraševec, Deveta brigada I, str. 23: „tega dne je bila z odredbo ustanovljena 18. divizija NOV in POJ, ki so jo sestavljale: 8. brigada, Levstikova, 9. brigada, sestavljena iz bataljonov Zapadnodolenjskega odreda, in 10. brigada“ (Odredba Glavnega štaba Slovenije z dne 14. septembra 1943); zborno mesto Zdenska vas.',
  },
  '4-prekomorska-brigada': {
    date: '1944-09-07', place: 'Bari (Italija)', source: 'https://znaci.org/00003/783.pdf',
    note: 'Pervanje i Hočevar, Četrta prekomorska brigada, str. 105: „Brigada je dobila naziv po vrstnem redu ustanovitve prekomorskih brigad, in sicer Četrta prekomorska brigada. Ustanovljena je bila 7. septembra 1944.“',
  },
  '9-srpska-brigada': {
    date: '1944-03-11', place: 'Rečica', source: 'https://znaci.org/00001/121_1.pdf',
    note: 'Deveta srpska udarna brigada u stroju i s narodom, „Rođenje Devete / Stroj u Rečici“: „Ovo poglavlje Spomen knjige govori o 11. martu 1944. — danu osnivanja Devete srpske brigade u Rečici.“',
  },
  'kozjanski-odred': {
    date: '1944-04-27', place: 'Kozjansko', source: 'https://znaci.org/00003/2086.pdf',
    note: 'Teropšič, Kozjanski odred II, str. 70 (izvori): Marjan Jerin, „Dan ustanovitve Kozjanskega odreda 27. 4. 1944“; Milan Kostevc, „Ustanovitev Kozjanskega bataljona 16. 3. 1944 in borbe do ustanovitve Kozjanskega odreda 27. 4. 1944“.',
  },
  'proleterski-bataljon-bk': {
    date: '1942-03-25', place: 'Čelinac', source: 'https://znaci.org/00003/490.pdf',
    note: 'Trikić i Repajić, Proleterski bataljon Bosanske krajine, str. 47: „Formiranju 1. krajiškog proleterskog bataljona, 25. marta 1942. godine, prisustvovali su najviši rukovodioci narodnooslobodilačkog pokreta u Bosanskoj krajini“; toga dana u Čelincu je bio narodni zbor.',
  },
  '1-tenkovski-bataljon': {
    date: '1943-09-21', place: 'Lika', source: 'https://znaci.org/00003/543.pdf',
    note: 'Vidaković, Prvi tenkovski bataljon, str. 125: „Odluku o formiranju tenkovskog bataljona doneo je Glavni štab NOV i PO Hrvatske 21. septembra 1943. godine“, od Tenkovske čete 1. korpusa (formirane 5. marta 1943), a ova od Prvog tenkovskog voda u Korenici.',
  },
  '3-diverzantski-odred': {
    date: '1944-09-07', place: 'Pobjenik kod Čazme', source: 'https://znaci.org/00003/541.pdf',
    note: 'Karanović, Treći diverzantski odred, str. 196-197: „u Pobjeniku kod Čazme na području Moslavine 7. 9. 1944. formiran Štab grupe diverzantskih odreda“; „Istog dana, također u Pobjeniku, formiran je Štab 3. diverzantskog odreda“, od 3. diverzantskog bataljona.',
  },
  '1-2-prekomorska-brigada': {
    date: '1943-10', place: 'Carbonara kod Barija (Italija)', source: 'https://znaci.org/00003/769.pdf',
    note: 'Vilhar i Klun, Prva in druga prekomorska brigada: prva se formirala u logoru Carbonara u oktobru 1943 (str. 242-243); za drugu „so bili trije bataljoni ... formirani 20. oktobra 1943; zaradi česar mora veljati ta datum tudi za osnovanje 2. prekomorske brigade“ (str. 268).',
  },
  '5-prekomorska-brigada': {
    date: '1944-12-23', place: 'Split', source: 'https://znaci.org/00003/816.pdf',
    note: 'Peta prekomorska brigada, str. 136: „Uradna ustanovitev brigade datira z dne 23. decembra 1944. Tega dne je bil v Splitu formiran štab brigade in ustanovljene so bile brigadne enote, razen 4. bataljona, ki je bil formiran 5. januarja 1945.“',
  },
  'sercerjeva-brigada': {
    date: '1942-10-06', place: 'Mokrc', source: 'https://znaci.org/00003/813.pdf',
    note: 'Ambrožič-Novljan, Šercerjeva brigada I, str. 16: „Tako je bila 6. oktobra 1942 popoldne opravljena na Mokrcu ustanovitev IV. slovenske narodnoosvobodilne udarne brigade Ljuba Šercerja“ (jasa Pri debeli bukvi).',
  },
  'kosovelova-brigada': {
    date: '1943-09-23', place: 'Gabrovica (Kras)', source: 'https://znaci.org/00003/773.pdf',
    note: 'Petelin, Kosovelova brigada, str. 25 i 37-38: operativni štab za zapadnu Sloveniju naredio je 23. septembra 1943. obrazovanje primorskih brigada; štab brigade sastao se 24. septembra u Gabrovici; spisak komandnog kadra počinje 23. septembrom 1943.',
  },
  'eskadrile-novj': {
    date: '1944-04-22', place: 'Benina (Libija)', source: 'https://znaci.org/00001/115_2.pdf',
    note: 'Pejčić, Prva i druga eskadrila NOVJ: „Prva eskadrila NOVJ formirana je 22. aprila 1944. na aerodromu Benina u Libiji“ kao No. 352 (Yugoslav) Squadron; druga, No. 351, „1. jula 1944.“',
  },
  '42-vazduhoplovna-divizija': {
    date: '1944-12-29', place: 'Zemun', source: 'https://znaci.org/00001/238_2.pdf',
    note: 'Pejčić, 42. vazduhoplovna divizija: „29. decembar 1944. smatra se datumom obrazovanja i formiranja 42. divizije“; štab je naređen usmenom naredbom Štaba Vazduhoplovstva NOVJ u Zemunu od 5. januara 1945.',
  },
  '18-srpska-brigada': {
    date: '1944-06', place: 'Veliki Jastrebac (Toplica)', source: 'https://znaci.org/00001/88_2.pdf',
    note: 'Milosavljević, Osamnaesta srpska brigada (pogl. „Pripreme i formiranje 18. brigade“): naredba o formiranju nije sačuvana; po kazivanju boraca u brigadu se stupalo „između 3. i 8. juna 1944. godine, a mnogi i najviše 6. juni“, pod Velikim Jastrepcem (Vojna enciklopedija navodi Gornju Bresnicu, autor to ne prihvata).',
  },
  '5-srpska-brigada': {
    date: '1944-01-14', place: 'Velika Plana (Prokuplje)', source: 'https://znaci.org/00001/86_2.pdf',
    note: 'Jovanović, Mirčetić, Peta srpska NOU brigada (pogl. „Brigada je rođena“): Treća južnomoravska brigada formirana je naredbom Glavnog štaba NOV i PO Srbije; o njenom osnivanju „tog dana, 14. januara 1944. godine … u selu Velika Plana (toplička) kod Prokuplja“ izveštava Nedeljko Karaičić.',
  },
  'cacanski-odred': {
    date: '1941-07-06', place: 'Kulinovci (Čačak)', source: 'https://znaci.org/00001/51_4.pdf',
    note: 'Pantelić, Marinković, Nikšić, Čačanski NOP odred (pogl. „Formiranje Čačanskog NOP odreda“): na sastanku Okružnog komiteta KPJ „u Kulinovcima, u kući braće Desimira i Ratka Vasiljevića, 6. jula“ imenovan je štab odreda; ustanak je počeo sutradan, na Ivanjdan 7. jula, kod manastira Stjenik.',
  },
  'mostarski-bataljon': {
    date: '1941-09', place: 'Konjic', source: 'https://znaci.org/00001/182_3.pdf',
    note: 'Ćemalović, Mostarski bataljon: spisak počinje „Borcima Konjičkog bataljona (septembar 1941 — juni 1942)“; na savetovanju na Tisovici 21. juna 1942. odlučeno je da se bataljon „umjesto Konjički … nazove Mostarski bataljon, što je u stvari bio od svog osnutka“ (str. 93).',
  },
  '13-krajiska-brigada': {
    date: '1943-08-23', place: 'Ribnik (Ključ)', source: 'https://znaci.org/00001/263_2.pdf',
    note: 'Zorić, Trinaesta krajiška brigada (str. 24): „Dvadeset trećeg avgusta Štab 2. NOU bosanskog korpusa izdao je naređenje kojim je Ribnički NOP odred proglasio 13. krajiškom brigadom“; odred je tada čistio Manjaču od četnika. Mesto je kraj odreda, ne mesto proglašenja.',
  },
  '1-krajiska-brigada': {
    date: '1942-05-21', place: 'Lamovita (Prijedor)', source: 'https://znaci.org/00001/226_1.pdf',
    note: 'Gončin, Rauš, Prva krajiška udarna proleterska brigada (str. 7): kolone boraca su „21. maja 1942. godine“ pristizale u dvorište škole pod Kozarom, iznad Lamovite, na drumu između Prijedora i Banjaluke.',
  },
  '1-dalmatinska-brigada': {
    date: '1942-09-06', place: 'Dobro kod Livna', source: 'https://znaci.org/00001/108_3.pdf',
    note: 'znaci.org odrednica: 5. 9. 1942.',
  },
  '4-krajiska-brigada': { date: '1942-09-09', place: 'Tičevo kod Bosanskog Grahova', source: FROM_CARD },
  '5-kozaracka-brigada': { date: '1942-09-23', place: 'Kozara', source: FROM_CARD },
  '2-dalmatinska-brigada': { date: '1942-10-03', source: FROM_CARD },
  '6-krajiska-brigada': { date: '1942-10-14', source: FROM_CARD },
  '13-proleterska-brigada': { date: '1942-11-07', source: FROM_CARD },
  '8-krajiska-brigada': { date: '1942-12-28', place: 'Cazin', source: FROM_CARD },
  '16-slavonska-omladinska-brigada': {
    date: '1942-12-29', place: 'Gornji Borki kod Daruvara', source: 'https://znaci.org/00002/407.pdf',
    note: 'Bataljoni se okupili 30–31. decembra; znaci.org odrednica: 30. 12. 1942.',
  },
  '17-slavonska-brigada': { date: '1942-12-30', place: 'kod Voćina', source: FROM_CARD },
  '18-slavonska-brigada': { date: '1943-02-11', place: 'Mijača kod Pakraca', source: FROM_CARD },
  'prva-vojvodjanska-brigada': {
    date: '1943-04-11', place: 'Brđani na Majevici', source: 'https://znaci.org/00001/132_1.pdf',
    note: 'Isto: znaci.org odrednica. Kartica je ranije navodila 1944.',
  },
  '2-vojvodjanska-brigada': { date: '1943-04-20', place: 'Majevica', source: FROM_CARD },
  '21-slavonska-brigada': {
    date: '1943-05-17', place: 'Orljavac kod Slavonske Požege', source: 'https://znaci.org/00001/254_1.pdf',
    note: 'znaci.org odrednica: s. Slatinski Drenovac.',
  },
  '4-banijska-brigada': {
    date: '1943-06-30', place: 'Obijaj (Banija)', source: 'https://znaci.org/00001/188_1.pdf',
    note: 'Formirana kao 2. brigada Unske operativne grupe; datum 1. 5. 1943. u odrednici odnosi se na drugu brigadu.',
  },
  'ljubljanska-brigada': { date: '1943-09-11', source: FROM_CARD },
  '4-splitska-brigada': { date: '1943-09', source: FROM_CARD },
  '25-brodska-brigada': {
    date: '1943-10-01', place: 'kod Slavonske Orahovice', source: 'https://znaci.org/00001/262_2.pdf',
    note: 'Knjiga pokazuje da je raniji datum 29. 9. 1943. pogrešan.',
  },
  '1-sumadijska-brigada': { date: '1943-10-05', source: FROM_CARD },
  '17-majevicka-brigada': {
    date: '1943-10-10', place: 'okolina Tuzle', source: 'https://znaci.org/odrednica.php?slug=17-majevicka-udarna-brigada',
    note: 'bs.wikipedia: 16. 10. 1943, Tuzla (svečana smotra). Knjiga brigade nije proverena.',
  },
  '19-bircanska-brigada': {
    date: '1943-10-24', place: 'Vlasenica', source: 'https://znaci.org/00001/267_2.pdf',
    note: 'bs.wikipedia: 23. 10. 1943.',
  },
  'tuzlanski-odred': {
    date: '1943-10-24', place: 'Tuzla', source: 'https://znaci.org/odrednica.php?slug=tuzla',
    note: 'sr.wikipedia (Vojna enciklopedija): 29. 10. 1943. Knjiga odreda nije proverena.',
  },
  '4-srpska-brigada': {
    date: '1943-11-20', place: 'Buci kod Kruševca', source: 'https://znaci.org/00001/149_2.pdf',
    note: 'Svečano postrojavanje 21. novembra; znaci.org odrednica: 21. 11. 1943.',
  },
  '32-zagorska-divizija': {
    date: '1943-12-12', place: 'Kalnik', source: 'https://znaci.org/odrednica.php?slug=32-zagorska-divizija-novj',
    note: 'Mesto prema hr.wikipedia; monografija nije proverena.',
  },
  '7-crnogorska-brigada': {
    date: '1943-12-30', place: 'Kolašin', source: 'https://znaci.org/00001/64_2.pdf',
    note: 'znaci.org odrednica: s. Vlahovići kod Kolašina.',
  },
  '8-crnogorska-brigada': { date: '1944-02-25', place: 'Berane', source: 'https://znaci.org/00001/275_1.pdf' },
  '14-srpska-brigada': {
    date: '1944-06-17', place: 'Ribare kod Đunisa', source: 'https://znaci.org/00001/66_3.pdf',
    note: 'Naredba pročitana 14. juna; smotra 17. juna usvojena kao dan formiranja.',
  },
  '25-srpska-divizija': { date: '1944-06-21', place: 'kod Jošanice u Pustoj reci', source: FROM_CARD },
  '7-vojvodjanska-brigada': { date: '1944-07-02', place: 'salaš Mušickog kod Batrovaca', source: 'https://znaci.org/00001/73_2.pdf' },
  '53-srednjobosanska-divizija': {
    date: '1944-07-23', place: 'srednja Bosna', source: 'https://znaci.org/00003/712.pdf',
    note: 'Štab počeo s radom 23. jula 1944; ime 53. od 15. decembra 1944.',
  },
  '25-srpska-brigada': {
    date: '1944-09-01', place: 'Strelac kod Pirota', source: 'https://znaci.org/00001/215_4.pdf',
    note: 'Naredba 22. divizije 6. 9. 1944; znaci.org i bs.wikipedia: 6. 9. 1944.',
  },
  '21-tuzlanska-brigada': { date: '1944-09-19', place: 'Pašabunar kod Tuzle', source: 'https://znaci.org/00001/250_2.pdf' },
  '4-proleterska-brigada': {
    date: '1942-06-10', source: 'https://znaci.org/00001/148.htm',
    note: 'Knjiga brigade (Janković): spisak boraca „na dan formiranja, 10. jun 1942.“ znaci.org odrednica: 17. 6. 1942, s. Ljubina na Zelengori.',
  },
  '5-proleterska-brigada': {
    date: '1942-06-12', place: 'Smriječno kod Šavnika', source: 'https://znaci.org/odrednica.php?slug=5-proterska-crnogorska-udarna-brigada',
    note: 'Odluka VŠ o formiranju 4. i 5. proleterske 10. 6. 1942. Knjiga brigade nije proverena.',
  },
  '6-istocnobosanska-brigada': {
    date: '1942-08-02', place: 'Šekovići kod Vlasenice', source: 'https://znaci.org/odrednica.php?slug=6-istocnobosanska-proleterska-udarna-brigada',
    note: 'Od Grupe udarnih istočnobosanskih bataljona. Knjiga brigade nije proverena.',
  },
  '10-hercegovacka-brigada': {
    date: '1942-08-10', place: 'kod Donjeg Malovana, blizu Kupresa', source: 'https://znaci.org/odrednica.php?slug=10-hercegovacka-udarna-brigada',
    note: 'Od Hercegovačkog NOP odreda i Mostarskog partizanskog bataljona. Knjiga brigade nije proverena.',
  },
  '7-banijska-brigada': {
    date: '1942-09-02', source: 'https://znaci.org/00001/63_1.pdf',
    note: 'Knjiga brigade (Đurić): Glavni štab Hrvatske naredio formiranje 2. 9. 1942, dok su bataljoni Banijskog odreda bili na putu za Moslavinu; kao brigada postrojeni nešto kasnije. sr.wikipedia: 2. 9. 1942, u Moslavini.',
  },
  '8-banijska-brigada': {
    date: '1942-09-07', place: 'Obljaj kod Gline', source: 'https://znaci.org/odrednica.php?slug=8-banijska-udarna-brigada',
    note: 'Formirana kao 8. hrvatska NO brigada, od 1, 2. i 4. bataljona Banijskog NOP odreda. Knjiga brigade nije proverena.',
  },
  '3-dalmatinska-brigada': {
    date: '1942-11-12', place: 'Vrba kod Sinja', source: 'https://znaci.org/odrednica.php?slug=3-dalmatinska-udarna-brigada',
    note: 'Od Mosećkog i Mosorskog partizanskog bataljona i Rogozničke čete. Rasformirana 6. 6. 1943. na Sutjesci, kasnije ponovo formirana.',
  },
  '9-dalmatinska-divizija': {
    date: '1943-02-11', place: 'Livno', source: 'https://znaci.org/00001/187.htm',
    note: 'Egić, Dva rođenja Devete dalmatinske divizije (str. 14): „Odmah nakon sjednice PK KPH za Dalmaciju, održane u Livnu 11. februara 1943. godine, u jeku četvrte neprijateljske ofanzive formirana je 9. dalmatinska divizija“, od 3, 4. i 5. brigade; na dan formiranja 2.119 boraca.',
  },
  '16-banijska-brigada': {
    date: '1942-12-26', place: 'Klasnić', source: 'https://znaci.org/odrednica.php?slug=16-banijska-udarna-brigada',
    note: 'Formirana kao 16. hrvatska NO brigada, od po jednog bataljona 7, 8. i 15. hrvatske brigade; odrednica: „s. Klasnić (kod Ogulina)“. Rasformirana 30. 6. 1943.',
  },
  '7-krajiska-brigada': {
    date: '1942-12-27', place: 'Orahovljani kod Ključa', source: 'https://znaci.org/odrednica.php?slug=7-krajiska-udarna-brigada',
    note: 'Od krajiške polubrigade i delova 3. krajiškog NOP odreda. Knjiga brigade nije proverena.',
  },
  '15-majevicka-brigada': {
    date: '1943-04-11', source: 'https://znaci.org/odrednica.php?slug=15-majevicka-udarna-brigada',
    note: 'Majevička grupa udarnih bataljona preimenovana u Majevičku NOU brigadu, kasnije 1. pa 15. majevička. sr.wikipedia: 23. 3. 1943. Knjiga brigade nije proverena.',
  },
  '12-dalmatinska-brigada': {
    date: '1943-09-15', place: 'Brač, Hvar, Vis i Šolta', source: 'https://znaci.org/00001/80_7.pdf',
    note: 'Knjiga brigade (Anić) računa brigadu od 15. rujna 1943. znaci.org odrednica: 21. 9. 1943, na Braču, Hvaru, Visu i Šolti.',
  },
  '3-makedonska-brigada': {
    date: '1944-02-26', place: 'Žegljane kod Kumanova', source: 'https://znaci.org/00001/71_2.pdf',
    note: 'Knjiga brigade (Mihailovski), str. 24: formirana u školskom dvorištu sela Žegnjana (Žegljane), 26. februara 1944.',
  },
  '18-hrvatska-brigada': {
    date: '1943-10-10', place: 'kod Tuzle (proglašena u Husinu 17. 10.)', source: 'https://znaci.org/00001/251_2.pdf',
    note: 'Knjiga brigade, str. 25-26: zvanično formirana 10. oktobra 1943; svečano proglašenje i smotra 17. oktobra u Husinu.',
  },
  '11-dalmatinska-brigada': {
    date: '1943-10-02', place: 'Biokovo', source: 'https://znaci.org/00003/547.pdf',
    note: 'Knjiga brigade (Rako, Družijanić), str. 24: prvi put se postrojila 2. oktobra 1943, na Biokovu (Kozica).',
  },
  '12-krajiska-brigada': {
    date: '1943-02-19', place: 'Drinić', source: 'https://znaci.org/00001/168_2.pdf',
    note: 'Knjiga brigade, str. 36-37: formirana između 12. i 24. februara 1943. u Driniću; 19. februara formirani Štab, dva bataljona i Prateći vod (kao 12. krajiška polubrigada).',
  },
  '17-srpska-brigada': {
    date: '1944-06-02', place: 'Mehane kod Kuršumlije', source: 'https://znaci.org/odrednica.php?slug=17-srpska-brigada',
    note: 'Hronologija na znaci.org: 2. 6. 1944. kod s. Mejane (blizu Kuršumlije) GŠ za Srbiju formirao 17. srpsku NO brigadu; knjiga brigade beleži proslavu godišnjice u s. Mehane 2. 6. 1947.',
  },
  '14-srednjobosanska-brigada': {
    date: '1943-10-17', place: 'Cer kod Prnjavora', source: 'https://znaci.org/00003/579.pdf',
    note: 'Knjiga brigade (Samardžija), str. 7-8: svečani čin formiranja određen za nedjelju 17. oktobra 1943. na Ceru kod Prnjavora (naredba štaba 11. divizije od 15. oktobra).',
  },
  '3-vojvodjanska-brigada': {
    date: '1943-05-15', place: 'Srem', source: 'https://znaci.org/00001/70_2.pdf',
    note: 'Knjiga brigade (Panić): autor uzima 15. maj 1943, kada je odluka o formiranju 3. grupe vojvođanskih udarnih bataljona saopštena komandantu; drugi autori uzimaju 2. jun 1943.',
  },
  'kalnicki-odred': {
    date: '1942-10-10', place: 'Bijela kod Daruvara', source: 'https://znaci.org/00003/558.pdf',
    note: 'Knjiga odreda (Milićević, str. 75): formirao ga je štab III. operativne zone u selu Bijela, istočno od Daruvara.',
  },
  'posavsko-trebavski-odred': {
    date: '1944-02-04', place: 'kod Gradačca', source: 'https://znaci.org/00001/302.pdf',
    note: 'Knjiga odreda (Tihić): spajanjem bataljona Posavskog (formiran 17. septembra 1943. u Obudovcu) i Trebavskog NOP odreda (20. septembra 1943. u Skugriću).',
  },
  '8-kordunaska-divizija': {
    date: '1942-11-22', place: 'Crevarska Strana na Petrovoj gori', source: 'https://znaci.org/00003/571.pdf',
    note: 'Zbornik HAK knj. 9: Naredba br. 95 Vrhovnog štaba od 22. novembra 1942; štab konstituisan u Suvoj Perni, divizija postrojena u Crevarskoj Strani.',
  },
  'cankarjeva-brigada': {
    date: '1942-09-28', place: 'Lapinje na Kočevskom', source: 'https://znaci.org/00003/767.pdf',
    note: 'Knjiga brigade (Ambrožič-Novljan, str. 26): ustanovni miting 28. septembra 1942. kod Lapinja, po dnevniku Glavnog štaba; često se navode 23. i 24. septembar.',
  },
  'gubceva-brigada': {
    date: '1942-09-04', place: 'Trebelno nad Mokronogom', source: 'https://znaci.org/00003/782.pdf',
    note: 'Knjiga brigade (Ambrožič-Novljan, str. 9): ustanovni miting u šumi južno od sela Trebelno.',
  },
  'dvanajsta-brigada': {
    date: '1943-09-24', place: 'Mokronog', source: 'https://znaci.org/00003/814.pdf',
    note: 'Knjiga brigade (Ambrožič-Novljan): ustanovni miting u Mokronogu; brigada nastala od jezgra Šlandrove brigade i 4. bataljona Gubčeve.',
  },
  'gradnikova-brigada': {
    date: '1943-04', place: 'Golobar kod Bovca', source: 'https://znaci.org/00003/825.pdf',
    note: 'Knjiga brigade (Petelin): od Severnoprimorskog odreda; ustanovni zbor na Golobaru na uskrsni ponedeljak, 26. aprila 1943, razbio je napad Italijana.',
  },
  'zidanskova-brigada': {
    date: '1944-01-08', place: 'Sv. Primož na Pohorju', source: 'https://znaci.org/00003/776.pdf',
    note: 'Knjiga brigade (Fajdiga): od Pohorskog odreda.',
  },
  'skofjeloski-odred': {
    date: '1944-07-30', place: 'Škofjeloški hribi', source: 'https://znaci.org/00003/809.pdf',
    note: 'Knjiga odreda (Lotrič): ukaz Glavnog štaba NOV i PO Slovenije od 30. jula 1944. o osnivanju Škofjeloškog i Kokrškog odreda.',
  },
  'istrski-odred': {
    date: '1943-10-07', place: 'Brkini', source: 'https://znaci.org/00003/811.pdf',
    note: 'Knjiga odreda (Zadnik, str. 86): štab 14. divizije dao je novoj jedinici ime pri osnivanju 7. oktobra 1943.',
  },
  'zapadnodolenjski-odred': {
    date: '1942-06', place: 'Dolenjska', source: 'https://znaci.org/00003/808.pdf',
    note: 'Knjiga odreda (Kraševec, str. 18): osnovan 24. ili 25. juna 1942, pri preuređenju 3. i stvaranju 5. grupe odreda, uglavnom od boraca rasformiranog Dolenjskog odreda.',
  },
  'braciceva-brigada': {
    date: '1943-09-23', place: 'Knežja Njiva, Loška dolina', source: 'https://znaci.org/00003/775.pdf',
    note: 'Knjiga brigade, II. deo (Fajdiga, str. 701): 13. SNOUB Mirko Bračič; do 3. oktobra 1943. SNOB-Loška.',
  },
  'tomsiceva-brigada': {
    date: '1942-07-16', place: 'Cesta na Kočevskem', source: 'https://znaci.org/00003/787.pdf',
    note: 'Strle, Tomšičeva brigada, 2. knjiga (str. 20-24): toga dana je na Cesti osnovan 2. proleterski udarni bataljon, i taj dan je proglašen danom osnivanja 1. SPUB Toneta Tomšiča.',
  },
  '1-slovenska-artilerijska-brigada': {
    date: '1944-05-06', place: 'Lašče', source: 'https://znaci.org/00003/826.pdf',
    note: 'Lah, Prva slovenska artilerijska brigada (str. 149-151): odluka Glavnog štaba NOV i PO Slovenije br. 320 od 6. maja 1944; 7. maja pročitana je artiljercima XV. i XVIII. divizije okupljenim u Laščama.',
  },
  'artilerija-9-korpusa': {
    date: '1944-06-14', place: 'Gornji Lokovec', source: 'https://znaci.org/00003/824.pdf',
    note: 'Lah, Artilerija 9. korpusa (str. 101-102): toga dana je imenovan štab artiljerije 9. korpusa i potčinjen mu divizion 31. divizije; spomenik na Gornjem Lokovcu.',
  },
  '19-srpska-brigada': {
    date: '1944-06-12', place: 'Gornja Jošanica', source: 'https://znaci.org/00001/87_1.pdf',
    note: 'Pejčić, Devetnaesta srpska brigada, gl. I (str. 17): formirana u selu Gornja Jošanica 12. juna 1944; jezgro je bio 1. bataljon iz 16. srpske brigade.',
  },
  '22-srpska-brigada': {
    date: '1944-09-12', place: 'Brdnjak kod Drugovca', source: 'https://znaci.org/00003/445.pdf',
    note: 'Gončin, 22. srpska kosmajska brigada (pogl. Svečanost na Brdnjaku): brigada je proglašena na Brdnjaku, između Drugovca i Selevca; spiskovi beleže svakog borca prvog sastava sa 12. 9. 1944.',
  },
  '12-vojvodjanska-brigada': {
    date: '1944-10-08', place: 'Vojlovica kod Pančeva', source: 'https://znaci.org/00003/443.pdf',
    note: 'Popov, 12. vojvođanska udarna brigada (pogl. Vojlovica, 8. oktobra): naredba Glavnog štaba NOV i PO Vojvodine o formiranju pročitana je na trgu u Vojlovici pred više od 2.000 boraca.',
  },
  '4-vojvodjanska-brigada': {
    date: '1943-10-07', place: 'šuma Varadin kod Višnjićeva', source: 'https://znaci.org/00001/230_2.pdf',
    note: 'Lagator, Četvrta vojvođanska brigada (pogl. Formiranje brigade): Glavni štab Vojvodine izdao je naredbu o formiranju 27. septembra; 7. oktobra 1943. brigada je svečano proglašena u šumi Varadin kod sela Grk (Višnjićevo).',
  },
  '1-kosovsko-metohijska-brigada': {
    date: '1944-06-24', place: 'Zbaždi', source: 'https://znaci.org/00001/185_7.pdf',
    note: 'Milković, Prva kosovsko-metohijska brigada (pogl. Brigada nova - borci stari): formirana 24. juna 1944. u selu Zbaždi od kosovsko-metohijskih bataljona Prve makedonsko-kosovske brigade; autor odbacuje druge datume iz komentara Zbornika.',
  },
  '8-vojvodjanska-brigada': {
    date: '1944-09-12', place: 'Jabuka na Fruškoj gori', source: 'https://znaci.org/00001/184_2.pdf',
    note: 'Božić, Rovovi i mostobrani (pogl. Formiranje Osme vojvođanske udarne brigade): na osnovu naredbe Glavnog štaba NOV i PO Vojvodine br. 28 od 11. septembra, formirana 12. septembra 1944. na fruškogorskom proplanku Jabuka.',
  },
  '19-sjevernodalmatinska-divizija': {
    date: '1943-10-11', place: 'Biovičino Selo', source: 'https://znaci.org/00003/575.pdf',
    note: 'Grgurević, Devetnaesta sjevernodalmatinska divizija (pogl. Formiranje): naredba Vrhovnog štaba od 4. oktobra 1943; svečano formiranje 11. oktobra 1943. u Biovičinom Selu (Bukovica).',
  },
  '21-srpska-brigada': {
    date: '1944-05-10', place: 'Trebež kod Darosave', source: 'https://znaci.org/00001/197_9.pdf',
    note: 'Đuković, Druga šumadijska - 21. srpska brigada (pogl. Formiranje brigade): 10. maja 1944. u mestu Trebež, na njivi Tanasija Ćirića iz Darosave, prvi put se postrojila 2. šumadijska brigada; borci su položili zakletvu.',
  },
  '14-hercegovacka-brigada': {
    date: '1944-09-04', place: 'Ljubinje', source: 'https://znaci.org/00001/268_2.pdf',
    note: 'Četrnaesta hercegovačka omladinska NOU brigada (Beograd 1988), pogl. Formiranje brigade: naredbom štaba 29. hercegovačke NOU divizije od 4. septembra 1944. godine u rejonu Ljubinja formirana je 14. brigada.',
  },
  '5-vojvodjanska-brigada': {
    date: '1943-11-15', place: 'Obršine (Majevica)', source: 'https://znaci.org/00001/81_1.pdf',
    note: 'Mraović, Peta vojvođanska brigada (pogl. Formiranje Pete vojvođanske brigade): komandant i komesar su 15. novembra pozvani u Štab XVI divizije; „Prema tome, Brigada je formirana 15. novembra 1943.“ Prvo okupljanje i smotra 17. novembra u selu Obršinama (posleratni napisi navode 17. XI u Ratkovićima, što dokumenta ne potvrđuju).',
  },
  '6-vojvodjanska-brigada': {
    date: '1944-01-17', place: 'Jabučje kod Sremske Rače', source: 'https://znaci.org/00001/252_2.pdf',
    note: 'Ninković, Šesta vojvođanska udarna brigada (Glava I): „Sedamnaesti januar bio je sunčan i prohladan. Tačno u 10 časova izvršena je smotra, a postrojenim borcima na Jabučju, južno od Sremske Rače, pročitana je naredba Glavnog štaba Vojvodine o formiranju 6. vojvođanske brigade“ (naredba br. 1 od 10. januara 1944).',
  },
  '13-vojvodjanska-brigada': {
    date: '1944-10-14', place: 'Kikinda', source: 'https://znaci.org/00003/431.pdf',
    note: 'Momčilović, Kako do brigade (pogl. Brigada u stroju, str. 583): „Četrnaestog oktobra na poljani koja se prostirala na južnoj strani od Kikinde bila je postavljena mala tribina“; brigada se postrojila i položila zakletvu pred narodom Kikinde. Prva naredba Štaba brigade nosi datum od 13. oktobra.',
  },
  '7-srpska-brigada': {
    date: '1944-02-04', place: 'Jabukovik (Crna Trava)', source: 'https://znaci.org/00001/277_3.pdf',
    note: 'Zlatković, Bakić, Sedma srpska brigada (pogl. Formiranje brigade kao prve operativne jedinice na anektiranom delu Srbije, str. 66): „Četvrtog februara 1944. godine, u crnotravskom selu Jabukoviku u 11,00 sati, ispred postrojenih boraca i okupljenog naroda“ pročitana je naredba Glavnog štaba o formiranju Pete južnomoravske brigade.',
  },
  '15-srpska-brigada': {
    date: '1944-06-02', place: 'Retkocer (Gornja Jablanica)', source: 'https://znaci.org/00003/477.pdf',
    note: 'Nikčević, Petnaesta srpska NO brigada (pogl. Formiranje 15. srpske NO brigade): „svečani čin formiranja brigade obavljen je 2. juna 1944. godine na mestu zvanom Šančevi u selu Retkocer“.',
  },
  '8-srpska-brigada': {
    date: '1944-03-08', place: 'Trgovište', source: 'https://znaci.org/00003/398.pdf',
    note: 'Damjanov, 8. srpska brigada (pogl. Od odreda do brigade): „A onda je došao 8. mart 1944. godine“, svečani stroj kod Trgovišta, kraj Pčinje; pisac napominje da izvori koji navode 6. mart za dan osnivanja Šeste južnomoravske brigade greše.',
  },
  '10-srpska-brigada': {
    date: '1944-05-08', place: 'Jabukovik (Crna Trava)', source: 'https://znaci.org/00003/381.pdf',
    note: 'Timotijević, Deseta srpska NOU brigada (pogl. Formiranje brigade): „Istog dana, 8. maja 1944, sekretar OK KPJ za Vranje Slavoljub Petrović-Đera, u ime GŠ NOV i PO za Srbiju, pročitao je naredbu u Jabukoviku za formiranje brigade.“',
  },
  '23-srpska-brigada': {
    date: '1944-09-02', place: 'Šuman Topla (Knjaževac)', source: 'https://znaci.org/00001/214_15.pdf',
    note: 'Mirčetić, 23. srpska brigada, Prilog 1 (str. 337): sastav štabova „od osnivanja brigade - 2. septembra 1944. - do kraja rata“; štab brigade bio je u selu Šuman Topla kod Knjaževca, gde je 5. septembra postrojen njen Prvi bataljon (pogl. Formiranje 23. srpske NO brigade).',
  },
  '12-srpska-brigada': {
    date: '1944-05-22', place: 'Ostrozub (Bistrica)', source: 'https://znaci.org/00003/841.pdf',
    note: 'Mirčetić, Dvanaesta srpska NOU brigada (Beograd 1991), pogl. Formiranje: „Dvadeset drugog maja formirana je Dvanaesta srpska brigada na padini Čobanac na planini Ostrozubu, južno od sela Bistrice“, od Babičkog (1. bataljon) i Crnotravskog odreda (2. bataljon).',
  },
  '20-srpska-brigada': {
    date: '1944-08-19', place: 'Bučje (Knjaževac)', source: 'https://znaci.org/00003/840.pdf',
    note: 'Mirčetić, Dvadeseta srpska brigada (Beograd 1986), Uvod: „formirana je od 14. do 21. avgusta 1944. iznad sela Bučja u knjaževačkom kraju, a za dan njenog formiranja uzimamo 19. avgust 1944.“',
  },
  '1-konjicka-brigada': {
    date: '1944-09-15', place: 'Slavkovica (Ljig)', source: 'https://znaci.org/00001/278_1.pdf',
    note: 'Gončin, 1. konjička brigada (I deo, Od Slavkovice): „15. septembar, dan predviđen za formiranje i smotru Brigade“; „16. septembra, dan posle formiranja Prve konjičke brigade“. Delovi brigade u Slavkovici kod Ljiga, septembar 1944 (fotografija u knjizi).',
  },
  'toplicki-odred': {
    date: '1941-08-03', place: 'Ajdanovac (Prokuplje)', source: 'https://znaci.org/00001/280_12.pdf',
    note: 'Dinić, Toplički NOP odred, Prilog 1: „Borci Topličkog NOP odreda na dan formiranja, 3. avgusta 1941. godine“; Prilog 2: „U Odredu je od njegovog formiranja u Ajdanovcu, 3. avgusta 1941.“',
  },
  'karlovacka-brigada': {
    date: '1944-03-05', place: 'Hrašće (Ozalj)', source: 'https://znaci.org/00003/546.pdf',
    note: 'Lulik, Zatezalo, Karlovačka udarna brigada (str. 82-84): „Ujutro, 5. ožujka 1944. godine … postrojila se čitava brigada na malom platou usred sela Hrašće“; „Na dan formiranja Karlovačka brigada imala je 640 boraca“.',
  },
  '14-primorsko-goranska': {
    date: '1942-11-26', place: 'Drežnica', source: 'https://znaci.org/00003/544.pdf',
    note: 'Matetić, 14. primorsko-goranska brigada (str. 33): „Dvadeset šestog novembra 1942. nova 14. primorsko-goranska brigada sa tri bataljona bila je postrojena u centru Drežnice“.',
  },
  '22-divizija': {
    date: '1944-05', place: 'desna obala Južne Morave', source: 'https://znaci.org/00001/235_3.pdf',
    note: 'Nikolić, 22. divizija (Formiranje 22. srpske divizije NOVJ, str. 101-102): u maju 1944. doneta je odluka „da se u južnoj Srbiji formiraju dve divizije: Prva srpska (21. NOVJ) na levoj obali Južne Morave, i Druga srpska (22. NOVJ) na desnoj obali“; naredbe je potpisao Svetozar Vukmanović Tempo, a 27. maja štab divizije se menja.',
  },
  '34-divizija': {
    date: '1944-01-30', place: 'Žumberak', source: 'https://znaci.org/00003/641.pdf',
    note: 'Hlaić, 34. udarna divizija (str. 29): „stigla je 30. siječnja 1944. naredba Vrhovnog štaba NOV i POJ … da se na području Druge operativne zone Žumberak, Pokuplje, Turopolje i Posavina formira 34. hrvatska NO divizija 4. korpusa NOVJ. Naredba je odmah provedena u život.“',
  },
  '4-sandzacka-brigada': {
    date: '1943-12-01', place: 'Pljevlja', source: 'https://znaci.org/00001/271_3.pdf',
    note: 'Četvrta sandžačka brigada (Lučić, Borbeni put 4. sandžačke NOU brigade, str. 112): „Brigada je formirana, uglavnom, od boraca iz sastava Bjelopoljskog i Pljevaljskog NOP odreda, 1. decembra 1943. godine, u Pljevljima“.',
  },
  '3-primorsko-goranska': {
    date: '1943-09-15', place: 'Škrljevo', source: 'https://znaci.org/00001/122_5.pdf',
    note: 'Mamula, Treća primorsko-goranska udarna brigada (Hronologija, str. 220): „15. septembar: Toga dana u rejonu Škrljeva u Hrvatskom primorju završeno je formiranje brigade.“',
  },
  '13-hercegovacka-brigada': {
    date: '1944-05-14', place: 'Hercegovina', source: 'https://znaci.org/00001/270_1.pdf',
    note: 'Seferović, Trinaesta hercegovačka NOU brigada: ratni put brigade „od njenog formiranja 14. maja 1944. u Hercegovini“; „Naredba br. 465 Štaba 29. NOU divizije od 14. maja 1944. o formiranju 13. hercegovačke NOU brigade“; prvo postrojavanje na Divinu 13. juna 1944.',
  },
  '12-hercegovacka-brigada': {
    date: '1943-11-16', place: 'Hercegovina', source: 'https://znaci.org/00001/243_2.pdf',
    note: 'Đikić, Dvanaesta hercegovačka NOU brigada (str. 13): „Dvanaesta hercegovačka narodnooslobodilačka udarna brigada formirana je 16. novembra 1943. godine“, od jedinica I, II i III grupe bataljona 10. hercegovačke brigade.',
  },
  '1-bokeljska-brigada': {
    date: '1944-10-05', place: 'Konjsko (Trebinje)', source: 'https://znaci.org/00003/384.pdf',
    note: 'Živković, Prva bokeljska NOU brigada (str. 152): brigada je formirana naredbom Štaba 2. udarnog korpusa od 29. septembra, a postrojena „5. oktobra 1944. u selu Konjsko, opština Zupci (jugoistočna Hercegovina)“, s četiri bataljona i oko 800 boraca.',
  },
  '6-dalmatinska-brigada': {
    date: '1943-10-08', place: 'Ervenik', source: 'https://znaci.org/00001/105_1.pdf',
    note: 'Damjanović, Šesta dalmatinska udarna brigada (str. 12): prva grupa severnodalmatinskih bataljona prikupljena je u s. Ervenik radi formiranja brigade; „Pre podne 8. oktobra bataljoni su bili postrojeni“ i pročitana je naredba Glavnog štaba Hrvatske o formiranju 2. brigade 19. divizije (kasnije 6. dalmatinska).',
  },
  'osjecka-brigada': {
    date: '1944-03-01', place: 'Slobodna Vlast (Đakovo)', source: 'https://znaci.org/00003/450.pdf',
    note: 'Cvetković, Osječka udarna brigada (str. 25): stvoreni su uvjeti „da se 1. ožujka 1944. formira i Osječka brigada, na prostoru kod sela Slobodne Vlasti“; u prvom stroju oko 600 boraca i rukovodilaca.',
  },
  '4-brigada-slavonije': {
    date: '1944-09-28', place: 'Podravska Slatina', source: 'https://znaci.org/00001/190_2.pdf',
    note: 'Obradović, Miletić, 4. NOU brigada Slavonije (str. 20): po naredbi štaba 6. korpusa od 24. 9. 1944. „Dvadeset osmog septembra zvanično je formirana 4. brigada 12. slavonske divizije“, u Podravskoj Slatini; na dan formiranja imala je 924 borca i rukovodioca.',
  },
  '12-slavonska-brigada': {
    date: '1942-10-11', place: 'Budići (Pakrac)', source: 'https://znaci.org/00003/523.htm',
    note: 'Anić, Joksimović, Gutić, Narodnooslobodilačka vojska Jugoslavije (tabela proleterskih brigada): Dvanaesta slavonska NO udarna brigada, „1. slavonska NOU brigada pri formiranju“, formirana 11. X 1942. u s. Budići (Pakrac) od delova 1. i 2. slavonskog NOP odreda, 958 boraca; proleterska od 26. X 1944.',
  },
  'zagrebacki-odred': {
    date: '1943-09-13', place: 'Zagrebačka gora', source: 'https://znaci.org/00003/523.htm',
    note: 'Anić, Joksimović, Gutić, Narodnooslobodilačka vojska Jugoslavije (tabela NOP odreda Hrvatske): Zagrebački odred, formiran 13. IX 1943. na Zagrebačkoj gori, dva bataljona, pod štabom 2. operativne zone Hrvatske.',
  },
  'mosorski-odred': {
    date: '1942-02-21', place: 'Mosor', source: 'https://znaci.org/00003/794.pdf',
    note: 'Velić, Petrić, Mosorski partizanski odred (str. 569–571): borci odreda „Od 21. veljače 1942. do 16. studenog 1944.“; I mosorski PO osnovan 21. veljače 1942, rasformiran 19. travnja 1942, ponovo formiran 11. listopada 1943, rasformiran 10. studenog 1944 (Anić i dr., tabela NOP odreda Hrvatske).',
  },
  'zascitni-bataljon-vpv': {
    date: '1944-04', place: 'Kočevski Rog (Baza 20)', source: 'https://znaci.org/00003/757.pdf',
    note: 'Mihevc, Na nevarnih poteh, str. 117-118: zaščitne čete Baze 20, Baze 80 (SNOS), PK Skoja in partijske šole (Baza 15 A) „so se v političnem vodstvu aprila 1944 odločili“ združiti v bataljon, „ki so ga poimenovali Zaščitni bataljon IOOF in CK KPS“; formalno 5. bataljon 2. brigade 1. divizije KNOJ. Baze vodstva, ki jih je enota varovala od 1942 (Tisovec, Novi breg, Podlipoglav, Dolomiti), so v seznamu pripadnikov (str. 293).',
  },
  'turopoljsko-posavski-odred': {
    date: '1943-08-08', place: 'Čička Poljana', source: 'https://znaci.org/00003/835.pdf',
    note: 'Huzjak, Turopoljsko-posavski partizanski odred (str. 5): „8. kolovoza 1943. godine na cvijetnim livadama kod sela Čička Poljana, pod vodstvom Kotarskog komiteta Komunističke partije Hrvatske — Velika Gorica osnovan je Turopoljsko-posavski partizanski odred.“',
  },
  '1-zagorska-brigada': {
    date: '1944-05-08', place: 'Selnica (Zlatar)', source: 'https://znaci.org/00003/625.pdf',
    note: 'Hlaić, Grebeni Ivančice (str. 18–20): formiranje Prve zagorske narodnooslobodilačke brigade „8. svibnja 1944. u Selnici“, pod Ivančicom; u svečanom stroju 486 naoružanih boraca i rukovodilaca.',
  },
  '6-crnogorska-brigada': {
    date: '1943-11-14', place: 'Drijenak (Kolašin)', source: 'https://znaci.org/00003/537.pdf',
    note: 'Šesta crnogorska narodnooslobodilačka udarna brigada — zbornik sjećanja (str. 43): bataljoni su se prebacili „na Babljak i Drijenak u blizini Kolašina, gdje je formirana VI crnogorska udarna brigada, na dan 14. novembra 1943.“',
  },
  '11-krajiska-brigada': {
    date: '1943-08-23', place: 'Kozara', source: 'https://znaci.org/00001/167_3.pdf',
    note: 'Milinović, Karasijević, Jedanaesta krajiška NOU brigada (str. 35): „štab 2. korpusa 23. avgusta formira od Ribničkog NOP odreda 13. krajišku NOU brigadu, a od Kozarskog NOP odreda 11. kozarsku NOU brigadu“; ime 11. krajiška (kozaračka) dobila je mesec dana kasnije.',
  },
  '3-banijska-brigada': {
    date: '1943-05-01', place: 'Komogovina (Kostajnica)', source: 'https://znaci.org/00003/447.pdf',
    note: 'Borojević, Sinovi Šamarice (str. 183): 1. maja 1943. „u selu Komogovini formirana je Četvrta banijska brigada“; 28. juna preimenovana u Prvu brigadu Unske operativne grupe, a 11. septembra 1943. ušla u Sedmu banijsku diviziju kao Treća.',
  },
  'macvanski-odred': {
    date: '1941-07-16', place: 'Bubanja (Glušci, Mačva)', source: 'https://znaci.org/00001/48_9.htm',
    note: 'Parmaković, Mačvanski partizanski odred, „Osnivanje Mačvanskog partizanskog odreda“: „Na dan 16. jula oko 9,00 časova svi su se okupili na sastanak … Osnovan je Mačvanski partizanski odred“, na Bubanji kod Glušaca.',
  },
  'posavski-odred': {
    date: '1941-07-31', place: 'Mala Vrbica', source: 'https://znaci.org/00001/279_3.pdf',
    note: 'Bojić, Posavski partizanski odred (str. 99): „Odluku o formiranju Posavskog narodnooslobodilačkog partizanskog odreda doneo je Glavni štab Srbije, 31. jula 1941. godine u Maloj Vrbici“; u odred su ušle 1. i 2. posavska i Tamnavska četa.',
  },
  '51-divizija': {
    date: '1944-10-31', place: 'Novi Sad', source: 'https://znaci.org/00002/427.pdf',
    note: 'Božić, Batinska bitka (str. 23): „Pedeset i prva vojvođanska divizija formirana je 31. oktobra 1944. u Novom Sadu odlukom Glavnog štaba NOV i PO Vojvodine“, najpre kao 3. vojvođanska; 51. od 13. novembra 1944.',
  },
  'vrhovni-stab': {
    date: '1941-06-27', place: 'Beograd', source: 'https://sh.wikipedia.org/wiki/Vrhovni_štab_NOV_i_POJ',
    note: 'sh.wikipedia: formiran 27. 6. 1941. u Beogradu, na sednici Politbiroa CK KPJ, kao Glavni štab NOPO Jugoslavije; ime Vrhovni štab od savetovanja u Stolicama, 26. 9. 1941.',
  },
  '1-proleterska-divizija': {
    date: '1942-11-01', place: 'Bosanski Petrovac', source: 'https://sh.wikipedia.org/wiki/1._proleterska_divizija_NOVJ',
    note: 'sh.wikipedia: „1. novembra 1942. godine u Bosanskom Petrovcu“.',
  },
  '2-proleterska-divizija': {
    date: '1942-11-01', place: 'Tičevo', source: 'https://sh.wikipedia.org/wiki/2._proleterska_divizija_NOVJ',
    note: 'sh.wikipedia: od 2. proleterske, 4. crnogorske i 2. dalmatinske brigade, 1. novembra 1942. u Tičevu.',
  },
  '3-udarna-divizija': {
    date: '1942-11-01', place: 'Tičevo', source: 'https://sh.wikipedia.org/wiki/3._udarna_divizija_NOVJ',
    note: 'sh.wikipedia: naredbom Vrhovnog štaba, od 5. crnogorske, 10. hercegovačke i 1. dalmatinske brigade, 1. novembra 1942. u Tičevu.',
  },
  '7-banijska-divizija': {
    date: '1942-11-22', source: 'https://sh.wikipedia.org/wiki/7._banijska_divizija_NOVJ',
    note: 'sh.wikipedia: „formirana je naredbom Vrhovnog komandanta NOV i POJ Josipa Broza Tita od 22. novembra 1942“; mesto ne navodi.',
  },
  'centralna-bolnica': {
    date: '1941-11', place: 'zapadna Srbija', source: 'https://sh.wikipedia.org/wiki/Centralna_bolnica_NOVJ',
    note: 'sh.wikipedia: „Centralna bolnica je oformljena novembra 1941. godine u zapadnoj Srbiji“, za vreme Prve neprijateljske ofanzive.',
  },
  '3-licka-brigada': {
    date: '1942-09-09', place: 'Mogorić (Gospić)', source: 'knjiga jedinice: Treća lička brigada (biblioteka Poreklo)',
    note: 'Šijan, Treća lička brigada (str. 16–17): „Ustalilo se mišljenje da je 9. brigada Hrvatske formirana 9. septembra 1942. godine“, „u selu Mogoriću“; dokumenta o tom danu nema, uzet je po sećanju preživelih boraca i starešina.',
  },
  'pozarevacki-odred': {
    date: '1941-08', place: 'Požarevački okrug', source: 'knjiga jedinice: Požarevački narodnooslobodilački partizanski odred (biblioteka Poreklo)',
    note: 'Popović, Požarevački NOP odred (str. 34, 37): partizanske jedinice okruga obrazovane su u avgustu 1941, a štab Požarevačkog partizanskog odreda u septembru 1941.',
  },
  'pionirska-ceta-divoselo': {
    date: '1942-11-07', place: 'Divoselo', source: 'knjiga jedinice: Ratnici od puške manji (biblioteka Poreklo)',
    note: 'Matić, Ratnici od puške manji (str. 20): „Sedmog studenoga 1942. godine formirana je ‚Prva pionirska partizanska četa‘“ u Divoselu.',
  },
  '1-proleterski-bataljon-hrvatske': {
    date: '1942-05-07', place: 'Korenica', source: 'knjiga jedinice: Prvi proleterski bataljon Hrvatske (biblioteka Poreklo)',
    note: 'Mamula i dr., Prvi proleterski bataljon Hrvatske: „od njenog formiranja 7. maja 1942. do ulaska u sastav 13. proleterske brigade »Rade Končar« u selu Sjeničak na Kordunu“; formiran u Titovoj Korenici („Korenica 7. maja 1942.“).',
  },
}

/** Sort key: a missing month goes to the end of its year, a missing day to the middle of its month */
export function formationKey(date: string): number {
  const [y, m, d] = date.split('-').map(Number)
  return y * 10000 + (m || 13) * 100 + (d || 15)
}
