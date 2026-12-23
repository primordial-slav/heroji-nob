// Photos, documents and stories that families sent through "Znam ovog borca" and that were checked and approved
// for publishing (the sender gave permission). How to add one: docs/FAMILY_CONTRIBUTIONS.md

/** A photograph or a document a family sent, beside the one `photo` (components/FamilyStory.tsx shows them as an album) */
export interface FamilyPiece {
  kind: 'photo' | 'document'
  file: string           // file in website/public/porodica/: the photo, or a document's first page
  pages?: string[]       // a document's other pages, in order
  caption?: string       // what it is, in the sender's words: 'Vojna knjižica', 'Sa saborcima, 1944.'
  transcripts?: string[] // what each page says, page by page, where it is written by hand or hard to read
}

export interface FamilyContribution {
  soldierId: string     // the record it belongs to
  photo?: string        // file in website/public/porodica/, e.g. '0002000003-1.jpg'
  photoCaption?: string // what the photo shows and when, in the sender's words
  photoFrom?: string    // where the portrait comes from when not from the sender: 'Vikipedija' (credited under it)
  text?: string         // the story, as sent (lightly edited for spelling only)
  pieces?: FamilyPiece[] // more photos and documents from the same sender
  from: string          // credit line, e.g. 'Ana Petrović, unuka'; 'iz porodične arhive' when the sender did not allow a name (no
                        // initial, no relation either: the user's rule, 2026-11-23)
  date: string          // when it was sent, 'YYYY-MM'
  origin?: 'facebook'   // not from the family but from a public Facebook page: the heading says so, `from` names the page
    | 'visitor'         // or from a visitor who is not of the family (a researcher, an anonymous report): "Od posetilaca"
  wikipedia?: string    // his article on Wikipedia, linked under the note ("Članak na Vikipediji"; the user, 2026-11-20)
  video?: string        // a video that tells of him (an interview, a film) the sender points to, linked under the note
                        // ("Video"), set to start where it speaks of him (&t=...s; the user, 2026-11-28, Vuletić Bruno)
}

export const familyContributions: FamilyContribution[] = [
  {
    soldierId: '0002000242', // Bakić Maksimov Mile, Prva lička
    photo: '0002000242-1.jpg',
    // the user's family archive (their MyHeritage tree, 2026-11-19): photos of him alone and the papers of his decoration;
    // the family photos with other people wait for the user's word on which may be shown
    pieces: [
      { kind: 'photo', file: '0002000242-2.jpg', caption: 'U uniformi' },
      { kind: 'photo', file: '0002000242-3.jpg', caption: 'U oficirskoj uniformi' },
      { kind: 'photo', file: '0002000242-4.jpg' },
      { kind: 'photo', file: '0002000242-5.jpg' },
      { kind: 'photo', file: '0002000242-6.jpg', caption: 'U kasnijim godinama' },
      {
        kind: 'document',
        file: '0002000242-7.jpg',
        caption: 'Povelja o odlikovanju Ordenom republike sa srebrnim vencem, 1984.',
        transcripts: ['Ukazom Predsedništva Socijalističke Federativne Republike Jugoslavije broj 90 od 17. oktobra 1984. godine, za naročite zasluge na polju javne delatnosti kojom se doprinosi opštem napretku zemlje, odlikovan je Mile M. Bakić Ordenom republike sa srebrnim vencem, o čemu se izdaje ova povelja. Kancelarija ordena, u Beogradu 17. oktobra 1984. godine. Šef Kancelarije ordena, [potpis]'],
      },
      {
        kind: 'document',
        file: '0002000242-8.jpg',
        caption: 'Iz novina: odlikovani Ordenom republike sa srebrnim vijencem',
        transcripts: ['Ordenom republike sa srebrnim vijencem: Bakić Maksima Mile, Popov Branka Dejan, Prijić Milana Radivoj; za osobite zasluge i uspjehe postignute u radu značajnom za socijalističku izgradnju zemlje'],
      },
    ],
    from: 'iz porodične arhive',
    date: '2026-10',
  },
  {
    soldierId: '0122959019', // Bajić Stevan Todor "Soko", Beška (Porodična arhiva)
    photo: '0122959019-1.jpg',
    photoCaption: 'Fotografija iz vojne knjižice',
    from: 'iz porodične arhive',
    date: '2026-10',
  },
  {
    soldierId: '0126000703', // Novaković Vuka Radomir, Čačanski NOP odred
    photo: '0126000703-1.jpg',
    text: 'Njegova slika nalazi se u Spomen-muzeju prve partizanske bolnice u rodnom selu u Donjoj Gorevnici kod Čačka. Njegovo ime upisano je na spomen-ploči na Zadružnom domu u Donjoj Gorevnici.',
    from: 'F. Adžić, rođak',
    date: '2026-11',
  },
  {
    soldierId: '0136006734', // Todosijević Dragić Jelica (Borci drugih jedinica – Srbija)
    text: 'Ne znamo gde je sahranjena. Ne znamo za sigurno ni gde je poginula. Neki kažu da su je ubili četnici 1942.',
    from: 'J. Todosijević, bratanica',
    date: '2026-11',
  },
  {
    soldierId: '0136021032', // Đoković Miodrag Dragan (Borci drugih jedinica – Srbija)
    photo: '0136021032-1.jpg',
    photoCaption: 'Spomen-bista ispred škole u Lađevcima',
    text: 'Pre rata, radio je kao učitelj (pre toga i izuzetan učenik) u rodnom mestu nakon čega je dobio nadimak „Uča” (negde napisano i kao „Učo”). Posle rata, njegovo ime sve do danas nosi Osnovna škola u Lađevcima kod Kraljeva. Tokom rata, bio je borac Kraljevačkog NOP odreda. Ispred škole, od 1976. godine nalazi se spomen-bista Dragana Đokovića, rad autora Ace Mitrovića. Bistu su podigli braća i majka Dragana Đokovića.',
    from: 'F. Adžić',
    origin: 'visitor',
    date: '2026-11',
    wikipedia: 'https://sr.wikipedia.org/wiki/Драган_Ђоковић_Учо',
  },
  {
    soldierId: '0001010635', // Ristović Milije Dobrica "Staća" of Kovanluk (Kraljevo), Prva proleterska; a visitor's message of 2026-11-19
    photo: '0001010635-1.jpg', // from his Wikipedia article; postwar, his portrait all the same (the user, 2026-11-20)
    photoFrom: 'Vikipedija',
    photoCaption: 'Posle rata',
    text: 'Nosilac Partizanske spomenice 1941. Posle rata bio je visoki funkcioner u Kraljevu, između ostalog predsednik Sreskog odbora. Umro je 1971. i sahranjen u Aleji nosilaca Partizanske spomenice 1941. u Kraljevu.',
    from: 'F. Adžić',
    origin: 'visitor',
    date: '2026-11',
    wikipedia: 'https://sr.wikipedia.org/wiki/Добрица_Ристовић',
  },
  {
    soldierId: '0136040042', // Jasnić Antonije Danica "Koka" of Kraljevo (census part Srbija); a visitor's message of 2026-11-20
    photo: '0136040042-1.jpg', // from her Wikipedia article (public domain)
    photoFrom: 'Vikipedija',
    photoCaption: 'U Studenici, 1940.',
    pieces: [{ kind: 'photo', file: '0136040042-2.jpg', caption: 'Spomen-ploča u selu Lisi kod Ivanjice, sa imenima streljanih boraca' }], // her Wikipedia article (CC0)
    text: 'Profesorka francuskog jezika u Gimnaziji u Kraljevu. Uhapšena je u junu 1941, pobegla iz zatvora sa Olgom Jovičić Ritom i stupila u Kraljevački NOP odred „Jovo Kursula”. U decembru 1941. ostala je uz ranjenike u selu Kaoni; zarobili su je četnici i streljali u selu Lisi kod Ivanjice. Posmrtno je odlikovana Partizanskom spomenicom 1941.',
    from: 'F. Adžić',
    origin: 'visitor',
    date: '2026-11',
    wikipedia: 'https://sr.wikipedia.org/wiki/Даница_Кока_Јаснић',
  },
  {
    soldierId: '0136014651', // Kolarević Miloš Tihomir "Tika" of Grdica (Kraljevo), census part Srbija; a visitor's message of 2026-11-20
    photo: '0136014651-1.jpg',
    photoCaption: '1930-ih',
    text: 'Tihomir Tika Kolarević i njegov rođeni brat Milomir iz Grdice kod Kraljeva stupili su na početku rata u različite vojske: Tika u partizane, Milomir u četnike. Tokom rata su se suočili, kada je Tika razoružao brata i njegovu jedinicu. Tika je poginuo u ratu, a Milomir je otišao u izbeglištvo u London, gde je umro od starosti nekoliko decenija kasnije. Od posleratnih godina u Grdici postoji Ulica Tike Kolarevića, a od 2000-ih jedna ulica nosi i Milomirovo ime, pored ulice brata protiv kojeg je ratovao. Izmišljena verzija dvojice braće, po njihovoj priči, pojavljuje se u filmu „Crvena zemlja” iz 1970-ih, smeštenom u Kraljevo 1941.',
    from: 'F. Adžić',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0036100540', // Karamatić Joze Ivo "Čović" of Plina Istočna (Ploče), 1. dalmatinska; the user sent the photos
    photo: '0036100540-1.jpg', // a boy in a partisan cap with a rifle, cut from a group photo, tinted
    pieces: [{ kind: 'photo', file: '0036100540-2.jpg', caption: 'U kasnijim godinama' }], // in a partisan cap, with his decorations
    // the photos' source, as the user gave it; under the heading "Sa Facebook stranice" (the user, 2026-11-19)
    from: '„Bitka na Sutjesci”',
    origin: 'facebook',
    date: '2026-11',
  },
  {
    soldierId: '0135000797', // Piperov Nikola Vlado (Borci drugih jedinica – Makedonija)
    text: 'Ispravka godine rođenja: na njegovoj spomen-bisti u selu Stojakovo uklesana je 1919. Popis iz 1964. navodi 1920.',
    from: 'Ispravka po prijavi',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0041900005', // Kovačević Pajov Dušan of Osječenica (Nikšić), Borci drugih jedinica
    text: 'Rođen 1923. u Osječenici kod Nikšića, a poginuo pri proboju Sremskog fronta, početkom aprila 1945. godine.',
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation (the user's rule, 2026-11-23)
    date: '2026-11',
  },
  {
    soldierId: '0097900021', // Sekulić Mane Miloš of Zbjeg (Slunj), Borci drugih jedinica
    photo: '0122907839-1.jpg',
    text: 'Ime mu se u izvorima razlikuje: knjige ga upisuju i kao Miloša, sina Manina, i kao Manu, sina Milošev. Znamo da je bio komesar i da je poginuo negde na Žumberku. Spasio je od streljanja svog sestrića Manojla Manu Kosanovića, koji je poginuo na Ilirskoj Bistrici goneći ustaše.',
    from: 'B. Batalo, praunuk',
    date: '2026-11',
  },
  {
    soldierId: '0060000921', // Kosanović Milovana Mane (Manojlo), Zbjeg: the nephew Miloš Sekulić saved from a firing squad
    text: 'Porodica ga navodi kao Manojla Manu Kosanovića. Njegov ujak Miloš Sekulić, komesar bataljona, spasio ga je od streljanja. Poginuo je kod Ilirske Bistrice, goneći ustaše.',
    from: 'B. Batalo, praunuk',
    date: '2026-11',
  },
  {
    soldierId: '0042000145', // Gaković Gojka Milorad, Banjani; the same man as Gaković Milorad 0013020151 of the 6. krajiška (linked)
    photo: '0042000145-1.jpg',
    text: 'Rođen u Banjanima kod Bosanskog Broda. Pre rata trgovac, povezan sa KPJ, ali nije bio aktivan član. Učesnik NOB-a od 1941. Prebacio je brojnu porodicu u Vojvodinu pre pokolja, pa se vratio u selo. Tifusar na Neretvi, ranjen na Sutjesci. U sastavu Šeste krajiške, a zatim 7. istočnobosanske muslimanske divizije. U memoarima saboraca pominje se pod nadimkom „Crni”. Predvodio je akciju zauzimanja i uništenja rudnika Ljubija 1943.',
    from: 'B. Obradović, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0122959607', // Krnić Ive Blaž of Konjevrate (Šibenik), survived; his photo in uniform is his portrait (the user's choice, 2026-11-19)
    photo: '9990000003-1.jpg',
    photoCaption: 'U uniformi',
    // the grandson's form of 16:23 (the wound and Bari), lightly edited for spelling
    text: 'Tijekom NOB-a teško je ranjen i prebačen u Bari (Italija), u savezničku bolnicu. Kasnije se vratio u borbu.', // the 16:23 form alone: the battles are his Porodična arhiva entry's (the user, 2026-11-23)
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation (the user's rule, 2026-11-23)
    date: '2026-11',
  },
  {
    soldierId: '0001003949', // Ivanović Radosava Špiro of Dragovoljići (Nikšić), Prva proleterska; the form of 2026-11-19 18:15
    text: 'Umro je 1976. godine. Penzionisan je kao pukovnik JNA.',
    from: 'S. Polić, pranećak',
    date: '2026-11',
  },
  {
    soldierId: '0010900056', // Ćulibrk Svetko of Risovac (Porodična arhiva 9990000004); the granddaughter's form of 2026-11-20 15:51
    photo: '0122959608-1.jpg',
    // she sent his two war memoirs as a typed PDF (the first was printed as "U Trećoj krajiškoj brigadi" in Bosanski
    // Petrovac u NOB, zbornik sjećanja, knj. V, 1974, pp. 235-239, which she sent whole) and allowed text and photos,
    // not her name
    pieces: [{
      kind: 'document',
      file: '0122959608-2.jpg',
      pages: ['0122959608-3.jpg', '0122959608-4.jpg', '0122959608-5.jpg', '0122959608-6.jpg'],
      caption: 'Njegova ratna sećanja: „Postao sam proleterski borac” (u zborniku Bosanski Petrovac u NOB, knj. V, 1974) i „Na pragu Srbije”',
    }],
    // her second form of 2026-11-26 15:14: his father, his day of birth and his village's municipality (318555)
    text: 'Otac mu se zvao Mile. Rođen je 16. 6. 1920. u Risovcu, Bosanski Petrovac.',
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation (the user's rule, 2026-11-23)
    date: '2026-11',
  },
  {
    soldierId: '0122908393', // Lukić Luke Petar of Gejkovac (Krstinja), killed at Jadovno 1941 (hak-19-vojnic); the great-granddaughter's form of 2026-11-20 17:28
    photo: '0122908393-1.jpg', // cut from the photo with his sons, shown whole in the album
    pieces: [{ kind: 'photo', file: '0122908393-2.jpg', caption: 'Sa sinovima Ilijom i Bogdanom' }],
    text: 'Prema porodičnom sjećanju, ljudi su odvedeni iz Mehina Stanja, a neki su završili u crkvi u Kladuši, odakle su odvedeni u Jadovno. Nakon rata djeca su ostala siročad, a djed je bio udomljen u Ljubljani. Ipak, nakon par dana vratio se na Kordun.',
    from: 'A. Petrušić, praunuka',
    date: '2026-11',
  },
  {
    soldierId: '0067000827', // Palčič Dino, b. 1925, Istarski odred; the great-grandson's form of 2026-11-20 17:48 (sent four times, its photo never arrived)
    // translated from Slovene by the sender
    text: 'Učestvovao je u borbama i radio kao stražar u tajnoj partizanskoj bolnici. Na kraju je izgubio nogu usled rane od gelera koja se inficirala. Posle rata živeo je u Ljubljani, gde je radio kao mehaničar na železničkoj stanici. Preminuo je 2007. godine u Ljubljani, gde je i sahranjen.',
    from: 'M. Palčič, praunuk',
    date: '2026-11',
  },
  {
    soldierId: '0021004079', // Radenković Milorada Živan of Počekovina (Trstenik), 4. srpska; the nephew's two forms of 2026-11-20 20:48 and 20:50
    // his own handwritten autobiography (after 1946) gives his path: Keserović's četnici from November 1943, over to the
    // partisans 19 March 1944 (2. južnomoravska), 16. brigada, 7. brigada of the 23rd division, 10. krajiška, 4. srpska;
    // the same book's "Radenković Živojin, vodnik, Medalja za hrabrost" (0021004080) is he: merged (316883, the user's word)
    photo: '0021004079-1.jpg', // cut from his military ID (Vojni otsek Novi Sad), shown whole in the album
    photoCaption: 'Fotografija iz vojne knjižice',
    text: 'Sa 15 godina učestvovao je u borbama na Kraljevu, a kada je video da je došlo do sukoba između četnika i partizana, vratio se kući u selo. Keserovićevi četnici mobilisali su ga 1943. i poslali u Toplicu. Kada je video da četnici vode borbe jedino protiv partizana, a da im Nemci dostavljaju municiju, prebegao je jastrebačkim partizanima. Kući ništa nije javljao, kako porodica ne bi trpela eventualne represalije, a u međuvremenu je Keserović poslao roditeljima saučešće i izveštaj da je poginuo u borbi sa partizanima. U oktobru 1944, na putu od Kruševca ka Kraljevu, svratio je kući, a majka je, kada ga je ugledala, pala u nesvest. Priča moje babe: „15. oktobar 1944. Čuje se da u naš sokak (koji je slepa ulica) dolazi neka mašinerija, bruji, klopara... Izađem na kapiju i vidim čelična grdosija ide prema našoj kući. Ta mašina dolazi do naše kapije i staje, a sa nje skače neki mladić u uniformi i prilazi mi. Pogledam bolje i padnem u nesvest!” Posle rata bio je pripadnik milicije u Čačku i Novom Sadu. Godine 1952. došao je kući na odmor i otišao sa društvom na Moravu da love ribu; pala mu je iz ruke bomba koja mu je raznela nogu, i na putu do bolnice umro je od krvarenja.',
    pieces: [
      {
        kind: 'document',
        file: '0021004079-2.jpg',
        pages: ['0021004079-3.jpg'],
        caption: 'Vojna knjižica',
        transcripts: [
          'Lični opis: stas visok, kosa smeđa, lice duguljasto, oči smeđe, nos pravilan, usta pravilna. Ime: Radenković M. Živan. Svojeručni potpis: Radenković Živan.',
          'Čin pri ispisu iz kadra: vodnik. Ocena: kažnjavan u jedinici nije bio, [nečitko] disciplinovan. Overa: Vojni otsek Novi Sad 1, br. 18, 21. II [194]7. Učestvovao u ratu 1941–1945. Ranjen 11. IV 1944. g. u levi kuk, drugi put 22. IV 1945. u levo rame [nečitko]. Odlikovan Medaljom za hrabrost.',
        ],
      },
      { kind: 'photo', file: '0021004079-4.jpg', caption: 'Sa saborcima; on stoji drugi sleva, u beloj uniformi. Na poleđini je njegova posveta bratu' },
      { kind: 'photo', file: '0021004079-5.jpg', caption: 'Sedi desno, sa automatom' },
      { kind: 'photo', file: '0021004079-6.jpg', caption: 'Sombor, 26. VII 1945; sedi u sredini' },
      {
        kind: 'document',
        file: '0021004079-7.jpg',
        pages: ['0021004079-8.jpg', '0021004079-9.jpg', '0021004079-10.jpg'],
        caption: 'Njegova autobiografija, pisana rukom',
        transcripts: [
          'Autobiografija. Radenković Živan, rođen 26. VII 1926. god. u selu Počekovina, srez Trstenik, Srbija, od oca + Milorada i majke Simone, rođene Crnoglavac. Od rođenja pa do 1941. živeo sam kod svoje kuće baveći se zemljoradnjom. Završio sam 4 razreda osnovne škole, a zanimanje mi je zemljoradnik. 6-tog aprila 1941. godine, kada je stara jugoslovenska vojska odstupala, tada sam i ja sa njima pošao kao izbeglica [?] od kuće od okupatora, i to u pravcu Čačka. Nakon toga, kada je neprijatelj zauzeo Čačak i kada je počeo da zarobljava vojsku, ja sam se tada vratio svojoj kući, gde sam nastavio sa svojim radom. U jesen 1941. godine, kada je bila berba kukuruza, naišli su četnici u moje selo, te su mi naredili da im nosim municiju u pravcu Kraljeva. Kada smo stigli do Čukojevca, tu se počela voditi borba između četnika i Nemaca; kod napada na Kraljevo video sam da i Partizani učestvuju u borbi zajedno sa četnicima protiv Nemaca. Kada smo ušli u [nečitko] Kraljevo, video sam četnike da izdaju [?] protiv Partizana, pošto su počeli voditi borbu protiv Partizana; ja sam se tada priključio Partizanima, i to Šumadijskom odredu. Videvši da se dve strane bore između Partizana i četnika, ja sam rešio da odem svojoj kući, a bio sam i mlad za borbu, pošto sam tada imao svega 15 godina. Oktobra meseca 1941-ve godine sam iz Čukojevca pošao u pravcu svoje kuće; pošto sam prešao reku Ibar, uputio sam se preko [nečitko] Goč planine, te preko [nečitko] planine sreza trsteničkog, i tako stigao svojoj kući.',
          'Kada sam stigao svojoj kući, nastavio sam i dalje svojim radom kod kuće. Polovinom decembra su naišli Partizani u moje selo, i pošto su našli mene sa još nekoliko drugova u kafani [nečitko] Markovića, pozvali su nas da srušimo most koji je ležao na reci [nečitko]. Taj poziv Partizana mi smo zadatak izvršili, pošto smo most i srušili u zajednici sa Partizanima. Pošto smo srušili most, naišle su nemačke trupe, i Partizani su nam savetovali da idemo svaki svojoj kući, a oni su takođe otišli svojim putem. Od kraja decembra 1941. godine pa do jula 1943. godine sam živeo kod svoje kuće radeći svoj zemljoradnički posao. Za sve to vreme nisam bio nikakav pripadnik nikakve političke organizacije. Januara 6-tog 1943. godine ubijen je od strane četnika moj komšija Miodrag [nečitko] i njegov [nečitko] Aleksić; nakon tri meseca doznao sam od četnika da mi preti opasnost, pošto sam učestvovao kod rušenja mosta sa Partizanima na reci [nečitko], i budući da sam se plašio četnika, bio sam primoran da se krijem. Dosadilo mi je to neprestano skrivanje, otac je moj tada rešio da me da u Poljsku stražu, pošto je poznavao kapetana [nečitko], glavnog komandanta Poljske straže. U Poljskoj straži sam bio stražar pred kasarnom, a posle u Trsteniku, a posle sam bio [nečitko] za čuvanje drva u Novo Selo. Za sve vreme provedeno u Poljskoj straži nisam primao platu niti ikakve prinadležnosti osim odeće. U Poljskoj straži sam proveo od jula 1943. do 28-og novembra 1943-će godine. 28-og novembra izdajom komandira straže [Vasić?], narednika i podnarednika [nečitko], bili smo predati četnicima, koji su nas odveli u šumu. Kako narednik tako isto i podnarednik su se izvukli, dok smo mi ostali sa četnicima. Decembra meseca sam bio raspoređen u četničku brigadu Nikole Gordića, kapetana, u kojoj sam ostao do 19. marta 1944. god. Za sve vreme provedeno u četnicima nisam u borbama učestvovao do napada na moje selo. Kod napada na selo Počekovinu učestvovao sam u borbi protiv [Ljotićeve?] vojske i milicije koja je bila pod komandom [nečitko].',
          'U pomenutoj borbi nikoga nisam ubio. U mojem mestu sam ostao samo jednu noć, i odatle sam dalje otišao sa četnicima u pravcu Goč planine. Na Goč planini smo se zadržali duže vreme, bez ikakvih borbi. Februara 28-og krenuli smo sa pomenute planine prema Toplici, ali sa kakvim ciljem, meni nije bilo poznato. U tom pokretu prema Toplici imali smo prvu borbu sa Partizanima kod Plane, a da li je to Velika Plana ili Mala Plana, to tačno ne znam; i tek tada sam ja video da se borba vodi protiv Partizana. Pošto se borba kod pomenutog mesta Plane završila, krenuli smo se prema Pustoj reci. Na [nečitko] Visu je takođe počela borba između Partizana i četnika. Kada je borba počela, ja sam se odvojio sa još šest drugova i prešao Partizanima na dan 19. marta posle podne, i stupio u II-gu Južnomoravsku brigadu, u kojoj sam dobio raspored i raspoređen u prvi bataljon, treću četu. U istoj jedinici sam ostao od 19. marta do juna 1944. god. Juna meseca sam raspoređen u četu [Zapadne Morave?] i zadatak nam je bio da imamo stvoriti šesnaestu brigadu. U Rasini smo osnovali šesnaestu brigadu, u kojoj sam ostao sve dok se nismo sastali sa Prvom divizijom [?]. U šesnaestoj brigadi sam bio vodnik I. voda Rasinskog [nečitko] omladinskog bataljona. Kada smo došli u [Borski?] rudnik, tada sam prekomandovan u 23-ću diviziju, 7-mu brigadu, III. bataljon, II. četu, gde sam ostao do napada na Beograd. Kod napada na Beograd budem ponovo prekomandovan u petu diviziju, X-tu Krajišku brigadu, II. bataljon, III. četu, i budem postavljen za vodnika prvog voda. U istoj jedinici sam ostao do 15-tog marta 1945. god. U istoj jedinici sam proizveden u čin vodnika. Pošto je 15-tog marta rasformirana X-ta Krajiška brigada, prekomandovan sam u 21-vu Srpsku diviziju, IV. brigadu, I-vi bataljon, III-ću četu, gde sam vršio dužnost vodnika prvog voda pomenute čete. U istoj jedinici sam odlikovan Medaljom za hrabrost,',
          'iz koje sam demobilisan 5-tog marta 1946. godine, pošto sam odslužio svoj rok. Po demobilizaciji iz J. A. vratio sam se svojoj kući, gde sam se prijavio kako Narodnim vlastima tako i vojnom delegatu sreza trsteničkog. Budući da sam kod kuće siromašnog stanja, stalo mi je bilo da potražim državnu službu, te sam napravio molbu na Odeljak železničko-saobraćajne milicije Novi Sad, što mi je i uspelo, te sam bio primljen u N. miliciju. U N. miliciju sam stupio 30-tog aprila 1946-te godine. Od 30-tog aprila 1946-te godine pa do 2-gog oktobra nalazio sam se na dužnosti u Železničko-saobraćajnoj miliciji u Novom Sadu, i to do dana današnjeg. Za tačnost gore navedenog tvrdim svojeručnim potpisom. Radenković Živan',
        ],
      },
      {
        kind: 'document',
        file: '0021004079-11.jpg',
        caption: 'Saučešće koje je komanda Keserovićevog Rasinskog korpusa poslala njegovim roditeljima, javljajući da je poginuo u borbi protiv partizana; on je tada već bio partizan',
        transcripts: ['Saučešće komandanta Rasinskog korpusa p. pukovnika Dragutina Keserovića i komandanta II Trsteničke brigade kapetana Nikole Gordića. U Toplici, 20. ov. meseca, u borbi protiv komunističke nemani, vršeći svoju najsvetiju dužnost, časno je položio svoj život na oltar slavne Otadžbine, a za svoj narod i za Njegovo Veličanstvo Kralja Petra II, vojnik-dobrovoljac II Trsteničke brigade Živan Radenković. Živan Radenković, dostojno vršeći svoju uzvišenu dužnost, predložen je za viteza Karađorđeve zvezde. Neka mu je slava i večita zahvalnost srpskog naroda, jer položi svoj život za našu slobodu i veličinu naše Otadžbine. Zastupa komandanta II Trsteničke brigade p. poručnik [potpis]'],
      },
    ],
    from: 'H. Radenković, bratanac',
    date: '2026-11',
  },
  {
    soldierId: '0122959615', // Radenković Milorada Živka of Počekovina (Porodična arhiva 9990000005), Živan's sister; the nephew's missing-fighter form of 2026-11-20 21:33
    photo: '0122959615-1.jpg', // cut from her military ID, shown whole in the album
    photoCaption: 'Fotografija iz vojne knjižice',
    text: 'Posle rata radila je u Tanjugu, Direkciji za informacije Vlade FNRJ, Radio Jugoslaviji, Saveznom zavodu za statistiku, Prijemnom centru FNRJ i Jugoslovenskoj foto agenciji, a od 1958. do penzionisanja radila je kao sekretar kabineta predsednika Savezne skupštine SFRJ. Nosilac je Ordena rada sa srebrnim vencem.',
    pieces: [
      {
        kind: 'document',
        file: '0122959615-2.jpg',
        pages: ['0122959615-3.jpg'],
        caption: 'Vojna knjižica',
        transcripts: [
          'Lični opis: stas srednji, kosa kestenjasta, lice okruglo, oči kestenjaste, nos pravilan, usta pravilna, osobeni znaci nema. Prezime, očevo ime i ime: Radenković Milorada Živka. Svojeručni potpis: Radenković Živka.',
          'Datum i mesto rođenja: 27. III 1929, Počekovina. Mesto stalnog boravka: Beograd. Vojni otsek sreza (grada): Beograd. Nacionalnost: srpkinja. Škole u građanstvu i pismenost: gimnazija [?]. Zanimanje i soc. poreklo: službenica, službeničko. Znanje jezika: srpsko-hrvatski. Datum stupanja u JNA: [nečitko] XII 1943. Osposobljen u JNA: VES 182. Otpušten iz JNA: [nečitko] 1945. Čin pri otpustu iz JNA: [nečitko].',
        ],
      },
      { kind: 'photo', file: '0122959615-4.jpg', caption: 'Stoji u sredini' },
      { kind: 'document', file: '0122959615-5.jpg', caption: 'Njena biografija (prva strana): uhapšena 1943. kao partizanski saradnik, pobegla iz zatvora i stupila u XVI jastrebački odred, u kome je već bio njen brat Živan' },
      { kind: 'document', file: '0122959615-6.jpg', caption: 'Rešenje o priznanju radnog staža, 1954: u NOB-u od 15. 12. 1943. do 15. 5. 1945.' },
      { kind: 'document', file: '0122959615-7.jpg', caption: 'Povelja o odlikovanju Ordenom rada sa srebrnim vencem' },
    ],
    from: 'H. Radenković, bratanac',
    date: '2026-11',
  },
  {
    soldierId: '0122959616', // Radenković Milorada Petar of Počekovina (Porodična arhiva 9990000006), Živan's and Živka's elder brother; the nephew's missing-fighter form of 2026-11-20 21:50
    photo: '0122959616-1.jpg', // the photo the family set on his medal's certificate
    photoCaption: 'U kasnijim godinama',
    text: 'Godine 1941. uključio se u prikupljanje oružja za borbu protiv okupatora. Učestvovao je u pripremi bitke na Popini kao deo grupe koja je, pod rukovodstvom kapetana Milenkovića, porušila most u selu Gornji Ribnik na putu Kruševac–Kraljevo. Tih dana bio je kurir na liniji Trstenik–Kruševac tokom priprema za pružanje otpora na Popini kod Trstenika. Kada su započele borbe između četnika i partizana, povukao se i gledao kako da spase glavu od četnika u dolini Zapadne Morave, koji su proganjali porodicu zbog sestre i brata koji su bili u partizanima. Partizanima se priključio 1944. godine, što je upisano u Monografiju o učesnicima NOR-a opštine Trstenik (str. 305).',
    pieces: [
      { kind: 'document', file: '0122959616-2.jpg', caption: 'Monografija o učesnicima NOR-a 1941–1945. opštine Trstenik (1996), str. 305: „Radenković (Milorada) Petar, rođen 1923. g., učesnik NOR-a od 1944. godine”' },
      { kind: 'document', file: '0122959616-3.jpg', caption: 'Uverenje o odlikovanju Medaljom rada, 1972.' },
    ],
    from: 'H. Radenković, bratanac',
    date: '2026-11',
  },
  {
    soldierId: '0029000349', // Lukić Risto Veljko "Kurjak", narodni heroj, first commander of the 17. majevička; a visitor's form of 2026-11-20 22:00
    // two wartime photos as printed in a book (photographed from its pages), with the book's captions; no text, and no
    // relation given, so a visitor's; his portrait stays the one the site had. The book, by his mail of 2026-12-09 18:16:
    // Radivoje Kovačević, Kurjak s Majevice
    pieces: [
      { kind: 'photo', file: '0029000349-1.jpg', caption: 'Na konju levo, kao komandant Majevičkog odreda, sa Rodoljubom Čolakovićem, u selu Vršani (iz knjige Radivoja Kovačevića „Kurjak s Majevice“)' },
      { kind: 'photo', file: '0029000349-2.jpg', caption: 'Slijeva nadesno: Haso Burić, Veljko Lukić Kurjak, Rodoljub Čolaković, Cviko Radovanović i Nikola Simić (april 1943, selo Vršani; iz knjige Radivoja Kovačevića „Kurjak s Majevice“)' },
    ],
    from: 'N. Zarić',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0122959609', // Milutinović Olga "Debela" of Gledić (Kraljevo), activist (Poruke posetilaca 9992000001); F. Adžić's message
    text: 'Njeno ime nosi Osnovna škola u Godačici kod Kraljeva, a ispred škole je od 1972. njena bista.',
    from: 'F. Adžić',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0122959610', // Vilotijević Dragomir "Crni" of Kraljevo, activist (Vikipedija 9991000001)
    text: 'Osnovna škola „Braća Vilotijević” u Kraljevu nosi ime njega i njegovog brata, narodnog heroja Rada Vilotijevića Viće.',
    from: 'F. Adžić',
    origin: 'visitor',
    date: '2026-11',
    wikipedia: 'https://sr.wikipedia.org/wiki/Драгомир_Вилотијевић_Црни',
  },
  {
    soldierId: '0122959611', // Kuzmanović Tihomir of Donja Gorevnica, activist (Vikipedija 9991000002)
    photo: '9990000007-1.jpg', // the relief of his plaque, as his portrait (the user, 2026-11-20)
    photoFrom: 'Vikipedija',
    photoCaption: 'Reljef sa spomen-ploče u Žiči',
    pieces: [{ kind: 'photo', file: '9990000007-2.jpg', caption: 'Spomen-ploča na Zadružnom domu u Žiči' }],
    text: 'Zadrugari i meštani Žiče postavili su mu spomen-ploču nad ulazom u Zadružni dom, koji je podignut 1935. na njegovu inicijativu.',
    from: 'F. Adžić',
    origin: 'visitor',
    date: '2026-11',
    wikipedia: 'https://sr.wikipedia.org/wiki/Тихомир_Кузмановић',
  },
  {
    soldierId: '0122912114', // Bogavac Vukašina Dragoslav, narodni heroj, of Veliđe (Berane), Vikipedija 9991000004; a visitor's message of 2026-11-20 (F. Adžić, who didn't write the article)
    photo: '0122912114-1.jpg', // F. Adžić's own, clearer than his Wikipedia article's, which it replaced (his message of 2026-11-20)
    text: 'U Kraljevu je radio u Fabrici vagona i bio među organizatorima protesta i štrajkova. Godine 1941. bio je sekretar Okružnog komiteta KPJ za Kraljevo i od pristiglih boraca sastavio je tri odreda; u Bosni je postao komesar Fočansko-čelebićkog odreda. Poginuo je u proleće 1942. na Vrbnici na Zelengori, kada su se 5. proleterska brigada, Vrhovni štab i ranjenici probijali iz četničkog obruča.',
    from: 'F. Adžić',
    origin: 'visitor',
    date: '2026-11',
    wikipedia: 'https://sr.wikipedia.org/wiki/Драгослав_Богавац',
  },
  {
    soldierId: '0136014584', // Pirić Velimir Đorđe of Čibukovac (Kraljevo), census part Srbija; one of the five Pirić brothers
    text: 'Bio je jedan od petorice braće Pirić iz Kraljeva, koji su svi bili partizani: Dragomir, Đorđije Đorđe, Milivoje, Jovan i Života. Rat je preživeo samo Života.',
    from: 'F. Adžić',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0136014585', // Pirić Velimir Milivoje of Čibukovac (Kraljevo), census part Srbija; one of the five Pirić brothers
    text: 'Bio je jedan od petorice braće Pirić iz Kraljeva, koji su svi bili partizani: Dragomir, Đorđije Đorđe, Milivoje, Jovan i Života. Rat je preživeo samo Života.',
    from: 'F. Adžić',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0122957805', // Kupres Marka Miloš of Kožuhe (Doboj), narodni heroj, Borci drugih jedinica
    text: 'U čast ovog narodnog heroja Kulturno-umjetničko društvo u Kožuhama nosi ime po njemu.',
    from: 'N. Kaišarević',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0069002027', // Čolnik Karel of Rošpoh (Maribor), Bračičeva brigada; a historian's form of 2026-11-21 08:23
    // (author of "Anzac Guerrillas", co-author of "The Greatest Escape"), sent in English, translated here; his three
    // photos (lost by the form's /api/prilog on Vercel) came again by mail on 2026-11-23: a portrait from the 1950 Australian
    // immigration file, the standing photo cut from Jože Petek's photograph of the escape, that whole photograph
    photo: '0069002027-1.jpg',
    photoCaption: 'Iz australijskog useljeničkog dosijea, 1950',
    pieces: [
      { kind: 'photo', file: '0069002027-2.jpg', caption: 'Isečak sa fotografije Jože Peteka, septembar 1944' },
      {
        kind: 'photo',
        file: '0069002027-3.jpg',
        caption: 'Kolona odbeglih ratnih zarobljenika i partizanske pratnje, boraca pohorske čete Lackovog odreda, na putu kroz Savinjsku dolinu. Fotografija: Jože Petek',
      },
    ],
    text: 'Bio je u pratnji pod komandom Franca Grudna koja je od 1. do 7. septembra 1944. sprovela 105 odbeglih ratnih zarobljenika iz zemalja Komonvelta i Francuske sa Pohorja do Save. Sa suprugom Anicom iselio se 1950. u Melburn, u Australiji. Godine 1985. pojavio se u dokumentarnom filmu Televizije Ljubljana i australijskog SBS-a „Pot k svobodi” („March to Freedom”).',
    from: 'E. Goldrick, istoričar',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0122959617', // Muhadinović Jovana Radovan of Kranji Do (Cetinje), not in any book on the site: his grandson's
    // missing-fighter form of 2026-11-21 18:05 (Porodična arhiva 9990000007); his own words, as sent
    text: 'Ratni vojni invalid. Ranjen na brdu Bukovica, Cetinjski srez, pri napadu na bunkersko gnijezdo neprijatelja. Odlikovan nekoliko puta; 1948. dodijeljena mu je Medalja za hrabrost.',
    from: 'J. Muhadinović, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0082000602', // Dimitrić (Dimitrijević) Branko "Jaša" of Jazak, 5. vojvođanska; his grandson's two forms of
    // 2026-11-21 20:16 and 20:36; the names of his wife, children and siblings left out (living people among them)
    photo: '0082000602-1.jpg', // in uniform with a titovka
    text: 'Nadimak iz rata: Jaša. Ranjen je u nogu tokom rata; operisan je nekoliko puta bez uspeha, a rana nikada nije potpuno zarasla. Posle rata doslužio je vojni rok u Gardijskoj brigadi. Živeo je povučeno u Jasku, oženio se 1947. i bavio se poljoprivredom; društveno-politički angažman nakon rata ga nije zanimao. Amaterski je svirao bas na igrankama. Preminuo je 2002. i sahranjen na seoskom groblju u Jasku.',
    pieces: [
      { kind: 'photo', file: '0082000602-2.jpg', caption: 'Posle rata, za vreme dosluženja vojnog roka u Gardijskoj brigadi; vidi se pečat' },
    ],
    from: 'D. Dimitrijević, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0060010080', // Macut Pavao, 8. kordunaška, načelnik štaba of its 2. brigada; a form of 2026-11-21 20:42 by a
    // distant relative. A public office of someone alive is dated, never "sada" (the user, 2026-11-21: "as of november
    // 2026 ... so we dont have to change it later")
    text: 'Posle rata služio je u Jugoslovenskoj narodnoj armiji i penzionisan je u činu pukovnika. Otac je Đura Macuta, predsednika Vlade Srbije u novembru 2026. Rođen je 1915, a umro 2008. ili 2009.',
    from: 'D. Dimitrijević, dalji rođak',
    date: '2026-11',
  },
  {
    soldierId: '0060001137', // Macut Nikole Đuro of Pješćanica, 8. kordunaška, fell 17.06.1943 at Cetingrad; the same
    // sender's form of 2026-11-21 20:39 (the office dated, as above)
    text: 'Rođeni stric Đura Macuta, predsednika Vlade Srbije u novembru 2026, koji je po njemu dobio ime.',
    from: 'D. Dimitrijević, dalji rođak',
    date: '2026-11',
  },
  {
    soldierId: '0122961304', // Macut Miloša Petar "Pero" of Pješčanica, not in any book: the same sender's missing-fighter
    // form of 2026-11-21 20:53 (Porodična arhiva 9990000009); of his death only "unclear circumstances" (the user,
    // 2026-11-21), not the investigation the family heard of; his photo from the same sender's mail of 2026-11-27 12:35
    photo: '0122961304-1.jpg',
    text: 'Porodica njegove sestričine pamti da je od oslobođenja Rume, 27. oktobra 1944, bio u OZN-i. Borio se na Sremskom frontu i ranjavan je više puta. Poginuo je verovatno 1945. ili 1946, pod nerazjašnjenim okolnostima.',
    from: 'D. Dimitrijević, pranećak',
    date: '2026-11',
  },
  {
    soldierId: '0122959606', // Eftimovski Gjore of Sušica (Gostivar), brother of Kiro (Porodična arhiva)
    text: 'Роден е 1925 година во село Сушица. Потекнува од многучлено сиромашно семејство. Уште како дете оди на печалба во Белград како општ работник, каде што се запознава со идеите на напредното работничко движење. За време на окупацијата на земјата во Белград е примен за член на СКОЈ, а нешто подоцна и за член на КПЈ. Кон крајот на 1941 година е уапсен од страна на Недиќевата полиција, но заради немање докази набрзо е пуштен на слобода. Особена активност и бестрашност покажува во вршењето на многу одговорни курирски задачи. Во единиците на Народноослободителната војска стапил доброволно во јуни 1943 година, како борец во составот на Космајскиот народноослободителен одред. Во една акција во 1944 година во Белград е заробен од германскиот фашистички окупатор и нешто подоцна стрелан во Бањица. За него постои спомен-обележје на гробиштата на ослободителите на Белград.',
    from: 'nećak',
    date: '2026-11',
  },
  {
    soldierId: '0135001012', // Eftimovski Božo Kiro of Sušica (Gostivar), census part Makedonija
    text: 'Роден е 1923 година во село Сушица. Потекнува од многучлено сиромашно семејство. Уште како дете останал сирак без татко, па бил присилен да оди на печалба во Белград, каде што работи како општ работник. Во слободните мигови постојано е во друштво со напредни работници и младинци, што му дава можност да се запознае со идеите на напредното работничко движење. Во Белград останал до капитулацијата на стара Југославија. Веднаш по капитулацијата се враќа во своето родно место, се приклучува во напредното движење и станал член на Месниот народноослободителен одбор. Бил член и на партискиот актив на селото. Во единиците на Народноослободителната војска стапил доброволно во мај 1944 година, како борец во составот на Првата македонско-косовска бригада. Со својата единица учествувал во сите борби и акции. Загинал на 28 август 1944 година во борбите за ослободување на Кичево. Неговиот брат Ѓоре (роден 1925 година, исто така од Сушица) во јуни 1943 година стапил во Космајскиот народноослободителен одред. Во една акција во 1944 година во Белград е заробен од германскиот окупатор и подоцна стрелан во Бањица. За него постои спомен-обележје на гробиштата на ослободителите на Белград.',
    from: 'nećak',
    date: '2026-11',
  },
  {
    soldierId: '0021004669', // Spasojević Miloša Milovan of Rušanj, 4. srpska: his grandson's form of 2026-11-22 12:43
    text: 'Preminuo je 24. decembra 1998. u Rušnju, gde je i sahranjen. Iza sebe je ostavio dve ćerke, četvoro unučadi i osmoro praunučadi.',
    from: 'B. Nikolić, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0018001538', // Sekulić Mane Sava, 2. vojvođanska (the book prints his name alone): a cousin's form of
    // 2026-11-22 17:36; the census's Sekulić Mane Savo of Žarkovac is the same man
    text: 'Sava Sekulić je rođen u Dobrincima, srez Ruma, 1922. godine, od oca Mane Sekulića iz sela Tobolić, kotar Slunj, i majke Milije Trbojević iz sela Bugar, kotar Bihać. Od sredine 1920. do početka Drugog svetskog rata Sekulići su živeli u selu Žarkovac kod Rume. Sava se u NOB uključio zajedno sa mlađim bratom Milanom početkom 1943. i poginuo je, prema nekim podacima, 6. maja 1945. kod sela Drljanovci blizu Bjelovara, u završnim operacijama za oslobođenje zemlje. Sused Rade Devrnja se sećao da su u izbeglištvu u Bogatiću, prilikom konačnog oslobođenja 1944, on i otac videli Savu kao člana neke vojvođanske partizanske jedinice i da je Sava viknuo Radinom ocu: „Čika Milane, sloboda, vratićemo se mi u naš Žarkovac!“',
    from: 'J. Eror, rođak',
    date: '2026-11',
  },
  {
    soldierId: '0136028645', // Kojić Ilije Miodrag of Brusnik, census part Srbija: his grandson's form of 2026-11-22 12:35,
    // in English (translated); his father's emigration, his brother's death and who may have killed him left out
    // (about others, a guess); the wedding photo is colourised; his face cut from it is his portrait (the user, 2026-11-23)
    photo: '0136028645-2.jpg',
    photoCaption: 'Na dan venčanja',
    pieces: [{ kind: 'photo', file: '0136028645-1.jpg', caption: 'Miodrag i Ružica na dan venčanja' }],
    text: 'Otac mu je bio Ilija, majka Milka, rođena Stojanović, a supruga Ružica, rođena Milošević, svi iz Brusnika. Ćerke Miroslava i Slobodanka bile su premale da ga zapamte. Ružica je išla kod Moše Pijade da traži pomoć da se pronađu Miodragovi posmrtni ostaci u istočnoj Bosni. Primio ju je na tri minuta i obećao da će pomoći, ali do toga nikad nije došlo.',
    from: 'M. Kojadinović, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0138008216', // Ćosić Ilije Bogdan of Bingula, census part Vojvodina: his brother's grandson's form of
    // 2026-11-22 18:54 with a wartime portrait, in his words; the error report of 18:50 (no sender) is the visitors' note
    // below (the user, 2026-11-23: the family's apart from the rest); his reply of 2026-11-27 17:31 added the orders and
    // Zemun (his brothers' stories and the talk of a film left out: other men, hearsay)
    photo: '0138008216-1.jpg',
    text: 'Bio je komesar i ađutant Peka Dapčevića na rejonu sremskog fronta kod Bingule. Ranjavan je tri puta: prvi put kod Aranđelovca, zatim kod Šarengrada i treći put kod Sesveta kod Zagreba. Odlikovan je Ordenom za hrabrost i Ordenom zasluga za narod III reda. Bio je u pokretu otpora u Zemunu, infiltriran na zemunski aerodrom: radio je za Lufthansu, gde su vršili sabotaže na avionima i prikupljali materijal za NOP. Za nepunih osam meseci od običnog borca postao je poručnik i politički komesar.',
    from: 'B. Kanja, pranećak',
    date: '2026-11',
  },
  {
    soldierId: '0138008216', // the same man: the error report of 2026-11-22 18:50, no sender; its words
    text: 'Nije rođen u Kuzminu nego u Binguli. Bio je poručnik, politički komesar. Preminuo je 1947. godine. Bio je u pokretu otpora u Zemunu, otišao je u Posavski odred, iz Posavskog odreda u 2. šumadijsku brigadu, koja je posle preformirana u 21. srpsku brigadu, a zatim je prešao u 31. srpsku brigadu 21. divizije.',
    from: 'Ispravka po prijavi',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0138006914', // Bućko J Milan of Bingula, census part Vojvodina: the error report of 2026-11-22 18:58, no sender
    // (fell by Grgurevci, a vodnik: rows by patch_record); the book it names, at the user's word (/pregled, 2026-11-23)
    text: 'U knjizi „Mladost slobodi darovana” o njemu je priča „Miner Vanja”.',
    from: 'Ispravka po prijavi',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0122961366', // Mijanović Nikole Milutin "Mošo" of Cetinje, Lovćenski odred, not in any book: his nephew's
    // missing-fighter form of 2026-11-22 23:01 (Porodična arhiva 9990000014); his career after the war at the user's word
    // (2026-11-22); the portrait is from after the war: his card's portrait at the user's word (2026-11-23, "Milutin add
    // photo as profile"), not among the home page's wartime portraits (wartimePortraits.ts)
    photo: '0122961366-1.jpg',
    photoCaption: 'Posle rata',
    text: 'Nosilac je Partizanske spomenice. Teško je ranjen u borbama protiv četnika u blizini Čeva u ljeto 1944. godine i zarobljen. Pobjegao je iz cetinjske bolnice, gdje je liječen da bi mu se sudilo. Poslije rata završio je studije srpskog jezika i jugoslovenske književnosti na beogradskom Filozofskom fakultetu. Bio je direktor Izdavačkog preduzeća „Narodna knjiga“ na Cetinju, sekretar Opštinskog komiteta SK Cetinje i direktor Narodnog muzeja SR Crne Gore. Umro je u Beogradu 1989. godine, gdje je i sahranjen.',
    from: 'I. Mijanović, sinovac',
    date: '2026-11',
  },
  {
    soldierId: '0122961367', // Mijanović Nikole Vladimir of Cetinje, Lovćenski odred, Milutin's brother, not in any book:
    // the same nephew's form of 2026-11-22 23:14 (Porodična arhiva 9990000015); his photo in uniform is his portrait
    photo: '0122961367-1.jpg',
    photoCaption: 'U uniformi',
    text: 'Rođen je 1924. godine na Cetinju, gdje je završio gimnaziju. Bio je predratni član SKOJ-a i nosilac Partizanske spomenice 1941, borac Lovćenskog partizanskog odreda. Zarobljen je 1942. godine od strane nacionalista Krsta Popovića i interniran u Italiju, odakle je pobjegao u septembru 1943, vratio se u Crnu Goru i ponovo se priključio NOP-u. Kraj rata dočekao je kao obavještajni oficir. Poslije rata završio je Ekonomski fakultet. Bio je sekretar Okružnog komiteta KPJ za Cetinje, direktor ATP „Tara“ i generalni direktor EI „Obod“. Umro je u Beogradu 2013. godine i sahranjen na Cetinju.',
    from: 'I. Mijanović, sinovac',
    date: '2026-11',
  },
  {
    soldierId: '0054003542', // Zrnić Simo of Turjak, 12. krajiška: his great-grandson's form of 2026-11-22 21:02 (no name for the card); the
    // prison death after the war shown at the user's word (2026-11-22)
    text: 'Bio je prvoborac. Posle rata umro je u zatvoru u Zenici; grobno mesto nije poznato.', // the user's own wording (/pregled, 2026-11-23)
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation (the user's rule, 2026-11-23)
    date: '2026-11',
  },
  {
    soldierId: '0038000017', // Aničić Ivana Dragoljub of Nepričava, 8. crnogorska: his niece's account through a man of
    // the next village (form of 2026-11-22 18:30, no name for the card); the user, 2026-11-22: the family's father and
    // fate on the card, the books' "poginuo kod Račinovaca" in their references
    text: 'Porodica pamti da mu je otac bio Ivan i da nije poginuo u ratu. Dugo se borio sa administracijom da dokaže da je greškom zaveden kao poginuli borac.',
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation (the user's rule, 2026-11-23)
    date: '2026-11',
  },
  {
    soldierId: '0001007129', // Mihić Gojka Maksim of Čavaš (Ravno), Prva proleterska, linked with his records in the 53.
    // srednjobosanska divizija and the 14. srednjobosanska (0033000402, 0056001266): his nephew's four forms of 2026-11-21/22 (permission for text, photos and
    // the name as initial, surname and relation); the photo the forms announced never came through, the user found it on
    // the family's site (mihici.com, which the nephew's form links) and gave it, 2026-11-23
    photo: '0001007129-1.jpg',
    text: 'Rođen je 1926. u hercegovačkom selu Čavaš, danas u opštini Ravno. Porodica se 1934. preselila u Miškovce kod Dervente.',
    from: 'V. Mihić, sinovac',
    date: '2026-11',
  },
  {
    soldierId: '0122961365', // Nišić Džafera Rizah of Živinice, 16. muslimanska, not in any book: his grandson's
    // missing-fighter form of 2026-11-22 20:24 (Porodična arhiva 9990000011); the column under the banner is in his album
    pieces: [{ kind: 'photo', file: '0122961365-1.jpg', caption: 'U stroju u Tuzli, oktobra 1943. Rizah Nišić je zamjenik komandira 2. čete drugog bataljona 16. muslimanske NOU brigade.' }],
    text: 'Poslije demobilizacije 1953. nastanio se u Gračanici, gdje je i preminuo 2004. godine.',
    from: 'S. Nišić, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0132046220', // Krstulović Ivana Zdravko of Split, census part Hrvatska (fell 1943 at Kalinovik): the form of
    // 2026-11-23 02:53 by his brother's grandson (the brother is Krstulović Ante "Tonko", Porodična arhiva 9990000016); the
    // census's year stands, the grave's 1944 is in the note; the photo of the grave in his album
    pieces: [{ kind: 'photo', file: '0132046220-1.jpg', caption: 'Grob na splitskom Lovrincu' }],
    text: 'Po obiteljskim pričama poginuo je za vrijeme Pete ofanzive, ali na njegovom grobu u Splitu piše 1944. Poslije rata braća su otišla po njegove posmrtne ostatke i pokopala ga na splitskom Lovrincu, pored majke Mile.',
    from: 'A. Krstulović, pranećak',
    date: '2026-11',
  },
  {
    soldierId: '0036100433', // Ivanišević-Andrijić Jerka Vjera "Vesna" of Split, 1. dalmatinska: a photo alone, form of
    // 2026-11-23 08:28 (no name for the card); her wartime portrait
    photo: '0036100433-1.jpg',
    photoCaption: 'U uniformi',
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation (the user's rule, 2026-11-23)
    date: '2026-11',
  },
  {
    soldierId: '0018000298', // Divljak Milorada Živko of Novi Karlovci, 2. vojvođanska: his grandson's form of 2026-11-23 08:45
    // (Porodična arhiva 9990000019 referenced, for the wound and the death in his rows)
    text: 'Učesnik je bitke na Sutjesci, gde je ranjen na dva mesta. Posle rata bio je upravnik sirotišta u Savinom Selu. Zatim se s porodicom preselio u Zrenjanin, gde je radio kao sekretar u „Luxolu“. Posle teškog infarkta penzionisan je. Umro je u Zrenjaninu 1990. godine.',
    from: 'S. Tuba, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0033000126', // Dvorski Josip of Herešin, 53. srednjobosanska divizija: his brother's grandson's form of 2026-11-23
    // 10:20 (the father Mijo by correction 317147); the brother is Dvorski Mije Martin (Porodična arhiva 9990000018)
    text: 'Brat je Martina Dvorskog iz Herešina, borca 21. slavonske udarne brigade.',
    from: 'D. Švalek, rođak',
    date: '2026-11',
  },
  {
    soldierId: '0122961368', // Krstulović Ivana Ante "Tonko" of Split, not in any book: his grandson's missing-fighter form of
    // 2026-11-23 03:11 (Porodična arhiva 9990000016); Zdravko (0132046220) is his brother
    text: 'Bio je prvoborac 1941. godine, pripadnik splitskih udarnih grupa koje su 1941. bacile bombe na talijansku vojnu glazbu u Splitu. Talijani su ga uhapsili i poslali na robiju u Italiju. Poslije kapitulacije Italije uspio se pridružiti slovenskim partizanima. Umro je u Splitu 1996. godine.',
    from: 'A. Krstulović, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0122961369', // Ivančić Paško of Split, not in any book: the same sender's missing-fighter form of 2026-11-23 08:24
    // (Porodična arhiva 9990000017)
    text: 'Od 1944. bio je borac, puškomitraljezac 20. dalmatinske divizije. Sudjelovao je u borbama za oslobođenje Knina, Gospića, Rijeke i Trsta. Po završetku rata, 1946. godine, izgubio je nogu pri čišćenju minskih polja u Sloveniji. Umro je u Splitu 1998. godine.',
    from: 'A. Krstulović, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0034900003', // Dvorski Mije Martin of Herešin, 21. slavonska (in the unit since 2026-11-23: the family names it; was 0122961370), not in any book: his grandson's missing-fighter
    // form of 2026-11-23 10:17 (Porodična arhiva 9990000018); the photo in uniform, from a document, is his portrait;
    // Josip (0033000126) is his brother
    photo: '0122961370-1.jpg',
    photoCaption: 'U uniformi',
    text: 'U 21. slavonsku udarnu brigadu stupio je dragovoljno 18. novembra 1943. Dva puta je ranjen 1944. godine u okolici Slavonske Požege. Nakon liječenja bio je u Glavnom štabu Hrvatske, a zatim u 1. bataljonu 2. autopuka 2. jugoslavenske armije.',
    from: 'D. Švalek, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0122940691', // Čelebić Ilije Jovan of Štitari (Cetinje), fell 1. 12. 1941 at Pljevlja: his nephew's form of
    // 2026-11-23 13:21 (on the Spomenica's record 0122926735, joined to this one the same day)
    text: 'Sahranjen je u spomen-kosturnici spomenika palima u Pljevaljskoj bici, na Stražici u Pljevljima.',
    from: 'Ž. Čelebić, sinovac',
    date: '2026-11',
  },
  {
    soldierId: '0132008320', // Kontić Ivan Joso of Trbounje (Drniš), census part Hrvatska: his niece's form of 2026-11-23 13:02
    // (text yes, no name for the card); the party by override
    text: 'Kao mlad bio je član KPJ i 1941. otišao je u partizane. Poginuo je u oslobađanju Rijeke, ali se ne zna gdje se sve borio.',
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation (the user's rule, 2026-11-23)
    date: '2026-11',
  },
  {
    soldierId: '0007900037', // (was 0122926745 in Borci drugih jedinica; in the 2. dalmatinska since 2026-11-23) Čelebić Ilije Novak of Štitari (Cetinje), Jovan's brother: their nephew's form of 2026-11-23
    // 13:30 (Porodična arhiva 9990000022 joined to his record: the wound and the death of 1946 in his rows)
    text: 'Ranjen je prilikom oslobađanja Cresa 1945, a umro je 1946. u bolnici u Zagrebu od zadobijenih rana. Grob mu je na Cetinju, gdje je prenesen iz Zagreba.',
    from: 'Ž. Čelebić, sinovac',
    date: '2026-11',
  },
  {
    soldierId: '0122905539', // Đukić Borivoja Vidoje of Mirosaljci (Arilje), 38. divizija: his nephew's form of 2026-11-23 13:38
    // (the place of death Odžak by override, as the census has it)
    text: 'Poginuo je u Bosni, u Posavini, u bici kod Odžaka, u borbi protiv dobro utvrđenih ustaških formacija. Sahranjen je zajedno sa više palih drugova kod Kule u Zvorniku.',
    from: 'M. Đukić, sinovac',
    date: '2026-11',
  },
  {
    soldierId: '0045000441', // Nevajda Luke Vasilj of Vlahović (Glina), 8. banijska: his grandson's form of 2026-11-23 13:46 (no
    // name for the card)
    text: 'Pobjegao je sa strijeljanja u Banskom Grabovcu; jedan je od nekolicine preživjelih.',
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation (the user's rule, 2026-11-23)
    date: '2026-11',
  },
  {
    soldierId: '0043000203', // Buturović Ahmeta Fadil of Prozor, 10. hercegovačka (linked with the Mostarski bataljon's
    // 0125000128, 317155): a post of the Facebook page "Bitka na Sutjesci" the user sent, 2026-11-23; the portrait cut from
    // it (tinted); the death by correction 317156
    photo: '0043000203-1.jpg',
    photoCaption: 'U uniformi',
    text: 'Komunist, borac 10. hercegovačke brigade na Neretvi i Sutjesci. Ubijen je 1993. godine u Sarajevu, za vreme opsade grada.',
    from: '„Bitka na Sutjesci”',
    origin: 'facebook',
    date: '2026-11',
  },
  {
    soldierId: '0040011900', // Čelebić Ilijin Joko of Štitari, 4. proleterska ("poginuo decembra 1942" in its two lists): his
    // nephew's missing-fighter form of 2026-11-23 13:36 for "Čelebić Đoko" is he, the family wins (the user, 2026-11-23);
    // Porodična arhiva 9990000023 referenced, the rows by correction 317154
    text: 'Za vrijeme rata bio je komesar u X crnogorskoj udarnoj brigadi. Nestao je 1949. godine kao pilot JRV, u padu aviona u Dunav.',
    from: 'Ž. Čelebić, sinovac',
    date: '2026-11',
  },
  {
    soldierId: '0122961373', // Siriščević Josip of Split, an illegal shot in Šibenik 22.5.1942 (a man of the movement, Porodična arhiva
    // 9990000026): his grandson's missing-fighter form of 2026-11-23 14:54 with three photos (after his comment the user passed on)
    photo: '0122961373-1.jpg',
    pieces: [
      { kind: 'photo', file: '0122961373-2.jpg', caption: 'Spomen-kamen u Splitu streljanim splitskim komunistima, 22. svibnja 1942.' },
      { kind: 'photo', file: '0122961373-3.jpg', caption: 'Spomen-ploča u Spomen-kosturnici na Lovrincu' },
    ],
    text: 'Nije bio pripadnik nijedne jedinice. Zbog ilegalnog rada u Splitu uhapsili su ga talijanski okupatori i strijeljali 22. 5. 1942. u Šibeniku, zajedno sa cijelom grupom koju je predvodio Rade Končar. Pokopan je u Spomen-kosturnici na splitskom groblju Lovrinac; ime mu je navedeno i u kosturnici i na spomeniku u Spomen-parku Šubićevac u Šibeniku. Njegov slučaj zabilježen je u dokumentima na stranici Znaci (znaci.org).',
    from: 'I. Profaca, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0013010439', // Heganović Salih, 6. krajiška (the survivors' list, name alone): his grandson's form of 2026-11-23 14:09
    text: 'Kao dijete pomagao sam mu pri kupanju, i objašnjavao mi je da su ožiljci na leđima od rane koju je zadobio od ustaša pri napadu partizana na Karlovac. Bio je u 6. krajiškoj brigadi. Poslije rata radio je kao rudar u Kaknju.',
    from: 'A. Velispahić, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0001013150', // Vihtner (the book: Vihner) Rudolfa Gordana, Prva proleterska: her son's forms of 2026-11-23 15:00 and
    // 15:41 with four photos (the surname, nationality and day of birth by correction 317157); the school photo her portrait;
    // her death and burial from his mail of 2026-11-27 14:23 (318568)
    photo: '0001013150-1.jpg',
    photoCaption: 'Đačka fotografija',
    pieces: [
      { kind: 'photo', file: '0001013150-2.jpg', caption: 'Sa suprugom Bojanom Belingarom' },
      { kind: 'photo', file: '0001013150-3.jpg', caption: 'Posle rata' },
      { kind: 'photo', file: '0001013150-4.jpg', caption: 'Sa sinom' },
    ],
    text: 'Rođena je 30. marta 1927. u Beogradu, od oca Rudolfa Vihtnera i majke Miroslave, rođene Predojević. Posle rata udala se za Slovenca Bojana Belingara, takođe partizana. Do penzionisanja radila je u Nuklearnom institutu u Vinči. Umrla je 17. marta 1982. i sahranjena je na Novom groblju u Beogradu.',
    from: 'B. Belingar, sin',
    date: '2026-11',
  },
  {
    soldierId: '0001005586', // Krnić Lovre Mirko of Konjevrate, Prva proleterska: his grandson's form of 2026-11-23 15:07 (from the book
    // Dalmatinci u Prvoj proleterskoj brigadi); the death by correction 317158
    photo: '0001005586-1.jpg',
    text: 'Za NOP radi od druge polovine 1941, član SKOJ-a od proljeća 1942. Početkom listopada 1942. odlazi u partizane i u Ključu stupa u 6. beogradski bataljon 1. proleterske brigade, prvo kao borac, zatim puškomitraljezac. U srpnju 1943. dolazi u Sinjski partizanski odred, gdje je komandir čete, a početkom 1945. radi pri Komandi mjesta Šibenik u KNOJ-u. Umro je 1990. godine.',
    from: 'L. Krnić, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0085000297', // Janković M Živko, 7. srpska: his granddaughter's photo of 2026-11-23 15:13 (no text); his face cut
    // from the family photo is his portrait, the whole photo in his album (the user, 2026-11-23: "crop photo")
    photo: '0085000297-2.jpg',
    pieces: [{ kind: 'photo', file: '0085000297-1.jpg', caption: 'Porodična fotografija' }],
    from: 'R. Janković, unuka',
    date: '2026-11',
  },
  {
    soldierId: '0021005315', // Tinkić Miodraga Svetozar, 4. srpska: a relative's form of 2026-11-23 15:24 (in Cyrillic); the photo from
    // Gončin's book, him with comrades in a trench on the Srem front, cut to him: his portrait (the user, 2026-11-23: "photo not
    // added")
    photo: '0021005315-1.jpg',
    photoCaption: 'U rovu na Sremskom frontu (iz knjige M. Gončina „22. srpska kosmajska brigada”)',
    text: 'Poreklom je iz Ćuprije; ime je dobio po dedi Svetozaru, trgovcu i kafedžiji. Otac Miodrag bio je savetnik Ministarstva finansija. Imao je sestre Veru i Leposavu. Bio je kapetan JA. Sahranjen je sa sestrom Verom na Novom groblju u Beogradu.',
    from: 'A. Milosavljević Tinkić, rođak',
    date: '2026-11',
  },
  {
    soldierId: '0118900042', // Petković Dane Dragica of Ostrvica, 3. lička: her granddaughter's form of 2026-11-23 15:32 with her wartime
    // photo (Porodična arhiva 9990000032 referenced, the death by correction 317160)
    photo: '0118900042-1.jpg',
    photoCaption: 'U uniformi, sa automatom',
    text: 'Udala se za Đuru Drobca (Jove). Živela je u Zemunu i Novom Sadu. Nosilac je Partizanske spomenice 1941; u NOV je stupila 1941, a ne marta 1944. Preminula je 13. februara 1991. u Novom Sadu, gde je i sahranjena pored supruga.',
    from: 'M. Drobac, unuka',
    date: '2026-11',
  },
  {
    soldierId: '0054002338', // Petić Nenad of Mala Žuljevica, 12. krajiška: his nephew's form of 2026-11-23 15:34 (rank by 317161)
    text: 'Bio je poručnik. Ranjen je kod Srpca, kroz noge. Preživio je rat.',
    from: 'O. Petić, nećak',
    date: '2026-11',
  },
  {
    soldierId: '0132011863', // Sarapa (the census: Savap) Ilije Ljuban of Donji Klasnić, census part Hrvatska, fell 1943 at the
    // Sutjeska: his grandmother's brother, the form of 2026-11-23 15:35 (the surname by override); his father is 0132011862
    text: 'Sin je Ilije Sarape, također partizana. Groba nema; tijelo nikada nije nađeno.',
    from: 'D. Dvanajščak, pranećakinja',
    date: '2026-11',
  },
  {
    soldierId: '0002001654', // Drobac Jove Đuro of Gračac, Prva lička: his granddaughter's form of 2026-11-23 15:36 with his photos
    // (Porodična arhiva 9990000033 referenced: the Spomenica); his wife is Petković Dragica (0118900042)
    photo: '0002001654-1.jpg',
    photoCaption: 'U oficirskoj uniformi',
    text: 'Nosilac mnogih odlikovanja i Partizanske spomenice 1941. Supruga mu je bila Dragica, rođena Petković, takođe nosilac Partizanske spomenice.',
    from: 'M. Drobac, unuka',
    date: '2026-11',
  },
  {
    soldierId: '0132011862', // Sarapa Rade Ilija of Donji Klasnić, census part Hrvatska: his great-granddaughter's form of 2026-11-23
    // 15:41 with his wartime photo (the death by override); Ljuban (0132011863) is his son; the burial from her mail of 2026-11-27 14:49
    photo: '0132011862-1.jpg',
    photoCaption: 'U partizanskoj uniformi',
    text: 'Iz NOB-a se vratio. S obitelji se preselio s Banije u Šidske Banovce, gdje je ubrzo umro od posljedica ranjavanja. Iza sebe je ostavio ženu i troje djece. Sahranjen je u Banovcima u Srijemu, to su tada bili Šidski Banovci.',
    from: 'D. Dvanajščak, praunuka',
    date: '2026-11',
  },
  {
    soldierId: '0091000267', // Milosavljević Ilija of Ćuprija, 20. srpska: a relative's form of 2026-11-23 15:42 (in Cyrillic; father,
    // day of birth, party, birthplace by correction 317163); the photo from the chronicle "Na Moravi Ćuprija", marked unknown fighter
    photo: '0091000267-1.jpg',
    photoCaption: 'Iz hronike „Na Moravi Ćuprija” (D. Đulić, M. Milačić), gde je obeležen kao nepoznati borac',
    text: 'Rođen je 22. maja 1922. od oca Bogomira I. Milosavljevića Tinkića i majke Stane. U SKOJ je primljen 1940, a u KPJ 1941. U njegovoj kući, kao i u kućama brata Živojina Žikice i sestre Seke, tokom rata su održavani kursevi prve pomoći; oni su izvezli i veliku partijsku zastavu koju su predali Okružnom komitetu SKOJ-a. Poginuo je 28. novembra 1944. Telo mu je vraćeno u Ćupriju i ovde je sahranjen, a ne na mestu pogibije kako piše u knjizi; njegova sahrana bila je navodno najveća u to vreme.',
    from: 'A. Milosavljević Tinkić, rođak',
    date: '2026-11',
  },
  {
    soldierId: '0002005456', // Mrkonjić Jankov Sava of Gaćeša Selo, Prva lička: his grandson's form of 2026-11-23 15:45 with his photo
    // (Porodična arhiva 9990000034 referenced for the line; the death by 317165)
    photo: '0002005456-1.jpg',
    text: 'U NOB-u od 1941, borac partizanskog odreda „Gaćeša Selo”; od februara 1942. u 3. četi 2. bataljona 1. kordunaškog partizanskog odreda. Kasnije borac 3. bataljona 1. ličke proleterske brigade i 1. bataljona 15. kordunaške brigade. U toku rata jednom je ranjen u nogu, kod Generalskog Stola. Posle rata demobilisan je i nastavio da radi u rudniku kao poslovođa smene. Umro je 1986. u Gaćeša Selu, gde je i sahranjen.',
    from: 'M. Mrkonjić, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0005900079', // (was 0122961375; in the Treća proleterska since 2026-11-23) Cvijetić Leke Milorad of Kordovina (Pljevlja), 3. proleterska sandžačka: his son's missing-fighter form of
    // 2026-11-23 15:11 (Porodična arhiva 9990000028; no name for the card)
    text: 'Posle rata bio je oficir JNA.',
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation (the user's rule, 2026-11-23)
    date: '2026-11',
  },
  {
    soldierId: '0122961376', // Jasenovčanin Vase Petar of Jasenovčani (Sisak), 7. banijska divizija: his granddaughter's missing-fighter
    // form of 2026-11-23 15:18 (Porodična arhiva 9990000029); his photo by her mail of 2026-12-06 09:27: taken 1945-1947, sent to his
    // father in Canada (who died in 1948), in what she thinks is a militia uniform
    photo: '0122961376-1.jpg',
    photoCaption: 'Ubrzo posle rata (1945–1947); fotografija poslata ocu u Kanadu',
    text: 'U rat je stupio sa 18 godina i cijeli rat bio borac 7. banijske udarne divizije. Ranjen je kod Prozora. Poslije rata bio je komandir milicijske stanice.',
    from: 'T. Kovačević, unuka',
    date: '2026-11',
  },
  {
    soldierId: '0122961377', // Radin-Mačukat Ante Ive-Vinko of Vodice: his grandson's missing-fighter form of 2026-11-23 15:24, the text
    // a page of a book of Vodice he photographed (Porodična arhiva 9990000030; no name for the card)
    pieces: [{ kind: 'document', file: '0122961377-1.jpg', caption: 'Stranica knjige o Vodicama, njegova natuknica (1045)' }],
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation (the user's rule, 2026-11-23)
    date: '2026-11',
  },
  {
    soldierId: '0122961378', // Kovačević Marko of Slovinci (Sisak), 7. banijska divizija: his granddaughter's missing-fighter form of
    // 2026-11-23 15:24 (Porodična arhiva 9990000031)
    text: 'Tokom rata bio je politički komesar u svojoj jedinici. Posle rata radio je kao matičar u Šašu i Sunji. Umro je 1968. godine.',
    from: 'T. Kovačević, unuka',
    date: '2026-11',
  },
  {
    soldierId: '0004000147', // Belingar Bojan of Ljubljana, Ljubljanska brigada: his son's form of 2026-11-23 16:02 with three files
    // (Porodična arhiva 9990000043 referenced; rows by 317169); his wife is Vihtner Gordana (0001013150); the day of birth 31, not 30,
    // by his mail of 2026-11-27 14:23 (318569)
    photo: '0004000147-1.jpg',
    photoCaption: 'U uniformi',
    pieces: [
      {
        kind: 'document',
        file: '0004000147-2.jpg',
        caption: 'Uprava SVPB-B, 7. 3. 1945: čin poručnika',
        transcripts: ['Uprava S V P B - B. Položaj 7.3.1945. Ekonomatu S V P B - B. Glavni štab NOV in POJ Slovenije, Personalni odsek je z aktom štev 510. z dne 20.2.1945. odobril rang poročnika politkomisarju Belingarju Bojanu! Iskreno čestitamo! Smrt fašizmu - svoboda narodu! Politkomisar: [potpis]. Upravnik poročnik: dr. [potpis]'],
      },
      { kind: 'photo', file: '0004000147-3.jpg', caption: 'Na susretu boraca, u kasnijim godinama' },
    ],
    text: 'Rođen je 31. jula 1927. u Ljubljani, od oca Petera i majke Zinke, rođene Kolar. Ceo radni vek, do penzionisanja 1976, proveo je u Saveznom sekretarijatu za unutrašnje poslove u Beogradu. Supruga mu je bila Gordana, rođena Vihtner, takođe partizanka. Umro je 5. avgusta 2011.',
    from: 'B. Belingar, sin',
    date: '2026-11',
  },
  {
    soldierId: '0070101809', // Kolar Stane, dr., Tomšičeva brigada: his grandmother's brother, the form of 2026-11-23 16:30 with his
    // officer's portrait and a newspaper obituary (the day of birth and of death by 317170: the obituary's 1944, the form's 1945)
    photo: '0070101809-1.jpg',
    photoCaption: 'U oficirskoj uniformi, pre rata',
    pieces: [{ kind: 'document', file: '0070101809-2.jpg', caption: 'Iz novina: dr. Stane Kolar' }],
    text: 'Rođen je 14. februara 1903. u Gornjoj Radgoni, od oca Ivana Kolara i majke Marije, rođene Kovač. Sa 23 godine završio je medicinu, a zatim radio kao vojni lekar u Bihaću i Ljubljani. Godine 1937. oženio se Banjalučankom Mirom Stojanović, profesorkom nemačkog. Poginuo je 23. marta sa još 22 partizana u mestu Češnjice iznad Blagovice kod Domžala. Posle rata njegovi posmrtni ostaci preneti su u porodičnu grobnicu Kolarovih na groblju Žale u Ljubljani.',
    from: 'B. Belingar, pranećak',
    date: '2026-11',
  },
  {
    soldierId: '0132038452', // Španja Ante Sime of Vodice, census part Hrvatska: his great-grandson's form of 2026-11-23 16:22
    text: 'Okružen talijansko-četničkim formacijama, bacio je bombu pod sebe.',
    from: 'L. Španja, praunuk',
    date: '2026-11',
  },
  {
    soldierId: '0132038451', // Španja Ante Luce of Vodice, census part Hrvatska: the same great-grandson's missing-fighter form of
    // 2026-11-23 16:28 ("Španja Lujo", the verbs feminine: she); the death by override
    text: 'Bila je borac Prve primorske čete. Izdali su je domaći izdajnici iz takozvane AKM (antikomunističke milicije, četnici); strijeljana je na Srimskoj lokvi zajedno s ostalim drugovima.',
    from: 'L. Španja, praunuk',
    date: '2026-11',
  },
  {
    soldierId: '0053000943', // Gradac Mate Ante of Zapadna Plina, 11. dalmatinska: a photo, form of 2026-11-23 16:27
    photo: '0053000943-1.jpg',
    photoCaption: 'Sa harmonikom',
    from: 'D. Gradac',
    date: '2026-11',
  },
  {
    soldierId: '0005000052', // Musić Seid "Sejdo" of Nova Varoš, Treća proleterska: his grandson's form of 2026-11-23 16:53 (no name)
    text: 'Po saznanju porodice, umro je u Sarajevu.',
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation (the user's rule, 2026-11-23)
    date: '2026-11',
  },
  {
    soldierId: '0162000182', // Studen Miloš, 1. tenkovski bataljon: his grandson's form of 2026-11-23 17:03 (Porodična arhiva 9990000041
    // referenced; rows by 317172)
    text: 'Rođen je 1921. U partizanima je od 1942, borac Prvog tenkovskog bataljona 8. kordunaške udarne divizije. Učestvovao je u borbama za Trst. Posle rata, na osnovu sporazuma Tita i Envera Hodže, bio je instruktor tenkovskih jedinica u Valoni. Kasnije je radio u šumskom gospodarstvu kao vozač kamiona. Preminuo je 2007. godine.',
    from: 'Č. Studen, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0036001847', // Srzić I Marica of Makarska, 1. dalmatinska: her grandmother's sister's great-nephew, form of 2026-11-23
    // 17:21 (no name; Porodična arhiva 9990000042, the death by 317174)
    text: 'Poginula je na Krekovima, na Sutjesci. Kad su svi oko nje poginuli, uzela je mitraljez i nastavila pucati dok nije poginula; navodno je bila vrlo uspješna s mitraljezom. Ranije, kad su joj rekli da joj je poginuo brat, rekla je: „Svi koji su poginuli su moja braća.” Vrtić u Makarskoj nosio je njeno ime.',
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation (the user's rule, 2026-11-23)
    date: '2026-11',
  },
  {
    soldierId: '0036001845', // Srzić S Frane of Makarska, 1. dalmatinska: the same sender, form of 2026-11-23 17:25 (no name; 317175)
    text: 'Ranjen je u borbama za Jajce i sakriven s ostalim ranjenicima u jednoj štali. Ustaše su uhvatile nekoga tko im je odao gdje se ranjenici nalaze, pa su ih žive zapalili zajedno sa štalom.',
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation (the user's rule, 2026-11-23)
    date: '2026-11',
  },
  {
    soldierId: '0131011230', // Fijačko Franc Andrej of Brezovec (Ptuj), census part Slovenija: his nephew's form of 2026-11-23 17:32
    text: 'Obitelj je protjerana sa svog ognjišta u logore Jasenovac i Stara Gradiška, a zatim internirana u Srijem (Irig, Ruma, Futog). Sudjelovao je u proboju Srijemskog fronta, ranjen je u glavu, izgubio oko i od posljedica umro.',
    from: 'J. Sušić Jurić, nećak',
    date: '2026-11',
  },
  {
    soldierId: '0025000514', // Kreco Dimitrijin Krsto of Tuzla, Tuzlanski odred: his granddaughter's form of 2026-11-23 17:44
    text: 'Njegov grob nikada nije pronađen.',
    from: 'A. Savić, unuka',
    date: '2026-11',
  },
  {
    soldierId: '0035104016', // Iveković Albina Svetozar of Klanjec, 32. divizija: his grandson's form of 2026-11-23 17:47 (317176)
    text: 'Umro je 2003. u Varaždinu.',
    from: 'B. Iveković, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0122961379', // Kovač Arsena Mirko of Donje Žešče, 4. armija: his grandson's missing-fighter form of 2026-11-23 15:58
    // (Porodična arhiva 9990000036); his face cut from the family photo is the portrait, the whole photo in the album
    photo: '0122961379-1.jpg',
    photoCaption: 'U kasnijim godinama',
    pieces: [{ kind: 'photo', file: '0122961379-2.jpg', caption: 'S porodicom' }],
    // his second form of 2026-12-22 11:18 (text yes, name no): life after the war, died 2005, so the note goes unsigned; its
    // photo is the same picture, closer (the portrait stays); its birth year 1925 (the first form's 1927) waits for the family
    text: 'U partizane je stupio 1943, kao vrlo mlad. Učestvovao je u oslobađanju Dalmacije i Trsta. Posle rata pošao je u školu za milicionere, ali je izbačen zbog nediscipline. Nastavio je da živi u selu u okolini Foče, oženio se i dobio prvog sina, a 1955. godine se sa suprugom, sinom i sestrama svoje supruge preselio u Orlovat kod Zrenjanina. Tamo je dobio još dva sina i kćer. Živeo je od običnih seoskih poslova. Preminuo je 2005.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0008002961', // (his family's record 0122961381 joined to this one, the user's word of 2026-11-23: both units) Vučković Frane Nikola of Brnaze, 4. splitska and 16. slavonska omladinska: his grandson's missing-fighter form of
    // 2026-11-23 16:28 with his wartime photo (Porodična arhiva 9990000038; no name for the card)
    photo: '0122961381-1.jpg',
    photoCaption: 'U partizanskoj uniformi',
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation (the user's rule, 2026-11-23)
    date: '2026-11',
  },
  {
    soldierId: '0028019015', // Vučeraković Petrov Jovan of Krnjice (Bar), 7. crnogorska: a man of his village sent a painted portrait,
    // form of 2026-11-23 16:53; on the card at the user's word (2026-11-23: "yeah put the drawing on")
    photo: '0028019015-1.jpg',
    photoCaption: 'Crtež',
    from: 'M. Pekić',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0122961384', // Zadnik Jože of Pregarje, intendant of the 3. prekomorska brigada: his grandson's message the user passed on,
    // 2026-11-23 (Porodična arhiva 9990000044; a new record, the user's answer: not the Tomšičeva's Jože of 1904); his wartime photo
    photo: '0122961384-1.jpg',
    photoCaption: 'U uniformi prekomorskih brigada',
    text: 'Rođen je 1901. u Pregarju. Bio je intendant 3. prekomorske brigade. Preživio je rat, a umro je 1964.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0133029946', // Samardžić (Vlado) Ives, census part BiH: Ivanka "Ives" Samardžić, a post of the Facebook page „Bitka na
    // Sutjesci” the user sent (2026-11-23); the rows by override; her portrait cut from the post
    photo: '0133029946-1.jpg',
    photoFrom: '„Bitka na Sutjesci”',
    text: 'Ivanka Ives Samardžić rođena je u Mostaru 25. januara 1925. Završila je osmi razred gimnazije u Sarajevu. Članica SKOJ-a bila je od 1943. Ustaše su je uhapsile 24. marta 1945. i posle nekoliko dana obesile tokom masovnog pogubljenja na Marijin Dvoru u Sarajevu. Prema izvorima, na suđenju se ponašala dostojanstveno.',
    from: '„Bitka na Sutjesci”',
    origin: 'facebook',
    date: '2026-11',
  },
  {
    soldierId: '0109000032', // Antolović Josip "Joka Hrvat", narodni heroj, Mačvanski odred: his grandson's mail of 2026-11-24 01:01
    // (no name given; Porodična arhiva 9990000050 referenced; rows by 317182); his photo on Psunj, never online
    photo: '0109000032-1.jpg',
    photoCaption: 'Na obroncima Psunja, kao komandant 12. slavonske brigade',
    pieces: [{ kind: 'photo', file: '0109000032-2.jpg', caption: 'Na obroncima Psunja' }],
    text: 'Od 10. veljače 1943. do 1. veljače 1944. bio je zapovjednik 12. slavonske proleterske udarne brigade, a od siječnja 1944. zapovjednik 33. divizije X. zagrebačkog korpusa. Njemu osobno najviše je značila upravo 12. slavonska, jer je u nju dao najviše. Umro je 28. siječnja 1999. u Zagrebu.',
    from: 'iz porodične arhive', // no name in the mail: no name, no relation
    date: '2026-11',
  },
  {
    soldierId: '0122972383', // (0132037115 until the chain of 2026-12-14) Perkov Filicije Ante of Primošten Burnji, census part Hrvatska: his nephew's son's mail of 2026-11-24
    // (the site's mail fallback, no permission lines: no name); a book's entry and his portrait; rows by override
    photo: '0132037115-1.jpg',
    pieces: [
      {
        kind: 'document',
        file: '0132037115-2.jpg',
        caption: 'Iz knjige „Žrtvama do pobjede i slobode“ (Šibenik 1978)',
        transcripts: ['PERKOV ANTE Filicija — rođen 1918. u Dragi — Burnji Primošten, zemljoradnik, Hrvat. U Skoj primljen 1942, član KP 1943. Odlaskom u NOV 1943. stupio u sastav 8. šibenske brigade 20. divizije. Te godine poginuo kao borac iste brigade u borbama kod Livna.'],
      },
    ],
    text: 'Prema obiteljskoj predaji, do kraja 1942. radio je u Njemačkoj, u tvornici Mercedesa. Kad je čuo za pokolj na području Primoštena, u kojem mu je strijeljan otac Filicijo, vratio se i s bratom Mladinom otišao u partizane. Obojica su poginula 1943.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0133021194', // Bandov (census: Bondov) Mato Srećko of Grgurići (Livno), census part BiH: a reader's mail of 2026-11-23
    // 21:46 with the entry of Brčić and Bogovac's book (no "Bondov" family in that region); surname, unit and death by override
    pieces: [
      {
        kind: 'document',
        file: '0133021194-1.jpg',
        caption: 'Rafael Brčić, Mile Bogovac, „Livanjski kraj u revolucionarnom radničkom pokretu i NOB”, Sarajevo 1979, spisak poginulih boraca',
        transcripts: ['BANDOV, Matin, SREĆKO, iz Grgurića, rođen 1923, zemljoradnik, Hrvat, u NOB stupio jula 1942, puškomitraljezac, poginuo u sastavu 10. hercegovačke brigade aprila 1943. kod Stoca.'],
      },
    ],
    text: 'Prezime mu je Bandov, a ne Bondov, kako piše u popisu žrtava rata iz 1964; Bondova u tom kraju nema. Tako ga navodi i knjiga „Livanjski kraj u revolucionarnom radničkom pokretu i NOB”.',
    from: 'S. Brešić',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0140001000', // Valtrović Đ Relja, 42. vazduhoplovna divizija: his son's mail of 2026-11-24 00:39 (the site's mail fallback,
    // no permission lines: no name); father, birth and occupation by 317183
    text: 'Bio je divan suprug i otac, i profesor kog su voljele generacije đaka.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0122961385', // Ujević Ante Zdravko of Krivodol, Biokovski odred: his grandson's mail of 2026-11-24 08:21 (the site's mail
    // fallback, no permission lines: no name; Porodična arhiva 9990000045); his photo with his brother Mate, his face the portrait
    photo: '0122961385-1.jpg',
    photoCaption: 'U partizanskoj uniformi',
    pieces: [{ kind: 'photo', file: '0122961385-2.jpg', caption: 'Sa bratom Matom Ujevićem, narodnim herojem' }],
    text: 'Godine 1943. s majkom Mareškom odlazi u Biokovo, zbog opasnosti od kazne po okružnici 3C, jer su ostali u obitelji, brat Mate i sestre Nediljka (kasnije udana Radivčić) i Antica (kasnije udana Kujundžić, supruga Nedjeljka Kujundžića, autora knjige „Imotska krajina u NOB”), već bili u partizanima; sve troje sudjelovali su u bitkama na Neretvi i Sutjesci. Pridružuje se kao kurir partizanskom odredu na području Kozice. Sudjeluje u borbama i teško je ranjen u borbi s Nijemcima na Korčuli 1944, kod Blata. Odatle je prebačen na Vis, a kasnije u savezničku bolnicu u Italiji. Završava srednju školu za djecu borce na Hvaru, a zatim u Zagrebu Pravni fakultet.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0122961386', // Arslanagić Hasana Mustafa of Arslanagića Most (Trebinje): his nephew's mail of 2026-11-24 (the site's mail
    // fallback, no permission lines: no name; Porodična arhiva 9990000046)
    text: 'Kao gimnazijalac u Trebinju bio je član SKOJ-a. Obitelj se preselila u Dubrovnik, gdje je radio ilegalno. Talijani su ga uhapsili i zatvorili na Mamuli, a zatim prebacili u Bari ili Brindisi. Nakon kapitulacije Italije talijanski komunisti su ga vratili, prema obiteljskom sjećanju u Istru, gdje je bio politički komesar. Nosilac je Partizanske spomenice 1941. Poslije rata bio je inspektor Jugoslavenskih željeznica i završio višu prometnu školu. Partijsku knjižicu oduzeli su mu 1945, a vratili 1948; sam ju je vratio 1983. Živio je i umro u Dubrovniku, devedesetih godina.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0122961387', // Kolundžija (Zdujić) Petka Dušanka of Prizren: her daughter's mail of 2026-11-24 (the site's mail fallback, no
    // permission lines: no name; Porodična arhiva 9990000047; born "8.11.2025" in the mail, read as 1925)
    text: 'Rođena je kao Dušanka Zdujić. Sa porodicom je radila ilegalno u okupiranom Prizrenu, a početkom 1943. otišla je u partizansku jedinicu u Drenici. Posle rata radila je u CK SKOJ-a, a zatim u socijalnoj i zdravstvenoj zaštiti.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0010900051', // Kolundžija Petra Mile of Krnjeuša (Bosanski Petrovac): the same daughter's mail of 2026-11-24 (no permission
    // lines: no name; Porodična arhiva 9990000048; born "12.07.2024" in the mail, read as 1924)
    text: 'U partizanima je bio od prvog dana ustanka, borac 3. krajiške brigade. Bio je vijećnik Prvog i Drugog zasjedanja ZAVNOBiH-a. Posle rata radio je u SKOJ-u, a kasnije u Beogradu.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0122961389', // Krišto Ante Ivo "Ivić" of Dobro (Livno): his missing-fighter form of 2026-11-23 22:14, sent as a screenshot
    // by mail (FormSubmit refused it); a comrade's son and neighbour, text and name allowed (Porodična arhiva 9990000049)
    text: 'U NOB-u je bio od 1941. i nosilac je Partizanske spomenice 1941.',
    from: 'S. Brešić, sin očevog druga i komšija',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0122961390', // Sučić Stjepana Ivan of Plaški: his daughter's missing-fighter form of 2026-11-24 09:02 by the site's mail
    // fallback (no permission lines: no name; Porodična arhiva 9990000051; "7. kordunaška divizija" as she writes it); her form
    // of 2026-11-28 09:18 with his photo (in a railwayman's cap, after the war) allows her name
    photo: '0122961390-1.jpg',
    text: 'U rat je otišao 1943, kao kurir 7. kordunaške divizije. Poslije rata sudjelovao je na omladinskim radnim akcijama Brčko–Banovići i Šamac–Sarajevo, a kasnije radio na željeznici, gdje je i umirovljen. Bio je korisnik boračke mirovine. Umro je 2018. i sahranjen u Plaškom.',
    from: 'N. Trbojević, kći',
    date: '2026-11',
  },
  {
    soldierId: '0007005370', // Ujević Ante Mate, narodni heroj, 2. dalmatinska: his brother Zdravko's grandson's mail of 2026-11-24 08:21
    // (no name; Porodična arhiva 9990000054 referenced, the Neretva and the Sutjeska); the user's note on /pregled 67b0185984;
    // the family's photo of him with his brother is his portrait (cut to him), the whole photo in his album
    photo: '0007005370-1.jpg',
    photoCaption: 'U partizanskoj uniformi',
    pieces: [{ kind: 'photo', file: '0007005370-2.jpg', caption: 'Sa bratom Zdravkom Ujevićem' }],
    text: 'Po obiteljskom sjećanju, sudjelovao je u bitkama na Neretvi i Sutjesci, kao i sestre Nediljka i Antica. Mlađi brat Zdravko bio je kurir Biokovskog odreda.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0007005371', // Ujević-Radovčić Ante Nediljka, 2. dalmatinska: her brother Zdravko's grandson's mail of 2026-11-24 08:21
    // (no name; Porodična arhiva 9990000055 referenced); the user's note on /pregled 67b0185984
    text: 'Po obiteljskom sjećanju, sudjelovala je u bitkama na Neretvi i Sutjesci, kao i brat Mate i sestra Antica.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0122961392', // Ujević Ante Antica of Krivodol, later Kujundžić: her brother Zdravko's grandson's mail of 2026-11-24 08:21
    // (no name; Porodična arhiva 9990000053); the user's note on /pregled 67b0185984
    text: 'Bila je u partizanima prije 1943. i sudjelovala u bitkama na Neretvi i Sutjesci, kao i brat Mate i sestra Nediljka. Kasnije se udala za Nedjeljka Kujundžića, autora knjige „Imotska krajina u NOB”.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0122961391', // Perkov Filicije Mladin of Primošten Burnji: his brother Ante's nephew's son's mail of 2026-11-24 (no name;
    // Porodična arhiva 9990000052); the user's note on /pregled 3fb351d5a4
    text: 'U partizane je otišao prije brata Ante, koji mu se pridružio kad se krajem 1942. vratio iz Njemačke, nakon što im je otac Filicijo strijeljan u pokolju na području Primoštena. Obojica su poginula 1943.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0122961393', // Race Franca Boris "Žarko" of Hrpelje: his great-nephew's missing-fighter form of 2026-11-24 10:05 with his photo
    // (text and name allowed; Porodična arhiva 9990000056, role activist: an illegal worker, no unit); the dates from the lexicon
    // Obrazi slovenskih pokrajin the sender gave; the ilegalac and the bust from his reply of 2026-11-27 13:43
    photo: '0122961393-1.jpg',
    photoCaption: 'U kasnijim godinama',
    text: 'Vodio je ilegalnu štampariju i bio nosilac Partizanske spomenice 1941. Prema leksikonu „Obrazi slovenskih pokrajin”: od decembra 1941. bio je u tehnici (ilegalnoj štampariji) CK KP Slovenije, od avgusta 1942. do aprila 1943. vodio je tehniku Petrač; uhapšen je i u junu 1943. osuđen na 30 godina, a iz zatvora u Parmi pušten je u decembru 1943. Od januara 1944. bio je partizanski učitelj u Hrpeljama, zatim je vodio tehniku Slavnik u Brkinima. Posle rata bio je građevinski preduzetnik u Trstu i od 1964. do 1987. predsednik Slovenske kulturno-gospodarske zveze. Umro je u Trstu 26. aprila 1995. Bio je ilegalac, pa ga verovatno nema na tipičnim spiskovima partizanskih boraca; u rodnom selu ima i bistu.',
    from: 'A. Race, pranećak',
    date: '2026-11',
  },
  {
    soldierId: '0122961394', // Kruc Dragutin of Zagreb, Kalnička brigada: his grandson's missing-fighter form of 2026-11-24 10:39 (text yes,
    // name no; Porodična arhiva 9990000057)
    text: 'Kao skojevac u Zagrebu nosio je oružje i materijal na vezu na Medvednicu. U partizane je otišao sa 19 godina; bio je borac Kalničke brigade 10. zagrebačkog korpusa, a zatim u sanitetu. Preživio je rat.',
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation
    date: '2026-11',
  },
  {
    soldierId: '0108000481', // Lapčević Stevo of Bišćanovo (Glina), 3. banijska brigada: his grandson's plain mail of 2026-11-24 10:18
    // (the form wouldn't send) with four photos (Porodična arhiva 9990000058; rows by 317188); his name allowed in his reply
    // of 2026-11-27 12:46 ("Slobodno možete staviti ko je poslao podatke")
    photo: '0108000481-1.jpg',
    photoCaption: 'U partizanskoj uniformi',
    pieces: [
      // the whole print cut to his figure, cap to boots, without its torn edge (the user's note on /pregled, 2026-11-24: "better crop")
      { kind: 'photo', file: '0108000481-6.jpg', caption: 'U partizanskoj uniformi, cela figura' },
      { kind: 'photo', file: '0108000481-2.jpg', caption: 'Kao oficir, posle rata' },
      { kind: 'photo', file: '0108000481-3.jpg', caption: 'Sa odlikovanjima' },
      { kind: 'photo', file: '0108000481-4.jpg', caption: 'U oficirskoj uniformi' },
    ],
    text: 'Rođen je 1925. u Bišćanovu kod Gline. Posle rata završio je školu KOV i KNOJ u Kragujevcu i službovao po Srbiji; penzionisan je krajem pedesetih kao kapetan. Umro je 2008. u Sremskoj Mitrovici, gde je i sahranjen.',
    from: 'S. Lapčević, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0057900008', // Petrenj Stevan Mara of Bosut, 3. vojvođanska (from the census, joined to her family's entry 9990000060): form of 2026-11-24 10:04 (text and name allowed;
    // "unuk" on all three Petrenj forms)
    text: 'Bila je u Trećoj vojvođanskoj brigadi. Grob joj je u Maloj Moštanici, gde ima i spomenik.',
    from: 'V. Petrenj, rođak',
    date: '2026-11',
  },
  {
    soldierId: '0122961707', // Petrenj Stevan Adam of Bosut (census 9027007908 with the Bosut book's entry, in 122): form of 2026-11-24 10:06; the death by override
    text: 'Pobegao je iz Jasenovca. Nije poginuo: umro je od tifusa u Birču.',
    from: 'V. Petrenj, rođak',
    date: '2026-11',
  },
  {
    soldierId: '0122961784', // Petrenj Stevan Stevan of Bosut (census 9027007910 with the Bosut book's entry, in 122): form of 2026-11-24 10:07; the death by override
    text: 'Poginuo je na Sremskom frontu.',
    from: 'V. Petrenj, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0010101525', // Žujić-Torbica Milana Zora of Brekinja, 3. krajiška proleterska: her grandson's form of 2026-11-24 10:51
    // with her photo (text and name allowed; Porodična arhiva 9990000059 referenced)
    photo: '0010101525-1.jpg',
    photoCaption: 'U partizanskoj uniformi',
    text: 'Učestvovala je u bici na Neretvi i u borbama za oslobođenje Beograda. Krajem rata bila je politički komesar čete za vezu (Savo O. Trikić, „Treća krajiška proleterska brigada”, str. 352). O njoj je pisao i Yugopapir, u članku „Zora Žujić, 19-godišnja Kozarčanka”.',
    from: 'A. Torbica, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0041900178', // Lekić Muratov Mahmut of Tuzi (the Spomenica's, Podgorica): his relative's form of 2026-11-24 11:36 (text and
    // name allowed; Porodična arhiva 9990000061 joined, ONE_MAN); the photo the form announced never arrived
    text: 'Bio je pekarski radnik iz Tuzi. Bio je jedan od organizatora SKOJ-a u Skadru i istaknuti partizan u rejonu Skadra, Tirane, Drača i Tuzi; blisko je sarađivao s Blažom Jovanovićem tokom njegove misije u Albaniji. Poginuo je u proljeće 1944. na Crkvinama kod Kolašina, kao komandir izviđačkog voda Pete proleterske crnogorske brigade. Grob mu nije poznat.',
    from: 'M. A., rođak',
    date: '2026-11',
  },
  {
    soldierId: '0122961396', // Šuran Bortola Marčelo: his grandson's missing-fighter form of 2026-11-24 11:51 (sent twice; Porodična arhiva 9990000062)
    text: 'Poginuo je negde na Gomancima, blizu Ilirske Bistrice, 1944. ili 1945. godine.',
    from: 'A. Šuran, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0122961397', // Miljenović Božo of Trupinjak (Krnjak): his granddaughter's missing-fighter form of 2026-11-24 12:07 (text yes,
    // name no; Porodična arhiva 9990000063); the brothers named in her mail of 2026-12-04 09:43: Milan (0060001336), Miloš (census
    // 0132017841), Petar (fell in 1946, after the war: no record)
    text: 'Bio je prvoborac, u odredu Trupinjska kosa. Iz rata je izašao kao kapetan, a kasnije postao major. Tri njegova brata su poginula: Milan 1943, Miloš, koji se 1945. sa svega 16 godina pridružio partizanima, kod Trsta, i Petar 1946, prilikom hvatanja ostataka ustaša.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0122961398', // Brajdić Antun of Zagreb: his grandson's missing-fighter form of 2026-11-24 12:00 (text yes, name no; Porodična
    // arhiva 9990000064); his brothers Rafael (0122961399) and Tomo (0122961400) at the user's word
    text: 'Bio je ilegalac u Zagrebu, a zatim otišao u partizane, s trojicom ili četvoricom braće; poznata su imena dvojice, Rafaela i Tome. Jedan od braće ranjen je tako da je izgubio vid, pa su ga ostali sve vreme vodili sa sobom. Svi su preživeli rat.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0122961399', // Brajdić Rafael, Antun's brother (9990000065): the same form; the user: "rafael and tomo for antun brajdic too"
    text: 'Brat Antuna Brajdića. Iz Zagreba je s braćom otišao u partizane; svi su preživeli rat.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0122961400', // Brajdić Tomo, Antun's brother (9990000066): the same form
    text: 'Brat Antuna Brajdića. Iz Zagreba je s braćom otišao u partizane; svi su preživeli rat.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0010000573', // Jeličić Mile Jovo of Vodenica, 3. krajiška: his grandson's form of 2026-11-24 12:55 (Porodična arhiva
    // 9990000067 referenced; the death by 317191: the family wins over the books' Sutjeska and Jasenovac)
    text: 'Ranjen je u bici za Drvar, kao borac Titovog bataljona. Avionom RAF-a evakuisan je u Italiju, u Bari, gde je podlegao ranama.',
    from: 'B. Jeličić, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0053003096', // Zaknić Franka Marko "Kutlić" of Blato, 11. dalmatinska: his grandson's form of 2026-11-24 12:45 (317192)
    text: 'Bio je kamenoklesar. Umro je 11. studenog 2010; grob mu je u Blatu na Korčuli.',
    from: 'D. Žaknić, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0122961402', // Ćirković Sava of Kozare (Vlasotince): his grandson's missing-fighter form of 2026-11-24 13:21 (text and name
    // allowed; Porodična arhiva 9990000070); forced into the chetniks, then a partisan to the war's end: a record (the rules)
    text: 'Rat ga je zatekao na odsluženju vojnog roka u Zagrebu. Krenuo je pešice kući, u selo Kozare kod Vlasotinca; na putu je uhapšen i neko vreme proveo u zatvoru u Višegradu. Na putu ka kući ponovo je uhvaćen i odveden u logor u Rumuniji, iz kojeg je pušten jer je Kozare tada bilo pod bugarskom kontrolom. Kod kuće su ga četnici prisilno mobilisali; po raspadu te jedinice priključio se partizanima i u njima ostao do kraja rata. Učestvovao je u oslobađanju Beograda. Umro je početkom devedesetih.',
    from: 'Z. Ćirković, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0060900390', // Kvočka Mile Petar of Broćanac: his grandson's missing-fighter form of 2026-11-24 02:32 by the site's mail fallback
    // (no permission lines: no name; Porodična arhiva 9990000071); born "1930" as the form gives it
    text: 'Učestvovao je u osnivanju 6. ličke brigade početkom novembra 1942. u Bihaću, a posle je prešao u 8. kordunašku diviziju. Preživeo je rat. Penzionisan je 1963, a umro je 2013. u Beogradu.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0040900252', // Anđelković Milana Dragiša of Gari (Kruševac), 4. crnogorska: his grandson's missing-fighter form of 2026-11-24 14:58
    // with a photo (text and name allowed; Porodična arhiva 9990000072); the portrait cut to him, the whole photo in the album
    photo: '0040900252-1.jpg',
    pieces: [{ kind: 'photo', file: '0040900252-2.jpg', caption: 'Cela fotografija' }],
    text: 'Bio je puškomitraljezac u ovoj jedinici. U borbama za oslobođenje Kraljeva, u novembru 1944, ranio ga je nemački snajper na mrtvoj straži. Posle rata je proveo par godina u Bosni i Hercegovini, učestvujući u hvatanju preostalih četničkih odmetnika. Zatim je bio u službi Narodne milicije u selu Vrdila kod Kraljeva i u Mataruškoj Banji. Penzionisan je 1968. Nosilac je Medalje za hrabrost.',
    from: 'N. Vuksanović, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0122961405', // Gutić Petra Petar of Vinalić (Vrlika): his great-grandson's missing-fighter form of 2026-11-24 16:18 (sent twice;
    // text yes, name no; Porodična arhiva 9990000073)
    text: 'Bio je oficir u partizanima.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0048011477', // Kilim Muje Smajo, 7. krajiška: his grandson's form of 2026-11-24 15:26 by the site's mail fallback (no
    // permission lines: no name; Porodična arhiva 9990000074 referenced; rows by 317457)
    // his photo by a form of 2026-11-25 13:16 (D. Ribić, no name)
    photo: '0048011477-1.jpg',
    text: 'Nije bio zemljoradnik, nego je radio u pilani. Bio je skojevac, u NOB-u od 1941, i borio se na Sutjesci. Sahranjen je u Jajcu, gdje je i živio.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0001005557', // Krilić Tome Nedo of Baćina, Prva proleterska: his father Toma's grandson's form and mail of 2026-11-24
    // 15:48 and 16:12 (text and name allowed); the father, a civilian, has no record (the user's rule)
    text: 'Otac Toma Krilić, rođen 1888, zarobljen je 1942. od Talijana i mučen u Gracu, jer su mu djeca, Nedo i Ivka, bila u partizanima; zatim je odveden u zatvor na Mamuli, gdje je ostao do kapitulacije Italije.',
    from: 'T. Krilić, rođak',
    date: '2026-11',
  },
  {
    soldierId: '0036000960', // Krilić T Ivka of Gradac (Ploče), 1. dalmatinska: the same form and mail
    text: 'Otac Toma Krilić, rođen 1888, zarobljen je 1942. od Talijana i mučen u Gracu, jer su mu djeca, Nedo i Ivka, bila u partizanima; zatim je odveden u zatvor na Mamuli, gdje je ostao do kapitulacije Italije.',
    from: 'T. Krilić, rođak',
    date: '2026-11',
  },
  {
    soldierId: '0053002696', // Srhoj Jure Petar, 11. dalmatinska: his nephew's form of 2026-11-24 20:22 (text and name allowed)
    text: 'Više puta je ranjavan u borbama. Poslije rata bio je neko vrijeme u vojsci, a zatim je otišao u mirovinu. Živio je u Trpnju, gdje smo se viđali svakodnevno. Bio je izuzetno vedra duha.',
    from: 'D. Srhoj, sinovac',
    date: '2026-11',
  },
  {
    soldierId: '0122908678', // Mrkonjić Jovana Ilija of Gaćeša Selo: his grandson's form of 2026-11-24 20:09 (Porodična arhiva 9990000075
    // joined; the family wins over the book's "komesar voda ... nehotično ubijen od bratića Save Mrkonjića"); his photo by the
    // same sender's form of 2026-11-27 21:19 (no caption; the credit stays as his first form allowed)
    photo: '0122908678-1.jpg',
    text: 'Bio je komandir odreda „Gaćeša Selo”. Od februara 1942. bio je komandir voda u 3. četi 2. bataljona 1. kordunaškog partizanskog odreda, a od početka aprila 1942. komandir iste čete. Poginuo je nesrećnim slučajem 10. aprila 1942, od rafala vlastitog puškomitraljesca, na Ruju kod Plaškog.',
    from: 'iz porodične arhive', // his latest forms (2026-11-27 21:18-21:19) say name no; no answer to the question by Saturday's window (the lead)
    date: '2026-11',
  },
  {
    soldierId: '0055000868', // Vojvodić Milutin of Novo Momčilovo, 17. srpska: his nephew's form of 2026-11-24 19:03 (text yes, name no)
    text: 'U partizane je otišao sa 16 godina, kao učenik gimnazije u Prokuplju. Datum pogibije je tačan, ali njegovo telo nikada nije pronađeno. Na seoskom groblju u Novom Momčilovu postoji grob s njegovim imenom, ali on tu nije sahranjen.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0132031085', // Opalić Dragan Miloš of Gornja Pastuša, census part Hrvatska: his nephew's two forms of 2026-11-24 18:53, 19:03
    text: 'Poginuo je kod Mošćenice, mesta između Petrinje i Siska. Sahranjen je na seoskom groblju u Gornjoj Pastuši.',
    from: 'D. Opalić, sinovac',
    date: '2026-11',
  },
  {
    soldierId: '0122961406', // Stipeč Ljudevita Ivan of Bribir (the census's "Stipeć"): his niece's form of 2026-11-24 18:48 (text yes,
    // name no; Porodična arhiva 9990000076 joined to his census entry; 0132003534 redirects)
    text: 'Nosilac je Partizanske spomenice i najmlađi borac iz Bribira. Pokopan je na partizanskom groblju u Bribiru.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0122961407', // Stipeč Ljudevita Mihovil of Bribir: the same niece's form of 2026-11-24 18:54 (9990000077; 0132003535 redirects)
    text: 'Nosilac je Partizanske spomenice. Pokopan je na partizanskom groblju u Bribiru.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0168001650', // Kanazir Spire Maksim of Split, 4. pomorski sektor: his nephew's form and two mails of 2026-11-24 19:42-19:49
    // (text and name allowed); his photo at a ship's gun and his service written out by hand came by mail at 23:07 and 23:22
    // (Porodična arhiva 9990000086 referenced; rows by 317471); his sisters 0122961408-09
    photo: '0168001650-1.jpg',
    photoCaption: 'Na brodu, uz top',
    pieces: [
      { kind: 'photo', file: '0168001650-2.jpg', caption: 'Na brodu, uz top, cela fotografija' },
      {
        kind: 'document',
        file: '0168001650-3.jpg',
        caption: 'Njegova služba, ispisana rukom',
        transcripts: ['KANAZIR MAKS (Špiro), 27. X. 1923 – SPLIT. Legitimacija Jugoslavenske mornarice broj 14/1944 [...]. Stupio u NOVJ: 09. 09. 1943. – Demobiliziran u XI/1946. – Čin vodnika I. kl. 1944. – Od 14. 05. 1944. na službi kod IV. pom. oblast štab. Brodovi: NB „Enare[?]”, mitraljezac od poč. 1943. do potapanja 23/IV/43[?]; brod NB-11 „Crvena zvijezda”, artiljerac na bredi 20 mm; brod „Kornat” NB-8 do 24/7/1944; „Lalan – Partizanka”, jahta Vrhovnog štaba na čelu s drugom Titom i Nacionalnog komiteta oslobođenja Jugoslavije. Odlikovanja: Prezidijum Nar. skupštine FNRJ – dodjela Ordena zasluge za narod br. 71238, ukaz I 325 od 24. VI. 1946; Komanda Jug. ratne mornarice – Medalja za hrabrost, pov. br. 1245/22. 04. 1946; Jug. ratna mornarica 10. 09. 1978. dodjeljuje brončanu plaketu RM za učešće u NOB-i na moru na NB-11 „Crvena zvijezda” i doprinos jačanju [...]. Mnogo knjiga posvećenih naoružanim brodovima mornarice NOV.'],
      },
    ],
    text: 'Sin Špire Kanazira, koji je 1909. iz Kotora došao u Split. Od sedmoro djece Špire Kanazira i njegove supruge Anke troje je bilo u ilegali i u partizanima: Maksim i njegove sestre Nedjeljka, udana Barić, i Jasna, udana Vasić.',
    from: 'J. Kanazir, sinovac',
    date: '2026-11',
  },
  {
    soldierId: '0122961408', // Kanazir Špire Nedjeljka (married Barić): her nephew's mail of 2026-11-24 19:42 (9990000078); his mail
    // of 2026-11-27 22:05 with her wartime photo, the prison, the hygienist, her days (rows by patch_record); her children and
    // grandchildren, named in it, are living people and stay off the card
    photo: '0122961408-1.jpg',
    text: 'Sestra Maksima Kanazira; s njim i sestrom Jasnom bila je u ilegali i u partizanima. Kao ilegalka bila je i zatvorena u ustaškom zatvoru. Higijeničarka je bila u borbi. Rođena je 7. 9. 1922. u Splitu (Varoš), a umrla 11. 11. 1993. u Splitu (Bačvice).',
    from: 'J. Kanazir, nećak',
    date: '2026-11',
  },
  {
    soldierId: '0122961409', // Kanazir Špire Jasna (married Vasić), 26. dalmatinska divizija: the same mail (9990000079)
    text: 'Sestra Maksima Kanazira; s njim i sestrom Nedjeljkom bila je u ilegali i u partizanima, u 26. dalmatinskoj diviziji 8. korpusa.',
    from: 'J. Kanazir, nećak',
    date: '2026-11',
  },
  {
    soldierId: '0122961410', // Grujić Vase Đuro of Brdo Utinjsko: a relative's missing-fighter form of 2026-11-24 19:42 (9990000080);
    // his photo (a printed portrait, "Grujić Đuro" under it) by the same sender's form of 2026-11-27 21:18
    photo: '0122961410-1.jpg',
    text: 'Borac od 1941. godine, u odredu „Gaćeša Selo”, a kasnije u 3. kordunaškoj brigadi.',
    from: 'iz porodične arhive', // his latest forms (2026-11-27 21:18-21:19) say name no; no answer to the question by Saturday's window (the lead)
    date: '2026-11',
  },
  {
    soldierId: '0060900391', // Grujić Vase Filip, 3. kordunaška: a relative's form of 2026-11-27 21:16 with his photo (a printed
    // portrait, "Grujić Filip" under it); no text, name no
    photo: '0060900391-1.jpg',
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation (the user's rule, 2026-11-23)
    date: '2026-11',
  },
  {
    soldierId: '0101000060', // Grkavac S Zorka of Grkavci, 12. hercegovačka: her brother's grandson's form of 2026-11-27 15:27 with
    // her wartime photo (cut from a group photo); no text, name no
    photo: '0101000060-1.jpg',
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation (the user's rule, 2026-11-23)
    date: '2026-11',
  },
  {
    soldierId: '0041000831', // Milović Petra Lazar "Lazo", 5. proleterska: Z. Rutešić's form of 2026-11-20 11:32 (text no, name no) and his
    // mail of 2026-11-21 02:13 ("Naravno da mozete da objavite ... napravite neki tekst"), no name; written up by 13 in his words and
    // ijekavica, the user's go of 2026-11-28 (board 12). Left out: his living daughter, his wife and sister, postwar life, the
    // quarrels and rumours about named men, the prisoners, the "Handžar"/Albanians he himself was unsure of
    text: 'Sa Savom Kovačevićem, koji mu je bio ujak, iako svega nekoliko godina stariji, bio je ko nokat i meso. Prije rata svi su tamo bili komunisti, a Lazo je u Partiju primljen 1937. U ratu su on i Sava bili među vodećima u velikoj zasjedi kod Klobuka, na samoj granici Hercegovine i Crne Gore, u kojoj je izginulo mnogo Talijana; tamo je poslije stajao spomenik toj pobjedi partizana. Lazo je tvrdio da su Savu ubili Nijemci, bez ikakvog dvoumljenja, i da je bio svjedok njegove pogibije. Iz rata je izašao kao pukovnik. Tri puta je predlagan za narodnog heroja i sva tri puta odbijen. U porodici se pamti kako su on i Sava došli u jednu kantinu gdje su se prodavale kobasice, a kad ih je prodavac pitao koliko komada žele, naručili su tri-četiri metra. Nikad u životu nije probao ni narandžu, ni limun, ni bananu, ni morsku ribu: jeo je samo ono što ima na Grahovu.',
    from: 'iz porodične arhive', // the sender did not allow a name: no name, no relation (the user's rule, 2026-11-23)
    date: '2026-11',
  },
  {
    soldierId: '0010000286', // Dašić Đure Risto of Ulcinj, 3. krajiška: his sister's son N. Ciganović's form of 2026-11-27 23:13 with a
    // printed photo (he is third from the left, with Russians, at the liberation of Belgrade: his face cut out, the whole photo
    // in the album); "all three Ristos are one man": the census's and the Lovćenski odred's entries referenced (318571-318573)
    photo: '0010000286-1.jpg',
    pieces: [{ kind: 'photo', file: '0010000286-2.jpg', caption: 'Risto (treći sa leve strane) u društvu Rusa, prilikom oslobađanja Beograda' }],
    text: 'Rođen je 27. 7. 1926. u Ulcinju. Kad je završio osmoletku, otišao je na školovanje u Beograd, kod neke beogradske porodice koja je leto provodila u babinoj kući u Ulcinju. Mobilisan je 1944, nakon oslobođenja Beograda, i poslat na sremski front, koji je preživeo. Poginuo je nakon oslobođenja Zagreba, a grob mu se ne zna, jer je prvobitna zajednička grobnica palih partizana u Šestinama kod Zagreba, pod izgovorom da se pravi monumentalni spomenik, raskopana.',
    from: 'N. Ciganović, sestrić',
    date: '2026-11',
  },
  {
    soldierId: '0002009826', // Eror Nikole Nada (married Ćanković), Prva lička: J. Eror's form of 2026-11-28 02:44 (a namesake, not of her
    // family: a visitor's note) with her wartime photo and two passages of Jovo Popović's monograph of the brigade (1988), told
    // here in short, not quoted
    photo: '0002009826-1.jpg',
    text: 'Prema monografiji Jove Popovića o Prvoj ličkoj proleterskoj brigadi (Beograd, 1988): 20. oktobra 1944. u Beogradu nosila je, s kuririma Milanom Tankosićem i Mićom Obradovićem, teško ranjenog komandanta 1. bataljona Jandru Žunića do brigadnog previjališta. Sutradan, 21. oktobra 1944, u borbi za Bežanijsku kosu, kao referent saniteta dva puta je pokušala da izvuče smrtno ranjenog komesara 2. bataljona Jovu Ćopića i oba puta je ranjena, u ruku i u nogu.',
    from: 'J. Eror',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0036030061', // Kronja Ante, political commissar of the 1. dalmatinska: S. Brešić's mail of 2026-11-28 01:12, who knew him
    // (name allowed); the books print "Cenčo" and stay so
    text: 'Ratno ime mu je ipak Čenčo (ponegdje u literaturi stoji Cenčo).',
    from: 'S. Brešić',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0013010199', // Ciganović Milan, 6. krajiška: N. Ciganović's group photo of 2026-11-27 20:54 (by mail), in his words; whole,
    // in the album, since which face is whose he gives by rows only ('verovatno' for Branko); the same photo on Branko's and Trivo's cards
    pieces: [{ kind: 'photo', file: '0013010199-1.jpg', caption: 'Prvi sa desne strane u drugom redu je Milan Ciganović, drugi (dete) je verovatno Branko Ciganović, treći, najviši, je Trivo Divjak' }],
    from: 'N. Ciganović, rođak',
    date: '2026-11',
  },
  {
    soldierId: '0013900109', // Ciganović Nikole Branko, 6. krajiška (9990000099): the same group photo, his son's mail of 2026-11-27 20:54
    pieces: [{ kind: 'photo', file: '0013010199-1.jpg', caption: 'Prvi sa desne strane u drugom redu je Milan Ciganović, drugi (dete) je verovatno Branko Ciganović, treći, najviši, je Trivo Divjak' }],
    from: 'N. Ciganović, sin',
    date: '2026-11',
  },
  {
    soldierId: '0013900110', // Divjak Nikole Trivo, 6. krajiška (9990000100): the same group photo, N. Ciganović's mail of 2026-11-27 20:54
    pieces: [{ kind: 'photo', file: '0013010199-1.jpg', caption: 'Prvi sa desne strane u drugom redu je Milan Ciganović, drugi (dete) je verovatno Branko Ciganović, treći, najviši, je Trivo Divjak' }],
    from: 'N. Ciganović, rođak',
    date: '2026-11',
  },
  {
    soldierId: '0122961412', // Marelj Dušana Smilja of Sreflije: her niece's form and mail of 2026-11-24 19:21-19:26 (text yes, name no:
    // "objavite samo njene podatke"; 9990000082); her face cut from the group photo, the whole photo in the album
    photo: '0122961412-1.jpg',
    photoCaption: 'U partizanskoj uniformi',
    pieces: [{ kind: 'photo', file: '0122961412-2.jpg', caption: 'Cela fotografija' }],
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0122961414', // Runtić Ante of Ogorje: his grandson's mails of 2026-11-24 14:58 and 18:06, in answer to the user's questions
    // (plain mail, no permission lines: no name; 9990000084)
    text: 'Bio je lučki radnik u Splitu i u partizane je otišao istog dana kad su talijanski fašisti ušli u grad. Supruga Ivka ostala je sama s dvoje djece i otišla u zbjeg, „vlakom bez voznog reda”, u selo Markušicu u Slavoniji, gdje su ih do kraja rata zbrinuli domaći Srbi. Cijeli rat nisu znali jedno za drugo. U NOB-u je bio do zadnjeg dana, a zatim se dugo raspitivao i napokon ih pronašao.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0132035715', // Benić Matija Ante of Senj, census part Hrvatska: a reader's error report of 2026-11-24 19:05 (M. Tomljanović)
    text: 'Prema crkvenom stališu duša, Antun Benić rođen je 19. svibnja 1924; otac mu je bio Josip, a majka Matija. Vjerojatno su ga zvali Ante.',
    from: 'Ispravka po prijavi',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0132035722', // Knifić Štefo Neda of Senj, census part Hrvatska: a reader's error report of 2026-11-24 19:25 (M. Tomljanović)
    // giving the page of Antifašistički vjesnik's calendar (3. 5. 1944)
    text: 'Prema „Antifašističkom vjesniku”: rođena je 22. studenoga 1925. u Senju, od oca Stjepana. Od lipnja 1942. bila je partizanska učiteljica i skojevska rukovoditeljica u Istri i Hrvatskom primorju. Poginula je 3. svibnja 1944. u neprijateljskoj zasjedi kod Strpa ispod Šumbera; teško ranjena, sama si je oduzela život da ne padne neprijatelju u ruke. Pokopana je na groblju u Sv. Martinu.',
    from: 'Ispravka po prijavi',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0046000452', // Jurković Ivana Jakov of Kotišina, 3. dalmatinska: his great-niece's form of 2026-11-24 20:54 by mail, with his
    // photo (text and name allowed; born 4. 2. 1914 by 317466)
    photo: '0046000452-1.jpg',
    from: 'Ž. Lovreta-Ujević, pranećakinja',
    date: '2026-11',
  },
  {
    soldierId: '0122961383', // Aleksić Ivana Miroslav: his grandson's form of 2026-11-24 23:42 with a photo (text yes, name no); the photo his
    // son's form of 11-23 announced never arrived; his face cut from the photo, the whole photo in the album
    photo: '0122961383-1.jpg',
    photoCaption: 'U El Šatu',
    pieces: [{ kind: 'photo', file: '0122961383-2.jpg', caption: 'U El Šatu, sa suprugom i sinom' }],
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0122961416', // Aleksić Ivana Dobrila, née Šeparović "Šćerban", of Blato: her son's missing-fighter form of 2026-11-24 22:37 with
    // her photo (text and name allowed; Porodična arhiva 9990000087)
    photo: '0122961416-1.jpg',
    text: 'Borac od 1941, u Biokovskom odredu i 1. mornaričkom odredu. Poslije rata do oko 1960. bila je domaćica, a zatim je do mirovine prodavala kruh.',
    from: 'R. Kačić-Alesić, sin',
    date: '2026-11',
  },
  {
    soldierId: '0006007690', // Vulelija Slavko, 13. proleterska: his granddaughter's form of 2026-11-24 22:00 with his photo (no name)
    photo: '0006007690-1.jpg',
    photoCaption: 'U partizanskoj uniformi',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0117000621', // Vulelija-Morožin Nikole Marija, Centralna bolnica: the same granddaughter's form of 2026-11-24 21:57 (no name)
    photo: '0117000621-1.jpg',
    photoCaption: 'U partizanskoj uniformi',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0043001432', // Šiliegović-Vučković Milka Njegoslava, 10. hercegovačka: her granddaughter's form of 2026-11-24 21:52 with
    // her Spomenica booklet (text and name allowed; Porodična arhiva 9990000088); her photo cut from the booklet, the booklet a paper.
    // The booklet reads "Vučković Milana Njegi": the father left to the user (the record's "Milka"/"Milko")
    photo: '0043001432-1.jpg',
    photoCaption: 'Iz knjižice Partizanske spomenice 1941, 1962.',
    pieces: [{
      kind: 'document',
      file: '0043001432-2.jpg',
      caption: 'Knjižica Partizanske spomenice 1941, br. 27290',
      transcripts: ['Na osnovu člana 7 Zakona o „Partizanskoj spomenici 1941” i člana 71 Ustavnog zakona o osnovama društvenog i političkog uređenja FNRJ i saveznim organima vlasti, izdaje se Vučković Milana Njegi knjižica „Partizanske spomenice 1941”. Broj 27290. [...] 62. god. Državni sekretar za poslove Narodne odbrane, general armije [potpis]. Svojeručni potpis nosioca Spomenice: [potpis]'],
    }],
    text: 'Posle rata kolonizirala u Gajdobru. Nosilac Partizanske spomenice. Umrla 1999.',
    from: 'M. Lugonja, unuka',
    date: '2026-11',
  },
  {
    soldierId: '0035109359', // Radotović (the book's "Radatović") Milana Stevo, 32. zagorska: his granddaughter's form and error report
    // of 2026-11-25 08:54, 08:57 (text yes, name no; Porodična arhiva 9990000089; rows by 317474)
    photo: '0035109359-1.jpg', // his portrait in uniform, from her mail of 2026-12-22 (a reply to our letter)
    text: 'Umro je 1982. Prezime mu nije Radatović, nego Radotović, a rodom je iz Tvrde Reke.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0036001071', // Lukin I Branko, 1. dalmatinska: a reader's form of 2026-11-25 08:19 (A. Krstulović, no relation given);
    // the two screenshots from Borci Sutjeske he announced never arrived; his Vrhovni štab entry there is linked (317475-317476)
    text: 'Bio je kurir Vrhovnog štaba tijekom bitke na Sutjesci. Njegovo ime nalazi se na spomeniku borcima 1. dalmatinske brigade na otoku Šolti.',
    from: 'A. Krstulović',
    origin: 'visitor', // a reader, no relation given (the lead, 2026-11-28: non-family notes carry origin 'visitor')
    date: '2026-11',
  },
  {
    soldierId: '0148002261', // Pivčević Frane Ivan, Mosorski odred: a reader's form of 2026-11-25 08:23 (A. Krstulović) with his photo
    photo: '0148002261-1.jpg',
    photoCaption: 'Iz knjige „Dva rođenja 9. dalmatinske divizije”',
    from: 'A. Krstulović',
    origin: 'visitor', // a reader, no relation given (the lead, 2026-11-28: non-family notes carry origin 'visitor')
    date: '2026-11',
  },
  {
    soldierId: '0040001041', // Perera-Matić Davida Izidor, 4. proleterska (0036900010 before the rebuild of 2026-12-22): a reader's form of 2026-11-25 08:24 (A. Krstulović) with his photo
    photo: '0036900010-1.jpg',
    from: 'A. Krstulović',
    origin: 'visitor', // a reader, no relation given (the lead, 2026-11-28: non-family notes carry origin 'visitor')
    date: '2026-11',
  },
  {
    soldierId: '0122051265', // Sarač Mileta Stevo of Kurjak: his grandson's form of 2026-11-25 09:14 (text and name allowed; death patched)
    text: 'Preminuo je u Beogradu 2012. godine. Počiva u Vrtu sećanja na Novom groblju u Beogradu.',
    from: 'M. Perić, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0138003640', // Pavlović Veljko Dušan of Bukovac, census part Vojvodina: a cousin's form of 2026-11-25 10:53 with his photo,
    // giving his niece's words (text yes, name no); the census's death (1944) stays: "Mama je imala informaciju"
    photo: '0138003640-1.jpg',
    text: 'Njegova sestričina piše: „Mama je imala informaciju da je poginuo na Sutjesci. Mama je podigla spomenik njemu, deda Veljku i baba Kristini u Bukovcu. Deda Veljko je streljan u Jasenovcu.”',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0138003640', // the same man: an error report of 2026-11-28 12:27, no sender (in Cyrillic: "Душанова мајка се звала
    // Христина, надимак Тина."); the note above quotes the niece's "baba Kristini" and stays as she wrote it
    text: 'Dušanova majka se zvala Hristina, nadimak Tina.',
    from: 'Ispravka po prijavi',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0007003292', // Matković Mate Stipe, 2. dalmatinska: his nephew's form of 2026-11-25 11:03 with two photos (no name): his
    // face as the nephew cut it, and the whole photo of veterans at the Sutjeska memorial on Tjentište
    photo: '0007003292-1.jpg',
    photoCaption: 'Kod spomenika na Tjentištu',
    pieces: [{ kind: 'photo', file: '0007003292-2.jpg', caption: 'Sa saborcima kod spomenika na Tjentištu' }],
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0022000431', // Đukić (the book's "Bukin") Radivoj of Gospođinci, 7. vojvođanska: his nephew's form of 2026-11-25 11:03
    // (text yes, name no; surname by 317484); a photo and more offered; his second form of 2026-11-26 08:35 (death by 318546)
    text: 'Prezime mu nije Bukin, nego Đukić. Rođen je 1927. u Gospođincima. Preminuo je 2002.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0022000432', // Đukić (the book's "Bukin") Stevan of Gospođinci, 7. vojvođanska: a grandnephew's form of 2026-11-25 11:07
    // (text yes, name no; surname by 317485)
    text: 'Prezime mu nije Bukin, nego Đukić; zvali su ga Bugar. Bio je mlađi brat mog dede po majci, rođenog 1900.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0007003818', // Opačić Jandrije Stevo of Biovičino Selo, narodni heroj, 2. dalmatinska: Jovo Kapičić's interview (the one under
    // Vuletić's note) from 3:30 and the video's description; sr.wikipedia agrees (entry 9992000006 referenced, 318581; settled on Stevo,
    // not Glišo, by the lead on the sources, 2026-11-28)
    text: 'U bici na Neretvi, kao desetar, prvi je prešao porušeni most u Jablanici, u noći 6/7. marta 1943. O tome govori Jovo Kapičić u intervjuu, a isto piše i u opisu tog videa.',
    video: 'https://www.youtube.com/watch?v=Mwq1Kq5FjFk&t=210s',
    from: 'iz intervjua Jova Kapičića',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0007005706', // Vuletić Petra Bruno, 2. dalmatinska: his neighbour's form of 2026-11-25 11:29 (text yes, name no; not family);
    // the interview by the same neighbour's mail of 2026-11-27 13:49: "evo ovdje na 2,56 počinje pričati o Brunu Vuletiću vezano
    // za most na Neretvi" (Jovo Kapičić on the Neretva, 6 March 1943)
    text: 'Pamtimo ga po tome što je prvi prešao most na Neretvi; o tom događaju govori Jovo Kapičić u jednom intervjuu.',
    video: 'https://www.youtube.com/watch?v=Mwq1Kq5FjFk&t=176s',
    from: 'sused',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0036000088', // Banović Ivan Ljubo of Zaostrog, 1. dalmatinska (until 2026-12-04 census part Hrvatska, 0132024064): his niece's two forms of 2026-11-25 13:08, 13:10
    // (text yes, name no; death_type patched to "ubijen")
    text: 'Ubile su ga ustaše.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0132020206', // Pavić Nikola Antun of Baćin, census part Hrvatska: his mother's cousin's form of 2026-11-25 14:41 with his
    // photo (text yes, name no)
    photo: '0132020206-1.jpg',
    photoCaption: 'U uniformi',
    text: 'Na spomen-obilježju žrtvama fašizma u Hrvatskoj Dubici, podignutom u doba socijalizma, uklesano je, između ostalih, i njegovo ime.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0122961418', // Samardžić Šimuna Stipan of Grab (Trilj), 10. dalmatinska: his grandson's missing-fighter form of 2026-11-25
    // 09:46 (text yes, name no; Porodična arhiva 9990000093); the NOO and 1943 from his reply of 2026-11-27 13:49
    text: 'Do 1943. bio je predsjednik NOO-a Grab, a kada su ga otkrili, otišao je u partizane, jer je već tada imao 39 godina. U rujnu 1946. otišao je s obitelji na kolonizaciju u Vojvodinu i trajno se nastanio u Stanišiću kraj Sombora, gdje je odgojio petoro djece. Umro je 6. ožujka 1978. i pokopan u Stanišiću.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0147900027', // Sušec Nikola of Novo Mjesto (Zelina), Zagrebački odred: his grandson's two missing-fighter forms of 2026-11-25
    // 11:24 and 11:32 (text yes, name no; Porodična arhiva 9990000094, moved to the odred from 0122961419)
    text: 'Mobiliziran je 1943. U ratu je bio telegrafist i preživio je tifus. Imao je krojački zanat i poslije rata radio je kao krojač. Umro je 1996.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0122961420', // Vrdoljak Pavao of Bila (Livno): his grandson's missing-fighter form of 2026-11-25 12:55 (text and name allowed;
    // Porodična arhiva 9990000095)
    text: 'Španjolski borac, ranjen u Španjolskoj. Nositelj Partizanske spomenice 1941.',
    from: 'J. Brdar, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0131014939', // Črv (Anton) Ivan of Šentviška Gora (Tolmin), census part Slovenija: his grandson's form of 2026-11-25
    // 19:08 (text yes, name no; birth, unit and death by override); his error report of 19:01 asked that Anton be read as his father
    text: 'U zapisima 3. prekomorske brigade zaveden je kao Ivan Čero. Živeo je u Pečinama kod Tolmina. Poginuo je na koti 684 na Planinici iznad Mostara i sahranjen je u spomen-kosturnici u Gorancima.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0006006033', // Saftić Andrije Juraj of Bribir, 13. proleterska: his grandson's form of 2026-11-25 20:00 (text and name
    // allowed, his first name only; Porodična arhiva 9990000104; rows by 317509)
    text: 'Umro je prirodnom smrću 1999. Pokopan je u Bribiru.',
    from: 'L., unuk',
    date: '2026-11',
  },
  {
    soldierId: '0122961421', // Bilandžić Ivana Filip of Maljkovo (Sinj), 10. dalmatinska: his relative's missing-fighter form of 2026-11-25
    // 18:47 with a book's entry (text yes, name no; Porodična arhiva 9990000096). The form had "Ivan Bilandžić, father Filip"; the
    // entry it sent prints "BILANDŽIĆ pok. Ivana FILIP", and the record follows the book
    pieces: [
      {
        kind: 'document',
        file: '0122961421-1.jpg',
        caption: 'Iz knjige',
        transcripts: ['BILANDŽIĆ pok. Ivana FILIP, borac 1. bataljona, rođen 1909. u s. Maljkovu—Sinj, poginuo 28. I 1945. Suho polje.'],
      },
    ],
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0034900004', // Bilandžić Dušan of Maljkovo (Sinj), 21. slavonska: his relative's missing-fighter form of 2026-11-25 20:35
    // (text yes, name no; Porodična arhiva 9990000097, moved to the brigade from 0122961422)
    text: 'Od 1942. bio je u NOB-u i član KPJ. Obnašao je dužnosti borca i političkog komesara čete i bataljona. Nakon rata bio je na vojnim dužnostima, a JNA je napustio 1960. u činu pukovnika.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0122972587', // (0132038426 until the chain of 2026-12-14) Roca Marka Ive of Vodice, census part Hrvatska (fell 1943, "Sutjeska"): his granddaughter's form of
    // 2026-11-27 13:47 with a printed photo (text and name allowed); she is Mile's daughter (0122961423), Ive his father.
    // Odred, vod, day and place patched (family over the census)
    photo: '0132038426-1.jpg',
    text: 'Roca Ive bio je borac Šibenskog partizanskog odreda. Bio je vodnik jednog voda 1. čete 1. bataljona tog odreda. Poginuo je 23. 5. 1943. kod sela Rastičeva za vrijeme 5. ofenzive.',
    from: 'V. Roca, unuka',
    date: '2026-11',
  },
  {
    soldierId: '0122961423', // Roca Ive Mile of Vodice: his daughter's missing-fighter form of 2026-11-25 19:05 (text and name allowed;
    // Porodična arhiva 9990000098); her photo of him in uniform, form of 2026-12-05 13:24 (cut to the chest; the whole in the album)
    photo: '0122961423-1.jpg',
    photoCaption: 'U partizanskoj uniformi',
    pieces: [{ kind: 'photo', file: '0122961423-2.jpg', caption: 'Cela fotografija' }],
    text: 'Preživio je rat i radio na obnovi zemlje. Poslije je završio vojnu školu u Divuljama i postao oficir JNA.',
    from: 'V. Roca Šestanović, kći',
    date: '2026-11',
  },
  {
    soldierId: '0104001691', // Vujnovac Mate Josip of Habjanovci, Osječka udarna brigada: his grandson's form of 2026-11-26 12:05 with his
    // photo and two pages of his military booklet (text, photos and name allowed; Porodična arhiva 9990000108; rows by 318549). The
    // booklet and the family write Josip, which the card takes (318550; the book prints Josif)
    photo: '0104001691-1.jpg',
    photoCaption: 'Fotografija iz vojne knjižice',
    pieces: [
      {
        kind: 'document',
        file: '0104001691-2.jpg',
        pages: ['0104001691-3.jpg'],
        caption: 'Vojna knjižica',
        transcripts: [
          '[Pečat: Vojni otsek Osijek] I. PODACI IDENTITETA. Lični opis: stas: srednji; kosa: crna; lice: okruglo; oči: smeđe[?]; nos: pravilan[?]; usta: [...]; osobeni znaci: nema. Ime: porodično (očevo rođeno) i rođeno: Vujnovac (Mate) Josip.',
          'III. SLUŽBA U STALNOM KADRU J. A. Kada je stupio: 12. IX. 1944. Ispisan: 20. XI. 1945. Rod vojske: intendantska služba. Jedinice u kojima je služio: Osječkoj ud. brigadi. [...]',
        ],
      },
    ],
    text: 'Rođen je 14. 4. 1919. u selu Habjanovci kod Osijeka. Bio je pripadnik Osječke udarne brigade i sudionik Bolmanske bitke.',
    from: 'J. Vujnovac, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0018001234', // Pavlović Steva (the book prints Света, 318554), 2. vojvođanska: his relative's form of 2026-11-26 13:27
    // (text, photos and name allowed; Porodična arhiva 9990000110); of her two photos only the second came: him in uniform,
    // his face cut as the portrait, the whole photo in the album; her missing-fighter form of 2026-11-25 14:02 ("Pavović", b. 1923,
    // Bukovac, d. 1962) is the same man (birthplace by 318556); what she says of his living daughters is left out
    photo: '0018001234-1.jpg',
    pieces: [{ kind: 'photo', file: '0018001234-2.jpg', caption: 'U uniformi' }],
    text: 'Rođen je 1923. u Bukovcu kod Novog Sada. Bio je politički komesar Druge fruškogorske brigade. Posle rata vratio se u Bukovac, oženio se i imao dve ćerke. Ubio se 1962. jer nije mogao da savlada ratne posledice. Sahranjen je u Bukovcu.',
    from: 'M. Milošević, rođaka',
    date: '2026-11',
  },
  {
    soldierId: '0010101432', // Ćurgus Đure Ljubiša, 3. krajiška: his sister's granddaughter's form of 2026-11-26 15:49 (text and
    // photos allowed, name not; Porodična arhiva 9990000109); of her two photos only the second came, his portrait. Her text
    // is long (his career after the war too): the war and his death kept, in her words
    photo: '0010101432-1.jpg',
    text: 'Bio je jedan od organizatora ustanka u petrovačkom kraju 1941. Najveći dio rata proveo je u Trećoj krajiškoj brigadi, gde je bio zamjenik političkog komesara, a potom politički komesar Četvrtog bataljona. Učesnik je Bitke na Sutjesci. Godine 1943. upućen je u Prvu vazduhoplovnu bazu NOVJ u Bariju, gde se obučavao za pilota i dobio čin kapetana; krajem rata bio je politički komesar 11. vazduhoplovne lovačke divizije. Posle rata general-potpukovnik JNA. Nosilac Partizanske spomenice 1941, Ordena ratne zastave i Ordena zasluga za narod. Umro je u Beogradu 19. jula 1988.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  // forms of 2026-11-26 evening by S. Brozović (text, photos and name allowed), his father's side and his mother's brothers
  {
    soldierId: '0122938109', // Brozović Jurja Katarina of Selce (the Selce list's "Katica"; name, village and death by override): his
    // aunt, his father's sister; the census's record of her (0132003892) joins this one at the next chain (ONE_MAN)
    photo: '0122938109-1.jpg',
    from: 'S. Brozović, nećak',
    date: '2026-11',
  },
  {
    soldierId: '0122938129', // Brozović Jurja Zvonimir of Selce (the list's "Zvonko"; name and death by override): his father
    photo: '0122938129-1.jpg',
    text: 'Penzionisan je u činu pukovnika. Umro je u Beogradu 2013, gde je i sahranjen.',
    from: 'S. Brozović, sin',
    date: '2026-11',
  },
  {
    soldierId: '0122961426', // Volf Antun Bogdan of Tršće: his mother's brother; the census's record (0132002962) and his family's
    // entry (9990000113; not the Partizanska spomenica but a fighter of 1941: his mail of 2026-11-29 12:02) joined by ONE_MAN at the chain of 2026-11-28 night (board 79's), re-keyed to its 0122 ID
    photo: '9990000113-1.jpg',
    from: 'S. Brozović, nećak',
    date: '2026-11',
  },
  {
    soldierId: '0095000644', // Volf Antuna Branko of Tršće, 14. primorsko-goranska: his mother's brother (318557; a fighter of 1941, not the Spomenica)
    photo: '0095000644-1.jpg',
    from: 'S. Brozović, nećak',
    date: '2026-11',
  },
  {
    soldierId: '0006007422', // Volf Antona Zvonimir of Tršće, 13. proleterska: his mother's brother, form of 2026-11-26 20:22 (a
    // fighter of 1941, not the Spomenica: his mail of 2026-11-29; his death on 1. 1. 1944 at Mrkonjić: 318559-318560; the census's Zvonko joined by 318558). His sister Nevenka
    // Volf's form (20:32) made a new record at the chain of 2026-11-28 night (board 79's; 9990000116): the next item
    photo: '0006007422-1.jpg',
    from: 'S. Brozović, nećak',
    date: '2026-11',
  },
  {
    soldierId: '0122961432', // Volf Antuna Nevenka of Tršće (Porodična arhiva 9990000116; married Brozović): his mother, form
    // of 2026-11-26 20:32 (text, photo and name allowed); in no book under either name, a new record of Borci drugih
    // jedinica at the chain of 2026-11-28 night (board 79's); her photo held until board 68's
    photo: '9990000116-1.jpg',
    from: 'S. Brozović, sin',
    date: '2026-11',
  },
  {
    soldierId: '0003013480', // Solać Stevana Rade of Meljnovac, Druga lička: his grandson's form of 2026-11-26 20:52 (text, photos and
    // name allowed; he writes "Solac", without the marks); of his three photos the first and third came: him in uniform (the
    // portrait) and him with his family (the album); life after the war stays in the note, the book's death (1977) stands
    photo: '0003013480-1.jpg',
    photoCaption: 'U uniformi',
    pieces: [{ kind: 'photo', file: '0003013480-2.jpg', caption: 'Sa porodicom' }],
    text: 'Posle rata živeo je u Apatinu. Sahranjen je 1977. u Apatinu.',
    from: 'R. Solać, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0122947310', // Jureković Ignaca Jakob of Klokovec (Hrvatsko zagorje u revoluciji): his grandson's two forms of
    // 2026-11-27 04:53 and 05:01 (text and name allowed); how he died and where he is buried; the two small children's
    // names left out (they may be living)
    text: 'Stradao je ranjen na kućnom pragu, pred ženom i dvoje male djece. Odvezen je do bolnice, gdje je bio mučen; nakon toga bacio se s drugog kata da ne oda prijatelje iz pokreta otpora Zagorja i Zagreba, odakle je došao, ili su ga bacili domaći izdajice fašisti. Pokopan je na groblju u Krapinskim Toplicama.',
    from: 'R. Jureković, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0132000243', // Ristić Milan Nikola of Benkovačko Selo (census, Croatia: fell 1945 at Rijeka): his granddaughter's form
    // of 2026-11-27 10:08 (text and name allowed); her words as written; the day she gives with "možda", so the card keeps 1945
    text: 'Pamtim da je poginuo na dan oslobođenja Rijeke dok je pio vode na nekoj česmi, raznela ga bomba. Možda je to bilo baš 3. 5. 1945. Sahranjen je u zajedničkoj grobnici, ne znamo gde.',
    from: 'N. Vojvodić Parojčić, unuka',
    date: '2026-11',
  },
  {
    soldierId: '0053001028', // Hausović Pere Martin of Luka, Ston, 11. dalmatinska: his grandson's form of 2026-11-28 16:05 with his
    // photo (text and photos allowed, name not); him in a partizanka with the star, cropped to head and shoulders
    photo: '0053001028-1.jpg',
    photoCaption: 'U partizanskoj uniformi',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0148000820', // Goldstein Emil of Sarajevo, Mosorski odred: his great-niece's form of 2026-11-28 17:14 (text and name
    // allowed); her words; the death in Zagreb 1959 in the rows since 2026-12-23 (344092; Porodična arhiva 9990000126, 318585)
    text: 'Živio je sa ženom u Beogradu neko vrijeme. Na mjestu rane iz 1943. dobio je rak. Umro je od raka u Zagrebu, na svoj 39. rođendan, 1959. Pokopan je na Mirogoju, uz strica Telemaha i brata Marija.',
    from: 'S. Goldstein, pranećakinja',
    date: '2026-11',
  },
  {
    soldierId: '0132011862', // the same Sarapa Rade Ilija: his granddaughter's form of 2026-11-28 18:49 (text and name allowed); her
    // words, the marks put in; Ljuban is 0132011863 and Ljuba likely Ljubica (0132011859, Drvar 1943); where the
    // living grandchildren live is left out
    text: 'Deda Ilija je imao petoro dece, dva sina i tri ćerke. Za njim su u rat otišli Ljuban i Ljuba, najstariji sin i ćerka (16 i 17 godina). Poginuli su. Ostala deca su živela, sin u Šidskim Banovcima, a ćerke u Osijeku i Tenji.',
    from: 'B. Brkljač, unuka',
    date: '2026-11',
  },
  {
    soldierId: '0040000799', // Mašanović Marka Krcun of Gornji Ceklin, 4. proleterska: his grandson's form of 2026-11-29 00:37 (text,
    // photos and name allowed), his words; six photos, of which his portrait and the one with three young fighters (the
    // others are book pages: not shown); the death of 1946 at Brajići in the rows by correction (the family's report)
    photo: '0040000799-1.jpg',
    text: 'Organizator i učesnik 13-julskog ustanka i slavne bitke na Košćelama (15. jula 1941), gdje je 58 partizana onesposobilo fašistički motorizovani bataljon od 800 vojnika, na putnom pravcu Rijeka Crnojevića – Cetinje. Učestvovao je u borbama kod Pljevalja, Livna, Bugojna, Kupresa, na Neretvi, Manjači, Sutjesci, kod Kolašina i u mnogim drugim mjestima. Sa svojim borcima učestvovao je u oslobođenju Sarajeva, Karlovca i velikog broja hrvatskih i slovenačkih mjesta i gradova, sve do Zidanog Mosta. Dva puta je ranjavan, kod Pljevalja 1. decembra 1941. i na Sutjesci juna 1943. Posebno se proslavio prilikom zarobljavanja i razoružavanja 7. njemačke divizije „Princ Eugen“ i njenog komandanta general-majora Šmithubera. Bio je zamjenik komandira samostalne Lovćenske udarne čete, zatim komandir voda Druge čete u Četvrtoj crnogorskoj proleterskoj brigadi, komandant Drugog bataljona Sedme crnogorske brigade od njenog osnivanja, a potom i komandant te brigade. Poginuo je u borbi sa četnicima, kao komandant Prve crnogorske brigade KNOJ-a, 20. februara 1946. u mjestu Brajići, između Budve i Cetinja. Nosilac je Partizanske spomenice 1941. i mnogih drugih odlikovanja.',
    pieces: [{ kind: 'photo', file: '0040000799-2.jpg', caption: 'Kao komandant Drugog bataljona (sjedi), s kuririma' }],
    from: 'V. Mašanović, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0028000205', // Mašanović Petra Janko of Gornji Ceklin, 7. crnogorska omladinska: his grandson's form of 2026-11-29
    // 01:10 (text, photos and name allowed), his words; four photos, of which his portrait cut from the whole (in the album)
    photo: '0028000205-1.jpg',
    text: 'Junak sa Kupresa, Prozora, Neretve i Sutjeske. Bio je zamjenik komandira i komandir čete u 1. bataljonu, pa komandant bataljona u 7. omladinskoj crnogorskoj brigadi. Ostao je upamćen po slavnoj naredbi prilikom poziva na juriš: „Drugovi, ravnanje po komandantu bataljona! Naprijed!“ Poginuo je 4. maja 1944. prilikom oslobođenja Berana, u borbi protiv domaćih saradnika okupatora (četnika i nedićevaca).',
    pieces: [{ kind: 'photo', file: '0028000205-2.jpg', caption: 'U partizanskoj uniformi' }],
    from: 'V. Mašanović, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0036900020', // Carev Ivana Dominko of Kaštel Gomilica (Porodična arhiva 9990000119), 1. dalmatinska and the
    // 1. tenkovska: his grandson's form of 2026-11-26 18:29 (text and name allowed), his words and variant
    text: 'Priključio se partizanima 8. 9. 1943. Sudjelovao u borbama za Klis, Livno, Studence. Ranjen u nogu kod Vira, Imotski. Sa Visa otišao na liječenje u Italiju, zatim iz Gravine upućen u Afriku na tenkovski kurs. Priključuje se Prvoj tenkovskoj brigadi. Sudjeluje u zauzimanju Nevesinja. Iz artiljerca prelazi za komandira tenka. Sudjeluje u borbama za Julijsku Bistricu. Učestvovao u paradi kroz Trst 10. 5. 1945.',
    from: 'I. Carev, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0122961437', // Gaćeša Đure Đorđe "Đoko" of Bihać (Porodična arhiva 9990000121): the form of 2026-11-27 23:53 of
    // his wife's brother's son (text and name allowed; he writes "rođak")
    text: 'Ranjen je 12. 4. 1945. kod Adaševaca, prilikom proboja sremskog fronta. Preživeo je rat, preminuo 2. 5. 2000. i sahranjen u Sremskoj Mitrovici.',
    from: 'N. Ciganović, rođak',
    date: '2026-11',
  },
  {
    soldierId: '0060900392', // Eror Laze Stanko of Kosjersko Selo, 8. kordunaška divizija (Porodična arhiva 9990000122): the form
    // of 2026-11-28 03:13 of his brother's grandson (text, photos and name allowed), his words; his wife and son unnamed (the
    // son, a year old in 1942, may be living); his portrait after the war, with his medals; the commission's record of 1946
    photo: '0060900392-1.jpg',
    photoCaption: 'Posle rata, sa odlikovanjima',
    text: 'Stanko Eror, od oca Laze i majke Kate, rođen je 1914. u zaseoku Kosjersko Selo (do rata pripadalo selu Begovo Brdo, nakon rata selu Gornja Žrvnica, selima koja su nekada činila veće selo sa zajedničkim nazivom Radovica, opština Cetingrad, kotar Slunj, Kordun). Stanko se pred početak rata priženio kod supruge, koja je bila iz mešovitog srpsko-hrvatskog braka, pa su živeli u Begovom Brdu, u kući njene majke Marije Obrovac i njenog rođaka Mate Obrovca, koji je dva puta spasao život Stanku: prvi put krijući ga na tavanu prilikom ustaškog pokolja na Preobraženje 19. 8. 1941, a drugi put prilikom pokolja Srba u Begovom Brdu 3. i 4. aprila 1942. Nakon tog pokolja ustaše su Stanka sa porodicom odvele u svoje 1 km udaljeno selo Batnoga, „da ga ne bi ubili partizani“, jer je bio jedan od retkih Srba koji su preživeli pokolj u Begovom Brdu. U Batnozi se počelo pričati „šta će Srbin u selu i da bi ga trebalo ubiti“, što je Stanku preneo sin Hrvata Filipa Paulića, nakon čega je Filip Paulić sa svojim sinom Josom nekako stupio u kontakt sa partizanskim obaveštajcem iz Žrvnice, Srbinom Blažom Matijevićem, kako bi organizovali Stankovo bekstvo iz Batnoge, a da to za posledicu nema osvetu prema njegovoj supruzi i sinu starom godinu dana. Dogovorili su da Stanko i Filipov hromi sin Joso Paulić čuvaju zajedno goveda u spaljenom Begovom Brdu, bliže partizanima iz Žrvnice, pa da Blažo zapuca u vazduh i navodno otme Stanka. To su i izveli, tako da se među ustašama u Batnozi pričalo kako je Stanko otet i ubijen, sve dok se nije pročulo da je u partizanima, nakon čega su Stankovu suprugu i sina zatvorili u ustaški zatvor u Slunju. Stanko je kao partizanski borac učestvovao u borbama za prvo oslobođenje Slunja 14. 11. 1942, kada su iz zatvora oslobođeni i njegova supruga i sin. Posle rata se demobilisao i kolonizovan je u Rumu. Umro je 1970.',
    pieces: [{ kind: 'document', file: '0060900392-2.jpg', caption: 'Zapisnik Komisije za agrarnu reformu i kolonizaciju pri vladi FNRJ, 28. jun 1946.' }],
    from: 'J. Eror, unuk brata',
    date: '2026-11',
  },
  {
    soldierId: '0122961439', // Jendričko Matije Slavko of Komarevo, 1. sisački odred (Porodična arhiva 9990000123): the form of
    // 2026-11-27 23:47 of his brother's granddaughter (text, photos and name allowed), her words; the grave in the album
    text: 'Član Prvog sisačkog partizanskog odreda. Poginuo je 1942. na postavljanju mina na pruzi Caprag–Sunja.',
    pieces: [{ kind: 'photo', file: '0122961439-2.jpg', caption: 'Nadgrobni spomenik' }],
    from: 'M. Kozarić Špoljarić, unuka brata',
    date: '2026-11',
  },
  {
    soldierId: '0122961440', // Horvat Stjepana Mirko of Kuršanec (Porodična arhiva 9990000124): his great-grandson's form of
    // 2026-11-28 08:50 (text allowed, name not), his words
    text: 'Bio je zatočenik mađarskog logora Szombathely, iz kojeg je pobjegao. Na samom kraju rata, negdje nakon oslobođenja Zagreba, unovačen je u NOVJ i, koliko znamo, završio je negdje u Istri. Govorio je da je išao u pravcu Videm–Krško tijekom marša. Bio je mitraljezac i mislim da je imao neka odlikovanja. Mislimo da je bio u 1. proleterskoj diviziji, ali nismo kompletno sigurni.',
    from: 'iz porodične arhive',
    date: '2026-11',
  },
  {
    soldierId: '0122961441', // Derado Grge Grgo of Supetar, 10. dalmatinska (Porodična arhiva 9990000127): his grandson's form of
    // 2026-11-28 19:46 (text and name allowed), his words
    text: 'Živio je u Supetru, osnovao obitelj i umro 1993. godine.',
    from: 'G. Derado, unuk',
    date: '2026-11',
  },
  {
    soldierId: '0122961427', // Marković Ante, predsjednik SIV-a (Hrvatski biografski leksikon 9993000001): S. Brešić's mail of
    // 2026-11-28 01:12 (name given as before), his words; his Spomenica, the NOB from 1941 and "Hrvat" stay in the note only,
    // not in the rows or the life line (the user: no Spomenica without a source; the lead, 11-29)
    text: 'Predsjednik SIV-a SFRJ. Rođen je 1924. u Konjicu, Hrvat, u SKOJ-u od 1940., a u KPJ od 1943. Nosilac Partizanske spomenice 1941., u NOB od 1941.',
    from: 'S. Brešić',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0170000121', // Oblak Franc of Bukov Vrh, Cankarjev bataljon: the form of 2026-11-29 11:20 of his niece's child
    // (text and name allowed), his words in Slovene; the birth, trade and death by correction, the rest in the Porodična
    // arhiva entry 9990000130 (wound, Begunje); the burial in the note only
    text: 'Franc Oblak, rojen 23. novembra 1912 v Bukovem Vrhu, kovaški pomočnik, udeležil se je poljanske vstaje, dražgoške bitke, ranjen na Mošenjski planini 13. januarja 1942, pri Perku v Kremeniku so ga Nemci zajeli in zaprli v begunjske zapore. 6. januarja 1945 so ga aretirali domobranci iz Črnega Vrha nad Polhovim Gradcem in ga ustrelili. Pokopan v Poljanah nad Škofjo Loko.',
    from: 'M. Valič, pranećak',
    date: '2026-11',
  },
  {
    soldierId: '0122930277', // Milenović Jeftimije Sinadin of Mlačište, narodni heroj: his great-granddaughter's form of
    // 2026-11-29 10:24 (text and name allowed); she vouches for his Wikipedia page (its infobox's death date, 26. 4. 1943,
    // is Ćićko's: not taken); the place of death from his books by override
    text: 'Na njegovoj kući u selu Mlačište danas stoji tabla da je to kuća narodnog heroja Sinadina Milenovića.',
    from: 'A. Ćirković, praunuka',
    date: '2026-11',
  },
  {
    soldierId: '0132023262', // Torkar Ante of Makarska, census part Hrvatska (printed "Forkar (Josip) Ante"): a visitor's form of
    // 2026-11-29 11:02 (text, photo and name allowed; no kinship given) with a post of the Facebook page „Bitka na Sutjesci”
    // (24. 8. 2024): the youngest fighter of the 1. splitski odred, shot by the fascists in Sinj on 26. 8. 1941; his portrait
    // cut from its photo of 1940 (Makarska, him in the middle). N. Đapić of Makarska wrote of him on 11-28. Name and death
    // by override
    photo: '0132023262-1.jpg',
    photoFrom: '„Bitka na Sutjesci”',
    photoCaption: 'Makarska, 1940',
    text: 'Borac Prvog splitskog partizanskog odreda u kolovozu 1941. godine, strijeljan nakon zarobljavanja u akciji kod Košuta.',
    from: 'I. Jović',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0057002362', // Ćosić Pere Jovan of Irig, 3. vojvođanska (linked to the 5. vojvođanska's 0082003930): his
    // granddaughter's form of 2026-11-29 14:50 (photo and name allowed; sent twice, the first without the name), his portrait
    photo: '0057002362-1.jpg',
    from: 'E. Gorjanović, unuka',
    date: '2026-11',
  },
  {
    soldierId: '0136014812', // Pavlović Radomir Tijosav of Mataruge (Kraljevo), census part Srbija: a visitor's form of
    // 2026-11-29 15:51 (text and name allowed; no kinship); his death's day by override. The photo of his grave he sent, a
    // picture printed in a book, waits for the user
    text: 'Njegovo mesto počivanja naziva se Usamljeni grob u Žiči, i nalazi se na levoj strani puta za Matarušku Banju blizu manastira Žiča. Poginuo je 7. oktobra 1941. kada je, noseći poštu Žičkoj/Kruševičkoj partizanskoj četi, zatekao nemačko artiljerijsko bombardovanje manastira Žiča. Pobegao je u obližnju šumu, gde su ga Nemci ubili mitraljezom. Narod je pronašao njegovo telo nakon 40 dana, sahranio ga i podigao mu spomenik na mestu njegove smrti.',
    from: 'F. Adžić',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0043000515', // Kelava Ive Ante (Zoro), 10. hercegovačka: a neighbour's form of 2026-11-29 (text and name allowed)
    text: 'Radnik – lugar. Za narodnog heroja proglašen 27. novembra 1953. godine.',
    from: 'S. Brešić, komšija',
    origin: 'visitor',
    date: '2026-11',
  },
  {
    soldierId: '0111900028', // Etinski Veljka Živojin of Mošorin (Porodična arhiva 9990000131), 51. vojvođanska divizija's artillery
    // brigade: his son's missing-fighter form of 2026-11-29 18:52 (text, photos and name allowed), his words, read into Latin;
    // the life after the war in the note only, his death in 2008 in the rows too (344091). The medal he photographed is the Medalja za hrabrost (he writes "orden")
    photo: '0111900028-1.jpg',
    pieces: [
      { kind: 'photo', file: '0111900028-2.jpg' },
      { kind: 'photo', file: '0111900028-3.jpg', pages: ['0111900028-4.jpg'], caption: 'Medalja za hrabrost' },
    ],
    text: 'Prijavio se u partizane 20. 10. 1944. Pešice sa drugovima otišao iz Mošorina u Sombor da krenu na Batinu gde su se vodile borbe. Upućen u Suboticu na obuku i postao nišandžija na topu ZIS 76 mm. Učestvovao u svim bitkama, a posebno se sećao bitke na Bolmanskom mostobranu i poslednje bitke 15. maja 1945. na Dravogradu. Posle rata se vratio u Mošorin gde je bio poljoprivrednik, zatvaran zbog „obaveznog otkupa poljoprivrednih proizvoda”. Kasnije, 1959, sa ženom i dvoje dece prešao u Novi Sad, završio zanat i radio do penzionisanja u „Jugoalatu” kao metaloglodač. Preminuo 2008. Odlikovan ordenom za hrabrost.',
    from: 'V. Etinski, sin',
    date: '2026-11',
  },
  {
    soldierId: '0057003843', // Čapela (Čapelja) Đura of Selenča, 3. vojvođanska (Porodična arhiva 9990000135): his great-grandson's form of
    // 2026-12-01 11:56 (text, photos and name allowed), his words; the daughters (one of them living, his grandmother) unnamed
    photo: '0057003843-1.jpg',
    pieces: [{ kind: 'photo', file: '0057003843-2.jpg' }],
    text: 'Puno ime Juraj Čapelja, skraćeno Đura Čapelja. Zemljoradnik, kasnije je bio stražar u Zemljoradničkoj zadruzi u Selenči. Oženio se pre rata (1938. godine) sa Marijom rođ. Zolnjan. Imali su dve ćerke. U oktobru 1941. godine Đura Čapelja bio je nasilno mobilisan u okupacionu mađarsku domobransku vojsku. U novembru 1944. godine je prešao u Narodnooslobodilačku vojsku Jugoslavije, tačnije u 14. vojvođansku udarnu slovačku brigadu. Kasnije je prebačen u 3. vojvođansku NOU brigadu. Njegova supruga Marija je preminula 8. februara 1975. godine. Udovac Đura Čapelja je preminuo 22. decembra 1976. godine u Selenči. Sahranjen u slovačkom evangelističkom groblju.',
    from: 'P. Častvan, praunuk',
    date: '2026-12',
  },
  {
    soldierId: '0076000861', // Radonić Đoke Jovan of Bačinci, 4. vojvođanska (Porodična arhiva 9990000136): his granddaughter's form of
    // 2026-12-02 22:33 (text and name allowed, no photos), her words; his wife unnamed
    text: 'Majka mu se zvala Ana. Deo detinjstva i školovanja pre odlaska u partizane proveo u manastirskom sirotištu u Sremu. Skrivali su ga do 15. godine monasi da ga ne odvede nemačka i ustaška vojska, obe su dolazile po dečake. Sa 16 godina, kad više nisu mogli da ga skrivaju, otišao je u partizane. Ranjavan. Oženio se u Ljubi u Sremu, imao troje dece, preminuo 1992. od raka bubrega.',
    from: 'D. Radonić, unuka',
    date: '2026-12',
  },
  {
    soldierId: '0057000513', // Ceh Martin of Laćarak, 3. vojvođanska (Porodična arhiva 9990000137): the form of 2026-12-03 18:27 by
    // the grandson of his brother Franjo (text and name allowed, no photos sent), his words with the slips mended
    text: 'Posle rata porodici Ceh oduzeli imovinu zbog nemačke nacionalnosti i neučestvovanja u ratu, iako je on bio partizanski oficir, a njegov otac Jakob partizanski jatak. Martinova slika bila je izložena u Muzeju revolucije u Novom Sadu.',
    from: 'S. Ceh, unuk njegovog brata',
    date: '2026-12',
  },
  {
    soldierId: '0122938142', // Rajić Dušanka of Kusonje, bolničarka in the book: the form of 2026-12-04 09:58 by Stoja's daughter (text yes,
    // name no); father, rank and place of death patched (family over the book); the birth year "1917.?" left out
    text: 'Bila je puškomitraljezac i poginula u obrani Garešnice. Na groblju u selu Podgarić podignut joj je spomenik.',
    from: 'iz porodične arhive',
    date: '2026-12',
  },
  {
    soldierId: '0132017841', // Miljenović Petar Miloš of Trupinjak, census part Hrvatska: his brother Božo's granddaughter's mail of
    // 2026-12-04 09:43 (a mail, no permission lines: no name); place of death patched to Trst
    text: 'Partizanima se pridružio 1945, sa svega 16 godina, i poginuo kod Trsta.',
    from: 'iz porodične arhive',
    date: '2026-12',
  },
  {
    soldierId: '0079900261', // (0132038303 until the chain of 2026-12-14) Alfirev Paško Šime of Vodice, census part Hrvatska: his niece's form and photo of 2026-12-05 13:30 (text,
    // photos and name allowed); place of death patched to Kašić (family over the census's Benkovac)
    photo: '0132038303-1.jpg',
    from: 'V. Roca Šestanović, nećakinja',
    date: '2026-12',
  },
  {
    soldierId: '0035006838', // Priča Milan, 32. zagorska divizija (the book prints his name alone): J. Eror's form of 2026-12-05 20:58 with
    // five photos (text, photos and name allowed). He knew him and recorded his memories: Milan Prica of Delić Poljana, who joined the
    // partisans in Podravina, where the division fought; surname Prica, father, birth, death by correction 344071 (Prica by the user's word, 2026-12-06). His words, the slips mended
    photo: '0035006838-1.jpg',
    photoCaption: 'U kasnijim godinama',
    pieces: [
      { kind: 'photo', file: '0035006838-2.jpg', caption: 'Na lečenju na Malti, sa Milanom Šarićem iz Dalmacije i Milanom Tutnjem iz Hrvatskog primorja' },
      { kind: 'photo', file: '0035006838-3.jpg', caption: 'Sa drugovima na Malti' },
      { kind: 'photo', file: '0035006838-4.jpg', caption: 'Sa drugovima na Malti' },
      {
        kind: 'document',
        file: '0035006838-5.jpg',
        caption: 'Poleđina fotografije sa Malte, 1944, sa imenima drugova',
        transcripts: ['Za dugo sećanje drugova sa Malte 1944. godina. Bjanić [?] Pajo, Slavonija; Božić Lazo, Kordun; Antić Nikola, Hr. Primorje; Dušan Dubajić, Lika; Malić Mihajlo, G. Kotar; Babić Dmitar, Lika; Prica Milan, Kordun.'],
      },
    ],
    text: 'Trebalo bi da je to Milan Prica (1928–2020) iz sela Delić Poljana kod Cetingrada, od oca Cvijana i majke Mile. Kao dečak nekoliko puta se našao ustašama u rukama, ali je uvek imao sreće da ga nisu ubili. Majka mu je stradala od tifusa 1943. u Klokoču. Jedna rođena sestra sa troje dece ubijena je u obruču na Petrovoj gori maja 1942, a tri rođene sestre ubijene su u pokolju u Cetingradu septembra 1942. Iz obruča na Petrovoj gori Milan se sa grupom civila predao ustašama u Vojniću, na poziv sa letka bačenog iz aviona. Kad mu je popisivač ponudio da se spase ako upiše ustašku pitomačku školu, odgovorio je: „Ja u ustaše ne idem.” Vozom je s ostalim civilima odveden u logor Stara Gradiška, odakle ga je izbavila Diana Budisavljević. U Zagrebu je izdvojen za rad u Nemačkoj, ali je posle selekcije u Mariboru vraćen u Zavod za gluhonijeme u Zagrebu, a odatle poslat u jednu hrvatsku porodicu u Novigrad Podravski, da radi na seoskom imanju. Tamo se, kad su partizani prošli kroz mesto, priključio partizanima. U napadu na aerodrom kod Velike Gorice ranila ga je eksplozija i teško mu povredila nogu. Iz partizanske bolnice u Glini premešten je u bolnicu u Otočcu, odatle na Vis, pa brodom na Maltu, gde ga je operisao američki lekar. Posle rata bio je u komisijama za dodelu boračkih penzija. Kad mu je 9. 9. 1991. zapaljena kuća, izbegao je u Ilok, a kasnije u Padej. Umro je u Futogu 2020, sahranjen je u Padeju.',
    from: 'J. Eror',
    origin: 'visitor',
    date: '2026-12',
  },
  {
    soldierId: '0060002220', // Višnjić Đure Branko of Delić Poljana, 8. kordunaška divizija: J. Eror's form of 2026-12-05 19:28 (text and
    // name allowed), from Milan Prica's recorded memories (0035006838); told in short: the comrade who turned back and the Ustaše by name
    // left out (others, unflattering or a guess)
    text: 'Prema sećanju Milana Price (1928–2020) iz Delić Poljane: partizani nisu imali dovoljno oružja, pa su se Branko i jedan njegov drug prijavili u ustaše u Slunju, da bi došli do oružja. Jedne noći pokušali su da s oružjem pobegnu iz ustaške kasarne; drug se u bekstvu predomislio i vratio, a Branko je pobegao i priključio se partizanima. Posle toga su ga, s još dvojicom Srba iz Delić Poljane, uhvatile ustaše iz Batnoge. Kad mu je ustaša rekao da legne da ga zakolje, Branko ga je udario u glavu, preskočio ogradu i pobegao, lakše ranjen od metka ispaljenog za njim. Milan ga je poslednji put video u obruču na Petrovoj gori maja 1942. Branko je poginuo 1943, kad je oslobađan Cetingrad, kao partizan koji je već imao čin: išao je odozdo, od Brkovića, i kod lipe kraj crkve pogodili su ga i ubili sa tornja.',
    from: 'J. Eror',
    origin: 'visitor',
    date: '2026-12',
  },
  {
    soldierId: '0005100809', // Raosavljević Stevana Ljubo of Štitarica, 3. proleterska sandžačka: his grandson's forms of 2026-12-06
    // 17:50 (no permissions) and 17:54 (text, photos and name allowed), the second with three files: his portrait (a halftone
    // print, blurred), the article on his rehabilitation (sent first on 2026-11-30, then without permission; entry 9990000134,
    // 318779) and again the unrelated court ruling of another person's pension case (left out). The note is the article's facts
    // in its ijekavica; rank potpukovnik by 344072
    photo: '0005100809-1.jpg',
    photoCaption: 'U oficirskoj uniformi',
    pieces: [{ kind: 'document', file: '0005100809-2.jpg', caption: 'Novinski članak o njegovoj rehabilitaciji' }],
    text: 'Na Sutjesci je ostao bez prve žene i djeteta. Po činu je bio potpukovnik. Poslije rata bio je u Štabu Šeste armije, zatim predsjednik Vojnog suda u Sarajevu i načelnik Odjeljenja za penzije Ministarstva odbrane. Kao navodni informbirovac uhapšen je 27. 4. 1949. i do 16. 10. 1952. bio je na Golom otoku; 1958. ponovo je uhapšen i tamo proveo još dvije godine. Apelacioni sud u Beogradu ga je rehabilitovao.',
    from: 'Lj. Raosavljević, unuk',
    date: '2026-12',
  },
  {
    soldierId: '0122958708', // Stiković Vidoja Milorad of Toci, Peta sandžačka brigada (fell April 1945): his great-grandson's form of
    // 2026-12-06 17:44 (text and name allowed)
    text: 'Imao je dva sina, dobio ih je u toku rata: Diko i Vidoje.',
    from: 'V. Vuksa, praunuk',
    date: '2026-12',
  },
  {
    soldierId: '0001006833', // Mašanović Mirka (Marka, by the family) Andrija of Ceklin, Prva proleterska: his grandson's form of
    // 2026-12-09 00:45 (text, photos and name allowed), his words, with one photo and a postwar video; father and death by 344075,
    // the war in the life line by Porodična arhiva 9990000145 (344074)
    photo: '0001006833-1.jpg',
    photoCaption: 'U oficirskoj uniformi',
    text: 'Teško je ranjen na Pljevljima 1. decembra 1941, nakon čega je poslije tri dana prebačen na slobodnu teritoriju, u bolnicu na Žabljak. Bio je na Sremskom frontu i učestvovao u oslobođenju Beograda. U poslijeratnom snimku govori o Trinaestojulskom ustanku u Crnoj Gori i o bici na Košćelama, 15. jula 1941, u kojoj je i sam učestvovao. Umro je u dubokoj starosti, u 88. godini života; na ispraćaju mu je govor držao Jovo Kapičić.',
    video: 'https://youtu.be/n7JLJvmobt4',
    from: 'V. Mašanović, unuk',
    date: '2026-12',
  },
  {
    soldierId: '0043900142', // Gaćinović Miro Branko of Meka Gruda, Porodična arhiva 9990000139 (a record of 122 until the chain of
    // 2026-12-09 moved him to the 10. hercegovačka): his son's forms of 2026-12-05 09:30 and 09:44 (text and photo yes, name no);
    // the photo a postwar army postcard ("Uspomena iz vojske"), rotated; death by 345008
    photo: '0043900142-1.jpg',
    photoCaption: 'Posle rata',
    text: 'Bio je borac od početka rata, a 1944. prešao je u Gardu u Beogradu. Ostao je vojno lice i penzionisan je kao kapetan. Umro je 2004. u Novom Sadu.',
    from: 'iz porodične arhive',
    date: '2026-12',
  },
  {
    soldierId: '0122969455', // Petković Frane Mate of Vrpolje, Porodična arhiva 9990000140: S. Rak's form of 2026-12-05 07:46 (his
    // granddaughter; text yes, name as initial, surname and relation); his brothers Marko 0036001486 and Nikola 0001009254, Josip
    // 0122969456; her words on another Mate Petković "born on Zlarin" are left for 05
    text: 'Kao mladić je u Kraljevini služio vojsku na Zlarinu, gdje se oženio i imao petero djece. U rat je otišao dan nakon pada Italije. Njegova braća Marko i Nikola poginuli su kao borci 1. proleterske dalmatinske brigade.',
    from: 'S. Rak, unuka',
    date: '2026-12',
  },
  {
    soldierId: '0122969456', // Petković Frane Josip of Vrpolje, Porodična arhiva 9990000141: S. Rak's form of 2026-12-05 07:54 (his
    // brother Mate's granddaughter); death patched (2012, Vrpolje)
    text: 'Kao maloljetan bio je kurir-padobranac. Kad su fašisti do smrti istukli njegova oca Franu, a braća Marko i Nikola poginula, partizani su ga poslali na Vis, gdje je počela njegova karijera vojnog lica. Umirovljen je 1969. kao major padobranstva. Umro je 2012. u Vrpolju, a sahranjen je u Splitu.',
    from: 'S. Rak, unuka brata',
    date: '2026-12',
  },
  {
    soldierId: '0132030253', // Matić Mate Vjekoslav "Luvijo" of Pazin (the census's Brtoši, Golagonica): his grandson's form of
    // 2026-12-10 10:05 (text, photos and name allowed), his words shortened to the man (the village's day of the Italian raid
    // cut to a line), his Istrian Croatian kept; one family photo, his portrait cut from it; death by patch_record
    photo: '0132030253-1.jpg',
    photoCaption: 'S porodične fotografije',
    pieces: [{ kind: 'photo', file: '0132030253-2.jpg', caption: 'Sa suprugom Lizom i kćerima' }],
    text: 'Kršten je 7. veljače 1907. kao Aloysius Emeraldus Luigi Mattich, ali su ga svi zvali Luvijo; jugoslavenske su vlasti to ime prevele kao Vjekoslav. Godine 1937. oženio je Elizabetu (Lizu) Lovrinić iz Lovrinića i dobili su tri kćeri. Živjeli su u zaseoku Matići, oko 2 km od Pazina. Na sijenu iznad njihove štale jedno je vrijeme boravio Rudo Bertoša, glavni partizan u okolici, ponekad i drugi; Liza im je kuhala i noću šivala košulje, kape i hlače. Nakon partizanske zasjede kod sela talijanski su vojnici zapalili jednu štalu u Matićima. Dana 6. rujna 1943. preuzeo je zadatak da ranjenog Marka Matejčića iz Bača otprati u partizansku bolnicu u Gologorici. Pri povratku, prečicom preko brda Sv. Juraj, spazili su ga talijanski vojnici i ubili na licu mjesta, zajedno s trinaestogodišnjim Franićem, koji je ondje čuvao krave. Obojica su sahranjena zajedno, umotani u istu plahtu, na groblju u Gologorici, a njegovi su posmrtni ostaci nakon četrdesetak dana preneseni na groblje u Pazin.',
    from: 'R. Sloković, unuk',
    date: '2026-12',
  },
  {
    soldierId: '0122974240', // (0135000288 until the chain of 2026-12-14) Milošev (Miloševski) Risto Atanas of Novaci, Bitola: his brother's grandson's forms of 2026-12-12 03:29 and
    // 03:32 (text, photos and name allowed), in English, translated; two books' entries on him against the census (patch_record), his
    // oral history as the family's, not in the fields; the portrait is the book's halftone, the coloured version he sent in the album.
    // Porodična arhiva 9990000148, joined to the census entry (same_as)
    photo: '0135000288-1.jpg',
    photoCaption: 'Iz knjige o palim borcima Bitole i okoline',
    pieces: [
      { kind: 'photo', file: '0135000288-2.jpg', caption: 'Ista fotografija, naknadno obojena' },
      {
        kind: 'document',
        file: '0135000288-3.jpg',
        caption: 'Iz knjige o palim borcima Bitole i okoline (str. 82)',
        transcripts: ['Miloševski Ristev Atanas, rođen 1921. u selu Novaci kod Bitole. Po zanimanju zemljoradnik. Narodnooslobodilačkoj vojsci Jugoslavije priključio se 6. septembra 1944. Učestvovao je u borbama koje je vodio 15. korpus. Poginuo je kao borac Druge makedonske brigade u borbama kod Slavonske Požege 21. aprila 1945. (prevod s makedonskog)'],
      },
      {
        kind: 'document',
        file: '0135000288-4.jpg',
        caption: 'Iz pregleda palih boraca po datumima (21. april, str. 128)',
        transcripts: ['Poginuo Miloševski Ristev Atanas (1921, Novaci – 21. april 1945, u blizini Slavonske Požege). Bio je zemljoradnik. Priključio se Narodnooslobodilačkoj vojsci Jugoslavije 6. septembra 1944. Učestvovao je u borbama Petnaestog korpusa protiv fašističkih jedinica na Sremskom frontu. Poginuo je kao pripadnik Druge makedonske brigade, u toku borbe u blizini Slavonske Požege. (prevod s makedonskog)'],
      },
    ],
    text: 'Podaci o njegovoj smrti se razlikuju. Po knjigama o palim borcima Bitole i okoline poginuo je 21. aprila 1945. kod Slavonske Požege, a po popisu žrtava rata 1944. u mestu Srem-Vrpolje. U porodici se prenosi svedočenje saborca koji je s njim bio na Sremskom frontu: Atanas je na vojnoj obuci, po jakoj kiši, stao na neotkrivenu minu. Taj saborac ga je sahranio, javio porodici u Novacima da je poginuo, a posle rata otišao s njima u Srem po njegove posmrtne ostatke. Porodica zasad ne može da utvrdi koji je podatak tačan.',
    from: 'N. Milosevski, unuk njegovog brata',
    date: '2026-12',
  },
  {
    soldierId: '0030000211', // Galović Jovo (Jovan) of Dragalić, 25. brodska: his granddaughter's form of 2026-12-12 19:02 (text and
    // name allowed); she offers photos, 13 asks for them; name, birthplace and death by 344080
    text: 'Dr. Jovan Galović rođen je u Dragaliću, u Slavoniji. Studirao je medicinu u Beogradu. Nakon rata radio je kao lekar u mirovnim misijama Ujedinjenih nacija. Umro je 2015. godine.',
    from: 'M. Mirić, unuka',
    date: '2026-12',
  },
  {
    soldierId: '0042000750', // Đerić Vasilija Gojko of Okruglo, 6. istočnobosanska: his great-grandson's form of 2026-12-13 23:24 (text and
    // name allowed); no row for a grave, so the note alone
    text: 'Grob mu je u selu Okruglo, opština Rogatica.',
    from: 'D. Đerić, praunuk',
    date: '2026-12',
  },
  {
    soldierId: '0070900014', // Murn Alojz of Milwaukee and Podgrad, Tomšičeva (0122974241 before 2026-12-22), Porodična arhiva 9990000146: his son's missing-fighter form of 2026-12-10
    // 00:07 (text and photos yes, name no), four photos, the coloured copy left out; not the Tomšičeva's Murn Alojz of Mirna Peč
    photo: '0122974241-1.jpg',
    photoCaption: 'U partizanskoj uniformi',
    pieces: [
      { kind: 'photo', file: '0122974241-3.jpg', caption: 'Sa saborcima' },
      { kind: 'photo', file: '0122974241-2.jpg', caption: 'U vojsci Kraljevine Jugoslavije, 13. puk' },
    ],
    text: 'Služio je u vojsci Kraljevine Jugoslavije 1937/38. na Sušaku kod Rijeke, u 13. puku, a 1939, 1940. i 1941. bio je po pola godine na vojnim vežbama. Od 1942. do 1946. bio je borac NOVJ: u Tomšičevoj brigadi, od 1944. u 3. bataljonu 1. brigade VDV (vojska državne varnosti), a od 1945. u sastavu KNOJ-a. Umro je 1999. u Podgradu kod Novog Mesta.',
    from: 'iz porodične arhive',
    date: '2026-12',
  },
  {
    soldierId: '0098900121', // Sarić Milivoje of Bijelo Polje, 4. sandžačka, Porodična arhiva 9990000147: his grandson's missing-fighter
    // form of 2026-12-09 22:17 (text and photos yes, name no); the one file that came, a book's page, his portrait cut from it
    photo: '0098900121-1.jpg',
    photoCaption: 'Iz knjige „Srez u ratu i revoluciji“',
    pieces: [
      {
        kind: 'document',
        file: '0098900121-2.jpg',
        caption: 'Iz knjige „Srez u ratu i revoluciji“ (levo)',
        transcripts: ['Milivoje Sarić, komandant bataljona u Četvrtoj udarnoj sandžačkoj brigadi i Velimir Stojanović, oficir OZN-e, poslije rata u Bijelom Polju'],
      },
    ],
    text: 'Bio je vojni starješina u 4. sandžačkoj udarnoj brigadi: u 3. bataljonu komandir čete, a kasnije komandant bataljona. U januaru 1944. u selu Šljivansko rukovodio je kursom za komandire četa, a od 12. januara do 12. februara 1944. pohađao je viši oficirski kurs pri Štabu 2. udarnog korpusa. Komandant 3. bataljona Lazar Popivoda posebno je pohvalio njegovu hrabrost i učešće u borbama.',
    from: 'iz porodične arhive',
    date: '2026-12',
  },
  {
    soldierId: '0146900038', // Malbaša Marko Mile of Medari, 12. slavonska, Porodična arhiva 9990000149: his granddaughter's missing-fighter
    // form of 2026-12-13 04:05 (text yes, name no, no photo); her words, her Croatian kept
    text: 'Tijekom prvih godina rata radio je kao općinar i u gruntovnici u Medarima kod Nove Gradiške, odakle je ilegalno pravio partizanima propusnice za kretanje kroz NDH. Godine 1943. mobiliziran je u domobrane, pa je prebjegao u partizane, gdje je bio ađutant. Zbog njegova odlaska u partizane kažnjena mu je obitelj: majka Marija je obješena, rodna kuća spaljena, ukućani prognani, a žena Staka poslana na prisilni rad u Njemačku. Nakon rata ostao je u vojnoj službi u JNA i umirovljen je kao potpukovnik, počasni pukovnik.',
    from: 'iz porodične arhive',
    date: '2026-12',
  },
  {
    soldierId: '0047000297', // Nožinić Nikole Mićo of Pobrđani, 16. banijska (its books: Milan; the census's Mićo 0132040691 is he): his grandson's
    // two forms of 2026-12-14 15:20 and 15:41 (text and name yes, no photo); his brother may be the census's Stevo 0132040692
    text: 'Pravo ime mu je bilo Mićo; u knjige brigade upisan je kao Milan. Nadimak mu je bio Rus, a celu porodicu zovu Rusi, jer mu je majka Natalija, rođena Nikitin, bila Ruskinja. Bio je zamenik komesara 2. bataljona 7. banijske brigade. Umro je od tifusa u bici na Neretvi i sahranjen je u Bijelom Polju kod Mostara; na grob su mu stavljene žice violine, jer je svirao. Otac Nikola rođen je 5. maja 1896. Imao je braću Dragana, Čedomira i Stevana i sestru Draginju.',
    from: 'S. Nožinić, unuk',
    date: '2026-12',
  },
  {
    soldierId: '0122974738', // Džalto Mate Perica of Livno (0133021314 before 2026-12-22; the census's Pero; Porodična arhiva 9990000151, same_as 9022021314): his grandson's
    // form of 2026-12-16 15:46 (text and name yes, no photo); his son is Tomislav 0112000105 of the Vrhovni štab. His words, his ijekavica
    text: 'U mladosti HSS-ovac, zatim jedan od prijeratnih sekretara KPJ, vlasnik krojačkog obrta i član KUD-a Dinara u glazbenoj i dramskoj sekciji. Poslije ubistva Stjepana Radića bio je politički zatvorenik u Kraljevini Jugoslaviji. Pod ustaškom okupacijom djelovao je u Livnu u organizaciji pokreta otpora. U jesen 1943. uhapšen je i odveden u koncentracijski logor Jasenovac, gdje je u proljeće 1944. ubijen. Nosilac Partizanske spomenice. Pravo ime mu nije bilo Pero, nego Perica.',
    from: 'D. Vidović, unuk',
    date: '2026-12',
  },
  {
    soldierId: '0112000105', // Džalto Petra Tomislav of Livno, Vrhovni štab: his nephew's form of 2026-12-16 15:52 (text and name yes)
    text: 'Otac mu se zvao Perica, a ne Petar. Perica je 1944. ubijen u koncentracijskom logoru Jasenovac.',
    from: 'D. Vidović, nećak',
    date: '2026-12',
  },
  {
    soldierId: '0122961431', // Volf Antuna Josip of Tršće (Porodična arhiva 9990000112): his sister Nevenka's son's form of 2026-12-16 13:04
    // (text, photo and name yes); the photo is the portrait
    photo: '0122961431-1.jpg',
    text: 'Sahranjen je u Tršću.',
    from: 'S. Brozović, sestrić',
    date: '2026-12',
  },
  {
    soldierId: '0007002302', // Kardum Šimuna Slavko of Dugopolje, 2. dalmatinska: his grand-nephew's mail of 2026-12-15 (a reply, no permission
    // lines: unsigned; "slobodno izrežite ili uredite fotografiju"); the clock's reflection at the foot cut away
    photo: '0007002302-1.jpg',
    from: 'iz porodične arhive',
    date: '2026-12',
  },
  {
    soldierId: '0164003446', // Živič Jožefa "Pepca" of Globoko, the Kozjanski odred's cook: her own oil painting (signed "J. Komadina - Živič")
    // of the odred crossing the Sotla, April 1945, photographed by Dr. T. Teropšič in 2003, sent 2026-12-17; the user, 12-17: "Yes, on her
    // card". Not her portrait: in her album only (a piece, no photo), his caption
    pieces: [{ kind: 'photo', file: '0164003446-1.jpg', caption: 'Jožefa Živič - Pepca. Prehod Kozjancev čez Sotlo pri vasi Dekmanca v aprilu 1945. Foto Tomaž Teropšič, 2003.' }],
    from: 'dr Tomaž Teropšič, vojni istoričar',
    origin: 'visitor',
    date: '2026-12',
  },
  {
    soldierId: '0117000597', // Viđak Arnira Milan of Split (the book's "VIDAK Arnira MILAJM"), Centralna bolnica, fell at the Sutjeska: a
    // neighbour's form of 2026-12-19 08:30 (A. Krstulović; text yes, name yes); the photo he announced never arrived; name by 344090
    text: 'Njegovo ime nalazi se u spomen-kosturnici palih boraca na splitskom groblju Lovrinac.',
    from: 'A. Krstulović, sused',
    origin: 'visitor',
    date: '2026-12',
  },
  {
    soldierId: '0132047056', // Viđak Arnira Rajka of Split (the census's "Vidak (Arnina)"), census part Hrvatska, Milan's sister: the same
    // neighbour's form of 2026-12-19 08:33; the photo he announced never arrived; name patched (ostali_overrides)
    text: 'Njeno ime i ime njenog brata Milana, koji je poginuo na Sutjesci, nalaze se u spomen-kosturnici palih boraca na splitskom groblju Lovrinac.',
    from: 'A. Krstulović, sused',
    origin: 'visitor',
    date: '2026-12',
  },
  {
    soldierId: '0138002389', // Pavlov Đurica Živan of Kikinda, census part Vojvodina: his grandson's form of 2026-12-20 18:48 (text yes,
    // name yes); the place of death patched, Pleternica for the census's "Pokternica"
    text: 'Otac Đurica došao je po njegove ostatke kako bi ga pokopao u Kikindi.',
    from: 'I. Pavlov, unuk',
    date: '2026-12',
  },
  {
    soldierId: '0070900015', // Medved Jože Maksimiljan "Bojan" of Šentvid pri Stični, Tomšičeva, Porodična arhiva 9990000152:
    // Dr. T. Teropšič's biography of 2026-12-17 (publish whole or in extracts; the family's written consent), his Slovene, cut
    photo: '9990000152-1.jpg',
    photoFrom: 'Arhiv družine Medved',
    photoCaption: 'Maksimiljan Medved, foto portret.',
    text: 'Maksimiljan Medved, za prijatelje Maks, se je rodil 15. oktobra 1923 v Št. Vidu pri Stični, v številni kmečki družini mami Karolini Jereb in očetu Jožetu Medvedu. Šolanje je nadaljeval na moški realni gimnaziji v Ljubljani. Obiskoval je tudi glasbeno šolo in lepo igral na harmoniko. Bil je napredno usmerjen in se zelo zgodaj povezal z Osvobodilno fronto Slovenskega naroda. Ob kapitulaciji jugoslovanske kraljeve vojske je zbiral odvrženo orožje in zaboje streliva. Vse zbrano je januarja 1942 predal partizanom. V letu 1942 so ga aretirali italijanski karabinjeri, ga zaprli in tudi kmalu izpustili. Leta 1943 je maturiral. Ob kapitulaciji Italije leta 1943 je vstopil v Loško partizansko brigado. Njegovi soborci so ga poznali pod partizanskim imenom Bojan. Ob jesenski nemški ofenzivi leta 1943 je bil pri Cerkniškem jezeru težko ranjen v nogo. Po ozdravitvi je postal borec Tomšičeve brigade, s katero je prišel konec leta 1943 v Brkine. Januarja 1944 so Bojana poslali v Slovensko Istro, da bi pomagal pri delu z mladino, ki ga je hitro vzljubila. Lepo je igral harmoniko in rad je prepeval pesmi. Mladino je učil partizanskih pesmi in krajših iger. Bojana so vključili v okrožni komite SKOJ za Južno Primorsko. Kmalu nato je bil postavljen za sekretarja SKOJa Srednjeprimorskega okrožja. Na Krasu je nadaljeval delo med mladimi Kraševci. Tu je padel 1. decembra 1944 v spopadu z italijanskimi fašisti v Pliskovici, v občini Sežana. Preden se je mrtev zgrudil, je zavpil »Smrt fašizmu.« Mrtvega so naložili na kmečki voz in odpeljali v Koprivo pred fašistično postojanko. Zvečer je mladina Koprive odpeljala voz in priljubljenega voditelja Bojana pokopala na vaškem pokopališču. Leta 1969 mu je bilo posmrtno podeljeno priznanje ob 25. letnici ustanovitve Srednjeprimorskega okrožja.',
    from: 'dr Tomaž Teropšič, vojni istoričar',
    origin: 'visitor',
    date: '2026-12',
  },
  {
    soldierId: '0122974740', // Medved Jože Anton "Tone", born in Ljubljana, Porodična arhiva 9990000153: the same mail
    photo: '9990000153-1.jpg',
    photoFrom: 'Arhiv družine Medved',
    photoCaption: 'Anton Medved, foto portret oficirja Jugoslovanske armade, 1946.',
    pieces: [{ kind: 'photo', file: '9990000153-2.jpg', caption: 'Anton Medved, foto portret, 1957.' }],
    text: 'Anton Medved, za prijatelje Tone, se je rodil 6. januarja 1927 v Ljubljani, v številni kmečki družini mami Karolini Jereb in očetu Jožetu Medvedu. Osnovno šolo je končal v Št. Vidu pri Stični v Sloveniji. Septembra 1943 so ga mobilizirali v Narodnoosvobodilno vojsko in partizanske odrede Slovenije (NOV in POS). Bil je v komandi mesta Stična – Grosuplje. Nato je bil dejaven v Dolenjskem partizanskem odredu, kjer je bil mitraljezec in nato vodnik zaščitnega voda. Bojeval se je proti nemškemu, nacističnemu okupatorju. Njegov starejši brat Maksimiljan Medved – Bojan je bil prav tako partizan. Padel je 1. decembra 1944 v spopadu z italijanskimi fašisti v občini Sežana. Tone je po 2. svetovni vojni bil v Korpusu narodne obrambe Jugoslavije (KNOJ), kjer so ga sprejeli v Komunistično partijo Jugoslavije. Konec leta 1948 se je v Ljubljani zaposlil na Državnem sekretariatu za notranje zadeve LRS. Leta 1966 je bil imenovan za načelnika oddelka za notranje zadeve Skupščine občine Sevnica. Leta 1980 je sklenil delovno razmerje v Upravi javne varnosti v Krškem kot načelnik oddelka za zatiranje kriminalitete in se na tem delovnem mestu upokojil leta 1982. Umrl je 23. julija 1988 v Ljubljani. Za svoje delo je Anton Medved prejel red zaslug za narod III. stopnje Socialistične federativne republike Jugoslavije, medaljo za hrabrost SFRJ in red zaslug za narod s srebrno zvezdo SFRJ (1976).',
    from: 'dr Tomaž Teropšič, vojni istoričar',
    origin: 'visitor',
    date: '2026-12',
  },
  {
    soldierId: '0060001655', // Pekeč Milivoja Nikola of Begovo Brdo, 8. kordunaška divizija: J. Eror's error form of 2026-12-10 02:10
    // (a visitor, not of his family); only the surname, as the user chose on 2026-12-23 ("eror": some)
    text: 'Otac Milivoj prezivao se Bastaja; deca rođena pre crkvenog venčanja nosila su majčino prezime.',
    from: 'J. Eror',
    origin: 'visitor',
    date: '2026-12',
  },
  {
    soldierId: '0132042919', // Paulić Franje Mićo of Batnoga (census part Hrvatska): J. Eror's error form of 2026-12-10 02:05, from
    // Milan Prica's memories; only how he fell, as the user chose on 2026-12-23 ("eror": some): what he was before he joined is left out
    text: 'Poginuo je kod Plaškog u borbi protiv četnika.',
    from: 'J. Eror',
    origin: 'visitor',
    date: '2026-12',
  },
]

export function contributionsFor(soldierId: string, otherIds: (string | undefined)[] = []): FamilyContribution[] {
  const ids = new Set([soldierId, ...otherIds.filter(Boolean)])
  return familyContributions.filter((c) => ids.has(c.soldierId))
}
