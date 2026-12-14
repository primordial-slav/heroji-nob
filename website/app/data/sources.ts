export interface PdfSource {
  id: string
  title: string
  author: string
  pdfPath: string
  thumbnail: string
  brigadeName: string
  description?: string
}

export const sources: PdfSource[] = [
  {
    id: 'prva-licka-proleterska',
    title: 'Prva lička proleterska brigada',
    author: 'Rajko Šarenac (ur.)',
    pdfPath: '/pdfs/prva-licka-proleterska.pdf',
    thumbnail: '/images/pdf-thumbs/prva-licka-proleterska.jpg',
    brigadeName: 'Prva lička proleterska brigada "Marko Orešković"',
    description: 'Monografija, Biblioteka Ratna prošlost naroda i narodnosti Jugoslavije, knj. 322'
  },
  {
    id: 'prva-proleterska-1',
    title: 'Prva proleterska brigada — tom 1',
    author: 'Veljko Miladinović (ur.)',
    pdfPath: '/pdfs/prva-proleterska-1.pdf',
    thumbnail: '/images/pdf-thumbs/prva-proleterska-1.jpg',
    brigadeName: 'Prva proleterska narodnooslobodilačka udarna brigada',
    description: 'Spisak boraca — prvi tom (A–I)'
  },
  {
    id: 'prva-proleterska-2',
    title: 'Prva proleterska brigada — tom 2',
    author: 'Veljko Miladinović (ur.)',
    pdfPath: '/pdfs/prva-proleterska-2.pdf',
    thumbnail: '/images/pdf-thumbs/prva-proleterska-2.jpg',
    brigadeName: 'Prva proleterska narodnooslobodilačka udarna brigada',
    description: 'Spisak boraca — drugi tom (I–O)'
  },
  {
    id: 'prva-proleterska-3',
    title: 'Prva proleterska brigada — tom 3',
    author: 'Veljko Miladinović (ur.)',
    pdfPath: '/pdfs/prva-proleterska-3.pdf',
    thumbnail: '/images/pdf-thumbs/prva-proleterska-3.jpg',
    brigadeName: 'Prva proleterska narodnooslobodilačka udarna brigada',
    description: 'Spisak boraca — treći tom (O–Ž)'
  },
  {
    id: 'druga-licka-spisak',
    title: 'Druga lička proleterska brigada — spisak poginulih',
    author: 'Vojnoistorijski institut',
    pdfPath: '/pdfs/druga-licka-spisak.pdf',
    thumbnail: '/images/pdf-thumbs/druga-licka-spisak.jpg',
    brigadeName: 'Druga lička proleterska brigada',
    description: 'Spisak poginulih, umrlih i nestalih boraca i starešina brigade'
  },
  {
    id: 'druga-licka-sjecanja-prezivjeli',
    title: 'Druga lička proleterska brigada — spisak preživjelih',
    author: 'Đuro Mileusnić',
    pdfPath: '/pdfs/druga-licka-sjecanja-prezivjeli.pdf',
    thumbnail: '/images/pdf-thumbs/druga-licka-sjecanja-prezivjeli.jpg',
    brigadeName: 'Druga lička proleterska brigada',
    description: 'Spisak preživjelih boraca i starješina Druge ličke proleterske brigade (iz zbornika sjećanja)'
  },
  {
    id: 'druga-licka-sjecanja-poginuli',
    title: 'Druga lička proleterska brigada — spisak poginulih (zbornik sjećanja)',
    author: 'Đuro Mileusnić',
    pdfPath: '/pdfs/druga-licka-sjecanja-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/druga-licka-sjecanja-poginuli.jpg',
    brigadeName: 'Druga lička proleterska brigada',
    description: 'Spisak poginulih, umrlih i nestalih boraca Druge ličke proleterske brigade (iz zbornika sjećanja); većina je i na spisku Vojnoistorijskog instituta'
  },
  {
    id: 'druga-licka-staresine',
    title: 'Druga lička proleterska brigada — starešinski sastav štaba brigade i bataljona',
    author: 'Đorđe J. Orlović',
    pdfPath: '/pdfs/druga-licka-staresine.pdf',
    thumbnail: '/images/pdf-thumbs/druga-licka-staresine.jpg',
    brigadeName: 'Druga lička proleterska brigada',
    description: 'Komandanti, komesari, njihovi zamenici, operativni, obaveštajni oficiri i intendanti štaba brigade i štabova bataljona od formiranja do kraja rata, s kratkom biografijom većine (str. 349–360)'
  },
  {
    id: 'treca-proleterska-brigada',
    title: 'Treća proleterska (sandžačka) brigada',
    author: 'Žarko Vidović',
    pdfPath: '/pdfs/treca-proleterska-brigada.pdf',
    thumbnail: '/images/pdf-thumbs/treca-proleterska-brigada.jpg',
    brigadeName: 'Treća proleterska (sandžačka) brigada',
    description: 'Monografija, Biblioteka Ratna prošlost naših naroda, knj. 144'
  },
  {
    id: 'treca-proleterska-poginuli-knj3',
    title: 'Treća proleterska (sandžačka) brigada — spisak poginulih i umrlih (zbornik sjećanja, knj. 3)',
    author: 'Šućro Hadžismajlović',
    pdfPath: '/pdfs/treca-proleterska-poginuli-knj3.pdf',
    thumbnail: '/images/pdf-thumbs/treca-proleterska-poginuli-knj3.jpg',
    brigadeName: 'Treća proleterska (sandžačka) brigada',
    description: 'Spisak poginulih i umrlih boraca i starješina po godinama, 1942-1945 (1.374 imena; u ovom primjerku nedostaju strane s početkom 1944. godine)'
  },
  {
    id: 'treca-proleterska-formiranje',
    title: 'Treća proleterska (sandžačka) brigada — spisak boraca i starešina na dan formiranja (zbornik sjećanja)',
    author: 'Čedomir Drulović i dr. (ur.)',
    pdfPath: '/pdfs/treca-proleterska-formiranje.pdf',
    thumbnail: '/images/pdf-thumbs/treca-proleterska-formiranje.jpg',
    brigadeName: 'Treća proleterska (sandžačka) brigada',
    description: 'Isti spisak kao u monografiji Žarka Vidovića, ćirilicom, kako ga je sredila redakcija zbornika sjećanja; po bataljonima i četama'
  },
  {
    id: 'ljubljanska-brigada',
    title: '10. slovenska NOV brigada „Ljubljanska“',
    author: 'Borivoj Lah – Boris',
    pdfPath: '/pdfs/ljubljanska-brigada.pdf',
    thumbnail: '/images/pdf-thumbs/ljubljanska-brigada.jpg',
    brigadeName: '10. slovenska narodnoosvobodilna udarna brigada "Ljubljanska"',
    description: 'Monografija Ljubljanske brigade'
  },
  {
    id: '13-proleterska-spisak',
    title: 'Trinaesta proleterska brigada „Rade Končar“',
    author: 'Todor Radošević (ur.)',
    pdfPath: '/pdfs/13-proleterska-spisak.pdf',
    thumbnail: '/images/pdf-thumbs/13-proleterska-spisak.jpg',
    brigadeName: '13. proleterska udarna brigada "Rade Končar"',
    description: 'Spisak palih i preživjelih boraca (treći dio monografije)'
  },
  {
    id: '2-dalmatinska-proleterska',
    title: '2. dalmatinska proleterska udarna brigada',
    author: 'Nikola Anić',
    pdfPath: '/pdfs/2-dalmatinska-proleterska.pdf',
    thumbnail: '/images/pdf-thumbs/2-dalmatinska-proleterska.jpg',
    brigadeName: '2. dalmatinska proleterska udarna brigada',
    description: 'Popis boraca 2. dalmatinske proleterske brigade NOVJ'
  },
  {
    id: '2-dalmatinska-stabovi',
    title: '2. dalmatinska proleterska udarna brigada — pregled štabova i komandi',
    author: 'Nikola Anić',
    pdfPath: '/pdfs/2-dalmatinska-stabovi.pdf',
    thumbnail: '/images/pdf-thumbs/2-dalmatinska-stabovi.jpg',
    brigadeName: '2. dalmatinska proleterska udarna brigada',
    description: 'Starešine štaba brigade s vremenom kad je ko bio na dužnosti, prištapskih četa, brigadne bolnice, štabova bataljona i komandi četa, po dužnostima (str. 473–486)'
  },
  {
    id: '4-splitska-brigada',
    title: '4. splitska udarna brigada',
    author: 'Vinko Uvodić (ur.)',
    pdfPath: '/pdfs/4-splitska-brigada.pdf',
    thumbnail: '/images/pdf-thumbs/4-splitska-brigada.jpg',
    brigadeName: '4. splitska udarna brigada',
    description: 'Popis poginulih i preživjelih boraca brigade'
  },
  {
    id: 'prva-vojvodjanska',
    title: 'Prva vojvođanska brigada',
    author: 'Vojnoistorijski institut',
    pdfPath: '/pdfs/prva-vojvodjanska.pdf',
    thumbnail: '/images/pdf-thumbs/prva-vojvodjanska.jpg',
    brigadeName: 'Prva vojvođanska brigada',
    description: 'Spisak boraca Prve vojvođanske brigade'
  },
  {
    id: '5-kozaracka',
    title: 'Peta kozaračka brigada',
    author: 'Lj. Borojević, D. Samardžija, R. Bašić',
    pdfPath: '/pdfs/5-kozaracka.pdf',
    thumbnail: '/images/pdf-thumbs/5-kozaracka.jpg',
    brigadeName: '5. krajiška (kozaračka) udarna brigada',
    description: 'Spisak poginulih, nestalih i umrlih boraca i rukovodilaca brigade'
  },
  {
    id: '2-vojvodjanska',
    title: 'Druga vojvođanska NOU brigada',
    author: 'Žarko Atanacković',
    pdfPath: '/pdfs/2-vojvodjanska.pdf',
    thumbnail: '/images/pdf-thumbs/2-vojvodjanska.jpg',
    brigadeName: '2. vojvođanska udarna brigada',
    description: 'Spisak boraca i starešina 2. vojvođanske brigade'
  },
  {
    id: '8-krajiska',
    title: 'Osma krajiška NOU brigada',
    author: 'Izudin Čaušević',
    pdfPath: '/pdfs/8-krajiska.pdf',
    thumbnail: '/images/pdf-thumbs/8-krajiska.jpg',
    brigadeName: '8. krajiška udarna brigada',
    description: 'Spisak poginulih i umrlih u toku NOR-a iz 8. krajiške brigade'
  },
  {
    id: '8-krajiska-sjecanja-poginuli',
    title: 'Osma krajiška brigada — sjećanja boraca: spisak poginulih i umrlih u toku NOR-a',
    author: 'Zbornik',
    pdfPath: '/pdfs/8-krajiska-sjecanja-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/8-krajiska-sjecanja-poginuli.jpg',
    brigadeName: '8. krajiška udarna brigada',
    description: 'Spisak poginulih i umrlih boraca brigade iz zbornika sećanja: otac, godina i mesto rođenja, kada je i gde poginuo, dužnost.'
  },
  {
    id: '6-krajiska',
    title: 'Šesta krajiška NOU brigada',
    author: 'Branko Damjanović, Savo Popović',
    pdfPath: '/pdfs/6-krajiska.pdf',
    thumbnail: '/images/pdf-thumbs/6-krajiska.jpg',
    brigadeName: '6. krajiška udarna brigada',
    description: 'Spisak poginulih i umrlih boraca i starješina brigade, s dopunskim spiskom'
  },
  {
    id: '6-krajiska-prezivjeli',
    title: 'Šesta krajiška NOU brigada — spisak preživjelih (ratna sjećanja)',
    author: 'Grupa autora',
    pdfPath: '/pdfs/6-krajiska-prezivjeli.pdf',
    thumbnail: '/images/pdf-thumbs/6-krajiska-prezivjeli.jpg',
    brigadeName: '6. krajiška udarna brigada',
    description: 'Spisak boraca brigade koji su preživeli rat, samo imena, s naknadnim spiskom (str. 747–762 knjige)'
  },
  {
    id: '6-krajiska-kadar',
    title: 'Šesta krajiška NOU brigada — spisak ratnog kadra 1942—1943 (ratna sjećanja)',
    author: 'Grupa autora',
    pdfPath: '/pdfs/6-krajiska-kadar.pdf',
    thumbnail: '/images/pdf-thumbs/6-krajiska-kadar.jpg',
    brigadeName: '6. krajiška udarna brigada',
    description: 'Starešine brigade 1942–1943. po dužnostima, od komandanata brigade do četnih bolničarki, samo imena (str. 739–745 knjige)'
  },
  {
    id: '4-krajiska',
    title: 'Četvrta krajiška NOU brigada',
    author: 'Rade Zorić',
    pdfPath: '/pdfs/4-krajiska.pdf',
    thumbnail: '/images/pdf-thumbs/4-krajiska.jpg',
    brigadeName: '4. krajiška udarna brigada',
    description: 'Spisak poginulih, umrlih i nestalih boraca i starešina 4. krajiške brigade'
  },
  {
    id: '3-krajiska-proleterska',
    title: 'Treća krajiška proleterska brigada',
    author: 'Savo Trikić',
    pdfPath: '/pdfs/3-krajiska-proleterska.pdf',
    thumbnail: '/images/pdf-thumbs/3-krajiska-proleterska.jpg',
    brigadeName: '3. krajiška proleterska udarna brigada',
    description: 'Spisak palih boraca Treće proleterske krajiške brigade s osnovnim matičnim podacima'
  },
  {
    id: '3-krajiska-spisak-boraca',
    title: 'Treća krajiška brigada — spisak boraca (zbornik sjećanja, knj. 3)',
    author: 'Grupa autora',
    pdfPath: '/pdfs/3-krajiska-spisak-boraca.pdf',
    thumbnail: '/images/pdf-thumbs/3-krajiska-spisak-boraca.jpg',
    brigadeName: '3. krajiška proleterska udarna brigada',
    description: 'Spisak boraca brigade koji su se borili u njenom sastavu od 22. 8. 1942. do 9. 5. 1945, preživelih i poginulih: odakle su, zanimanje, kada su stupili u NOB i u brigadu, dužnost, sudbina; s dopunom i prilogom (str. 579 i dalje)'
  },
  {
    id: '3-krajiska-sastav-1942',
    title: 'Treća krajiška brigada — sastav brigade polovinom novembra 1942. (zbornik sjećanja, knj. 1–2)',
    author: 'Grupa autora',
    pdfPath: 'https://znaci.org/00001/31_263.htm',
    thumbnail: '/images/pdf-thumbs/3-krajiska-sastav-1942.jpg',
    brigadeName: '3. krajiška proleterska udarna brigada',
    description: 'Svi borci i starešine brigade polovinom novembra 1942, po štabu, politodjelu, intendanturi, bataljonima, četama i vodovima: dužnost, godina i mesto rođenja, narodnost, zanimanje, kod mnogih i kasnija sudbina (tekst na znaci.org, bez skenirane knjige)'
  },
  {
    id: '17-slavonska-poginuli',
    title: 'Sedamnaesta slavonska brigada — poginuli',
    author: 'Zdravko B. Cvetković',
    pdfPath: '/pdfs/17-slavonska-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/17-slavonska-poginuli.jpg',
    brigadeName: '17. slavonska udarna brigada',
    description: 'Spisak poginulih boraca 17. udarne brigade'
  },
  {
    id: '17-slavonska-prezivjeli',
    title: 'Sedamnaesta slavonska brigada — preživjeli',
    author: 'Zdravko B. Cvetković',
    pdfPath: '/pdfs/17-slavonska-prezivjeli.pdf',
    thumbnail: '/images/pdf-thumbs/17-slavonska-prezivjeli.jpg',
    brigadeName: '17. slavonska udarna brigada',
    description: 'Spisak preživjelih boraca 17. udarne brigade'
  },
  {
    id: '25-srpska-divizija',
    title: '25. srpska NOU divizija',
    author: 'Milojica Pantelić',
    pdfPath: '/pdfs/25-srpska-divizija.pdf',
    thumbnail: '/images/pdf-thumbs/25-srpska-divizija.jpg',
    brigadeName: '25. srpska udarna divizija',
    description: 'Spisak poginulih boraca i rukovodilaca 25. divizije'
  },
  {
    id: '1-sumadijska',
    title: 'Prva šumadijska brigada',
    author: 'Isidor Đuković',
    pdfPath: '/pdfs/1-sumadijska.pdf',
    thumbnail: '/images/pdf-thumbs/1-sumadijska.jpg',
    brigadeName: '1. šumadijska brigada',
    description: 'Spiskovi poginulih boraca i starešina i boraca koji su preživeli rat'
  },
  {
    id: '18-slavonska',
    title: '18. slavonska brigada',
    author: 'Rade Roksandić, Zdravko B. Cvetković',
    pdfPath: '/pdfs/18-slavonska.pdf',
    thumbnail: '/images/pdf-thumbs/18-slavonska.jpg',
    brigadeName: '18. slavonska udarna brigada',
    description: 'Spisak poginulih i umrlih boraca i rukovodilaca 18. udarne brigade i spisak preživelih boraca'
  },
  {
    id: '4-banijska',
    title: 'Četvrta banijska brigada — zbornik sjećanja',
    author: 'Zbornik sjećanja',
    pdfPath: '/pdfs/4-banijska.pdf',
    thumbnail: '/images/pdf-thumbs/4-banijska.jpg',
    brigadeName: '4. banijska brigada',
    description: 'Spisak boraca 4. banijske brigade'
  },
  {
    id: '4-banijska-starjesine',
    title: 'Četvrta banijska brigada — starešine štabova',
    author: 'Zbornik sjećanja',
    pdfPath: '/pdfs/4-banijska-starjesine.pdf',
    thumbnail: '/images/pdf-thumbs/4-banijska-starjesine.jpg',
    brigadeName: '4. banijska brigada',
    description: 'Komandanti, politički komesari, njihovi zamenici, načelnici štaba i ostale starešine štaba brigade i štabova bataljona, po dužnostima, samo imena (str. 52–53)'
  },
  {
    id: '4-srpska',
    title: 'Četvrta srpska udarna brigada',
    author: 'Milorad Gončin',
    pdfPath: '/pdfs/4-srpska.pdf',
    thumbnail: '/images/pdf-thumbs/4-srpska.jpg',
    brigadeName: '4. srpska udarna brigada',
    description: 'Spisak boraca Četvrte srpske udarne brigade'
  },
  {
    id: '7-vojvodjanska',
    title: 'Sedma vojvođanska udarna brigada',
    author: 'Nikola Božić',
    pdfPath: '/pdfs/7-vojvodjanska.pdf',
    thumbnail: '/images/pdf-thumbs/7-vojvodjanska.jpg',
    brigadeName: '7. vojvođanska udarna brigada',
    description: 'Spisak boraca 7. vojvođanske udarne brigade (preživeli, poginuli i umrli posle rata)'
  },
  {
    id: '19-bircanska',
    title: 'Devetnaesta birčanska NOU brigada',
    author: 'Zbornik',
    pdfPath: '/pdfs/19-bircanska.pdf',
    thumbnail: '/images/pdf-thumbs/19-bircanska.jpg',
    brigadeName: '19. birčanska brigada',
    description: 'Spisak boraca 19. birčanske brigade'
  },
  {
    id: '2-krajiska',
    title: 'Druga krajiška narodnooslobodilačka udarna brigada',
    author: 'Milorad Gončin',
    pdfPath: '/pdfs/2-krajiska.pdf',
    thumbnail: '/images/pdf-thumbs/2-krajiska.jpg',
    brigadeName: '2. krajiška udarna brigada',
    description: 'Spisak poginulih i umrlih boraca i rukovodilaca 2. krajiške brigade u toku NOR-a'
  },
  {
    id: 'tuzlanski-odred',
    title: 'Tuzlanski narodnooslobodilački partizanski odred',
    author: 'Grupa autora',
    pdfPath: '/pdfs/tuzlanski-odred.pdf',
    thumbnail: '/images/pdf-thumbs/tuzlanski-odred.jpg',
    brigadeName: 'Tuzlanski NOP odred',
    description: 'Spisak boraca Tuzlanskog NOP odreda'
  },
  {
    id: 'uzicki-odred',
    title: 'Užički partizanski odred „Dimitrije Tucović“ — spisak poginulih boraca',
    author: 'Zbornik',
    pdfPath: '/pdfs/uzicki-odred.pdf',
    thumbnail: '/images/pdf-thumbs/uzicki-odred.jpg',
    brigadeName: 'Užički NOP odred',
    description: 'Spisak boraca Užičkog NOP odreda poginulih u narodnooslobodilačkom ratu 1941-1945.'
  },
  {
    id: 'pozega-cete',
    title: 'Požega u NOR i revoluciji 1941—1945 — spiskovi požeških četa',
    author: 'Jovan R. Radovanović',
    pdfPath: '/pdfs/pozega-cete.pdf',
    thumbnail: '/images/pdf-thumbs/pozega-cete.jpg',
    brigadeName: 'Užički NOP odred',
    description: 'Spiskovi boraca 1. i 2. požeške čete Užičkog odreda 1941—1942, Pilatovačke čete na dan formiranja, boraca na obezbeđivanju objekata u Požegi, učesnika NOR-a iz sela Požege u drugim jedinicama 1941, 1. čete 5. bataljona Užičkog odreda 1944. i poginulih i umrlih boraca Požeške čete 2. proleterske brigade, po selima; spiskove su posle rata sastavili preživeli borci četa. Spiskovi radnika partizanskih radionica, simpatizera i izbeglica nisu uneti.'
  },
  {
    id: '14-srpska',
    title: 'Četrnaesta srpska (niška) NO brigada — spisak poginulih',
    author: 'Zbornik',
    pdfPath: '/pdfs/14-srpska.pdf',
    thumbnail: '/images/pdf-thumbs/14-srpska.jpg',
    brigadeName: '14. srpska udarna brigada',
    description: 'Spisak poginulih boraca i starešina odreda i 14. srpske brigade'
  },
  {
    id: '7-crnogorska-omladinska',
    title: 'Sedma crnogorska omladinska brigada „Budo Tomović“ — spisak poginulih',
    author: 'Mitar Đurišić',
    pdfPath: '/pdfs/7-crnogorska-omladinska.pdf',
    thumbnail: '/images/pdf-thumbs/7-crnogorska.jpg',
    brigadeName: '7. crnogorska omladinska brigada',
    description: 'Spisak poginulih boraca 7. crnogorske omladinske NOU brigade'
  },
  {
    id: '7-crnogorska-zbornik-poginuli',
    title: 'Sedma crnogorska omladinska brigada „Budo Tomović“ — zbornik sjećanja, poginuli borci i starješine',
    author: 'Zbornik',
    pdfPath: '/pdfs/7-crnogorska-zbornik-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/7-crnogorska-zbornik-poginuli.jpg',
    brigadeName: '7. crnogorska omladinska brigada',
    description: 'Poginuli borci i starešine brigade iz zbornika sećanja: rođenje, četa i bataljon, kada je i gde poginuo.'
  },
  {
    id: '17-majevicka',
    title: 'Sedamnaesta majevička NOU brigada — spisak poginulih i umrlih',
    author: 'Grupa autora',
    pdfPath: '/pdfs/17-majevicka.pdf',
    thumbnail: '/images/pdf-thumbs/17-majevicka.jpg',
    brigadeName: '17. majevička brigada',
    description: 'Spisak boraca Trećeg majevičkog NOP odreda i 17. majevičke NOU brigade poginulih i umrlih u NOR'
  },
  {
    id: '25-brodska-poginuli',
    title: 'Brodska brigada — spisak poginulih boraca',
    author: 'Nail Redžić',
    pdfPath: '/pdfs/25-brodska-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/25-brodska.jpg',
    brigadeName: '25. brodska brigada',
    description: 'Spisak poginulih boraca Brodske brigade 28. divizije'
  },
  {
    id: '25-brodska-sastav',
    title: 'Brodska brigada — sastav u oktobru 1943.',
    author: 'Nail Redžić',
    pdfPath: '/pdfs/25-brodska-sastav.pdf',
    thumbnail: '/images/pdf-thumbs/25-brodska-sastav.jpg',
    brigadeName: '25. brodska brigada',
    description: 'Spisak boraca i rukovodilaca koji su bili u Brodskoj brigadi u oktobru 1943. godine'
  },
  {
    id: '25-srpska-brigada',
    title: '25. srpska brigada — spiskovi poginulih i ranjenih',
    author: 'Milorad Madić, Dušan Jončić',
    pdfPath: '/pdfs/25-srpska-brigada.pdf',
    thumbnail: '/images/pdf-thumbs/25-srpska-brigada.jpg',
    brigadeName: '25. srpska brigada',
    description: 'Spisak poginulih i spisak ranjenih boraca i rukovodilaca 25. srpske brigade'
  },
  {
    id: '21-tuzlanska',
    title: '21. tuzlanska istočnobosanska NOU brigada — spisak poginulih',
    author: 'Grupa autora',
    pdfPath: '/pdfs/21-tuzlanska.pdf',
    thumbnail: '/images/pdf-thumbs/21-tuzlanska.jpg',
    brigadeName: '21. tuzlanska brigada',
    description: 'Spisak poginulih boraca i starješina 21. tuzlanske NOU brigade'
  },
  {
    id: '53-srednjobosanska-divizija',
    title: '53. srednjobosanska NOU divizija — spisak poginulih, zarobljenih i nestalih',
    author: 'Mladen Vukosavljević, Drago Karasijević',
    pdfPath: '/pdfs/53-srednjobosanska-divizija.pdf',
    thumbnail: '/images/pdf-thumbs/53-srednjobosanska-divizija.jpg',
    brigadeName: '53. srednjobosanska divizija',
    description: 'Spisak poginulih, zarobljenih i nestalih boraca Pedeset treće NOU srednjebosanske divizije'
  },
  {
    id: '21-slavonska',
    title: '21. slavonska NOU brigada — spisak poginulih, umrlih i nestalih',
    author: 'Bogdan Bosiočić',
    pdfPath: '/pdfs/21-slavonska.pdf',
    thumbnail: '/images/pdf-thumbs/21-slavonska.jpg',
    brigadeName: '21. slavonska brigada',
    description: 'Spisak poginulih, umrlih i nestalih boraca i starješina Dvadeset prve udarne slavonske brigade'
  },
  {
    id: '32-divizija',
    title: '32. divizija — spisak boraca',
    author: 'Grupa autora',
    pdfPath: '/pdfs/32-divizija.pdf',
    thumbnail: '/images/pdf-thumbs/32-divizija.jpg',
    brigadeName: '32. zagorska divizija',
    description: 'Spisak boraca 32. divizije i Zapadne grupe odreda (poginuli označeni zvjezdicom, nestali crticom)'
  },
  {
    id: '32-divizija-borci',
    title: '32. divizija NOVJ — borci divizije po jedinicama',
    author: 'Grupa autora',
    pdfPath: '/pdfs/32-divizija-borci.pdf',
    thumbnail: '/images/pdf-thumbs/32-divizija-borci.jpg',
    brigadeName: '32. zagorska divizija',
    description: 'Borci štaba divizije, prištapskih jedinica, brigada Braća Radić, Matija Gubec, Mihovil Pavlek Miškina i I udarne zagorske, i borci s nepotpunim podacima: godina i mesto rođenja, narodnost, zanimanje, kada su stupili u NOV, sudbina; borac je naveden u svakoj jedinici u kojoj se borio (str. 431–662 knjige)'
  },
  {
    id: '32-divizija-kadar',
    title: '32. divizija NOVJ — komandni sastav',
    author: 'Grupa autora',
    pdfPath: '/pdfs/32-divizija-kadar.pdf',
    thumbnail: '/images/pdf-thumbs/32-divizija-kadar.jpg',
    brigadeName: '32. divizija',
    description: 'Starešine štaba divizije i jedinica pri štabu, brigada »Braća Radić«, »Matija Gubec«, »Mihovil Pavlek Miškina« i 1. zagorske, njihovih bataljona i pratećih četa, po dužnostima (str. 286–295)'
  },
  {
    id: '1-dalmatinska',
    title: 'Prva dalmatinska proleterska brigada — spisak poginulih',
    author: 'Mirko Novović',
    pdfPath: 'https://znaci.org/00001/32_1.htm',
    thumbnail: '/images/pdf-thumbs/1-dalmatinska.jpg',
    brigadeName: '1. dalmatinska proleterska brigada',
    description: 'Spisak boraca Prve dalmatinske proleterske NOU brigade poginulih u toku narodnooslobodilačkog rata (tekst na znaci.org, bez skenirane knjige)'
  },
  {
    id: '1-dalmatinska-monografija',
    title: 'Prva dalmatinska proleterska brigada — komandiri i komesari četa, narodni heroji, poginuli',
    author: 'Mirko Novović, Stevan Petković',
    pdfPath: '/pdfs/1-dalmatinska-monografija.pdf',
    thumbnail: '/images/pdf-thumbs/1-dalmatinska-monografija.jpg',
    brigadeName: '1. dalmatinska proleterska brigada',
    description: 'Komandiri i politički komesari četa po bataljonima, biografije narodnih heroja brigade i spisak boraca poginulih u ratu, isti kao na znaci.org, ovde sa skeniranom knjigom'
  },
  {
    id: 'zene-1-dalmatinska',
    title: 'Žene Hrvatske u narodnooslobodilačkoj borbi — žene borci I. dalmatinske proleterske brigade',
    author: 'Zbornik',
    pdfPath: '/pdfs/zene-1-dalmatinska.pdf',
    thumbnail: '/images/pdf-thumbs/zene-1-dalmatinska.jpg',
    brigadeName: '1. dalmatinska proleterska brigada',
    description: 'Spisak žena boraca brigade iz 1944–1945 (dokument 368): dužnost i čin, datum i mesto rođenja, kada su stupile u NOV, odlikovanja i mišljenje štaba o svakoj'
  },
  {
    id: '1-dalmatinska-komandni-sastav',
    title: 'Prva dalmatinska proleterska brigada — promene u komandnom sastavu',
    author: 'Mirko Novović, Stevan Petković',
    pdfPath: '/pdfs/1-dalmatinska-komandni-sastav.pdf',
    thumbnail: '/images/pdf-thumbs/1-dalmatinska-komandni-sastav.jpg',
    brigadeName: '1. dalmatinska proleterska brigada',
    description: 'Komandanti, komesari, njihovi zamenici, načelnici štaba, intendanti, referenti saniteta, omladinski rukovodioci i obaveštajni oficiri štaba brigade i svakog bataljona od 6. septembra 1942. do kraja rata, s vremenom kad je ko bio na dužnosti (str. 435–443)'
  },
  {
    id: '1-dalmatinska-formiranje',
    title: 'Prva dalmatinska proleterska brigada — starešinski sastav na dan formiranja',
    author: 'Mirko Novović, Stevan Petković',
    pdfPath: '/pdfs/1-dalmatinska-formiranje.pdf',
    thumbnail: '/images/pdf-thumbs/1-dalmatinska-formiranje.jpg',
    brigadeName: '1. dalmatinska proleterska brigada',
    description: 'Starešine štaba brigade, političkog odeljenja, bataljona i četa 6. septembra 1942. u selu Dobro kod Livna: dužnost, godina rođenja, narodnost, zanimanje (str. 55–58)'
  },
  {
    id: '16-slavonska-omladinska',
    title: '16. slavonska omladinska NOU brigada „Jože Vlahović“ — spiskovi poginulih i rukovodilaca',
    author: 'Stevo Pravdić, Nail Redžić',
    pdfPath: '/pdfs/16-slavonska-omladinska.pdf',
    thumbnail: '/images/pdf-thumbs/16-slavonska-omladinska.jpg',
    brigadeName: '16. slavonska omladinska brigada „Jože Vlahović“',
    description: 'Spisak poginulih boraca i rukovodilaca brigade; spisak poginulih u Pokuplju i na Žumberku; rukovodioci brigade od njenog formiranja do kraja rata (str. 389-428 knjige)'
  },
  {
    id: '8-crnogorska',
    title: 'Osma crnogorska NOU brigada — zbornik sjećanja',
    author: 'Boško Brajović i dr. (ur.)',
    pdfPath: '/pdfs/8-crnogorska.pdf',
    thumbnail: '/images/pdf-thumbs/8-crnogorska.jpg',
    brigadeName: '8. crnogorska brigada',
    description: 'Spisak palih drugova boraca i starješina brigade (str. 471-501 knjige) i dopunski spisak palih iz Uba (str. 509-510)'
  },
  {
    id: 'druga-proleterska',
    title: 'Druga proleterska brigada — ilustrovana monografija (1942—1992)',
    author: 'Miodrag Žiko Avramović',
    pdfPath: '/pdfs/druga-proleterska.pdf',
    thumbnail: '/images/pdf-thumbs/druga-proleterska.jpg',
    brigadeName: 'Druga proleterska brigada',
    description: 'Poginuli, umrli i nestali borci Brigade, po mestu i danu pogibije: Sutjeska, istočna Bosna, Pljevlja i Prijepolje, zapadna Srbija, Sremski front (str. 274-278 knjige)'
  },
  {
    id: 'borci-sutjeske-4-proleterska',
    title: 'Borci Sutjeske — borci brigade na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-4-proleterska.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-4-proleterska.jpg',
    brigadeName: '4. proleterska crnogorska brigada',
    description: 'Prozivka boraca sa Sutjeske: svi borci brigade u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: '4-proleterska-poginuli',
    title: 'Četvrta proleterska crnogorska brigada — spisak poginulih',
    author: 'Blažo Janković',
    pdfPath: '/pdfs/4-proleterska-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/4-proleterska-poginuli.jpg',
    brigadeName: '4. proleterska crnogorska brigada',
    description: 'Borci i starešine brigade poginuli od 1942. do 1945, po godinama: rođenje, zanimanje, dužnost, kada su i gde pali'
  },
  {
    id: '4-proleterska-formiranje',
    title: 'Četvrta proleterska — zbornik sjećanja, knj. 2: borci i starešine na dan formiranja brigade',
    author: 'Zbornik',
    pdfPath: '/pdfs/4-proleterska-formiranje.pdf',
    thumbnail: '/images/pdf-thumbs/4-proleterska-formiranje.jpg',
    brigadeName: '4. proleterska crnogorska brigada',
    description: 'Spisak boraca i starešina na dan formiranja brigade, 17. juna 1942, po štabovima, bataljonima i četama: dužnost, mesto i godina rođenja, zanimanje, članstvo u KPJ i SKOJ-u i šta je s njim bilo.'
  },
  {
    id: 'borci-sutjeske-5-proleterska',
    title: 'Borci Sutjeske — borci brigade na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-5-proleterska.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-5-proleterska.jpg',
    brigadeName: '5. proleterska crnogorska brigada',
    description: 'Prozivka boraca sa Sutjeske: svi borci brigade u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: '5-proleterska-partizanke',
    title: 'Partizanke Pete proleterske crnogorske brigade',
    author: 'Grupa autora',
    pdfPath: 'poreklo:5-proleterska-partizanke',
    thumbnail: '/images/pdf-thumbs/5-proleterska-partizanke.jpg',
    brigadeName: '5. proleterska crnogorska brigada',
    description: 'Biografije partizanki brigade: rođenje, put u NOB, dužnosti u brigadi, rane i odlikovanja, život posle rata (str. 43–278).'
  },
  {
    id: 'borci-sutjeske-6-istocnobosanska',
    title: 'Borci Sutjeske — borci brigade na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-6-istocnobosanska.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-6-istocnobosanska.jpg',
    brigadeName: '6. istočnobosanska proleterska brigada',
    description: 'Prozivka boraca sa Sutjeske: svi borci brigade u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: '6-istocnobosanska-dopuna',
    title: 'Šesta proleterska istočnobosanska brigada — dopuna spiska boraca',
    author: 'Rudi Petovar, Savo Trikić',
    pdfPath: '/pdfs/6-istocnobosanska-dopuna.pdf',
    thumbnail: '/images/pdf-thumbs/6-istocnobosanska-dopuna.jpg',
    brigadeName: '6. istočnobosanska proleterska brigada',
    description: 'Borci brigade čiji podaci nisu objavljeni u knjizi „Borbeni put Šeste proleterske brigade“ (1977), prikupljeni do 1981: rođenje, kada su stupili u NOB, dužnost, sudbina; i borci kojima nije utvrđeno mesto i vreme pogibije (str. 676 i dalje)'
  },
  {
    id: 'borci-sutjeske-10-hercegovacka',
    title: 'Borci Sutjeske — borci brigade na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-10-hercegovacka.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-10-hercegovacka.jpg',
    brigadeName: '10. hercegovačka brigada',
    description: 'Prozivka boraca sa Sutjeske: svi borci brigade u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: 'borci-sutjeske-7-banijska',
    title: 'Borci Sutjeske — borci brigade na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-7-banijska.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-7-banijska.jpg',
    brigadeName: '7. banijska brigada „Vasilj Gaćeša“',
    description: 'Prozivka boraca sa Sutjeske: svi borci brigade u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: '7-banijska-poginuli',
    title: 'Sedma banijska brigada — spisak poginulih i umrlih',
    author: 'Ljuban Đurić',
    pdfPath: '/pdfs/7-banijska-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/7-banijska-poginuli.jpg',
    brigadeName: '7. banijska brigada „Vasilj Gaćeša“',
    description: 'Nepotpun spisak poginulih u ratu i umrlih pripadnika brigade: rođenje, narodnost, zanimanje, kada su stupili u NOVJ, bataljon, gde i kada su pali (str. 394–462)'
  },
  {
    id: 'borci-sutjeske-8-banijska',
    title: 'Borci Sutjeske — borci brigade na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-8-banijska.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-8-banijska.jpg',
    brigadeName: '8. banijska brigada',
    description: 'Prozivka boraca sa Sutjeske: svi borci brigade u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: '8-banijska-poginuli',
    title: 'Osma banijska NOU brigada — pregled palih i umrlih boraca',
    author: 'Ljuban Đurić',
    pdfPath: '/pdfs/8-banijska-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/8-banijska-poginuli.jpg',
    brigadeName: '8. banijska brigada',
    description: 'Pali i umrli borci brigade od 7. septembra 1942. do 6. decembra 1944: rođenje, zanimanje, kada su stupili u brigadu, dužnost, gde i kada su pali (str. 247–312)'
  },
  {
    id: '8-banijska-kadar',
    title: 'Osma banijska NOU brigada — pregled komandnog kadra',
    author: 'Ljuban Đurić',
    pdfPath: '/pdfs/8-banijska-kadar.pdf',
    thumbnail: '/images/pdf-thumbs/8-banijska-kadar.jpg',
    brigadeName: '8. banijska brigada',
    description: 'Štab brigade, Politodel i štabovi pet bataljona, po dužnostima (str. 244–246)'
  },
  {
    id: 'borci-sutjeske-3-dalmatinska',
    title: 'Borci Sutjeske — borci brigade na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-3-dalmatinska.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-3-dalmatinska.jpg',
    brigadeName: '3. dalmatinska brigada',
    description: 'Prozivka boraca sa Sutjeske: svi borci brigade u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: '9-dalmatinska-divizija',
    title: 'Dva rođenja Devete dalmatinske divizije — spisak poginulih i nestalih',
    author: 'Obrad Egić',
    pdfPath: '/pdfs/9-dalmatinska-divizija.pdf',
    thumbnail: '/images/pdf-thumbs/9-dalmatinska-divizija.jpg',
    brigadeName: '9. dalmatinska divizija',
    description: 'Borci i rukovodioci divizije koji su poginuli i nestali u borbama od 11. februara do 15. aprila 1943, imena sa očevim imenom (str. 121–126)'
  },
  {
    id: '3-dalmatinska-poginuli',
    title: 'Dva rođenja Devete dalmatinske divizije — spisak poginulih i nestalih',
    author: 'Obrad Egić',
    pdfPath: '/pdfs/3-dalmatinska-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/3-dalmatinska-poginuli.jpg',
    brigadeName: '3. dalmatinska brigada',
    description: 'Poginuli i nestali borci i rukovodioci 3. samostalne dalmatinske brigade od 14. aprila do 6. juna 1943, imena sa očevim imenom (str. 126–128)'
  },
  {
    id: 'borci-sutjeske-16-banijska',
    title: 'Borci Sutjeske — borci brigade na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-16-banijska.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-16-banijska.jpg',
    brigadeName: '16. banijska brigada',
    description: 'Prozivka boraca sa Sutjeske: svi borci brigade u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: '16-banijska-poginuli',
    title: 'Šesnaesta banijska narodnooslobodilačka udarna brigada',
    author: 'Ljuban P. Đurić',
    pdfPath: 'poreklo:16-banijska-poginuli',
    thumbnail: '/images/pdf-thumbs/16-banijska-poginuli.jpg',
    brigadeName: '16. banijska brigada',
    description: 'Spisak poginulih boraca i starešina brigade od 26. decembra 1942. do 30. juna 1943, s godinom i mestom rođenja i mestom pogibije (str. 201–247).'
  },
  {
    id: 'borci-sutjeske-7-krajiska',
    title: 'Borci Sutjeske — borci brigade na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-7-krajiska.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-7-krajiska.jpg',
    brigadeName: '7. krajiška brigada',
    description: 'Prozivka boraca sa Sutjeske: svi borci brigade u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: '7-krajiska-spisak',
    title: 'Sedma krajiška brigada — preživjeli i poginuli (zbornik, knj. 2)',
    author: 'Grupa autora',
    pdfPath: '/pdfs/7-krajiska-spisak.pdf',
    thumbnail: '/images/pdf-thumbs/7-krajiska-spisak.jpg',
    brigadeName: '7. krajiška brigada',
    description: 'Preživeli i poginuli borci i rukovodioci od formiranja brigade decembra 1942. do kraja rata: rođenje, narodnost, zanimanje, kada su stupili u NOB, dužnost, sudbina (str. 447 i dalje)'
  },
  {
    id: 'borci-sutjeske-15-majevicka',
    title: 'Borci Sutjeske — borci brigade na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-15-majevicka.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-15-majevicka.jpg',
    brigadeName: '15. majevička brigada',
    description: 'Prozivka boraca sa Sutjeske: svi borci brigade u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: '15-majevicka-spisak',
    title: 'Petnaesta majevička brigada — spisak boraca',
    author: 'Grupa autora',
    pdfPath: '/pdfs/15-majevicka-spisak.pdf',
    thumbnail: '/images/pdf-thumbs/15-majevicka-spisak.jpg',
    brigadeName: '15. majevička brigada',
    description: 'Narodni heroji brigade i spisak svih njenih boraca: godina i mesto rođenja, narodnost, zanimanje, kada su stupili u NOB i došli u brigadu, sudbina (str. 484–557)'
  },
  {
    id: 'borci-sutjeske-prva-proleterska',
    title: 'Borci Sutjeske — borci brigade na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-prva-proleterska.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-prva-proleterska.jpg',
    brigadeName: 'Prva proleterska narodnooslobodilačka udarna brigada',
    description: 'Prozivka boraca sa Sutjeske: svi borci brigade u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: 'prva-proleterska-stroj-u-rudom',
    title: 'Prva proleterska brigada — borci brigade na dan njenog osnivanja (stroj u Rudom)',
    author: 'Miloš Vuksanović',
    pdfPath: '/pdfs/prva-proleterska-stroj-u-rudom.pdf',
    thumbnail: '/images/pdf-thumbs/prva-proleterska-stroj-u-rudom.jpg',
    brigadeName: 'Prva proleterska narodnooslobodilačka udarna brigada',
    description: 'Borci koji su 21. decembra 1941. stajali u stroju u Rudom, po štabovima, bataljonima i četama: rođenje, zanimanje, dužnost i šta je s kim bilo u ratu (str. 433–492). Zvezdica uz ime označava borca koji je poginuo u ratu.'
  },
  {
    id: 'beogradski-bataljon',
    title: 'Beogradski bataljon Prve proleterske brigade 1941–1945. — spisak boraca',
    author: 'Grupa autora',
    pdfPath: '/pdfs/beogradski-bataljon.pdf',
    thumbnail: '/images/pdf-thumbs/beogradski-bataljon.jpg',
    brigadeName: 'Prva proleterska narodnooslobodilačka udarna brigada',
    description: 'Svi borci Beogradskog bataljona od prvih dana ustanka do 1. marta 1945, kada je postao 3. bataljon Prve proleterske, po tome kada su došli u bataljon: zanimanje, rođenje, članstvo u KPJ i SKOJ-u, šta je s kim bilo u ratu'
  },
  {
    id: 'dalmatinci-prva-proleterska',
    title: 'Dalmatinci u Prvoj proleterskoj — popis boraca',
    author: 'Tomislav Jelić, Vitomir Pirak',
    pdfPath: '/pdfs/dalmatinci-prva-proleterska.pdf',
    thumbnail: '/images/pdf-thumbs/dalmatinci-prva-proleterska.jpg',
    brigadeName: 'Prva proleterska narodnooslobodilačka udarna brigada',
    description: 'Borci Prve proleterske brigade iz Dalmacije, s biografijom svakog: rođenje, zanimanje, put u NOB i u brigadu, borbe, sudbina; i dodatni spisak onih za koje autori nisu prikupili podatke (str. 467–754)'
  },
  {
    id: 'crnogorski-bataljon',
    title: 'Prvi crnogorski bataljon Prve proleterske NOU brigade — spiskovi boraca koji su stupili u bataljon 1942–1945',
    author: 'Zbornik sjećanja',
    pdfPath: '/pdfs/crnogorski-bataljon.pdf',
    thumbnail: '/images/pdf-thumbs/crnogorski-bataljon.jpg',
    brigadeName: 'Prva proleterska narodnooslobodilačka udarna brigada',
    description: 'Borci koji su u Prvi crnogorski bataljon Prve proleterske stupili 1942, 1943, 1944. i 1945. i borci bez potpunih podataka: rođenje, zanimanje, kada su stupili u NOB, sudbina; ćirilica (str. 713–795)'
  },
  {
    id: 'rudarska-ceta',
    title: 'Rudarska četa — spisak boraca u Rudom 21. XII 1941.',
    author: 'Branislav Božović',
    pdfPath: '/pdfs/rudarska-ceta.pdf',
    thumbnail: '/images/pdf-thumbs/rudarska-ceta.jpg',
    brigadeName: 'Prva proleterska narodnooslobodilačka udarna brigada',
    description: 'Borci Rudarske čete (rudari Trepče i Kopaonika) kada je ušla u Prvu proletersku u Rudom 21. decembra 1941, s biografijom svakog (str. 426–430)'
  },
  {
    id: 'prva-proleterska-dopunski',
    title: 'Prva proleterska brigada, knjiga 4 — dopunski spisak pripadnika',
    author: 'Grupa autora',
    pdfPath: '/pdfs/prva-proleterska-dopunski.pdf',
    thumbnail: '/images/pdf-thumbs/prva-proleterska-dopunski.jpg',
    brigadeName: 'Prva proleterska narodnooslobodilačka udarna brigada',
    description: 'Pripadnici brigade koje je redakcija pronašla posle spiska u prve tri knjige, s podacima o svakom (str. 1065–1071)'
  },
  {
    id: 'prva-proleterska-garibaldi',
    title: 'Prva proleterska brigada, knjiga 4 — spisak pripadnika bataljona »Garibaldi«',
    author: 'Grupa autora',
    pdfPath: '/pdfs/prva-proleterska-garibaldi.pdf',
    thumbnail: '/images/pdf-thumbs/prva-proleterska-garibaldi.jpg',
    brigadeName: 'Prva proleterska narodnooslobodilačka udarna brigada',
    description: 'Italijanski vojnici koji su posle kapitulacije Italije prišli partizanima, sa štabom bataljona, samo imena i dužnosti (str. 1072–1082)'
  },
  {
    id: 'borci-sutjeske-druga-proleterska',
    title: 'Borci Sutjeske — borci brigade na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-druga-proleterska.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-druga-proleterska.jpg',
    brigadeName: 'Druga proleterska brigada',
    description: 'Prozivka boraca sa Sutjeske: svi borci brigade u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: 'borci-sutjeske-treca-proleterska',
    title: 'Borci Sutjeske — borci brigade na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-treca-proleterska.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-treca-proleterska.jpg',
    brigadeName: 'Treća proleterska (sandžačka) brigada',
    description: 'Prozivka boraca sa Sutjeske: svi borci brigade u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: 'borci-sutjeske-3-krajiska',
    title: 'Borci Sutjeske — borci brigade na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-3-krajiska.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-3-krajiska.jpg',
    brigadeName: '3. krajiška proleterska udarna brigada',
    description: 'Prozivka boraca sa Sutjeske: svi borci brigade u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: 'borci-sutjeske-1-dalmatinska',
    title: 'Borci Sutjeske — borci brigade na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-1-dalmatinska.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-1-dalmatinska.jpg',
    brigadeName: '1. dalmatinska proleterska brigada',
    description: 'Prozivka boraca sa Sutjeske: svi borci brigade u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: 'borci-sutjeske-2-dalmatinska',
    title: 'Borci Sutjeske — borci brigade na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-2-dalmatinska.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-2-dalmatinska.jpg',
    brigadeName: '2. dalmatinska proleterska udarna brigada',
    description: 'Prozivka boraca sa Sutjeske: svi borci brigade u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: '12-dalmatinska',
    title: 'Dvanaesta dalmatinska udarna brigada (Prva otočka) — spisak poginulih',
    author: 'Nikola Anić',
    pdfPath: '/pdfs/12-dalmatinska.pdf',
    thumbnail: '/images/pdf-thumbs/12-dalmatinska.jpg',
    brigadeName: '12. dalmatinska (1. otočka) brigada',
    description: 'Spisak poginulih boraca i rukovodilaca brigade, po borbama, od Sućurja, 22. septembra 1943, do Ilirske Bistrice, 6. maja 1945. (str. 353–366 knjige), i pregled rukovodećeg kadra štaba brigade i štabova bataljona, s vremenom kad je ko bio na dužnosti (str. 339–342)'
  },
  {
    id: '3-makedonska',
    title: 'Treća makedonska brigada — spisak poginulih boraca',
    author: 'Kiril Mihailovski Grujica',
    pdfPath: '/pdfs/3-makedonska.pdf',
    thumbnail: '/images/pdf-thumbs/3-makedonska.jpg',
    brigadeName: '3. makedonska brigada',
    description: 'Spisak poginulih boraca brigade: odakle su, godina rođenja, gde su i kada pali (str. 359–368 knjige)'
  },
  {
    id: '18-hrvatska',
    title: 'Osamnaesta hrvatska istočnobosanska brigada — spisak boraca',
    author: 'Grupa autora',
    pdfPath: '/pdfs/18-hrvatska.pdf',
    thumbnail: '/images/pdf-thumbs/18-hrvatska.jpg',
    brigadeName: '18. hrvatska istočnobosanska brigada',
    description: 'Spisak boraca brigade, preživelih i poginulih: godina i mesto rođenja, narodnost, zanimanje, kada su stupili u brigadu, dužnost, sudbina (str. 582–696 knjige)'
  },
  {
    id: '18-hrvatska-starjesine',
    title: 'Osamnaesta hrvatska istočnobosanska brigada — spisak starješinskog sastava',
    author: 'Grupa autora',
    pdfPath: '/pdfs/18-hrvatska-starjesine.pdf',
    thumbnail: '/images/pdf-thumbs/18-hrvatska-starjesine.jpg',
    brigadeName: '18. hrvatska istočnobosanska brigada',
    description: 'Starešine štaba brigade, bataljona i četa i prištapskih jedinica, po dužnostima, samo imena (str. 573–581 knjige)'
  },
  {
    id: '11-dalmatinska',
    title: 'Jedanaesta dalmatinska udarna brigada — popis boraca',
    author: 'Milan Rako, Slavko Družijanić',
    pdfPath: '/pdfs/11-dalmatinska.pdf',
    thumbnail: '/images/pdf-thumbs/11-dalmatinska.jpg',
    brigadeName: '11. dalmatinska brigada',
    description: 'Popis boraca brigade: poginuli, nestali i preživeli (na dan 15. maja 1945): dužnost, rođenje, zanimanje, kada su stupili u NOB, sudbina (str. 479–600 knjige)'
  },
  {
    id: 'zene-11-dalmatinska',
    title: 'Žene Hrvatske u narodnooslobodilačkoj borbi — žene borci XI. dalmatinske brigade',
    author: 'Zbornik',
    pdfPath: '/pdfs/zene-11-dalmatinska.pdf',
    thumbnail: '/images/pdf-thumbs/zene-11-dalmatinska.jpg',
    brigadeName: '11. dalmatinska brigada',
    description: 'Spisak žena boraca brigade iz 1944–1945 (dokument 376): datum i mesto rođenja, dužnost i čin, kada su stupile u NOV, odlikovanja i mišljenje štaba o svakoj'
  },
  {
    id: '11-dalmatinska-stabovi',
    title: 'Jedanaesta dalmatinska udarna brigada — pregled štabova i komandi',
    author: 'Milan Rako, Slavko Družijanić',
    pdfPath: '/pdfs/11-dalmatinska-stabovi.pdf',
    thumbnail: '/images/pdf-thumbs/11-dalmatinska-stabovi.jpg',
    brigadeName: '11. dalmatinska brigada',
    description: 'Starešine štaba brigade s vremenom kad je ko bio na dužnosti, prištapskih četa, previjališta i podoficirskog kursa, štabova bataljona i komandi četa, po dužnostima (str. 611–624)'
  },
  {
    id: '12-krajiska-poginuli',
    title: 'Dvanaesta krajiška NOU brigada — spisak poginulih',
    author: 'Joco Marjanović, Mile Kukolj, Milutin Vujović, Boro Gaćeša, Rade Ranilović',
    pdfPath: '/pdfs/12-krajiska-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/12-krajiska-poginuli.jpg',
    brigadeName: '12. krajiška brigada',
    description: 'Poginuli borci i rukovodioci brigade: dužnost, godina i mesto rođenja, gde su i kada pali'
  },
  {
    id: '12-krajiska-prezivjeli',
    title: 'Dvanaesta krajiška NOU brigada — spisak preživjelih',
    author: 'Joco Marjanović, Mile Kukolj, Milutin Vujović, Boro Gaćeša, Rade Ranilović',
    pdfPath: '/pdfs/12-krajiska-prezivjeli.pdf',
    thumbnail: '/images/pdf-thumbs/12-krajiska-prezivjeli.jpg',
    brigadeName: '12. krajiška brigada',
    description: 'Preživeli borci i rukovodioci brigade: godina i mesto rođenja'
  },
  {
    id: '17-srpska',
    title: 'Sedamnaesta srpska brigada — spisak boraca',
    author: 'Predrag Milenković',
    pdfPath: '/pdfs/17-srpska.pdf',
    thumbnail: '/images/pdf-thumbs/17-srpska.jpg',
    brigadeName: '17. srpska brigada',
    description: 'Spisak boraca brigade koji su preživeli rat i spisak poginulih boraca: rođenje, kada su stupili u brigadu, dužnost, gde su i kada pali (str. 317–373 knjige)'
  },
  {
    id: '14-srednjobosanska',
    title: '14. srednjobosanska NOU brigada — spisak poginulih i preživjelih',
    author: 'Stevo Samardžija',
    pdfPath: '/pdfs/14-srednjobosanska.pdf',
    thumbnail: '/images/pdf-thumbs/14-srednjobosanska.jpg',
    brigadeName: '14. srednjobosanska brigada',
    description: 'Spisak poginulih, umrlih i nestalih boraca i rukovodilaca brigade, i spisak boraca koji su preživeli rat, po opštinama (str. 393–458 knjige)'
  },
  {
    id: '3-vojvodjanska',
    title: 'Treća vojvođanska NOU brigada — spiskovi boraca i starešina',
    author: 'Radovan Panić',
    pdfPath: '/pdfs/3-vojvodjanska.pdf',
    thumbnail: '/images/pdf-thumbs/3-vojvodjanska.jpg',
    brigadeName: '3. vojvođanska brigada',
    description: 'Spiskovi boraca i starešina brigade: poginuli, oni čija je sudbina ostala neutvrđena, i preživeli (str. 479 i dalje)'
  },
  {
    id: 'kalnicki-odred',
    title: 'Kalnički partizanski odred — spisak boraca',
    author: 'Žarko Milićević',
    pdfPath: '/pdfs/kalnicki-odred.pdf',
    thumbnail: '/images/pdf-thumbs/kalnicki-odred.jpg',
    brigadeName: 'Kalnički partizanski odred',
    description: 'Spisak boraca Kalničkoga partizanskog odreda, poginulih i preživelih (str. 311 i dalje)'
  },
  {
    id: 'kalnicki-odred-kadar',
    title: 'Kalnički partizanski odred — rukovodioci',
    author: 'Žarko Milićević',
    pdfPath: '/pdfs/kalnicki-odred-kadar.pdf',
    thumbnail: '/images/pdf-thumbs/kalnicki-odred-kadar.jpg',
    brigadeName: 'Kalnički partizanski odred',
    description: 'Rukovodioci prvih oružanih grupa i formacija na Kalniku 1941–1942, štaba odreda, njegovih bataljona, četa i vodova, s vremenom kad je ko bio na dužnosti (str. 282–303, 305)'
  },
  {
    id: 'posavsko-trebavski-odred',
    title: 'Posavsko-trebavski odred — spisak boraca',
    author: 'Esad Tihić',
    pdfPath: '/pdfs/posavsko-trebavski-odred.pdf',
    thumbnail: '/images/pdf-thumbs/posavsko-trebavski-odred.jpg',
    brigadeName: 'Posavsko-trebavski partizanski odred',
    description: 'Spisak boraca odreda po opštinama iz kojih su došli (str. 313 i dalje)'
  },
  {
    id: '8-kordunaska-divizija',
    title: 'Osma kordunaška udarna divizija — popis palih boraca',
    author: 'Historijski arhiv u Karlovcu (Zbornik, knj. 9)',
    pdfPath: '/pdfs/8-kordunaska-divizija.pdf',
    thumbnail: '/images/pdf-thumbs/8-kordunaska-divizija.jpg',
    brigadeName: '8. kordunaška divizija',
    description: 'Popis palih boraca Osme divizije, po prezimenu, s brigadom u kojoj su bili (str. 806 i dalje)'
  },
  {
    id: '8-kordunaska-divizija-kadar',
    title: 'Osma kordunaška udarna divizija — pregled komandnog kadra',
    author: 'Ignjatije Perić',
    pdfPath: '/pdfs/8-kordunaska-divizija-kadar.pdf',
    thumbnail: '/images/pdf-thumbs/8-kordunaska-divizija-kadar.jpg',
    brigadeName: '8. kordunaška divizija',
    description: 'Komandanti, politički komesari i načelnici štaba divizije, njenih brigada i bataljona, s vremenom na dužnosti i šta je s kim bilo (str. 762–775)'
  },
  {
    id: 'cankarjeva',
    title: 'Cankarjeva brigada — seznam cankarjevcev, padli',
    author: 'Lado Ambrožič-Novljan',
    pdfPath: '/pdfs/cankarjeva.pdf',
    thumbnail: '/images/pdf-thumbs/cankarjeva.jpg',
    brigadeName: 'Cankarjeva brigada',
    description: 'Spisak boraca brigade koji su preživeli rat (str. 815 i dalje) i spisak njenih poginulih (str. 847 i dalje)'
  },
  {
    id: 'cankarjeva-kader',
    title: 'Cankarjeva brigada — poveljniški kader',
    author: 'Lado Ambrožič-Novljan',
    pdfPath: '/pdfs/cankarjeva-kader.pdf',
    thumbnail: '/images/pdf-thumbs/cankarjeva-kader.jpg',
    brigadeName: 'Cankarjeva brigada',
    description: 'Komandanti, politički komesari, njihovi zamenici i načelnici štaba brigade i komandanti i komesari bataljona, s vremenom na dužnosti (str. 810–814)'
  },
  {
    id: 'gubceva',
    title: 'Gubčeva brigada — seznam gubčevcev, padli',
    author: 'Lado Ambrožič-Novljan',
    pdfPath: '/pdfs/gubceva.pdf',
    thumbnail: '/images/pdf-thumbs/gubceva.jpg',
    brigadeName: 'Gubčeva brigada',
    description: 'Spisak boraca brigade koji su preživeli rat (str. 979 i dalje) i spisak njenih poginulih (str. 1016 i dalje)'
  },
  {
    id: 'gubceva-kader',
    title: 'Gubčeva brigada — poveljniški kader',
    author: 'Lado Ambrožič-Novljan',
    pdfPath: '/pdfs/gubceva-kader.pdf',
    thumbnail: '/images/pdf-thumbs/gubceva-kader.jpg',
    brigadeName: 'Gubčeva brigada',
    description: 'Komandanti, politički komesari, njihovi zamenici i načelnici štaba brigade i komandanti i komesari bataljona, s vremenom na dužnosti (str. 975–978)'
  },
  {
    id: 'dvanajsta',
    title: 'Dvanajsta brigada — seznam padlih, seznam borcev XII. SNOUB',
    author: 'Lado Ambrožič-Novljan',
    pdfPath: '/pdfs/dvanajsta.pdf',
    thumbnail: '/images/pdf-thumbs/dvanajsta.jpg',
    brigadeName: '12. slovenačka brigada',
    description: 'Spisak poginulih boraca brigade i spisak onih koji su preživeli rat, na kraju knjige'
  },
  {
    id: 'dvanajsta-kader',
    title: 'Dvanajsta brigada — poveljniški kader',
    author: 'Lado Ambrožič-Novljan',
    pdfPath: '/pdfs/dvanajsta-kader.pdf',
    thumbnail: '/images/pdf-thumbs/dvanajsta-kader.jpg',
    brigadeName: 'Dvanajsta brigada',
    description: 'Komandanti, politički komesari, njihovi zamenici i načelnici štaba brigade i bataljona, s vremenom na dužnosti; šefovi obaveštajnog centra, intendanti, sanitetski referenti i sekretari SKOJ-a, samo imena (str. 571–574)'
  },
  {
    id: 'gradnikova',
    title: 'Gradnikova brigada — pregled borcev',
    author: 'Stanko Petelin',
    pdfPath: '/pdfs/gradnikova.pdf',
    thumbnail: '/images/pdf-thumbs/gradnikova.jpg',
    brigadeName: 'Gradnikova brigada',
    description: 'Spisak boraca poginulih u brigadi i spisak ostalih: onih koji su preživeli rat ili nisu poginuli dok su bili u njoj (str. 840 i dalje)'
  },
  {
    id: 'gradnikova-kader',
    title: 'Gradnikova brigada — poveljstvo in narodni heroji',
    author: 'Stanko Petelin',
    pdfPath: '/pdfs/gradnikova-kader.pdf',
    thumbnail: '/images/pdf-thumbs/gradnikova-kader.jpg',
    brigadeName: 'Gradnikova brigada',
    description: 'Komandanti, politički komesari, njihovi zamenici i načelnici štaba brigade, s vremenom kad je ko bio na dužnosti, i kratke biografije narodnih heroja brigade (str. 791–799)'
  },
  {
    id: 'zidanskova',
    title: 'Zidanškova brigada — seznam borcev',
    author: 'Mirko Fajdiga',
    pdfPath: '/pdfs/zidanskova.pdf',
    thumbnail: '/images/pdf-thumbs/zidanskova.jpg',
    brigadeName: 'Zidanškova brigada',
    description: 'Spisak boraca brigade; kod poginulih godina rođenja i pogibije (str. 731 i dalje)'
  },
  {
    id: 'zidanskova-kader',
    title: 'Zidanškova brigada — poveljniški kader',
    author: 'Mirko Fajdiga',
    pdfPath: '/pdfs/zidanskova-kader.pdf',
    thumbnail: '/images/pdf-thumbs/zidanskova-kader.jpg',
    brigadeName: 'Zidanškova brigada',
    description: 'Komandanti, politički komesari, njihovi zamenici, načelnici štaba i sekretari SKOJ-a brigade, s vremenom na dužnosti (str. 729–730)'
  },
  {
    id: 'skofjeloski-odred',
    title: 'Škofjeloški odred — seznam borcev',
    author: 'Tone Lotrič',
    pdfPath: '/pdfs/skofjeloski-odred.pdf',
    thumbnail: '/images/pdf-thumbs/skofjeloski-odred.jpg',
    brigadeName: 'Škofjeloški odred',
    description: 'Spisak boraca odreda, samo imena, kako su upisani u sačuvanoj arhivi odreda (str. 314 i dalje)'
  },
  {
    id: 'istrski-odred',
    title: 'Istrski odred — seznam borcev, padli',
    author: 'Maks Zadnik',
    pdfPath: '/pdfs/istrski-odred.pdf',
    thumbnail: '/images/pdf-thumbs/istrski-odred.jpg',
    brigadeName: 'Istarski odred',
    description: 'Spisak boraca odreda (str. 827 i dalje), bez poginulih, i spisak poginulih s kratkim podacima (str. 849 i dalje)'
  },
  {
    id: 'istrski-odred-kader',
    title: 'Istrski odred — poveljniški kader',
    author: 'Maks Zadnik',
    pdfPath: '/pdfs/istrski-odred-kader.pdf',
    thumbnail: '/images/pdf-thumbs/istrski-odred-kader.jpg',
    brigadeName: 'Istrski odred',
    description: 'Komandanti, politički komesari, njihovi zamenici i načelnici štaba odreda, njegovih bataljona i četa, s vremenom na dužnosti (str. 821–826)'
  },
  {
    id: 'zapadnodolenjski-odred',
    title: 'Zapadnodolenjski odred — seznam odredovcev, padli',
    author: 'Velimir Kraševec',
    pdfPath: '/pdfs/zapadnodolenjski-odred.pdf',
    thumbnail: '/images/pdf-thumbs/zapadnodolenjski-odred.jpg',
    brigadeName: 'Zapadnodolenjski odred',
    description: 'Spisak boraca odreda (str. 333 i dalje) i spisak njegovih poginulih (str. 340 i dalje)'
  },
  {
    id: 'braciceva',
    title: 'Bračičeva brigada, II. del — padli borci, borci, ki so vojno preživeli',
    author: 'Mirko Fajdiga',
    pdfPath: '/pdfs/braciceva.pdf',
    thumbnail: '/images/pdf-thumbs/braciceva.jpg',
    brigadeName: 'Bračičeva brigada',
    description: 'Spisak poginulih boraca brigade (str. 722 i dalje) i onih koji su preživeli rat (str. 746 i dalje)'
  },
  {
    id: 'tomsiceva-1',
    title: 'Tomšičeva brigada, 1. knjiga — borci udarne grupe, udarnih patrulj in čete ter 1. proletarskega bataljona',
    author: 'Franci Strle',
    pdfPath: '/pdfs/tomsiceva-1.pdf',
    thumbnail: '/images/pdf-thumbs/tomsiceva-1.jpg',
    brigadeName: 'Tomšičeva brigada',
    description: 'Spiskovi boraca jedinica iz kojih je brigada nastala: udarne grupe 3. bataljona Ljube Šercera, Dakijeve leteće udarne patrole, Proleterske udarne patrole i čete i 1. slovenačkog proleterskog udarnog bataljona Toneta Tomšiča (1. knjiga, str. 535 i dalje)'
  },
  {
    id: 'tomsiceva-2',
    title: 'Tomšičeva brigada, 2. knjiga — seznam borcev 1942—1943',
    author: 'Franci Strle',
    pdfPath: '/pdfs/tomsiceva-2.pdf',
    thumbnail: '/images/pdf-thumbs/tomsiceva-2.jpg',
    brigadeName: 'Tomšičeva brigada',
    description: 'Spisak boraca brigade od 16. jula 1942. do 13. jula 1943. (2. knjiga, str. 847 i dalje)'
  },
  {
    id: 'tomsiceva-3',
    title: 'Tomšičeva brigada, 3. knjiga — borci 1942—1943, izpuščeni iz 2. knjige',
    author: 'Franci Strle',
    pdfPath: '/pdfs/tomsiceva-3.pdf',
    thumbnail: '/images/pdf-thumbs/tomsiceva-3.jpg',
    brigadeName: 'Tomšičeva brigada',
    description: 'Borci brigade od 16. jula 1942. do 13. jula 1943. koji su izostali iz spiska 2. knjige ili su se naknadno javili (3. knjiga, str. 647 i dalje)'
  },
  {
    id: 'tomsiceva-4',
    title: 'Tomšičeva brigada, 4. knjiga — seznama borcev 1943—1945',
    author: 'Franci Strle',
    pdfPath: '/pdfs/tomsiceva-4.pdf',
    thumbnail: '/images/pdf-thumbs/tomsiceva-4.jpg',
    brigadeName: 'Tomšičeva brigada',
    description: 'Spiskovi boraca brigade od 13. jula 1943. do 1. aprila 1944. i od 1. aprila 1944. do 15. maja 1945. (4. knjiga, str. 576 i dalje)'
  },
  {
    id: '1-slovenska-artilerijska',
    title: 'Prva slovenska artilerijska brigada',
    author: 'Borivoj Lah – Boris',
    pdfPath: '/pdfs/1-slovenska-artilerijska.pdf',
    thumbnail: '/images/pdf-thumbs/1-slovenska-artilerijska.jpg',
    brigadeName: '1. slovenačka artiljerijska brigada',
    description: 'Spisak starešina, spisak artiljeraca i spisak poginulih (str. 388 i dalje)'
  },
  {
    id: 'artilerija-9-korpusa',
    title: 'Artilerija 9. korpusa',
    author: 'Borivoj Lah – Boris',
    pdfPath: '/pdfs/artilerija-9-korpusa.pdf',
    thumbnail: '/images/pdf-thumbs/artilerija-9-korpusa.jpg',
    brigadeName: 'Artiljerija 9. korpusa',
    description: 'Spisak boraca artiljerije, spisak poginulih i spisak starešina (str. 316 i dalje)'
  },
  {
    id: '19-srpska',
    title: 'Devetnaesta srpska brigada — poginuli i preživeli',
    author: 'Predrag Pejčić',
    pdfPath: '/pdfs/19-srpska.pdf',
    thumbnail: '/images/pdf-thumbs/19-srpska.jpg',
    brigadeName: '19. srpska brigada',
    description: 'Poginuli, nestali i umrli po jedinicama i borci koji su preživeli rat: rođenje, dužnost, kada i gde su pali (str. 411–612)'
  },
  {
    id: '22-srpska',
    title: '22. srpska kosmajska brigada — poginuli i preživeli borci',
    author: 'Milorad Gončin',
    pdfPath: '/pdfs/22-srpska.pdf',
    thumbnail: '/images/pdf-thumbs/22-srpska.jpg',
    brigadeName: '22. srpska kosmajska brigada',
    description: 'Poginuli i preživeli borci i starešine brigade: rođenje, kada su stupili u brigadu, dužnost, gde su pali (str. 317–399)'
  },
  {
    id: '12-vojvodjanska',
    title: '12. vojvođanska udarna brigada — spisak boraca i poginulih',
    author: 'Branislav Popov Miša',
    pdfPath: '/pdfs/12-vojvodjanska.pdf',
    thumbnail: '/images/pdf-thumbs/12-vojvodjanska.jpg',
    brigadeName: '12. vojvođanska brigada',
    description: 'Spisak boraca po mestima u kojima su živeli pre stupanja u brigadu i spisak poginulih: odakle su, godina rođenja, gde su pali (str. 207–258)'
  },
  {
    id: '4-vojvodjanska',
    title: 'Četvrta vojvođanska brigada — pripadnici i poginuli',
    author: 'Špiro Lagator',
    pdfPath: '/pdfs/4-vojvodjanska.pdf',
    thumbnail: '/images/pdf-thumbs/4-vojvodjanska.jpg',
    brigadeName: '4. vojvođanska brigada',
    description: 'Spisak pripadnika brigade na dan 7. oktobra 1943. i spisak poginulih i umrlih do 1. 3. 1946: rođenje, zanimanje, dužnost, gde su pali (str. 281–334)'
  },
  {
    id: '1-kosovsko-metohijska',
    title: 'Prva kosovsko-metohijska brigada — spiskovi boraca',
    author: 'Milutin Milković',
    pdfPath: '/pdfs/1-kosovsko-metohijska.pdf',
    thumbnail: '/images/pdf-thumbs/1-kosovsko-metohijska.jpg',
    brigadeName: '1. kosovsko-metohijska brigada',
    description: 'Spiskovi boraca: kosovsko-metohijski bataljoni od kojih je brigada formirana, borci koji su stupili 1944. iz Porečja i Tetova i od Junika i Dečana, poginuli i ranjeni (str. 351–383)'
  },
  {
    id: '8-vojvodjanska',
    title: 'Rovovi i mostobrani: Osma vojvođanska brigada — poginuli i nestali',
    author: 'Nikola Božić',
    pdfPath: '/pdfs/8-vojvodjanska.pdf',
    thumbnail: '/images/pdf-thumbs/8-vojvodjanska.jpg',
    brigadeName: '8. vojvođanska brigada',
    description: 'Spisak poginulih i nestalih boraca i rukovodilaca brigade: rođenje, gde su i kada pali ili nestali (str. 675–722)'
  },
  {
    id: '19-sjevernodalmatinska',
    title: 'Devetnaesta sjevernodalmatinska divizija — popis poginulih i umrlih',
    author: 'Dragutin Grgurević',
    pdfPath: '/pdfs/19-sjevernodalmatinska.pdf',
    thumbnail: '/images/pdf-thumbs/19-sjevernodalmatinska.jpg',
    brigadeName: '19. severnodalmatinska divizija',
    description: 'Popis poginulih i umrlih boraca divizije od formiranja do kraja rata: odakle su, gde su i kada pali (str. 253–299)'
  },
  {
    id: '19-sjevernodalmatinska-kadar',
    title: 'Devetnaesta sjevernodalmatinska divizija — pregled komandnog kadra i narodni heroji',
    author: 'Dragutin Grgurević',
    pdfPath: '/pdfs/19-sjevernodalmatinska-kadar.pdf',
    thumbnail: '/images/pdf-thumbs/19-sjevernodalmatinska-kadar.jpg',
    brigadeName: '19. severnodalmatinska divizija',
    description: 'Komandanti i politički komesari divizije i njenih brigada, s vremenom na dužnosti, članovi politodela 1943–1945. i narodni heroji divizije, s kratkom biografijom (str. 240–252)'
  },
  {
    id: '21-srpska',
    title: 'Druga šumadijska - 21. srpska brigada — u koloni brigade',
    author: 'Isidor Đuković',
    pdfPath: '/pdfs/21-srpska.pdf',
    thumbnail: '/images/pdf-thumbs/21-srpska.jpg',
    brigadeName: '21. srpska brigada',
    description: 'Poginuli, preživeli i drugi koji su se borili u brigadi (Druga šumadijska): roditelji, rođenje, dužnost, kada su stupili u brigadu i gde su pali (str. 387–472)'
  },
  {
    id: '14-hercegovacka',
    title: 'Četrnaesta hercegovačka omladinska NOU brigada — spisak boraca i poginulih',
    author: 'Grupa autora',
    pdfPath: '/pdfs/14-hercegovacka.pdf',
    thumbnail: '/images/pdf-thumbs/14-hercegovacka.jpg',
    brigadeName: '14. hercegovačka brigada',
    description: 'Spisak boraca koji su prošli kroz brigadu: godina i mesto rođenja; poginuli, s jedinicom i mestom pogibije (str. 243–287)'
  },
  {
    id: '14-hercegovacka-komandni-sastav',
    title: 'Četrnaesta hercegovačka omladinska NOU brigada — komandni sastav',
    author: 'Grupa autora',
    pdfPath: '/pdfs/14-hercegovacka-komandni-sastav.pdf',
    thumbnail: '/images/pdf-thumbs/14-hercegovacka-komandni-sastav.jpg',
    brigadeName: '14. hercegovačka (omladinska) brigada',
    description: 'Štab brigade, štabovi bataljona, komande četa, prateći vodovi, komandiri i politički delegati vodova i prištapske jedinice, po dužnostima, s vremenom kad je ko bio na dužnosti (str. 234–242)'
  },
  {
    id: '5-vojvodjanska',
    title: 'Peta vojvođanska brigada — spisak boraca i starešina',
    author: 'Nikola Mraović',
    pdfPath: '/pdfs/5-vojvodjanska.pdf',
    thumbnail: '/images/pdf-thumbs/5-vojvodjanska.jpg',
    brigadeName: '5. vojvođanska brigada',
    description: 'Spisak boraca i starešina brigade: godina i mesto rođenja, zanimanje, dužnost u brigadi, gde su pali ili nestali (str. 429–584)'
  },
  {
    id: '6-vojvodjanska',
    title: 'Šesta vojvođanska udarna brigada — spisak poginulih',
    author: 'Živan M. Ninković',
    pdfPath: '/pdfs/6-vojvodjanska.pdf',
    thumbnail: '/images/pdf-thumbs/6-vojvodjanska.jpg',
    brigadeName: '6. vojvođanska brigada',
    description: 'Spisak poginulih boraca i rukovodilaca: godina i mesto rođenja, datum i mesto pogibije, gde su sahranjeni (str. 175–199)'
  },
  {
    id: '6-vojvodjanska-stabovi',
    title: 'Šesta vojvođanska udarna brigada — spisak štabova i komandi',
    author: 'Živan M. Ninković',
    pdfPath: '/pdfs/6-vojvodjanska-stabovi.pdf',
    thumbnail: '/images/pdf-thumbs/6-vojvodjanska-stabovi.jpg',
    brigadeName: '6. vojvođanska brigada',
    description: 'Članovi štaba brigade i štabova njenih bataljona i komandi četa, po dužnostima, samo imena (str. 171–174)'
  },
  {
    id: '13-vojvodjanska',
    title: 'Kako do brigade — spisak pripadnika XIII vojvođanske brigade',
    author: 'Đorđe Momčilović',
    pdfPath: '/pdfs/13-vojvodjanska.pdf',
    thumbnail: '/images/pdf-thumbs/13-vojvodjanska.jpg',
    brigadeName: '13. vojvođanska brigada',
    description: 'Spisak pripadnika brigade: imena, ponegde nadimak ili mesto; autor napominje da spisak nije potpun (str. 771–793)'
  },
  {
    id: '7-srpska',
    title: 'Sedma srpska brigada — spisak boraca i poginulih',
    author: 'Đura Zlatković, Miloš D. Bakić',
    pdfPath: '/pdfs/7-srpska.pdf',
    thumbnail: '/images/pdf-thumbs/7-srpska.jpg',
    brigadeName: '7. srpska brigada',
    description: 'Spisak boraca početkom maja 1944. po selima i spisak poginulih, umrlih i nestalih: rođenje, kada su stupili u brigadu, gde su pali (str. 459–501)'
  },
  {
    id: '15-srpska',
    title: 'Petnaesta srpska NO brigada — spiskovi boraca, poginulih i ranjenih',
    author: 'Vojislav Nikčević',
    pdfPath: '/pdfs/15-srpska.pdf',
    thumbnail: '/images/pdf-thumbs/15-srpska.jpg',
    brigadeName: '15. srpska brigada',
    description: 'Spisak boraca i rukovodilaca brigade, spisak poginulih i spisak ranjenih: rođenje, dužnost, kada i gde su pali ili ranjeni (str. 155–173)'
  },
  {
    id: '8-srpska',
    title: '8. srpska brigada — Nezaboravnik (spisak poginulih)',
    author: 'Petar Damjanov',
    pdfPath: '/pdfs/8-srpska.pdf',
    thumbnail: '/images/pdf-thumbs/8-srpska.jpg',
    brigadeName: '8. srpska brigada',
    description: '„Nezaboravnik“, spisak poginulih boraca brigade: rođenje, datum i mesto pogibije (str. 265–297)'
  },
  {
    id: '10-srpska',
    title: 'Deseta srpska NOU brigada — spisak poginulih',
    author: 'Radovan Timotijević',
    pdfPath: '/pdfs/10-srpska.pdf',
    thumbnail: '/images/pdf-thumbs/10-srpska.jpg',
    brigadeName: '10. srpska brigada',
    description: 'Spisak poginulih boraca i rukovodilaca: rođenje, kada su stupili u brigadu, dužnost, gde su pali i sahranjeni (str. 488–541)'
  },
  {
    id: '23-srpska',
    title: '23. srpska brigada — pregled poginulih i umrlih',
    author: 'Dragoljub Ž. Mirčetić Duško',
    pdfPath: '/pdfs/23-srpska.pdf',
    thumbnail: '/images/pdf-thumbs/23-srpska.jpg',
    brigadeName: '23. srpska brigada',
    description: 'Pregled poginulih i umrlih boraca i rukovodilaca: godina i mesto rođenja, zanimanje, kada su stupili u NOVJ, jedinica, gde su pali i sahranjeni (str. 352–388)'
  },
  {
    id: '12-srpska',
    title: 'Dvanaesta srpska NOU brigada — pregled poginulih i umrlih',
    author: 'Dragoljub Ž. Mirčetić',
    pdfPath: '/pdfs/12-srpska.pdf',
    thumbnail: '/images/pdf-thumbs/12-srpska.jpg',
    brigadeName: '12. srpska brigada',
    description: 'Pregled poginulih i umrlih boraca i rukovodilaca: godina i mesto rođenja, zanimanje, kada su stupili u NOVJ, jedinica, gde su pali i sahranjeni (str. 355–400)'
  },
  {
    id: '20-srpska',
    title: 'Dvadeseta srpska brigada — pregled poginulih i umrlih',
    author: 'Dragoljub Mirčetić Duško',
    pdfPath: '/pdfs/20-srpska.pdf',
    thumbnail: '/images/pdf-thumbs/20-srpska.jpg',
    brigadeName: '20. srpska brigada',
    description: 'Pregled poginulih i umrlih boraca i rukovodilaca: godina i mesto rođenja, zanimanje, kada su stupili u NOVJ, jedinica, gde su pali i sahranjeni (str. 321–385)'
  },
  {
    id: '1-konjicka',
    title: '1. konjička brigada — pali borci i ratni spisak',
    author: 'Milorad Gončin',
    pdfPath: '/pdfs/1-konjicka.pdf',
    thumbnail: '/images/pdf-thumbs/1-konjicka.jpg',
    brigadeName: '1. konjička brigada',
    description: 'Spisak palih boraca i rukovodilaca (rođenje, gde su pali) i ratni spisak starešina i boraca brigade, samo imena (str. 317–327)'
  },
  {
    id: 'toplicki-odred',
    title: 'Toplički NOP odred — borci na dan formiranja, poginuli i umrli, narodni heroji',
    author: 'Dragoljub Dinić Mića',
    pdfPath: '/pdfs/toplicki-odred.pdf',
    thumbnail: '/images/pdf-thumbs/toplicki-odred.jpg',
    brigadeName: 'Toplički NOP odred',
    description: 'Borci odreda na dan formiranja, spisak poginulih i umrlih boraca i rukovodilaca i narodni heroji koji su se borili u odredu, sa fotografijama (str. 302–344)'
  },
  {
    id: 'karlovacka',
    title: 'Karlovačka udarna brigada — borci na dan formiranja i poginuli',
    author: 'Josip Lulik Pepo, Đuro Zatezalo',
    pdfPath: '/pdfs/karlovacka.pdf',
    thumbnail: '/images/pdf-thumbs/karlovacka.jpg',
    brigadeName: 'Karlovačka udarna brigada',
    description: 'Popis boraca i rukovodilaca brigade na dan formiranja u Hrašću 5. marta 1944. i popis poginulih boraca i rukovodilaca (str. 379–414)'
  },
  {
    id: 'karlovacka-kadar',
    title: 'Karlovačka udarna brigada — pregled komandnog kadra',
    author: 'Josip Lulik Pepo, Đuro Zatezalo',
    pdfPath: '/pdfs/karlovacka-kadar.pdf',
    thumbnail: '/images/pdf-thumbs/karlovacka-kadar.jpg',
    brigadeName: 'Karlovačka udarna brigada',
    description: 'Štab brigade i štabovi četiri bataljona s vremenom kad je ko bio na dužnosti i šta je s kim bilo, komandiri, komesari i delegati četa i vodova, prištapske čete i vodovi, pozadina (str. 371–378)'
  },
  {
    id: '14-primorsko-goranska',
    title: '14. primorsko-goranska brigada — spisak poginulih boraca',
    author: 'Vladimir-Dušan Matetić',
    pdfPath: '/pdfs/14-primorsko-goranska.pdf',
    thumbnail: '/images/pdf-thumbs/14-primorsko-goranska.jpg',
    brigadeName: '14. primorsko-goranska brigada',
    description: 'Spisak poginulih boraca brigade, s rođenjem, dužnošću i mestom pogibije (str. 227–264)'
  },
  {
    id: '22-divizija',
    title: '22. divizija — spisak poginulih boraca i rukovodilaca',
    author: 'Živojin Nikolić Brka',
    pdfPath: '/pdfs/22-divizija.pdf',
    thumbnail: '/images/pdf-thumbs/22-divizija.jpg',
    brigadeName: '22. divizija',
    description: 'Spisak poginulih boraca i rukovodilaca divizije, po brigadama: mesto rođenja, dan i mesto pogibije (str. 445–476)'
  },
  {
    id: '34-divizija',
    title: '34. udarna divizija — pregled poginulih boraca i rukovodilaca',
    author: 'Vladimir Hlaić',
    pdfPath: '/pdfs/34-divizija.pdf',
    thumbnail: '/images/pdf-thumbs/34-divizija.jpg',
    brigadeName: '34. divizija',
    description: 'Pregled poginulih boraca i rukovodilaca divizije: čin, brigada, rođenje, stupanje u NOB, mesto i dan pogibije (str. 401–432)'
  },
  {
    id: '34-divizija-kadar',
    title: '34. udarna divizija — vojno i političko-partijsko rukovodstvo',
    author: 'Vladimir Hlaić',
    pdfPath: '/pdfs/34-divizija-kadar.pdf',
    thumbnail: '/images/pdf-thumbs/34-divizija-kadar.jpg',
    brigadeName: '34. divizija',
    description: 'Starešine štaba divizije, divizijskog komiteta KPJ, političkog odeljenja, intendanture i saniteta, brigada »Franjo Ogulinac Seljo«, 16. omladinske »Joža Vlahović«, Karlovačke i Žumberačke, partizanskih odreda i samostalnih jedinica divizije, po dužnostima (str. 389–399)'
  },
  {
    id: '4-sandzacka',
    title: '4. sandžačka brigada — poginuli i ranjeni borci',
    author: 'Čedo Drulović',
    pdfPath: '/pdfs/4-sandzacka.pdf',
    thumbnail: '/images/pdf-thumbs/4-sandzacka.jpg',
    brigadeName: '4. sandžačka brigada',
    description: 'Spisak poginulih boraca i rukovodilaca (rođenje, gde su pali) i spisak ranjenih, s mestom i danom ranjavanja (str. 460–485)'
  },
  {
    id: '3-primorsko-goranska',
    title: '3. primorsko-goranska brigada — starešine, bolničari i poginuli',
    author: 'Bogdan Mamula',
    pdfPath: '/pdfs/3-primorsko-goranska.pdf',
    thumbnail: '/images/pdf-thumbs/3-primorsko-goranska.jpg',
    brigadeName: '3. primorsko-goranska brigada',
    description: 'Spisak starešina brigade i četnih bolničara, s dužnošću, i spisak poginulih pripadnika brigade, s rođenjem i mestom pogibije (str. 234–259)'
  },
  {
    id: '3-primorsko-goranska-stabovi',
    title: '3. primorsko-goranska brigada — štabovi brigade i bataljona',
    author: 'Bogdan Mamula',
    pdfPath: '/pdfs/3-primorsko-goranska-stabovi.pdf',
    thumbnail: '/images/pdf-thumbs/3-primorsko-goranska-stabovi.jpg',
    brigadeName: '3. primorsko-goranska brigada',
    description: 'Članovi štaba brigade, štabova bataljona i starešine samostalnih jedinica, po dužnostima, s vremenom na dužnosti i kako se završila (str. 227–233)'
  },
  {
    id: '13-hercegovacka',
    title: '13. hercegovačka brigada — poginuli i borci brigade',
    author: 'Mensur Seferović',
    pdfPath: '/pdfs/13-hercegovacka.pdf',
    thumbnail: '/images/pdf-thumbs/13-hercegovacka.jpg',
    brigadeName: '13. hercegovačka brigada',
    description: 'Poginuli borci i starešine brigade (rođenje, dan i mesto pogibije) i spisak boraca koji su se borili u brigadi, samo imena (str. 316–347)'
  },
  {
    id: '13-hercegovacka-starjesine',
    title: '13. hercegovačka brigada — starešinski sastav',
    author: 'Mensur Seferović',
    pdfPath: '/pdfs/13-hercegovacka-starjesine.pdf',
    thumbnail: '/images/pdf-thumbs/13-hercegovacka-starjesine.jpg',
    brigadeName: '13. hercegovačka brigada',
    description: 'Štab brigade i jedinice pri štabu, štabovi bataljona i komande četa, po dužnostima, s vremenom kad je ko bio na dužnosti (str. 305–315)'
  },
  {
    id: '12-hercegovacka',
    title: '12. hercegovačka brigada — spisak poginulih boraca i starešina',
    author: 'Osman Đikić',
    pdfPath: '/pdfs/12-hercegovacka.pdf',
    thumbnail: '/images/pdf-thumbs/12-hercegovacka.jpg',
    brigadeName: '12. hercegovačka brigada',
    description: 'Spisak poginulih boraca i starešina brigade, po opštinama: rođenje, dužnost, gde i kada su pali (str. 207–220)'
  },
  {
    id: '1-bokeljska',
    title: '1. bokeljska brigada — spisak poginulih i umrlih boraca',
    author: 'Dušan Živković',
    pdfPath: '/pdfs/1-bokeljska.pdf',
    thumbnail: '/images/pdf-thumbs/1-bokeljska.jpg',
    brigadeName: '1. bokeljska brigada',
    description: 'Spisak poginulih i umrlih boraca brigade i nestalih u borbi: bataljon, rođenje, gde i kada su pali (str. 315–321)'
  },
  {
    id: '1-bokeljska-spisak',
    title: '1. bokeljska brigada — jedinični spisak brigade',
    author: 'Dušan Živković',
    pdfPath: '/pdfs/1-bokeljska-spisak.pdf',
    thumbnail: '/images/pdf-thumbs/1-bokeljska-spisak.jpg',
    brigadeName: '1. bokeljska brigada',
    description: 'Spisak brigade od formiranja 5. oktobra 1944. do kraja rata, po jedinicama: štab, bataljoni i jedinice pri štabu, dužnost i ime svakog borca i starešine (str. 291–314). Borac prekomandovan u drugu jedinicu upisan je i u nju, pa se neki javljaju dva puta. Stranice na znaci.org nemaju tekst, samo slike: imena su pročitana sa slika.'
  },
  {
    id: '6-dalmatinska',
    title: '6. dalmatinska brigada — spisak poginulih boraca',
    author: 'Danilo Damjanović',
    pdfPath: '/pdfs/6-dalmatinska.pdf',
    thumbnail: '/images/pdf-thumbs/6-dalmatinska.jpg',
    brigadeName: '6. dalmatinska brigada',
    description: 'Spisak poginulih boraca brigade: odakle su, gde i kada su pali (str. 259–271)'
  },
  {
    id: '6-dalmatinska-kadar',
    title: '6. dalmatinska brigada — spisak komandnog kadra',
    author: 'Danilo Damjanović',
    pdfPath: '/pdfs/6-dalmatinska-kadar.pdf',
    thumbnail: '/images/pdf-thumbs/6-dalmatinska-kadar.jpg',
    brigadeName: '6. dalmatinska brigada',
    description: 'Komandanti, komesari, njihovi zamenici, načelnici i ostale starešine štaba brigade i štabova bataljona, po dužnostima, samo imena (str. 257–258)'
  },
  {
    id: 'osjecka',
    title: 'Osječka udarna brigada — poginuli, umrli i preživeli borci',
    author: 'Zdravko B. Cvetković',
    pdfPath: '/pdfs/osjecka.pdf',
    thumbnail: '/images/pdf-thumbs/osjecka.jpg',
    brigadeName: 'Osječka udarna brigada',
    description: 'Spisak poginulih i umrlih boraca brigade i spisak preživelih boraca, po opštinama rođenja (str. 207–254)'
  },
  {
    id: 'osjecka-rukovodioci',
    title: 'Osječka udarna brigada — spisak rukovodilaca',
    author: 'Zdravko B. Cvetković',
    pdfPath: '/pdfs/osjecka-rukovodioci.pdf',
    thumbnail: '/images/pdf-thumbs/osjecka-rukovodioci.jpg',
    brigadeName: 'Osječka udarna brigada',
    description: 'Komandanti, komesari i načelnici štaba brigade, komandanti i komesari bataljona, komandiri i komesari četa, samo imena (str. 203–206)'
  },
  {
    id: 'osjecka-zene',
    title: 'Žene Hrvatske u narodnooslobodilačkoj borbi — žene borci Osječke brigade',
    author: 'Zbornik',
    pdfPath: '/pdfs/osjecka-zene.pdf',
    thumbnail: '/images/pdf-thumbs/osjecka-zene.jpg',
    brigadeName: 'Osječka udarna brigada',
    description: 'Drugarice Osječke brigade po bataljonima, kako ih je štab brigade popisao za I. kongres AFŽ Hrvatske (dokument 420): datum i mesto rođenja, od kada su u partizanima'
  },
  {
    id: '4-brigada-slavonije',
    title: '4. NOU brigada Slavonije (Druga brodska brigada) — spiskovi poginulih i ranjenih',
    author: 'Stanko Obradović, Antun Miletić',
    pdfPath: '/pdfs/4-brigada-slavonije.pdf',
    thumbnail: '/images/pdf-thumbs/4-brigada-slavonije.jpg',
    brigadeName: '4. brigada Slavonije',
    description: 'Spisak poginulih boraca i rukovodilaca brigade (četa i dužnost, datum i mesto rođenja, datum i mesto pogibije) i spisak ranjenih (jedinica i dužnost, kada su ranjeni), prilozi 2 i 3 knjige (str. 164 i dalje)'
  },
  {
    id: '4-brigada-slavonije-rukovodioci',
    title: '4. NOU brigada Slavonije (Druga brodska brigada) — pregled rukovodilaca',
    author: 'Stanko Obradović, Antun Miletić',
    pdfPath: '/pdfs/4-brigada-slavonije-rukovodioci.pdf',
    thumbnail: '/images/pdf-thumbs/4-brigada-slavonije-rukovodioci.jpg',
    brigadeName: '4. brigada Slavonije',
    description: 'Rukovodioci štaba brigade i prištapskih jedinica i četiri bataljona, od komandanta do vodnika, po dužnostima, s tim odakle su i kad su bili na dužnosti, i drugovi na raznim dužnostima u brigadi, prilog 1 knjige (str. 177–182)'
  },
  {
    id: '12-slavonska-zene',
    title: 'Dvanaesta slavonska — spisak žena boraca',
    author: 'Jovan Kokot',
    pdfPath: 'https://znaci.org/00001/46_225.htm',
    thumbnail: '/images/pdf-thumbs/12-slavonska-zene.jpg',
    brigadeName: '12. proleterska slavonska brigada',
    description: 'Spisak žena boraca 12. proleterske slavonske brigade, poginulih, umrlih i preživelih, s kratkim životopisima (tekst na znaci.org, bez skenirane knjige; spisak svih boraca brigade knjiga je najavila, ali nije objavljen)'
  },
  {
    id: 'zagrebacki-odred',
    title: 'Zagrebački partizanski odred — popis boraca',
    author: 'Zbornik',
    pdfPath: '/pdfs/zagrebacki-odred.pdf',
    thumbnail: '/images/pdf-thumbs/zagrebacki-odred.jpg',
    brigadeName: 'Zagrebački partizanski odred',
    description: 'Popis boraca odreda iz zbornika dokumenata i sećanja (str. 407–418): uglavnom preživeli koji su se posle rata prijavili SUBNOR-u u Zelini i poginuli koje pominju ratni dokumenti i sećanja; selo, opština i sudbina. Bataljoni koji su celi otišli u brigadu „Matija Gubec“ i u Zagorsku brigadu nisu u njemu.'
  },
  {
    id: 'mosorski-odred',
    title: 'Mosorski partizanski odred — popis boraca',
    author: 'Miroslav Velić, Ante V. Petrić',
    pdfPath: '/pdfs/mosorski-odred.pdf',
    thumbnail: '/images/pdf-thumbs/mosorski-odred.jpg',
    brigadeName: 'Mosorski partizanski odred',
    description: 'Popis boraca Mosorskog partizanskog odreda 1942–1944 (prvi deo popisa, str. 355–562): I mosorski odred, Mosorski bataljon, Leteća mosorska četa i odred od oktobra 1943. do novembra 1944, s rođenjem, zanimanjem, dolaskom u odred i sudbinom. Drugi deo popisa, borci komandi mesta i terenski radnici, nije unet.'
  },
  {
    id: 'mosorski-odred-2',
    title: 'Mosorski partizanski odred — drugi deo popisa',
    author: 'Miroslav Velić, Ante V. Petrić',
    pdfPath: '/pdfs/mosorski-odred-2.pdf',
    thumbnail: '/images/pdf-thumbs/mosorski-odred-2.jpg',
    brigadeName: 'Mosorski partizanski odred',
    description: 'Drugi deo popisa iz iste knjige (str. 573–648): borci komandi mesta, partijsko-politički i terenski radnici s područja Mosora. U spisku odreda su borci, oni za koje zapis kaže da su bili borci, navodi vojnu dužnost ili jedinicu vojske, i pripadnici radnih bataljona. Terenski i politički radnici, odbornici i članice AFŽ uneti su kao aktivisti, svako uz zapis borca koji je na sajtu ako je to on, ostali među Borcima drugih jedinica.'
  },
  {
    id: 'mosorski-odred-kader',
    title: 'Mosorski partizanski odred — pregled rukovodećeg kadra',
    author: 'Miroslav Velić, Ante V. Petrić',
    pdfPath: '/pdfs/mosorski-odred-kader.pdf',
    thumbnail: '/images/pdf-thumbs/mosorski-odred-kader.jpg',
    brigadeName: 'Mosorski partizanski odred',
    description: 'Rukovodeći kadar odreda 1942–1944, po dužnostima, od komandanata odreda do komandira vodova, vodnih delegata i četnih bolničarki, samo imena (str. 563–568)'
  },
  {
    id: 'turopoljsko-posavski-odred',
    title: 'Turopoljsko-posavski partizanski odred — spisak poginulih i umrlih',
    author: 'Višnja Huzjak',
    pdfPath: '/pdfs/turopoljsko-posavski-odred.pdf',
    thumbnail: '/images/pdf-thumbs/turopoljsko-posavski-odred.jpg',
    brigadeName: 'Turopoljsko-posavski partizanski odred',
    description: 'Popis poginulih boraca odreda (99, s mestom rođenja, datumom i mestom pogibije) i streljani i umrli borci odreda u ratu (16), str. 17–20 (Muzej Turopolja, Velika Gorica 1983)'
  },
  {
    id: 'zascitna-enota-vpv',
    title: 'Na nevarnih poteh: razvoj zaščitne enote vojaško političnega vodstva narodnoosvobodilnega boja Slovenije 1943–1945',
    author: 'Mira Mihevc',
    pdfPath: '/pdfs/zascitna-enota-vpv.pdf',
    thumbnail: '/images/pdf-thumbs/zascitna-enota-vpv.jpg',
    brigadeName: 'Zaščitni bataljon IOOF in CK KPS',
    description: 'Pripadnici zaštitne jedinice vojno-političkog rukovodstva NOB Slovenije koji su preživeli rat, s datumom i mestom rođenja i bazama u kojima su služili, zatim poginuli borci, narodni heroji i nosioci Spomenice 1941 (str. 293–310).'
  },
  {
    id: '1-zagorska',
    title: '1. zagorska brigada — spisak poginulih boraca i rukovodilaca',
    author: 'Vladimir Hlaić',
    pdfPath: '/pdfs/1-zagorska.pdf',
    thumbnail: '/images/pdf-thumbs/1-zagorska.jpg',
    brigadeName: '1. zagorska brigada',
    description: 'Spisak poginulih boraca i rukovodilaca brigade, od 8. maja 1944. do 15. maja 1945: godina i mesto rođenja, kada i gde su pali (str. 191–205)'
  },
  {
    id: '6-crnogorska',
    title: 'Šesta crnogorska udarna brigada — poginuli borci i starešine',
    author: 'Zbornik',
    pdfPath: '/pdfs/6-crnogorska.pdf',
    thumbnail: '/images/pdf-thumbs/6-crnogorska.jpg',
    brigadeName: '6. crnogorska brigada',
    description: 'Spisak poginulih boraca i starešina brigade, s onima koji su umrli od rana i bolesti: rođenje, dužnost, gde i kada su pali (str. 871 i dalje)'
  },
  {
    id: '11-krajiska-poginuli',
    title: 'Jedanaesta krajiška NOU brigada — spisak poginulih boraca',
    author: 'Đuro Milinović, Drago Karasijević',
    pdfPath: '/pdfs/11-krajiska-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/11-krajiska-poginuli.jpg',
    brigadeName: '11. krajiška (kozaračka) brigada',
    description: 'Spisak poginulih boraca brigade, po opštinama: rođenje, narodnost, zanimanje, kada su stupili u NOV, dužnost, gde i kada su pali (str. 439–463)'
  },
  {
    id: '11-krajiska-zene',
    title: 'Jedanaesta krajiška NOU brigada — spisak žena boraca',
    author: 'Đuro Milinović, Drago Karasijević',
    pdfPath: '/pdfs/11-krajiska-zene.pdf',
    thumbnail: '/images/pdf-thumbs/11-krajiska-zene.jpg',
    brigadeName: '11. krajiška (kozaračka) brigada',
    description: 'Spisak žena boraca koje su bile u brigadi, samo imena (str. 425)'
  },
  {
    id: '3-banijska',
    title: 'Sinovi Šamarice — spisak rukovodilaca i boraca Treće banijske brigade',
    author: 'Jovo Borojević',
    pdfPath: '/pdfs/3-banijska.pdf',
    thumbnail: '/images/pdf-thumbs/3-banijska.jpg',
    brigadeName: '3. banijska brigada',
    description: 'Spisak rukovodilaca i boraca brigade, samo imena (str. 195–205)'
  },
  {
    id: 'macvanski-odred',
    title: 'Mačvanski partizanski odred — spisak boraca',
    author: 'Dragoslav Parmaković',
    pdfPath: 'https://znaci.org/00001/48_102.htm',
    thumbnail: '/images/pdf-thumbs/macvanski-odred.jpg',
    brigadeName: 'Mačvanski (Podrinski) NOP odred',
    description: 'Spisak boraca Mačvanskog (Podrinskog) NOP odreda, prvi deo (jul 1941 – mart 1942): po mestima iz kojih su stupili u odred, s podacima o svakom (tekst na znaci.org, bez skenirane knjige; drugi deo nije objavljen)'
  },
  {
    id: 'posavski-odred',
    title: 'Posavski partizanski odred — borci odreda',
    author: 'Milosav Bojić',
    pdfPath: '/pdfs/posavski-odred.pdf',
    thumbnail: '/images/pdf-thumbs/posavski-odred.jpg',
    brigadeName: 'Posavski partizanski odred',
    description: 'Spisak boraca Posavskog partizanskog odreda 1941: komanda, bolnica i bataljoni, s podacima o svakom (str. 565–742)'
  },
  {
    id: '51-divizija',
    title: 'Batinska bitka — borci 51. vojvođanske divizije poginuli i nestali',
    author: 'Nikola Božić',
    pdfPath: '/pdfs/51-divizija.pdf',
    thumbnail: '/images/pdf-thumbs/51-divizija.jpg',
    brigadeName: '51. vojvođanska divizija',
    description: 'Borci 51. vojvođanske divizije poginuli i nestali u Batinskoj bici, novembra 1944: rođenje, dužnost, gde i kada su pali (str. 469–501)'
  },
  {
    id: '51-divizija-savic',
    title: '51. vojvođanska divizija',
    author: 'Sreta Savić',
    pdfPath: '/pdfs/51-divizija-savic.pdf',
    thumbnail: '/images/pdf-thumbs/51-divizija-savic.jpg',
    brigadeName: '51. vojvođanska divizija',
    description: 'Spisak poginulih boraca i rukovodilaca divizije od formiranja, 1. novembra 1944, do kraja rata, 15. maja 1945, po brigadama: 7, 8, 12. i 14. (slovačka), artiljerijska, prištapske jedinice; rođenje, dužnost, gde i kada su pali (str. 219–288)'
  },
  {
    id: 'borci-sutjeske-vrhovni-stab',
    title: 'Borci Sutjeske — pripadnici na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-vrhovni-stab.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-vrhovni-stab.jpg',
    brigadeName: 'Vrhovni štab NOV i POJ',
    description: 'Prozivka boraca sa Sutjeske: svi pripadnici Vrhovnog štaba, njegovih službi, Pratećeg bataljona i britanske vojne misije u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: 'vtr-grmec',
    title: 'Vojnotehnička radionica Vrhovnog štaba NOV i POJ u Grmeču',
    author: 'Grupa autora',
    pdfPath: '/pdfs/vtr-grmec.pdf',
    thumbnail: '/images/pdf-thumbs/vtr-grmec.jpg',
    brigadeName: 'Vrhovni štab NOV i POJ',
    description: 'Radnici vojnotehničke radionice Vrhovnog štaba u Grmeču 1942–1943, sa zanatom i mestom odakle su, oni koji su poginuli ili umrli u ratu i posle njega, obezbeđenje radionice i radnici drvarske livnice (str. 361–364).'
  },
  {
    id: 'borci-sutjeske-1-proleterska-divizija',
    title: 'Borci Sutjeske — štab divizije na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-1-proleterska-divizija.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-1-proleterska-divizija.jpg',
    brigadeName: '1. proleterska divizija',
    description: 'Prozivka boraca sa Sutjeske: štab divizije, njegove službe i prateće jedinice u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: 'borci-sutjeske-2-proleterska-divizija',
    title: 'Borci Sutjeske — štab divizije na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-2-proleterska-divizija.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-2-proleterska-divizija.jpg',
    brigadeName: '2. proleterska divizija',
    description: 'Prozivka boraca sa Sutjeske: štab divizije, njegove službe i prateće jedinice u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: 'borci-sutjeske-3-udarna-divizija',
    title: 'Borci Sutjeske — štab divizije na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-3-udarna-divizija.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-3-udarna-divizija.jpg',
    brigadeName: '3. udarna divizija',
    description: 'Prozivka boraca sa Sutjeske: štab divizije, njegove službe i prateće jedinice u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: 'borci-sutjeske-7-banijska-divizija',
    title: 'Borci Sutjeske — štab divizije na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-7-banijska-divizija.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-7-banijska-divizija.jpg',
    brigadeName: '7. banijska divizija',
    description: 'Prozivka boraca sa Sutjeske: štab divizije, njegove službe i prateće jedinice u bici, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: 'borci-sutjeske-centralna-bolnica',
    title: 'Borci Sutjeske — pripadnici na Sutjesci',
    author: 'Viktor Kučan',
    pdfPath: '/pdfs/borci-sutjeske-centralna-bolnica.pdf',
    thumbnail: '/images/pdf-thumbs/borci-sutjeske-centralna-bolnica.jpg',
    brigadeName: 'Centralna bolnica',
    description: 'Prozivka boraca sa Sutjeske: osoblje Centralne bolnice i ranjenici čija se jedinica nije mogla utvrditi, s podacima o svakom i šta je s njim bilo do kraja rata.'
  },
  {
    id: '3-licka',
    title: 'Treća lička brigada',
    author: 'Milan Šijan',
    pdfPath: 'poreklo:3-licka',
    thumbnail: '/images/pdf-thumbs/3-licka.jpg',
    brigadeName: '3. lička proleterska brigada',
    description: 'Spisak poginulih, umrlih i nestalih boraca brigade i njeni narodni heroji (str. 361–413).'
  },
  {
    id: 'pozarevacki-odred',
    title: 'Požarevački narodnooslobodilački partizanski odred',
    author: 'Strahinja Popović',
    pdfPath: 'poreklo:pozarevacki-odred',
    thumbnail: '/images/pdf-thumbs/pozarevacki-odred.jpg',
    brigadeName: 'Požarevački NOP odred',
    description: 'Popis boraca odreda od 1941. do oktobra 1944, s podacima o svakom (str. 238–307; priredio Miodrag Stojanović Kole).'
  },
  {
    id: '1-proleterski-bataljon',
    title: 'Prvi proleterski bataljon Hrvatske',
    author: 'Bogdan Mamula, Rudi Bašić, Branko Vurdelja, Dušan Pekić',
    pdfPath: 'poreklo:1-proleterski-bataljon',
    thumbnail: '/images/pdf-thumbs/1-proleterski-bataljon.jpg',
    brigadeName: '1. proleterski bataljon Hrvatske',
    description: 'Spisak boraca bataljona, s godinom i mestom rođenja i sudbinom (str. 262–277).'
  },
  {
    id: 'pionirska-ceta',
    title: 'Ratnici od puške manji',
    author: 'Gojko Matić',
    pdfPath: 'poreklo:pionirska-ceta',
    thumbnail: '/images/pdf-thumbs/pionirska-ceta.jpg',
    brigadeName: 'Prva naoružana pionirska partizanska četa',
    description: 'Popis boraca čete koju je autor vodio kao komandir: rođenje, kad je ko postao borac, dužnost u četi i život posle rata (str. 125–132).'
  },
  {
    id: 'zbornik-heroja-1957',
    title: 'Zbornik narodnih heroja Jugoslavije',
    author: 'Grupa autora',
    pdfPath: 'poreklo:zbornik-heroja-1957',
    thumbnail: '/images/pdf-thumbs/zbornik-heroja.jpg',
    brigadeName: '',
    description: 'Portreti narodnih heroja proglašenih do 1957: rođenje, put u NOB, smrt ili život posle rata i dan kad je ko proglašen. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o heroju koji je već na sajtu, njegov portret iz knjige dodali smo njegovom zapisu.'
  },
  {
    id: 'narodni-heroji-1982-1',
    title: 'Narodni heroji Jugoslavije — tom 1',
    author: 'Grupa autora',
    pdfPath: 'poreklo:narodni-heroji-1982-1',
    thumbnail: '/images/pdf-thumbs/narodni-heroji-1982-1.jpg',
    brigadeName: '',
    description: 'Biografije svih narodnih heroja, drugo izdanje (1982), prvi tom (A–M): rođenje, život pre rata, put u NOB, smrt ili život posle rata i dan kad je ko proglašen. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o heroju koji je već na sajtu, njegovu biografiju iz knjige dodali smo njegovom zapisu.'
  },
  {
    id: 'narodni-heroji-1982-2',
    title: 'Narodni heroji Jugoslavije — tom 2',
    author: 'Grupa autora',
    pdfPath: 'poreklo:narodni-heroji-1982-2',
    thumbnail: '/images/pdf-thumbs/narodni-heroji-1982-2.jpg',
    brigadeName: '',
    description: 'Biografije svih narodnih heroja, drugo izdanje (1982), drugi tom (N–Ž): rođenje, život pre rata, put u NOB, smrt ili život posle rata i dan kad je ko proglašen. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o heroju koji je već na sajtu, njegovu biografiju iz knjige dodali smo njegovom zapisu.'
  },
  {
    id: 'trebinjci-pali',
    title: 'Trebinjci pali u borbi za slobodu 1941–1945',
    author: 'Grupa autora',
    pdfPath: 'poreklo:trebinjci-pali',
    thumbnail: '/images/pdf-thumbs/trebinjci-pali.jpg',
    brigadeName: '',
    description: 'Spomenica SUBNOR-a Trebinje (1974): borci sa područja opštine koji su pali u ratu (str. 13–96) i borci iz cele Jugoslavije koji su poginuli kod Trebinja (str. 159–174), s rođenjem, jedinicama i smrću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Spisak žrtava fašističkog terora iz iste knjige nije unet.'
  },
  {
    id: 'pali-za-lepsa-svitanja',
    title: 'Pali za lepša svitanja',
    author: 'Al. Tadić',
    pdfPath: 'poreklo:pali-za-lepsa-svitanja',
    thumbnail: '/images/pdf-thumbs/pali-za-lepsa-svitanja.jpg',
    brigadeName: '',
    description: 'Majke narodnih heroja pričaju o svojim sinovima i kćerima (1967); nad svakom pričom je kratka biografija heroja: rođenje, zanimanje, KPJ, NOB, smrt i dan kad je proglašen. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o heroju koji je već na sajtu, njegovu biografiju iz knjige dodali smo njegovom zapisu.'
  },
  {
    id: 'ofanziva-1942-poginuli',
    title: 'Ofanziva proleterskih brigada u leto 1942.',
    author: 'Mišo Leković',
    pdfPath: '/pdfs/ofanziva-1942-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/ofanziva-1942-poginuli.jpg',
    brigadeName: '',
    description: 'Spisak boraca 1, 2, 3. i 4. proleterske brigade poginulih i nestalih u pohodu u zapadnu Bosnu, od 24. juna do 30. septembra 1942 (str. 698–711), po brigadama i bataljonima, s rođenjem, zanimanjem i smrću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'hak-20-gospic-perusic',
    title: 'Kotar Gospić i kotar Perušić u narodnooslobodilačkom ratu 1941–1945.',
    author: 'Zdenka Krivokuća',
    pdfPath: '/pdfs/hak-20-gospic-perusic.pdf',
    thumbnail: '/images/pdf-thumbs/hak-20-gospic-perusic.jpg',
    brigadeName: '',
    description: 'Iz zbornika Historijskog arhiva u Karlovcu (knj. 20): pali borci s područja kotara Gospić i kotara Perušić 1941–1945 (str. 986–1045) i nosioci Partizanske spomenice 1941 (str. 1194–1209), po opštinama i selima, s rođenjem, putem u NOB i smrću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Spiskovi žrtava fašističkog terora i umrlih od tifusa iz iste knjige nisu uneti.'
  },
  {
    id: 'hak-10-korenica-udbina',
    title: 'Kotar Korenica i kotar Udbina u NOR-u i socijalističkoj izgradnji',
    author: 'Gojko Vezmar',
    pdfPath: '/pdfs/hak-10-korenica-udbina.pdf',
    thumbnail: '/images/pdf-thumbs/hak-10-korenica-udbina.jpg',
    brigadeName: '',
    description: 'Iz zbornika Historijskog arhiva u Karlovcu (knj. 10): pali borci s područja kotara Korenica i kotara Udbina 1941–1945 (str. 990–1039), po opštinama i selima, s rođenjem, putem u NOB i smrću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Spiskovi žrtava fašističkog terora i umrlih od tifusa iz iste knjige nisu uneti.'
  },
  // Village chronicles of the Poreklo library ("Hronike sela" and others): the fighters' lists, a book across units each
  {
    id: 'hronika-prigrevica',
    title: 'Prigrevica',
    author: 'Zorica Korica-Aćimović',
    pdfPath: 'poreklo:hronika-prigrevica',
    thumbnail: '/images/pdf-thumbs/hronika-prigrevica.jpg',
    brigadeName: '',
    description: 'Monografija sela Prigrevica kod Apatina (1997), u koje su posle rata naseljene porodice boraca iz Like i Banije: poginuli, umrli i nestali borci NOR-a iz tih porodica (str. 307–331) i nosioci Partizanske spomenice 1941. (str. 339–353), s rođenjem, jedinicom i smrću ili životom posle rata. Spiskovi boraca koji su u rat stupili kasnije, samo s imenom, nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'hronika-medak',
    title: 'Lika i Srbi Medačke opštine',
    author: 'Dušan Uzelac',
    pdfPath: 'poreklo:hronika-medak',
    thumbnail: '/images/pdf-thumbs/hronika-medak.jpg',
    brigadeName: '',
    description: 'Monografija sela nekadašnje opštine Medak kod Gospića (2004): borci NOR-a iz tih sela koji su poginuli u borbi s neprijateljem, po selima (str. 434–465), i nosioci Partizanske spomenice 1941. (str. 506–513), s rođenjem, jedinicom i smrću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'hronika-hasani',
    title: 'Hašani',
    author: 'Jovan Jakšić',
    pdfPath: 'poreklo:hronika-hasani',
    thumbnail: '/images/pdf-thumbs/hronika-hasani.jpg',
    brigadeName: '',
    description: 'Monografija sela Hašani kod Bosanske Krupe (1991): poginuli, umrli i nestali borci NOR-a iz sela (str. 135–138), nosioci Partizanske spomenice 1941. (str. 138) i ostali preživeli učesnici NOR-a, samo s imenom (str. 139). Preživeli kojima je borački staž priznat za rad za NOP nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'hronika-podgocka-naselja',
    title: 'Podgočka naselja trsteničkog kraja',
    author: 'Momčilo R. Todosijević',
    pdfPath: 'poreklo:hronika-podgocka-naselja',
    thumbnail: '/images/pdf-thumbs/hronika-podgocka-naselja.jpg',
    brigadeName: '',
    description: 'Monografija sela pod Gočem kod Trstenika (2008): borci iz Gornjeg Ribnika poginuli na Sremskom frontu (str. 194–195) i učesnici NOR-a iz Odžaka koji su poginuli ili nestali u ratu (str. 344–345). Spiskovi poginulih od četnika i žrtava fašističkog terora nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'hronika-prekopcelica',
    title: 'Prekopčelica, predgrađe Caričinog Grada',
    author: 'Nikola C. Stanković',
    pdfPath: 'poreklo:hronika-prekopcelica',
    thumbnail: '/images/pdf-thumbs/hronika-prekopcelica.jpg',
    brigadeName: '',
    description: 'Monografija sela Prekopčelica kod Lebana (2012): borci iz sela po brigadama i odredima NOVJ u kojima su bili (str. 121–124) i poginuli u partizanima (str. 126). Pripadnici pozadinskih jedinica i učesnici koje su naveli samo rođaci nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'hronika-brezovica-stublica',
    title: 'Brezovica i Stublica',
    author: 'Milan Bogićević, Milan Panić',
    pdfPath: 'poreklo:hronika-brezovica-stublica',
    thumbnail: '/images/pdf-thumbs/hronika-brezovica-stublica.jpg',
    brigadeName: '',
    description: 'Monografija sela Brezovica i Stublica kod Trstenika (2015): učesnici NOR-a iz Brezovice mobilisani oktobra 1944. i poginuli i nestali u ratu (str. 113–115) i učesnici NOR-a iz Stublice (str. 478–479). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'hronika-makce',
    title: 'Makce',
    author: 'Zorica Korica-Aćimović',
    pdfPath: 'poreklo:hronika-makce',
    thumbnail: '/images/pdf-thumbs/hronika-makce.jpg',
    brigadeName: '',
    description: 'Monografija sela Makce kod Velikog Gradišta (2000): Makčani poginuli, umrli i nestali u ratu, većinom borci 25. divizije (str. 62–64), i učesnici NOR-a koji su preživeli rat, s godinom rođenja i odlikovanjem (str. 64–66). Žrtve fašističkog terora iz istog spiska nisu unete. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'hronika-donje-vidovo',
    title: 'Donje Vidovo',
    author: 'Miroslav Dimitrijević',
    pdfPath: 'poreklo:hronika-donje-vidovo',
    thumbnail: '/images/pdf-thumbs/hronika-donje-vidovo.jpg',
    brigadeName: '',
    description: 'Monografija sela Donje Vidovo kod Paraćina (1997): iz spiska poginulih meštana uneti su samo oni koje knjiga beleži kao učesnike NOB-a (str. 127), ne i žrtve fašističkog terora i ostali poginuli. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'hronika-petrlas',
    title: 'Petrlaš: selo koje nestaje',
    author: 'Stanimir Stavrov',
    pdfPath: 'poreklo:hronika-petrlas',
    thumbnail: '/images/pdf-thumbs/hronika-petrlas.jpg',
    brigadeName: '',
    description: 'Monografija sela Petrlaš kod Dimitrovgrada (2001): borci iz Petrlaša u Prvoj caribrodskoj, 8, 10. i 12. srpskoj brigadi, 13. dopunskom bataljonu i drugim jedinicama NOVJ (str. 348). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'hronika-labukovo',
    title: 'Labukovo: zapisi obojeni lirikom',
    author: 'Srbislav Jocić',
    pdfPath: 'poreklo:hronika-labukovo',
    thumbnail: '/images/pdf-thumbs/hronika-labukovo.jpg',
    brigadeName: '',
    description: 'Monografija sela Labukovo kod Svrljiga (2007): meštani poginuli u NOB-u od 1941. do 1945. (str. 44); oni koje knjiga navodi kao taoce, žrtve terora i logoraše nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'hronika-beli-breg',
    title: 'Beli Breg (Aleksinac)',
    author: 'Slobodan V. Stanojević',
    pdfPath: 'poreklo:hronika-beli-breg',
    thumbnail: '/images/pdf-thumbs/hronika-beli-breg.jpg',
    brigadeName: '',
    description: 'Monografija sela Beli Breg kod Aleksinca (2009): meštani učesnici NOR-a, s godinom rođenja, danom kad su stupili u jedinicu i jedinicom, i poginuli i umrli neposredno posle rata (str. 113–114). Zarobljenici, internirani i vojnici Jugoslovenske vojske iz iste tabele nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'hronika-donja-gorevnica',
    title: 'Donja Gorevnica (zemlja i ljudi)',
    author: 'Radul Marković, Miloljub S. Pantović',
    pdfPath: 'poreklo:hronika-donja-gorevnica',
    thumbnail: '/images/pdf-thumbs/hronika-donja-gorevnica.jpg',
    brigadeName: '',
    description: 'Monografija sela Donja Gorevnica kod Čačka (1996): iz spiska palih boraca i žrtava iz sela uneti su samo borci (str. 233–238), ne i žrtve terora i vojnici Jugoslovenske vojske. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'ostrvica',
    title: 'Ostrvica: selo Ostrvica kod Gospića',
    author: 'Jovan D. Pandžić',
    pdfPath: 'poreklo:ostrvica',
    thumbnail: '/images/pdf-thumbs/ostrvica.jpg',
    brigadeName: '',
    description: 'Monografija sela Ostrvica kod Gospića (2003): popis domaćinstava sela s promenama u toku rata (str. 617–663), svaki član porodice i šta je s njim bilo. Uneti su samo borci, oni za koje zapis kaže da su bili borci, navodi vojnu dužnost ili jedinicu; civili, žrtve terora i pripadnici vojske NDH nisu. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'divoselo',
    title: 'Divoselo, Čitluk i Ornice u vremenu i trajanju',
    author: '',
    pdfPath: 'poreklo:divoselo',
    thumbnail: '/images/pdf-thumbs/divoselo.jpg',
    brigadeName: '',
    description: 'Monografija sela Divoselo, Čitluk i Ornice kod Gospića: pali borci i oficiri tih sela 1941–1945, svaki s kratkom biografijom (str. 425–435). Dvojica vojnika Jugoslovenske vojske poginulih u aprilskom ratu nisu uneta. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'mogoric',
    title: 'Mogorić (Lika)',
    author: '',
    pdfPath: 'poreklo:mogoric',
    thumbnail: '/images/pdf-thumbs/mogoric.jpg',
    brigadeName: '',
    description: 'Monografija sela Mogorić u Lici: 110 palih boraca sela sa spomen-ploče na Spomen-domu, svaki s kratkom biografijom (str. 191–199), i nosioci Partizanske spomenice 1941. iz sela (str. 201). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'vrebac',
    title: 'Vrebac, Zavođe, Pavlovac: koreni vekovnog trajanja',
    author: '',
    pdfPath: 'poreklo:vrebac',
    thumbnail: '/images/pdf-thumbs/vrebac.jpg',
    brigadeName: '',
    description: 'Monografija sela Vrebac, Zavođe i Pavlovac kod Gospića: pali borci NOR-a tih sela od 1941. do 1945, po selima, svaki s kratkom biografijom (str. 298–311). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'licko-petrovo-selo',
    title: 'Da se ne ponovi: Ratna kronika ranije općine Ličko Petrovo Selo',
    author: 'Miloš Pužić',
    pdfPath: 'poreklo:licko-petrovo-selo',
    thumbnail: '/images/pdf-thumbs/licko-petrovo-selo.jpg',
    brigadeName: '',
    description: 'Ratna kronika nekadašnje općine Ličko Petrovo Selo (1985): pali borci po selima (Ličko Petrovo Selo, Novo Selo, Željava, Arapov Do, Rešetar, Zaklopača i Lisina, Donji Vaganac), u tabeli s godinama rođenja, stupanja u NOV i pogibije, mestom pogibije, jedinicom i dužnošću (str. 207–214). Umrli od tifusa, gladi i mina nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'bosansko-grahovo',
    title: 'Bosansko Grahovo u NOR-u 1941–1945',
    author: '',
    pdfPath: 'poreklo:bosansko-grahovo',
    thumbnail: '/images/pdf-thumbs/bosansko-grahovo.jpg',
    brigadeName: '',
    description: 'Pali borci narodnooslobodilačkog rata sa područja Bosanskog Grahova, po selima, svaki s kratkom biografijom (str. 642–697). Spisak žrtava fašističkog terora koji sledi nije unet. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'staromajdansko',
    title: 'Staromajdansko područje u NOB 1941–1945. godine',
    author: '',
    pdfPath: 'poreklo:staromajdansko',
    thumbnail: '/images/pdf-thumbs/staromajdansko.jpg',
    brigadeName: '',
    description: 'Poginuli borci i žrtve fašističkog terora sa područja Starog Majdana kod Sanskog Mosta, po selima, svaki s kratkom biografijom (str. 177–246), i spiskovi preminulih i živih boraca i učesnika rata 1983. i nosilaca Partizanske spomenice 1941, samo imena (str. 247–266). Uneti su poginuli borci i nosioci spomenice; borci i učesnici rata iz spiskova imena označeni su kao učesnici, jer spisak ne kaže ko je bio borac, a ko aktivista; žrtve terora nisu unete. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'han-pijesak',
    title: 'Han Pijesak, prostor-vrijeme-ljudi',
    author: '',
    pdfPath: 'poreklo:han-pijesak',
    thumbnail: '/images/pdf-thumbs/han-pijesak.jpg',
    brigadeName: '',
    description: 'Borci opštine Han Pijesak i oni koji su pali na njenom području: poginuli u Pjenovcu 21. januara 1942. i u drugoj neprijateljskoj ofanzivi, većinom borci Prve proleterske brigade (str. 106–109), narodni heroji i istaknuti učesnici NOB-a (str. 147–150) i poginuli borci 1941–1945, svaki s kratkom biografijom (str. 151–161). Uneti su i, označeni kao aktivisti, partijski i terenski radnici koje spisak broji među poginulima. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'skakavac',
    title: 'Skakavac i Skakavčani kod Petrovca',
    author: '',
    pdfPath: 'poreklo:skakavac',
    thumbnail: '/images/pdf-thumbs/skakavac.jpg',
    brigadeName: '',
    description: 'Borci i učesnici NOB-a iz sela Skakavca kod Bosanskog Petrovca: prvoborci, nosioci Partizanske spomenice 1941. (str. 163–165), učesnici NOR-a koji su preživeli rat (str. 166–173) i poginuli borci (str. 173–177), svaki s kratkom biografijom, i članovi narodnooslobodilačkih odbora, odbora AFŽ-a, omladinske organizacije i KPJ, samo imena (str. 181–191), uneti kao aktivisti. Preživeli za koje biografija kaže samo da su bili učesnici NOR-a označeni su kao učesnici. Žrtve terora i jedan koji je 1943. prešao četnicima nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'zitoradje',
    title: 'Žitorađe kroz istoriju',
    author: '',
    pdfPath: 'poreklo:zitoradje',
    thumbnail: '/images/pdf-thumbs/zitoradje.jpg',
    brigadeName: '',
    description: 'Učesnici NOR-a iz Žitorađa kod Vladičinog Hana, samo imena (str. 86), ranjeni i poginuli borci iz sela (str. 86–88) i borci srpskih brigada poginuli prilikom oslobođenja sela u septembru i oktobru 1944, svaki s kratkom biografijom (str. 89–91). Žrtve fašističkog terora nisu unete. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'brod-crna-trava',
    title: 'Brod - selo kod Crne Trave',
    author: '',
    pdfPath: 'poreklo:brod-crna-trava',
    thumbnail: '/images/pdf-thumbs/brod-crna-trava.jpg',
    brigadeName: '',
    description: 'Prilog III, poginuli 1941–1945. iz sela Brod kod Crne Trave, tabela s mahalom, datumom i mestom pogibije i jedinicom (str. 808–809). Uneti su samo oni za koje tabela navodi jedinicu, jer se među ostalima nalaze i civilne žrtve. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'revolucionarno-grahovo',
    title: 'Revolucionarno Grahovo',
    author: '',
    pdfPath: 'poreklo:revolucionarno-grahovo',
    thumbnail: '/images/pdf-thumbs/revolucionarno-grahovo.jpg',
    brigadeName: '',
    description: 'Borci iz Grahova kod Nikšića pali u NOR-u i revoluciji 1941–1945, svaki s kratkom biografijom (str. 93–128), i poginuli narodni heroji (str. 81–91). Uneti su i, označeni kao aktivisti, pripadnici pokreta stradali u zatvorima i logorima, a od žrtava fašističkog terora (str. 129–133) samo aktivisti i borci. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'kolasin',
    title: 'Kolašin',
    author: '',
    pdfPath: 'poreklo:kolasin',
    thumbnail: '/images/pdf-thumbs/kolasin.jpg',
    brigadeName: '',
    description: 'Poginuli u NOR-u i revoluciji sa područja Kolašina, svaki s kratkom biografijom (str. 683–724), i nosioci Partizanske spomenice 1941. s dužnošću koju su imali krajem rata (str. 732–743). Aktivisti pokreta označeni su kao aktivisti, a poginuli za koje biografija kaže samo da su bili u NOP-u kao učesnici; od žrtava fašizma i rata (str. 726–731) uneti su samo borci. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'bozice',
    title: 'Vasojevićko selo Božiće i Božićani',
    author: 'Vladimir Radovanov Dubak',
    pdfPath: 'poreklo:bozice',
    thumbnail: '/images/pdf-thumbs/bozice.jpg',
    brigadeName: '',
    description: 'Borci iz Božića kod Andrijevice po bratstvima, samo imena, kako ih autor broji po Konvenciji o borcu (str. 316–317), nosioci Partizanske spomenice 1941. (str. 317) i poginuli kao borci ili saradnici NOPJ (str. 318–319). Poginuli pripadnici četničkog pokreta nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'otocac-brinje',
    title: 'Otočac i Brinje u NOB 1941–1945',
    author: '',
    pdfPath: 'poreklo:otocac-brinje',
    thumbnail: '/images/pdf-thumbs/otocac-brinje.jpg',
    brigadeName: '',
    description: 'Popis palih boraca, žrtava fašističkog terora i preživelih boraca i aktivnih učesnika NOB-a nekadašnje opštine Otočac, po selima: pali borci (str. 411–433) i preživeli borci i aktivni učesnici NOB-a (str. 461–531), s rođenjem, stupanjem u NOB i dužnošću. Uneti su i aktivni učesnici, politički radnici, odbornici i članovi SKOJ-a i AFŽ-a, označeni kao aktivisti; žrtve terora nisu. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'hak-14-donji-lapac',
    title: 'Kotar Donji Lapac u narodnooslobodilačkom ratu 1941–1945.',
    author: 'Grupa autora',
    pdfPath: '/pdfs/hak-14-donji-lapac.pdf',
    thumbnail: '/images/pdf-thumbs/hak-14-donji-lapac.jpg',
    brigadeName: '',
    description: 'Iz zbornika Historijskog arhiva u Karlovcu (knj. 14): pali borci s područja kotara Donji Lapac 1941–1945 (str. 1041–1094), po opštinama i selima, s rođenjem, putem u NOB i smrću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Spiskovi žrtava fašističkog terora i umrlih od tifusa iz iste knjige nisu uneti.'
  },
  {
    id: 'hak-13-gracac',
    title: 'Kotar Gračac u narodnooslobodilačkom ratu 1941–1945.',
    author: 'Grupa autora',
    pdfPath: '/pdfs/hak-13-gracac.pdf',
    thumbnail: '/images/pdf-thumbs/hak-13-gracac.jpg',
    brigadeName: '',
    description: 'Iz zbornika Historijskog arhiva u Karlovcu (knj. 13): pali borci s područja kotara Gračac 1941–1945 (str. 917–965), po opštinama, s rođenjem, putem u NOB i smrću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Spiskovi žrtava fašističkog terora i umrlih od tifusa iz iste knjige nisu uneti.'
  },
  {
    id: 'hak-7-plascanska-dolina',
    title: 'Plaščanska dolina i okolica u NOR-u 1941–1945.',
    author: 'Grupa autora',
    pdfPath: '/pdfs/hak-7-plascanska-dolina.pdf',
    thumbnail: '/images/pdf-thumbs/hak-7-plascanska-dolina.jpg',
    brigadeName: '',
    description: 'Iz zbornika Historijskog arhiva u Karlovcu (knj. 7): pali borci s područja Plaščanske doline i okoline 1941–1945 (str. 689–701), po opštinama i selima, s rođenjem, putem u NOB i smrću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Spiskovi žrtava fašističkog terora i umrlih od tifusa iz iste knjige nisu uneti.'
  },
  {
    id: 'hak-19-vojnic',
    title: 'Kotar Vojnić u narodnooslobodilačkoj borbi i socijalističkoj revoluciji',
    author: 'Grupa autora',
    pdfPath: '/pdfs/hak-19-vojnic.pdf',
    thumbnail: '/images/pdf-thumbs/hak-19-vojnic.jpg',
    brigadeName: '',
    description: 'Iz zbornika Historijskog arhiva u Karlovcu (knj. 19): pali borci s područja kotara Vojnić 1941–1945 (str. 1123–1177), po opštinama i selima, s rođenjem, putem u NOB i smrću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Spiskovi žrtava fašističkog terora i umrlih od tifusa iz iste knjige nisu uneti.'
  },
  {
    id: 'hak-18-slunj-veljun',
    title: 'Kotar Slunj i kotar Veljun u NOR i socijalističkoj izgradnji, 2. dio',
    author: 'Grupa autora',
    pdfPath: '/pdfs/hak-18-slunj-veljun.pdf',
    thumbnail: '/images/pdf-thumbs/hak-18-slunj-veljun.jpg',
    brigadeName: '',
    description: 'Iz zbornika Historijskog arhiva u Karlovcu (knj. 18): pali borci s područja kotara Slunj i kotara Veljun 1941–1945 (str. 921–977), po opštinama i selima, s rođenjem, putem u NOB i smrću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Spiskovi žrtava fašističkog terora i umrlih od tifusa iz iste knjige nisu uneti.'
  },
  {
    id: 'hak-15-duga-resa',
    title: 'Duga Resa: radovi iz dalje prošlosti, NOB-e i socijalističke izgradnje',
    author: 'Grupa autora',
    pdfPath: '/pdfs/hak-15-duga-resa.pdf',
    thumbnail: '/images/pdf-thumbs/hak-15-duga-resa.jpg',
    brigadeName: '',
    description: 'Iz zbornika Historijskog arhiva u Karlovcu (knj. 15): pali borci s područja sadašnje opštine Duga Resa 1941–1945 (str. 1060–1090), po opštinama i selima, s rođenjem, putem u NOB i smrću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Spiskovi žrtava fašističkog terora i umrlih od tifusa iz iste knjige nisu uneti.'
  },
  {
    id: 'hak-12-dreznica',
    title: 'Partizanska Drežnica',
    author: 'Grupa autora',
    pdfPath: '/pdfs/hak-12-dreznica.pdf',
    thumbnail: '/images/pdf-thumbs/hak-12-dreznica.jpg',
    brigadeName: '',
    description: 'Iz zbornika Historijskog arhiva u Karlovcu (knj. 12): pali borci s područja opštine Drežnica 1941–1945 (str. 865–876), po selima, s rođenjem, putem u NOB i smrću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Spisak žrtava fašističkog terora i rata iz iste knjige nije unet.'
  },
  {
    id: 'hak-16-gornje-dubrave',
    title: 'Općina Gornje Dubrave',
    author: 'Grupa autora',
    pdfPath: '/pdfs/hak-16-gornje-dubrave.pdf',
    thumbnail: '/images/pdf-thumbs/hak-16-gornje-dubrave.jpg',
    brigadeName: '',
    description: 'Iz zbornika Historijskog arhiva u Karlovcu (knj. 16): pali borci s područja opštine Gornje Dubrave 1941–1945 (str. 889–899), po selima, s rođenjem, putem u NOB i smrću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Spisak žrtava fašističkog terora i rata iz iste knjige nije unet.'
  },
  {
    id: 'sjenicak',
    title: 'Sjeničak: kronika kordunaškog sela',
    author: 'Mile Mrkalj',
    pdfPath: '/pdfs/sjenicak.pdf',
    thumbnail: '/images/pdf-thumbs/sjenicak.jpg',
    brigadeName: '',
    description: 'Hronika kordunaškog sela iz izdanja Historijskog arhiva u Karlovcu, s dva njena spiska: pali i umrli borci 1941–1945 iz Donjeg, Gornjeg i Lasinjskog Sjeničaka (str. 330–338), po selima, s rođenjem, putem u NOB i smrću, i nosioci Partizanske spomenice 1941 (str. 385–389). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Spiskovi žrtava fašističkog terora i umrlih od tifusa i prehlade iz iste knjige nisu uneti.'
  },
  {
    id: 'tuzla-spomen-knjiga',
    title: 'Spomen-knjiga poginulih tuzlanskih boraca NOR-a i žrtava fašističkog terora 1941–1945.',
    author: 'Grupa autora',
    pdfPath: '/pdfs/tuzla-spomen-knjiga.pdf',
    thumbnail: '/images/pdf-thumbs/tuzla-spomen-knjiga.jpg',
    brigadeName: '',
    description: 'Spomen-knjiga opštine Tuzla: biografije njenih učesnika NOR-a koji su poginuli 1941–1945 (str. 13–300), rođenih, nastanjenih ili zaposlenih u Tuzli ili onih koji su iz nje otišli u partizane, često s fotografijom, s jedinicom, rođenjem i smrću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Drugi deo knjige, žrtve fašističkog terora, nije unet.'
  },
  {
    id: 'jajce-1941-poginuli',
    title: 'Jajačko područje u oslobodilačkom ratu i revoluciji 1941–1945, knj. I',
    author: 'Grupa autora',
    pdfPath: '/pdfs/jajce-1941-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/jajce-1941-poginuli.jpg',
    brigadeName: '',
    description: 'Iz zbornika sećanja o jajačkom kraju (knj. I): spisak boraca s jajačkog područja poginulih 1941. godine, s rođenjem, jedinicom i smrću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'jajce-1942-poginuli',
    title: 'Jajačko područje u oslobodilačkom ratu i revoluciji 1941–1945, knj. II',
    author: 'Grupa autora',
    pdfPath: '/pdfs/jajce-1942-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/jajce-1942-poginuli.jpg',
    brigadeName: '',
    description: 'Iz zbornika sećanja o jajačkom kraju (knj. II): spisak boraca i aktivista NOP-a s jajačkog područja poginulih 1942. godine, s rođenjem, jedinicom i smrću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'spomenica-crnogorskim-antifasistima',
    title: 'Spomenica crnogorskim antifašistima 1941–1945',
    author: 'Grupa autora',
    pdfPath: '/pdfs/spomenica-crnogorskim-antifasistima.pdf',
    thumbnail: '/images/pdf-thumbs/spomenica-crnogorskim-antifasistima.jpg',
    brigadeName: '',
    description: 'Spisak crnogorskih antifašista poginulih i umrlih 1941–1945, po opštinama, u tabeli: ime, ime oca, godina i mesto rođenja, godina smrti i mesto pogibije. Svi koje knjiga navodi vode se kao partizani. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'moste-polje-spomenica-1941',
    title: 'Zbornik občine Ljubljana Moste-Polje',
    author: 'Polde Maček ml. (gl. ur.)',
    pdfPath: '/pdfs/moste-polje-spomenica-1941.pdf',
    thumbnail: '/images/pdf-thumbs/moste-polje-spomenica-1941.jpg',
    brigadeName: '',
    description: 'Nosioci Partizanske spomenice 1941 sa područja današnje opštine Moste-Polje u Ljubljani, iz arhiva CK ZKS (str. 257–260): ime, godina rođenja i zanimanje, a za one koji su umrli posle rata i godina smrti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'vis-spomenica-1941',
    title: 'Vis 1941–1945',
    author: 'Veseljko Huljić',
    pdfPath: '/pdfs/vis-spomenica-1941.pdf',
    thumbnail: '/images/pdf-thumbs/vis-spomenica-1941.jpg',
    brigadeName: '',
    description: 'Nosioci Partizanske spomenice 1941 sa viškog otočja (str. 521), samo imena, i rečenica knjige o narodnom heroju Andriji Božaniću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu sa ostrva koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'prilog-u-krvi-pali-borci',
    title: 'Prilog u krvi',
    author: 'Opštinski odbor SUBNOR-a Pljevlja',
    pdfPath: '/pdfs/prilog-u-krvi-pali-borci.pdf',
    thumbnail: '/images/pdf-thumbs/prilog-u-krvi-pali-borci.jpg',
    brigadeName: '',
    description: 'Pali borci NOR-a pljevaljskog sreza od aprila 1941. do 15. maja 1945 (str. 141–216), sa biografijom svakog. Knjiga među pale borce ubraja i partijske i političke radnike, odbornike i saradnike NOP-a: i oni su uneti, označeni kao aktivisti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'jevreji-jugoslavije-ucesnici-nor',
    title: 'Jevreji Jugoslavije 1941–1945. Žrtve genocida i učesnici narodnooslobodilačkog rata',
    author: 'Jaša Romano',
    pdfPath: '/pdfs/jevreji-jugoslavije-ucesnici-nor.pdf',
    thumbnail: '/images/pdf-thumbs/jevreji-jugoslavije-ucesnici-nor.jpg',
    brigadeName: '',
    description: 'Spisak jevrejskih učesnika u narodnooslobodilačkom ratu, sa biografijom svakog (str. 307 i dalje). Spisak broji sve koji su bili u NOP-u: uneti su svi, a politički i pozadinski radnici i oni koje su uhvatili na putu u partizane označeni su kao aktivisti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'hrvatsko-zagorje-1981',
    title: 'Hrvatsko zagorje u revoluciji',
    author: 'Grupa autora',
    pdfPath: '/pdfs/hrvatsko-zagorje-1981.pdf',
    thumbnail: '/images/pdf-thumbs/hrvatsko-zagorje-1981.jpg',
    brigadeName: '',
    description: 'Popis poginulih učesnika NOB-a 1941–1945. s područja općina Donja Stubica, Ivanec, Klanjec, Krapina, Pregrada, Zabok, Zaprešić i Zlatar-Bistrica, s rođenjem, jedinicom i smrću. Popis zajedno navodi borce i žrtve fašističkog terora; uneti su borci i, označeni kao aktivisti, članovi KPJ, SKOJ-a i NOO-a, politički radnici i kuriri, a žrtve terora nisu. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'imotska-krajina-pali-borci',
    title: 'Imotska krajina u NOB-u 1941–1945.',
    author: 'Nedjeljko Kujundžić (ur.)',
    pdfPath: '/pdfs/imotska-krajina-pali-borci.pdf',
    thumbnail: '/images/pdf-thumbs/imotska-krajina-pali-borci.jpg',
    brigadeName: '',
    description: 'Pali borci i žrtve fašističkog terora po selima Imotske krajine (str. 163–472), s rođenjem, putem u NOV i smrću. Uneti su pali borci iz dela koji knjiga za svako selo naslovljava »Poginuli borci«, a skojevci, komunisti i politički radnici koje knjiga tamo ubraja označeni su kao aktivisti; žrtve terora nisu unete. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    // znaci.org 00001/126: the title page, the imprint and the seven pages with the three lists
    id: 'zagreb-zbornik-sjecanja-1982',
    title: 'Zagreb 1941–1945. Zbornik sjećanja 1',
    author: 'Grupa autora',
    pdfPath: '/pdfs/zagreb-zbornik-sjecanja-1982.pdf',
    thumbnail: '/images/pdf-thumbs/zagreb-zbornik-sjecanja-1982.jpg',
    brigadeName: '',
    description: 'Sećanja učesnika pokreta otpora u Zagrebu (Školska knjiga, Zagreb 1982). Iz nje su uneta tri spiska: prozivka boraca Prvog zagrebačkog partizanskog odreda iz leta 1941, sa zanimanjem i sudbinom svakog borca (str. 306–307), imena učesnika u diverzijama 1941. (str. 98–99) i članovi Mesnog komiteta KPH za Zagreb iz 1941, sa kratkim biografijama (str. 101–104). Diverzanti i članovi komiteta koji nisu otišli u partizane označeni su kao aktivisti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.',
  },
  {
    // znaci.org 00001/127: the whole book
    id: 'telmanovci',
    title: 'Telmanovci. Zapisi o njemačkoj partizanskoj četi „Ernest Telman“',
    author: 'Nail Redžić',
    pdfPath: '/pdfs/telmanovci.pdf',
    thumbnail: '/images/pdf-thumbs/telmanovci.jpg',
    brigadeName: 'Njemačka partizanska četa „Ernest Telman“',
    description: 'Priča o četi u kojoj su se protiv fašizma borili Nemci iz Slavonije i prebezi iz Vermahta (Narodna armija, Beograd 1984). Osnovana je 15. avgusta 1943. u Slatinskom Drenovcu i borila se uz Podravski odred, 18. slavonsku i 25. brodsku brigadu do novembra 1944. Kroz nju je prošlo više od stotinu boraca, a rat je preživeo tek svaki deseti. Knjiga nema spisak, pa smo iz priče izdvojili 86 ljudi: 61 iz čete i 25 oko nje, porodice boraca i saborce iz drugih jedinica. Uz svakog stoji kratak prikaz onoga što knjiga piše o njemu. Saborci i porodice koji nisu bili u četi nalaze se u svojim jedinicama ili među Borcima drugih jedinica.',
  },
  {
    // znaci.org 00003/2866-2868 (one book in three files): the title page, the colophon and the four pages of names
    id: 'boj-belokranjcev',
    title: 'Boj Belokranjcev',
    author: 'Rudi Vogrič',
    pdfPath: '/pdfs/boj-belokranjcev.pdf',
    thumbnail: '/images/pdf-thumbs/boj-belokranjcev.jpg',
    brigadeName: '',
    description: 'Knjiga o ratu u Beloj krajini (Partizanska knjiga, Ljubljana 1973). Iz nje su uneta četiri spiska: vod partizanske straže iz Dragatuša iz jeseni 1943, sa datumom rođenja i selom svakog borca (str. 342), poslanici prve okružne narodnooslobodilačke skupštine Bele krajine, koja se sastala 18. juna 1944. (str. 535), i poslanici sreskih skupština Metlika i Črnomelj iz jeseni 1944. (str. 536–537). Poslanici su označeni kao aktivisti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.',
  },
  {
    // znaci.org 00003/683, the pages of the people entered; the scan has no title page, the title describes it
    id: 'dotrscina-strijeljani',
    title: 'Streljani u Dotršćini 1941–1945. Životopisi',
    author: 'Autor nepoznat',
    pdfPath: '/pdfs/dotrscina-strijeljani.pdf',
    thumbnail: '/images/pdf-thumbs/dotrscina-strijeljani.jpg',
    brigadeName: '',
    description: 'Životopisi ljudi streljanih u Dotršćini, šumi kod Maksimira u Zagrebu, po abecednom redu, kucani na mašini oko 1980. Primerak sa kojeg smo radili nema naslovnu stranu ni ime autora, pa je naslov naš. Uneti su zarobljeni partizani i, označeni kao aktivisti, članovi KPJ i SKOJ-a, borci udarnih grupa i oni koje su streljali jer su pomagali partizane; taoci i drugi za koje u životopisu ne piše da su bili u NOP-u nisu uneti. Strane su blede i teško čitljive, zato uz svako ime stoji naš kratak izvod iz životopisa. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    // znaci.org 00003/679, the pages with names
    id: 'zagreb-spomenici-revolucije',
    title: 'Spomenici i spomen-obilježja radničkog pokreta i narodne revolucije u Zagrebu',
    author: 'Regionalni zavod za zaštitu spomenika kulture u Zagrebu',
    pdfPath: '/pdfs/zagreb-spomenici-revolucije.pdf',
    thumbnail: '/images/pdf-thumbs/zagreb-spomenici-revolucije.jpg',
    brigadeName: '',
    description: 'Popis spomenika, bista i spomen-ploča u Zagrebu sa tekstom svake od njih, kucan na mašini 1981. Uneta su imena sa 110 spomenika i ploča: pali borci iz zagrebačkih fabrika, škola, fakulteta, društava i okolnih sela, a kao aktivisti ilegalci, štampari i novinari koji su radili za NOP. Na nekim pločama borci i žrtve fašističkog terora stoje zajedno, bez razlike: ime sa takve ploče dodali smo samo zapisu borca za kojeg znamo i iz druge knjige. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što piše na ploči dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    // znaci.org 00003/667, the whole booklet
    id: 'krapina-uspomene-nob-u-kamenu',
    title: 'Uspomene NOB uklesane u kamenu',
    author: 'Antun Kozina',
    pdfPath: '/pdfs/krapina-uspomene-nob-u-kamenu.pdf',
    thumbnail: '/images/pdf-thumbs/krapina-uspomene-nob-u-kamenu.jpg',
    brigadeName: '',
    description: 'Šetnja po spomenicima krapinskog i pregradskog kraja sa tekstom svakog od njih (Krapina, 1966). Uneta su imena palih boraca sa spomenika i ploča u Krapini, Petrovskom, Žutnici, Putkovcu, Straži, Humu na Sutli, Pregradi, Marincima i Vinagori, a kao aktivisti prvi NOO opštine Hum na Sutli i oni koji su poginuli radeći za NOP; žrtve fašističkog terora nisu unete. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    // znaci.org 00003/506, the list alone (the book's pp. 10-358); the PDF there is the OCR's text set anew
    id: 'sibenik-zrtvama-do-pobjede-i-slobode',
    title: 'Žrtvama do pobjede i slobode',
    author: 'Dane Berović (ur.)',
    pdfPath: '/pdfs/sibenik-zrtvama-do-pobjede-i-slobode.pdf',
    thumbnail: '/images/pdf-thumbs/sibenik-zrtvama-do-pobjede-i-slobode.jpg',
    brigadeName: '',
    description: 'Zbornik poginulih boraca, žrtava fašističkog terora i žrtava rata šibenske općine 1941–1945. (Općinski odbor SUBNOR-a Šibenik, 1978), po abecednom redu, s rođenjem, putem u NOV i smrću svakoga od njih. Uneti su borci i, označeni kao aktivisti, oni za koje knjiga piše da su radili za NOP ili ga pomagali, članovi KPJ, SKOJ-a i NOO-a; ostale žrtve terora i rata nisu unete. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'knjazevac-pomenik',
    title: 'Pomenik žrtava Drugog svetskog rata područja opštine Knjaževac',
    author: 'Radiša Dragićević (prir.)',
    pdfPath: 'poreklo:knjazevac-pomenik',
    thumbnail: '/images/pdf-thumbs/knjazevac-pomenik.jpg',
    brigadeName: '',
    description: 'Svi stradali u Drugom svetskom ratu s područja opštine Knjaževac, po selima (str. 37–327), s rođenjem i smrću: partizani, četnici, streljani i civili zajedno. Uneti su partizanski borci i, označeni kao aktivisti, komunisti, skojevci, odbornici i saradnici partizana; četnici, civili i oni koje je osudila nova vlast nisu. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'iskra-in-plamen-padli',
    title: 'Iskra in plamen 3',
    author: 'Marjan Moškrič (ur.)',
    pdfPath: '/pdfs/iskra-in-plamen-padli.pdf',
    thumbnail: '/images/pdf-thumbs/iskra-in-plamen-padli.jpg',
    brigadeName: '',
    description: 'Iz zbornika o NOB u selima nekadašnje opštine Polje kod Ljubljane: „Svoja življenja so dali za svobodo”, umrli iz tih sela po selima, s godinama rođenja i smrti i mestom pogibije. Uneti su samo pali u NOV; umrli u internaciji i zatvorima, taoci i ostale žrtve nisu. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'cazinska-krajina-pali-borci',
    title: 'Stradanja u Cazinskoj krajini i antifašistička borba (1941–1945)',
    author: 'Dušan D. Miljković',
    pdfPath: '/pdfs/cazinska-krajina-pali-borci.pdf',
    thumbnail: '/images/pdf-thumbs/cazinska-krajina-pali-borci.jpg',
    brigadeName: '',
    description: 'Spisak palih boraca Cazinske krajine, po opštinama (Bihać, Bosanska Krupa, Cazin, Velika Kladuša) i selima, s imenom oca i godinama rođenja i pogibije. Spisak srpskih civilnih žrtava iz iste knjige nije unet. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'derventa-pali-borci',
    title: 'Radnički pokret i NOR Dervente – dokumenti i sjećanja',
    author: 'Midhat Dizdarević',
    pdfPath: '/pdfs/derventa-pali-borci.pdf',
    thumbnail: '/images/pdf-thumbs/derventa-pali-borci.jpg',
    brigadeName: '',
    description: 'Spisak palih boraca narodnooslobodilačkog rata s područja opštine Derventa, s rođenjem, jedinicom i mestom pogibije. Spisak žrtava fašističkog terora iz iste knjige nije unet. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'sanski-most-borci',
    title: 'Srez Sanski Most u NOB 1941–1945. godine, knj. III',
    author: 'Branko J. Bokan',
    pdfPath: '/pdfs/sanski-most-borci.pdf',
    thumbnail: '/images/pdf-thumbs/sanski-most-borci.jpg',
    brigadeName: '',
    description: 'Spiskovi boraca sanskog sreza po naseljima: poginuli u NOB, nosioci Partizanske spomenice 1941. i borci NOB živi 15. maja 1945, s rođenjem, zanimanjem, stupanjem u NOB i dužnošću. Iz trećeg spiska uneti su borci (borac, vojna dužnost ili čin, jedinica) i, označeni kao aktivisti, odbornici i članovi SKOJ-a i AFŽ-a bez vojne dužnosti; žrtve fašističkog terora nisu. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'rat-i-djeca-kozare',
    title: 'Rat i djeca Kozare — pali kao borci narodnooslobodilačkog rata',
    author: 'Dragoje Lukić',
    pdfPath: 'https://znaci.org/00001/106_8.htm',
    thumbnail: '/images/pdf-thumbs/rat-i-djeca-kozare.jpg',
    brigadeName: '',
    description: 'Iz knjige o deci Kozare u ratu, poglavlje „Pali kao borci narodnooslobodilačkog rata”: 370 kozarskih dečaka i devojčica mlađih od 15 godina koji su poginuli kao borci, po opštinama, s mestom i godinama rođenja i pogibije (tekst na znaci.org, bez skenirane knjige). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'krizani-v-boju-za-svobodo',
    title: 'Križani v boju za svobodo / S. Croce nella lotta per la libertà',
    author: 'Skupina avtorjev',
    pdfPath: '/pdfs/krizani-v-boju-za-svobodo.pdf',
    thumbnail: '/images/pdf-thumbs/krizani-v-boju-za-svobodo.jpg',
    brigadeName: '',
    description: 'Knjiga o ljudima sela Križ kod Trsta u ratu: životopisi palih (uneti su oni koji su bili u partizanima ili u vojsci i, označeni kao aktivisti, aktivisti Osvobodilne fronte i terenci), i tabele Križana u NOVJ i boraca NOV koji su živeli u Križu, s ocem, rođenjem, stupanjem u NOV, činom i jedinicom. Dobrovoljci u Španiji, Križani u italijanskim jedinicama i deportirci nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'vinodolska-selca',
    title: 'Vinodolska Selca u borbi',
    author: 'Vinko Antić',
    pdfPath: '/pdfs/vinodolska-selca.pdf',
    thumbnail: '/images/pdf-thumbs/vinodolska-selca.jpg',
    brigadeName: '',
    description: 'Iz priloga knjige o Selcima kod Crikvenice u ratu: spisak boraca iz Selaca poginulih u NOB, s dužnošću, jedinicom, rođenjem i pogibijom, i prvoborci i nosioci Partizanske spomenice 1941. Uneti su i, označeni kao aktivisti, saradnici NOP-a pogubljeni u logorima. Spisak organizovanih učesnika NOB (samo imena, s članicama AFŽ-a i odbornicima) i spiskovi žrtava nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'susak-rijeka-spomenica',
    title: 'Sušak i Rijeka u NOB — nosioci Partizanske spomenice 1941',
    author: 'Radule Butorović',
    pdfPath: '/pdfs/susak-rijeka-spomenica.pdf',
    thumbnail: '/images/pdf-thumbs/susak-rijeka-spomenica.jpg',
    brigadeName: '',
    description: 'Iz priloga knjige o Sušaku i Rijeci u NOB: nosioci Partizanske spomenice 1941. s područja opštine Rijeka, ime i mesto, kako ih je sastavio opštinski odbor SUBNOR-a. Spiskovi članova KPJ i SKOJ-a iz 1941. poginulih u NOB nisu uneti, jer ne kažu ko je bio borac. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'zene-vi-korpus-poginule',
    title: 'Žene Hrvatske u narodnooslobodilačkoj borbi — poginule drugarice borci VI. korpusa',
    author: 'Zbornik',
    pdfPath: '/pdfs/zene-vi-korpus-poginule.pdf',
    thumbnail: '/images/pdf-thumbs/zene-vi-korpus-poginule.jpg',
    brigadeName: '',
    description: 'Iz zbornika dokumenata o ženama Hrvatske u NOB (dokument 427): popis poginulih drugarica boraca i rukovodilaca u jedinicama VI. korpusa NOVJ, koji je štab korpusa sastavio 23. decembra 1944, s dužnošću i jedinicom, godinom i mestom rođenja i time kada je i u kojoj borbi poginula. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'ludbreg-poginuli',
    title: 'Dvadeset osma slavonska NO udarna divizija u sjeverozapadnoj Hrvatskoj i u dvije borbe za oslobođenje Ludbrega',
    author: 'Radojica Nenezić i drugi',
    pdfPath: '/pdfs/ludbreg-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/ludbreg-poginuli.jpg',
    brigadeName: '',
    description: 'Spiskovi boraca poginulih u dve borbe za Ludbreg: 17. slavonske brigade u Ludbregu i Šemovcu 3. oktobra 1943, brigade »Braća Radić« kod Šemovca istog dana i 17. slavonske u Ludbregu 6. jula 1944 (str. 84–85, 287–289), s godinom i mestom rođenja. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'dolomiti-v-nob-3',
    title: 'Dolomiti v NOB (3)',
    author: 'Rudolf Hribernik - Svarun',
    pdfPath: '/pdfs/dolomiti-v-nob-3.pdf',
    thumbnail: '/images/pdf-thumbs/dolomiti-v-nob-3.jpg',
    brigadeName: '',
    description: 'Narodni heroji Dolomita, brda zapadno od Ljubljane, nosioci Spomenice 1941. i prvoborci koji su poginuli, s datumom i mestom rođenja (str. 667–671). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'sanitetska-sluzba-lekari',
    title: 'Sanitetska služba u NOR-u 1941–1945, knjiga IV — spisak lekara poginulih u NOR-u',
    author: 'Zbornik radova',
    pdfPath: 'https://znaci.org/00001/199_15.htm',
    thumbnail: '/images/pdf-thumbs/sanitetska-sluzba-lekari.jpg',
    brigadeName: '',
    description: 'Lekari koji su izgubili život u ratu, s kratkom biografijom: odakle su, kada su stupili u NOVJ, dužnost i jedinica, smrt (tekst na znaci.org, bez skenirane knjige). Uneti su oni koji su bili u vojsci, a lekari koji su kao saradnici pokreta ubijeni u pozadini (organizovali ustanak, krili i lečili partizane) označeni su kao aktivisti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'korosko-zdravstvo',
    title: 'Koroško partizansko zdravstvo — seznami pacientov in osebja',
    author: 'Anton Ikovic, Marijan Linasi',
    pdfPath: '/pdfs/korosko-zdravstvo.pdf',
    thumbnail: '/images/pdf-thumbs/korosko-zdravstvo.jpg',
    brigadeName: '',
    description: 'Ranjeni i bolesni borci i aktivisti u Koruškoj do februara 1944, pacijenti koruških partizanskih bolnica, koruški borci lečeni van bolnica i sanitetsko osoblje, s kratkom biografijom (str. 282–355). Uneti su borci i osoblje partizanskih bolnica, a politički radnici na terenu i lekari i medicinske sestre koji su partizanima slali lekove označeni su kao aktivisti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'artileristi-prekomorci',
    title: 'Artileristi prekomorci',
    author: 'Karel Levičnik',
    pdfPath: '/pdfs/artileristi-prekomorci.pdf',
    thumbnail: '/images/pdf-thumbs/artileristi-prekomorci.jpg',
    brigadeName: '',
    description: 'Spisak poginulih artiljeraca prekomoraca, Slovenaca i Istrana koji su iz Italije i Afrike došli u artiljerijske jedinice formirane na Visu i u Italiji, i spisak komandanata i komesara tih jedinica (str. 227–234). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'virovitica-spomenica-1941',
    title: 'Virovitica u narodnooslobodilačkoj borbi i socijalističkoj revoluciji',
    author: 'Savo Velagić',
    pdfPath: '/pdfs/virovitica-spomenica-1941.pdf',
    thumbnail: '/images/pdf-thumbs/virovitica-spomenica-1941.jpg',
    brigadeName: '',
    description: 'Nosioci Partizanske spomenice 1941 iz opštine Virovitica, četrnaest biografija uz fotografije (str. 221–239). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'vis-zrtve-nob',
    title: 'Vis 1941–1945',
    author: 'Veseljko Huljić',
    pdfPath: '/pdfs/vis-zrtve-nob.pdf',
    thumbnail: '/images/pdf-thumbs/vis-zrtve-nob.jpg',
    brigadeName: '',
    description: 'Žrtve tokom NOB-a sa spomen-ploča viškog otočja (str. 516–520): poginuli u borbama i umrli od rana i bolesti iz Visa, Komiže, Biševa, Oključne i sela pod Humom, samo ime i ime oca. Taoci koje su Italijani streljali 1943. i umrli u ustaškim zatvorima nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu sa ostrva koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'xxxi-divizija-stabi',
    title: 'Med Triglavom in Trstom — Zgodovina XXXI. divizije',
    author: 'Stanko Petelin-Vojko',
    pdfPath: '/pdfs/xxxi-divizija-stabi.pdf',
    thumbnail: '/images/pdf-thumbs/xxxi-divizija-stabi.jpg',
    brigadeName: '',
    description: 'Štabovi XXXI. divizije i njenih brigada, Gradnikove, Prešernove i Vojkove (str. 557–562): komandanti, komesari, njihovi zamenici i načelnici štaba, svaki s danima kad je bio na dužnosti, i ko je od njih poginuo. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: '15-brigada-stabi',
    title: 'Petnajsta brigada',
    author: 'Mile Pavlin',
    pdfPath: '/pdfs/15-brigada-stabi.pdf',
    thumbnail: '/images/pdf-thumbs/15-brigada-stabi.jpg',
    brigadeName: '',
    description: 'Komandanti, politički komesari, njihovi zamenici i načelnici štaba 15. slovenačke brigade i komandanti i komesari njenih bataljona (str. 447–450), svaki s danima kad je bio na dužnosti i, gde je dužnost tako završio, da je ranjen, oboleo ili poginuo. Brigada nije na sajtu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: '15-divizija-stabi',
    title: 'Petnajsta divizija',
    author: 'Lado Ambrožič-Novljan',
    pdfPath: '/pdfs/15-divizija-stabi.pdf',
    thumbnail: '/images/pdf-thumbs/15-divizija-stabi.jpg',
    brigadeName: '',
    description: 'Komandni sastav 15. divizije NOV i PO Slovenije (str. 583–584): komandanti, politički komesari, njihovi zamenici i pomoćnici i načelnici štaba, svaki s danima kad je bio na dužnosti. Divizija nije na sajtu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'jb-odred-stabi',
    title: 'Jeseniško-bohinjski odred',
    author: 'Mile Pavlin',
    pdfPath: '/pdfs/jb-odred-stabi.pdf',
    thumbnail: '/images/pdf-thumbs/jb-odred-stabi.jpg',
    brigadeName: '',
    description: 'Štabovi Jeseničko-bohinjskog odreda, njegova tri bataljona i školskog logora, avgust 1944 – maj 1945 (str. 354–356): komandanti, politički komesari, njihovi pomoćnici i zamenici i načelnik štaba, svaki s danima kad je bio na dužnosti. Odred nije na sajtu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'banijski-odredi-kadar',
    title: 'Banijski partizanski odredi — pregled starešinskog kadra',
    author: 'Ljuban Đurić',
    pdfPath: '/pdfs/banijski-odredi-kadar.pdf',
    thumbnail: '/images/pdf-thumbs/banijski-odredi-kadar.jpg',
    brigadeName: '',
    description: 'Starešine banijskih partizanskih odreda 1941–1945 (str. 372–378): malih odreda i seoskih grupa boraca 1941, Banijskog partizanskog odreda i njegovih bataljona, udarnih bataljona, partizanskih četa i dva odreda Banije 1944, po dužnostima. Odredi nisu na sajtu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'letalci-prekomorci-kader',
    title: 'Letalci prekomorci',
    author: 'Rafael Perhauc',
    pdfPath: '/pdfs/letalci-prekomorci-kader.pdf',
    thumbnail: '/images/pdf-thumbs/letalci-prekomorci-kader.jpg',
    brigadeName: '',
    description: 'Rukovodeći kadar 1. i 2. lovačke eskadrile NOVJ, vazduhoplovnog odreda NOVJ u Alžiru i 1. vazduhoplovnog puka (str. 322–325): čin i dužnost svakog, s danima kad je bio na njoj. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'niksicki-odred-pali-borci',
    title: 'Nikšićki odred',
    author: 'Gojko Miljanić',
    pdfPath: '/pdfs/niksicki-odred-pali-borci.pdf',
    thumbnail: '/images/pdf-thumbs/niksicki-odred-pali-borci.jpg',
    brigadeName: '',
    description: 'Imena palih boraca sa područja bivšeg nikšićkog sreza i opštine Herceg-Novi (str. 393–420): mesto i godina rođenja, mesto i godina pogibije; i narodni heroji Nikšića i Herceg-Novog, sa biografijom svakog (str. 423–427). Skoro svi su prošli kroz Nikšićki odred, a pali su u brigadama, u odredu i na drugim dužnostima. Stranice na znaci.org nemaju tekst, samo slike: imena su pročitana sa slika. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'teslic-u-nob-borci',
    title: 'Teslić u NOB',
    author: 'Advan Hozić',
    pdfPath: '/pdfs/teslic-u-nob-borci.pdf',
    thumbnail: '/images/pdf-thumbs/teslic-u-nob-borci.jpg',
    brigadeName: '',
    description: 'Spisak boraca narodnooslobodilačkog rata opštine Teslić (str. 234–267) i spisak poginulih i umrlih boraca (str. 269–279), sa biografijom svakog. Spiskovi uz borce broje i odbornike i saradnike NOP-a: uneti su samo oni za koje zapis kaže da su bili borci ili u NOVJ, ili navodi vojnu dužnost ili jedinicu vojske. Stranice na znaci.org nemaju tekst, samo slike: imena su pročitana sa slika. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'lovcenski-odred-pali-borci',
    title: 'Lovćenski partizanski odred',
    author: 'Đuro Vujović',
    pdfPath: '/pdfs/lovcenski-odred-pali-borci.pdf',
    thumbnail: '/images/pdf-thumbs/lovcenski-odred-pali-borci.jpg',
    brigadeName: '',
    description: 'Poginuli, streljani i umrli borci NOR-a 1941–1945. sa teritorije Lovćenskog NOP odreda, po srezovima (cetinjski, barski, kotorski) i selima, sa biografijom svakog (str. 611–713). Autor u pale borce broji sve iz pokreta koji su izgubili život, i aktiviste, a žrtve terora ne; uneti su svi. Stranice na znaci.org nemaju tekst, samo slike: imena su pročitana sa slika. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'krusevac-1944-poginuli',
    title: 'Oslobođenje Kruševca 1944. godine',
    author: 'Grupa autora',
    pdfPath: '/pdfs/krusevac-1944-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/krusevac-1944-poginuli.jpg',
    brigadeName: '',
    description: 'Spisak boraca poginulih u borbama za oslobođenje Kruševca septembra i oktobra 1944, po jedinicama: 4. proleterska crnogorska, 3, 6. i 17. srpska brigada i Komanda kruševačkog vojnog područja (str. 273–283), s rođenjem i smrću. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'u-rovovima-srema-poginuli',
    title: 'U rovovima Srema',
    author: 'Milorad Gončin',
    pdfPath: '/pdfs/u-rovovima-srema-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/u-rovovima-srema-poginuli.jpg',
    brigadeName: '',
    description: 'Spisak boraca poginulih na Sremskom frontu (str. 230–267), po brigadama i po mestu gde su pali, samo imena, ponekad s dužnošću. Knjiga nije vezana za jednu jedinicu. Gde po imenu, brigadi i mestu pogibije sigurno znamo da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'sremski-front-poginuli',
    title: 'Sremski front',
    author: 'Dragoljub Tmušić',
    pdfPath: '/pdfs/sremski-front-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/sremski-front-poginuli.jpg',
    brigadeName: '',
    description: 'Spiskovi boraca poginulih na Sremskom frontu od oktobra 1944. do aprila 1945, po divizijama i brigadama, svaki posle kratke istorije jedinice: samo imena, ponekad s očevim inicijalom. Knjiga nije vezana za jednu jedinicu. Gde po imenu, brigadi i vremenu pogibije sigurno znamo da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Spiskovi palih crvenoarmejaca s kraja knjige nisu uneti.'
  },
  {
    id: '1-krajiska',
    title: 'Prva krajiška udarna proleterska brigada',
    author: 'Milorad Gončin, Stevo Rauš',
    pdfPath: '/pdfs/1-krajiska.pdf',
    thumbnail: '/images/pdf-thumbs/1-krajiska.jpg',
    brigadeName: '1. krajiška proleterska udarna brigada',
    description: 'Spisak poginulih, umrlih i nestalih boraca brigade, 2.127 imena: rođenje, kada su stupili u NOB i u brigadu, četa i bataljon, dužnost, kada i gde su pali i gde su sahranjeni (str. 331–442). Podatke je istražio i obradio Slobodan Spegar Spego.'
  },
  {
    id: '13-krajiska',
    title: 'Trinaesta krajiška brigada',
    author: 'Milan N. Zorić',
    pdfPath: '/pdfs/13-krajiska.pdf',
    thumbnail: '/images/pdf-thumbs/13-krajiska.jpg',
    brigadeName: '13. krajiška brigada',
    description: 'Dva spiska: borci i rukovodioci koji su bili u brigadi u avgustu i septembru 1943, s mestom, dužnošću i, za poginule, kada su pali i gde su sahranjeni; članovi KPJ partijske organizacije brigade u maju 1945, s danom prijema u Partiju i dužnošću (str. 365–404).'
  },
  {
    id: 'mostarski-bataljon',
    title: 'Mostarski bataljon',
    author: 'Enver Ćemalović',
    pdfPath: '/pdfs/mostarski-bataljon.pdf',
    thumbnail: '/images/pdf-thumbs/mostarski-bataljon.jpg',
    brigadeName: 'Mostarski bataljon',
    description: 'Borci Konjičkog bataljona (septembar 1941 — jun 1942), Mostarskog bataljona (jun 1942 — jun 1943) i Mostarskog bataljona u Mostarskom partizanskom odredu (jun 1943 — maj 1944), svaki s kratkim životopisom: rođenje, zanimanje, SKOJ i KPJ, dolazak u bataljon, dužnost i sudbina (str. 329–392).'
  },
  {
    id: 'cacanski-odred',
    title: 'Čačanski narodnooslobodilački partizanski odred „Dr Dragiša Mišović“',
    author: 'Milojica Pantelić, Radovan M. Marinković, Vladimir Nikšić',
    pdfPath: '/pdfs/cacanski-odred.pdf',
    thumbnail: '/images/pdf-thumbs/cacanski-odred.jpg',
    brigadeName: 'Čačanski NOP odred „Dr Dragiša Mišović“',
    description: 'Pali borci odreda, po krajevima (Dragačevo, Ljubić, Trnava, Takovo, Čačak) i selima: otac, zanimanje, rođenje, bataljon u kome je borac bio i kako je i gde poginuo.'
  },
  {
    id: '5-srpska',
    title: 'Peta srpska NOU brigada',
    author: 'Stanimir Jovanović, Dragoljub Mirčetić',
    pdfPath: '/pdfs/5-srpska.pdf',
    thumbnail: '/images/pdf-thumbs/5-srpska.jpg',
    brigadeName: '5. srpska brigada',
    description: 'Spisak poginulih i umrlih boraca i rukovodilaca brigade (prilog br. 2): godina i mesto rođenja, zanimanje, kada je ko stupio u NOVJ, bataljon i dužnost, kada i gde je pao i gde je sahranjen (str. 450–510).'
  },
  {
    id: '18-srpska',
    title: 'Osamnaesta srpska brigada',
    author: 'Krstivoje Milosavljević',
    pdfPath: '/pdfs/18-srpska.pdf',
    thumbnail: '/images/pdf-thumbs/18-srpska.jpg',
    brigadeName: '18. srpska brigada',
    description: '„Oni su se borili u 18. srpskoj brigadi“: 5.047 boraca i rukovodilaca brigade po autorovom računu, od toga 780 poginulih, 787 ranjenih, 47 nestalih i 49 umrlih od bolesti, s godinom i mestom rođenja, dužnošću i time gde je ko pao ili bio ranjen (str. 313–426). Spisak je sastavljen iz evidencije SUBNOR-a, ratne sanitetske dokumentacije 25. divizije i sačuvanih dokumenata brigade.'
  },
  {
    id: 'cacanski-kraj-pali',
    title: 'Čačanski kraj u NOB — pali borci i žrtve',
    author: 'Grupa autora',
    pdfPath: '/pdfs/cacanski-kraj-pali.pdf',
    thumbnail: '/images/pdf-thumbs/cacanski-kraj-pali.jpg',
    brigadeName: '',
    description: 'Poginuli i stradali iz čačanskog kraja 1941–1945, po krajevima (Dragačevo, Ljubić, Takovo, Trnava, Čačak) i selima: otac, zanimanje, rođenje, jedinica i kako je ko poginuo. Uneti su borci i, označeni kao aktivisti, članovi KPJ i SKOJ-a, odbornici, saradnici NOP-a i radnici partizanskih radionica 1941; civilne žrtve i četnici nisu. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'pozega-pali',
    title: 'Požega u NOR i revoluciji 1941—1945',
    author: 'Jovan R. Radovanović',
    pdfPath: '/pdfs/pozega-pali.pdf',
    thumbnail: '/images/pdf-thumbs/pozega-pali.jpg',
    brigadeName: '',
    description: 'Prilog Dragoljuba Munjića: spisak palih boraca NOR-a, žrtava fašističkog terora i civilnih žrtava rata u srezu požeškom, po selima, s rođenjem, jedinicom i time kako je ko poginuo. Uneti su borci i, označeni kao aktivisti, saradnici NOP-a, odbornici i radnici partizanskih radionica; civilne žrtve i vojnici bivše jugoslovenske vojske nisu. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'na-moravi-cuprija',
    title: 'Hronika Ćuprije',
    author: 'Dimitrije Đulić, Miodrag Milačić',
    pdfPath: '/pdfs/na-moravi-cuprija.pdf',
    thumbnail: '/images/pdf-thumbs/na-moravi-cuprija.jpg',
    brigadeName: '',
    description: 'Istorija Ćuprije i sreza Ravaničkog do 1945 (na koricama „Na Moravi Ćuprija“). Uneti su prvoborci kraja iz 1941. (str. 337–338) i, iz priloga, spisak palih boraca NOB-a po selima sreza i u Ćupriji (str. 379–383), s godinama sa njihovih slika, i članovi prvih partijskih ćelija, SKOJ-a i narodnooslobodilačkih odbora 1944–1945 (str. 385–395), označeni kao aktivisti. Žrtve fašističkog terora, koje su u istom spisku, nisu unete. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: '4-pomorski-sektor',
    title: 'Četvrti pomorski obalni sektor Mornarice NOVJ',
    author: 'Kažimir Pribilović',
    pdfPath: '/pdfs/4-pomorski-sektor.pdf',
    thumbnail: '/images/4-pomorski-sektor.jpg',
    brigadeName: 'IV pomorski obalni sektor',
    description: 'Popis boraca IV POS-a 1943–1945, koji su sastavili Sekcija boraca sektora i autor (4.702 imena, sa mestom odakle je ko), i poginuli i umrli borci sektora, sa dužnošću i kako su pali (str. 418–478).'
  },
  {
    id: '4-pomorski-sektor-stab',
    title: 'Četvrti pomorski obalni sektor Mornarice NOVJ — štab IV POS-a',
    author: 'Kažimir Pribilović',
    pdfPath: '/pdfs/4-pomorski-sektor-stab.pdf',
    thumbnail: '/images/pdf-thumbs/4-pomorski-sektor-stab.jpg',
    brigadeName: 'IV pomorski obalni sektor',
    description: 'Komandanti, politički komesari, njihovi pomoćnici i načelnici štaba sektora, s vremenom kad je ko bio na dužnosti (Prilog X, str. 485)'
  },
  {
    id: 'viski-bataljon',
    title: 'Vis 1941-1945',
    author: 'Veseljko Huljić',
    pdfPath: '/pdfs/viski-bataljon.pdf',
    thumbnail: '/images/pdf-thumbs/viski-bataljon.jpg',
    brigadeName: 'Viški dobrovoljački bataljon',
    description: 'Spisak boraca Viškog dobrovoljačkog bataljona na Visu krajem januara 1944: komanda, čete, vodovi i desetine Biševa i Oključne (str. 538–539).'
  },
  {
    id: 'kokrski-odred-1',
    title: 'Kokrški odred - narodnoosvobodilni boj pod Karavankami I',
    author: 'Ivan Jan',
    pdfPath: '/pdfs/kokrski-odred-1.pdf',
    thumbnail: '/images/pdf-thumbs/kokrski-odred.jpg',
    brigadeName: 'Kokrški odred',
    description: 'Spisak boraca Kokrškog odreda prvog sastava, jun 1942 - januar 1943, po štabu, bataljonima i četama: odakle je ko, dužnosti i šta je s kim bilo (str. 509–525).'
  },
  {
    id: 'kokrski-odred',
    title: 'Kokrški odred - narodnoosvobodilni boj pod Karavankami III',
    author: 'Ivan Jan',
    pdfPath: '/pdfs/kokrski-odred.pdf',
    thumbnail: '/images/pdf-thumbs/kokrski-odred.jpg',
    brigadeName: 'Kokrški odred',
    description: 'Spisak boraca Drugog kokrškog odreda, autorova rekonstrukcija po spiskovima i dokumentima odreda: štabovi, obaveštajni centar i tačke, kurirske stanice, sanitet, radionice i bataljoni po četama i periodima, s godinom rođenja i ko je pao (str. 453–478).'
  },
  {
    id: 'cankarjev-bataljon',
    title: 'Cankarjev bataljon in dražgoška bitka',
    author: 'Ivan Jan',
    pdfPath: '/pdfs/cankarjev-bataljon.pdf',
    thumbnail: '/images/pdf-thumbs/cankarjev-bataljon.jpg',
    brigadeName: 'Cankarjev bataljon',
    description: 'Formacija bataljona u Dražgošama, španski borci i narodni heroji, poginuli cankarjevci po bitkama 1941–1942, preživeli nosioci Spomenice 1941. i ostali preživeli učesnici dražgoške bitke (str. 338–346).'
  },
  {
    id: 'novosadski-odred',
    title: 'Novosadski partizanski odred - dva puta rođen',
    author: 'Vanja Sanader',
    pdfPath: '/pdfs/novosadski-odred.pdf',
    thumbnail: '/images/pdf-thumbs/novosadski-odred.jpg',
    brigadeName: 'Novosadski partizanski odred',
    description: 'Popis pripadnika Novosadskog partizanskog odreda 1941. i 1944. godine: ime, dužnost, odakle je ko i od kada (str. 85–92).'
  },
  {
    id: 'deveta',
    title: 'Deveta brigada II',
    author: 'Velimir Kraševec-Igor',
    pdfPath: '/pdfs/deveta.pdf',
    thumbnail: '/images/pdf-thumbs/deveta.jpg',
    brigadeName: 'Deveta brigada (Kočevska)',
    description: 'Seznam borcev IX. SNOB Kočevske: ime, godina i mesto rođenja, a za poginule godina i mesto pogibije (str. 425–446).'
  },
  {
    id: 'deveta-kader',
    title: 'Deveta brigada II — poveljniški kader',
    author: 'Velimir Kraševec-Igor',
    pdfPath: '/pdfs/deveta-kader.pdf',
    thumbnail: '/images/pdf-thumbs/deveta-kader.jpg',
    brigadeName: 'Deveta brigada',
    description: 'Komandanti, politički komesari, njihovi zamenici i načelnici štaba brigade i komandanti i komesari bataljona, s vremenom na dužnosti i ko je pao na dužnosti (str. 401–404)'
  },
  {
    id: '4-prekomorska',
    title: 'Četrta prekomorska brigada',
    author: 'Edvin Pervanje, Jože A. Hočevar',
    pdfPath: '/pdfs/4-prekomorska.pdf',
    thumbnail: '/images/pdf-thumbs/4-prekomorska.jpg',
    brigadeName: '4. prekomorska brigada',
    description: 'Spisak poginulih i umrlih boraca i komandni kadar brigade: štab, komanda mesta, bataljoni, samostalna četa i komande četa (str. 327–333).'
  },
  {
    id: '9-srpska',
    title: 'Deveta srpska udarna brigada u stroju i s narodom',
    author: 'spomen-knjiga',
    pdfPath: '/pdfs/9-srpska.pdf',
    thumbnail: '/images/pdf-thumbs/9-srpska.jpg',
    brigadeName: '9. srpska brigada',
    description: 'Stroj u Rečici: 377 boraca na dan formiranja, 11. marta 1944; komandni sastav brigade, bataljona i četa sa datumima dužnosti; bolničarke i borci, stroj žena. Imenik boraca s kratkim životopisom (str. 47–372) znaci.org nema.'
  },
  {
    id: 'kozjanski-odred',
    title: 'Kozjanski odred II',
    author: 'Tomaž Teropšič',
    pdfPath: '/pdfs/kozjanski-odred.pdf',
    thumbnail: '/images/pdf-thumbs/kozjanski-odred.jpg',
    brigadeName: 'Kozjanski odred',
    description: 'Seznam borcev in bork Kozjanskega odreda: 3.495 osoba od osnivanja do rasformiranja, s datumom i mestom rođenja, dolaskom u NOV, zanimanjem i napomenom (gde je ko bio, ko je pao); stranice su ovde crno-bele, tekst kao u knjizi.'
  },
  {
    id: 'proleterski-bataljon-bk',
    title: 'Proleterski bataljon Bosanske krajine',
    author: 'Savo Trikić, Dušan Repajić',
    pdfPath: '/pdfs/proleterski-bataljon-bk.pdf',
    thumbnail: '/images/pdf-thumbs/proleterski-bataljon-bk.jpg',
    brigadeName: 'Proleterski bataljon Bosanske krajine',
    description: 'Spisak boraca bataljona: biografija svakog, uz njegovu fotografiju, od rođenja i dolaska u Kozaračku, Grmečku ili Drvarsku proletersku četu do pogibije ili kraja rata (str. 256–362).'
  },
  {
    id: '1-tenkovski-bataljon',
    title: 'Prvi tenkovski bataljon',
    author: 'Vujo Vidaković',
    pdfPath: '/pdfs/1-tenkovski-bataljon.pdf',
    thumbnail: '/images/pdf-thumbs/1-tenkovski-bataljon.jpg',
    brigadeName: 'Prvi tenkovski bataljon',
    description: 'Popis pripadnika Tenkovskog voda Grupe partizanskih odreda za Liku, Tenkovske čete 1. korpusa i Tenkovskog bataljona Glavnog štaba NOV i PO Hrvatske (251 ime, str. 337–340).'
  },
  {
    id: '3-diverzantski-odred',
    title: 'Treći diverzantski odred',
    author: 'Vukašin Karanović',
    pdfPath: '/pdfs/3-diverzantski-odred.pdf',
    thumbnail: '/images/pdf-thumbs/3-diverzantski-odred.jpg',
    brigadeName: 'Treći diverzantski odred',
    description: 'Pregled boraca i starešina 3. diverzantske grupe, čete, bataljona i odreda (imena, sa oznakom poginulih i umrlih posle rata) i pregled poginulih diverzanata sa dužnošću i godinom (prilog IV, str. 587–591).'
  },
  {
    id: '1-2-prekomorska',
    title: 'Prva in druga prekomorska brigada',
    author: 'Srečko Vilhar, Albert Klun',
    pdfPath: '/pdfs/1-2-prekomorska.pdf',
    thumbnail: '/images/pdf-thumbs/1-2-prekomorska.jpg',
    brigadeName: '1. i 2. prekomorska brigada',
    description: 'Spisak poginulih boraca i borkinja obe brigade (rođenje, kada i gde je ko pao) i komandni kadar u logorima Carbonara i Gravina, na Korčuli, Hvaru i Visu, i komande četa (str. 357–372).'
  },
  {
    id: '5-prekomorska',
    title: 'Peta prekomorska brigada',
    author: 'Albert Klun, Rado Bordon i dr.',
    pdfPath: '/pdfs/5-prekomorska.pdf',
    thumbnail: '/images/pdf-thumbs/5-prekomorska.jpg',
    brigadeName: '5. prekomorska brigada',
    description: 'Spisak poginulih boraca i borkinja (256: rođenje, kada i gde je ko pao) i komandni kadar brigade, bataljona i četa (str. 283–301).'
  },
  {
    id: 'sercerjeva',
    title: 'Šercerjeva brigada I',
    author: 'Lado Ambrožič-Novljan',
    pdfPath: '/pdfs/sercerjeva.pdf',
    thumbnail: '/images/pdf-thumbs/sercerjeva.jpg',
    brigadeName: 'Šercerjeva brigada',
    description: 'Spisak dobrovoljaca Šercerjeve brigade od osnivanja 6. oktobra 1942. do kraja februara 1943. (ime, partizansko ime i mesto) i spisak poginulih do kraja 1943, po mestu i danu pogibije (str. 509–523).'
  },
  {
    id: 'kosovelova',
    title: 'Kosovelova brigada',
    author: 'Stanko Petelin',
    pdfPath: '/pdfs/kosovelova.pdf',
    thumbnail: '/images/pdf-thumbs/kosovelova.jpg',
    brigadeName: 'Kosovelova brigada',
    description: 'Spisak poginulih, nestalih i umrlih od rana (504 imena: rođenje, mesto, kada i gde je ko pao) i komandni kadar brigade i njenih bataljona sa datumima dužnosti (str. 803–824).'
  },
  {
    id: 'eskadrile-novj',
    title: 'Prva i druga eskadrila NOVJ',
    author: 'Predrag Pejčić',
    pdfPath: '/pdfs/eskadrile-novj.pdf',
    thumbnail: '/images/pdf-thumbs/eskadrile-novj.jpg',
    brigadeName: '1. i 2. eskadrila NOVJ',
    description: 'Spiskovi ljudstva prve i druge eskadrile NOVJ (352. i 351. skvadron RAF-a): broj, čin, dužnost, rođenje i kako je ko došao u eskadrile, sa Bliskog istoka, iz italijanskog zarobljeništva ili iz zemlje; na kraju imena čija eskadrila nije utvrđena (str. 331–354).'
  },
  {
    id: '42-vazduhoplovna',
    title: '42. vazduhoplovna divizija',
    author: 'Predrag Pejčić',
    pdfPath: '/pdfs/42-vazduhoplovna.pdf',
    thumbnail: '/images/pdf-thumbs/42-vazduhoplovna.jpg',
    brigadeName: '42. vazduhoplovna divizija',
    description: 'Spisak ljudstva divizije po pukovima (421, 422. i 423. vazduhoplovni puk), štabu, samostalnoj četi i aeroplanskim radionicama: čin i dužnost (str. 291–321).'
  },
  {
    id: 'bitka-kod-oborova-poginuli',
    title: 'Bitka kod Oborova',
    author: 'Milan Brunović, Tomo Sović',
    pdfPath: '/pdfs/bitka-kod-oborova-poginuli.pdf',
    thumbnail: '/images/pdf-thumbs/bitka-kod-oborova-poginuli.jpg',
    brigadeName: '',
    description: 'Imena 128 boraca 2. moslavačke brigade i Posavskog partizanskog odreda poginulih kod Oborova 29. marta 1944 (str. 158–160). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'zrtve-rata-1964-slo',
    title: 'Žrtve rata 1941–1945: SR Slovenija',
    author: 'Savezni zavod za statistiku (popis 1964); Muzej žrtava genocida',
    pdfPath: 'https://www.muzejgenocida.rs/wp-content/uploads/2024/03/Slo.pdf',
    thumbnail: '/images/pdf-thumbs/zrtve-rata-1964-slo.jpg',
    brigadeName: '',
    description: 'Popis žrtava rata iz 1964, sa područja Slovenije, po opštinama i selima: uneti su samo borci NOB-a koji su poginuli ili umrli u ratu, ne i žrtve terora. Popis nije vezan za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što popis kaže o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica. Popis je objavio Muzej žrtava genocida.'
  },
  {
    id: 'zrtve-rata-1964-hrv',
    title: 'Žrtve rata 1941–1945: SR Hrvatska',
    author: 'Savezni zavod za statistiku (popis 1964); Muzej žrtava genocida',
    pdfPath: 'https://www.muzejgenocida.rs/wp-content/uploads/2024/03/Hrv.pdf',
    thumbnail: '/images/pdf-thumbs/zrtve-rata-1964-hrv.jpg',
    brigadeName: '',
    description: 'Popis žrtava rata iz 1964, sa područja Hrvatske, po opštinama i selima: uneti su samo borci NOB-a koji su poginuli ili umrli u ratu, ne i žrtve terora. Popis nije vezan za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što popis kaže o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica. Popis je objavio Muzej žrtava genocida.'
  },
  {
    id: 'zrtve-rata-1964-bih',
    title: 'Žrtve rata 1941–1945: SR Bosna i Hercegovina',
    author: 'Savezni zavod za statistiku (popis 1964); Muzej žrtava genocida',
    pdfPath: 'https://www.muzejgenocida.rs/wp-content/uploads/2024/03/BiH.pdf',
    thumbnail: '/images/pdf-thumbs/zrtve-rata-1964-bih.jpg',
    brigadeName: '',
    description: 'Popis žrtava rata iz 1964, sa područja Bosne i Hercegovine, po opštinama i selima: uneti su samo borci NOB-a koji su poginuli ili umrli u ratu, ne i žrtve terora. Popis nije vezan za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što popis kaže o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica. Popis je objavio Muzej žrtava genocida.'
  },
  {
    id: 'zrtve-rata-1964-crg',
    title: 'Žrtve rata 1941–1945: SR Crna Gora',
    author: 'Savezni zavod za statistiku (popis 1964); Muzej žrtava genocida',
    pdfPath: 'https://www.muzejgenocida.rs/wp-content/uploads/2024/03/Crg.pdf',
    thumbnail: '/images/pdf-thumbs/zrtve-rata-1964-crg.jpg',
    brigadeName: '',
    description: 'Popis žrtava rata iz 1964, sa područja Crne Gore, po opštinama i selima: uneti su samo borci NOB-a koji su poginuli ili umrli u ratu, ne i žrtve terora. Popis nije vezan za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što popis kaže o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica. Popis je objavio Muzej žrtava genocida.'
  },
  {
    id: 'zrtve-rata-1964-mak',
    title: 'Žrtve rata 1941–1945: SR Makedonija',
    author: 'Savezni zavod za statistiku (popis 1964); Muzej žrtava genocida',
    pdfPath: 'https://www.muzejgenocida.rs/wp-content/uploads/2024/03/Mak.pdf',
    thumbnail: '/images/pdf-thumbs/zrtve-rata-1964-mak.jpg',
    brigadeName: '',
    description: 'Popis žrtava rata iz 1964, sa područja Makedonije, po opštinama i selima: uneti su samo borci NOB-a koji su poginuli ili umrli u ratu, ne i žrtve terora. Popis nije vezan za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što popis kaže o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica. Popis je objavio Muzej žrtava genocida.'
  },
  {
    id: 'zrtve-rata-1964-srb',
    title: 'Žrtve rata 1941–1945: SR Srbija (bez pokrajina)',
    author: 'Savezni zavod za statistiku (popis 1964); Muzej žrtava genocida',
    pdfPath: 'https://www.muzejgenocida.rs/wp-content/uploads/2024/03/Srb.pdf',
    thumbnail: '/images/pdf-thumbs/zrtve-rata-1964-srb.jpg',
    brigadeName: '',
    description: 'Popis žrtava rata iz 1964, sa područja uže Srbije, po opštinama i selima: uneti su samo borci NOB-a koji su poginuli ili umrli u ratu, ne i žrtve terora. Popis nije vezan za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što popis kaže o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica. Popis je objavio Muzej žrtava genocida.'
  },
  {
    id: 'zrtve-rata-1964-kos',
    title: 'Žrtve rata 1941–1945: Kosovo i Metohija',
    author: 'Savezni zavod za statistiku (popis 1964); Muzej žrtava genocida',
    pdfPath: 'https://www.muzejgenocida.rs/wp-content/uploads/2024/03/Kos.pdf',
    thumbnail: '/images/pdf-thumbs/zrtve-rata-1964-kos.jpg',
    brigadeName: '',
    description: 'Popis žrtava rata iz 1964, sa područja Kosova i Metohije, po opštinama i selima: uneti su samo borci NOB-a koji su poginuli ili umrli u ratu, ne i žrtve terora. Popis nije vezan za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što popis kaže o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica. Popis je objavio Muzej žrtava genocida.'
  },
  {
    id: 'zrtve-rata-1964-voj',
    title: 'Žrtve rata 1941–1945: Vojvodina',
    author: 'Savezni zavod za statistiku (popis 1964); Muzej žrtava genocida',
    pdfPath: 'https://www.muzejgenocida.rs/wp-content/uploads/2024/03/Voj.pdf',
    thumbnail: '/images/pdf-thumbs/zrtve-rata-1964-voj.jpg',
    brigadeName: '',
    description: 'Popis žrtava rata iz 1964, sa područja Vojvodine, po opštinama i selima: uneti su samo borci NOB-a koji su poginuli ili umrli u ratu, ne i žrtve terora. Popis nije vezan za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što popis kaže o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica. Popis je objavio Muzej žrtava genocida.'
  },
  {
    id: 'kotor-varos',
    title: 'Opština Kotor-Varoš i Skender-Vakuf u NOB-u 1941–1945',
    author: '',
    pdfPath: 'poreklo:kotor-varos',
    thumbnail: '/images/pdf-thumbs/kotor-varos.jpg',
    brigadeName: '',
    description: 'Spiskovi poginulih, umrlih i nestalih učesnika NOR-a opština Kotor-Varoš i Skender-Vakuf po mesnim organizacijama SUBNOR-a (str. 333–354), sa rođenjem, jedinicom i smrću, i nosioci Partizanske spomenice 1941. obe opštine (str. 357). Uneti su i učesnici koji nisu bili borci, označeni kao aktivisti ili učesnici. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'sokolac',
    title: 'Sokolac putevima Romanije i istorije',
    author: 'Jovo Ilije Krsmanović',
    pdfPath: 'poreklo:sokolac',
    thumbnail: '/images/pdf-thumbs/sokolac.jpg',
    brigadeName: '',
    description: 'Spisak poginulih boraca Sokolca u Drugom svetskom ratu 1941–1945. (str. 524–571), 503 kratke biografije: rođenje, stupanje u NOV, jedinica i pogibija. Spisak poginulih četnika iz iste knjige nije unet. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'popovo-polje',
    title: 'Popovo polje u Narodnooslobodilačkoj borbi',
    author: '',
    pdfPath: 'poreklo:popovo-polje',
    thumbnail: '/images/pdf-thumbs/popovo-polje.jpg',
    brigadeName: '',
    description: 'Prilog „Borci iz Popova polja pali u NOR-u” (str. 419–430): rođenje, dužnost, mesto i dan pogibije. Spisak žrtava fašističkog terora iz iste knjige nije unet. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'bijelo-polje',
    title: 'Bijelo Polje',
    author: '',
    pdfPath: 'poreklo:bijelo-polje',
    thumbnail: '/images/pdf-thumbs/bijelo-polje.jpg',
    brigadeName: '',
    description: 'Prilozi monografije: nosioci Partizanske spomenice 1941. (str. 733–753) i poginuli borci NOR-a bjelopoljskog sreza (str. 778–886), sa rođenjem, jedinicama i smrću. Spisak boraca koji su bili u stroju Treće sandžačke brigade na dan formiranja (str. 754–774) još nije unet, jer su imena u skenu teško čitljiva; nisu uneti ni poginuli u Aprilskom ratu i žrtve terora. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'lezimir',
    title: 'Godišnjak za istraživanje genocida, sv. 12/1 (2020)',
    author: 'Stevo Dapčević',
    pdfPath: 'poreklo:lezimir',
    thumbnail: '/images/pdf-thumbs/lezimir.jpg',
    brigadeName: '',
    description: 'Članak „Žrtve sela Ležimira 1941–1945.” (str. 95–120): svi stradali iz Ležimira u Sremu. Uneti su samo borci, oni za koje spisak kaže da su pali u NOB-u; žrtve terora i oni koje su ubili partizani nisu. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'prva-niska-gimnazija',
    title: 'Prva niška gimnazija 1878–1969.',
    author: '',
    pdfPath: 'poreklo:prva-niska-gimnazija',
    thumbnail: '/images/pdf-thumbs/prva-niska-gimnazija.jpg',
    brigadeName: '',
    description: 'Pregled gimnazijalaca raznih generacija poginulih u NOB-u i žrtava fašističkog terora (str. 221–232): poginuli kao borci partizanskih odreda i NOVJ, i od ubijenih i streljanih oni koji su bili u pokretu. Učenici stradali u internaciji i u bombardovanju nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'binovce',
    title: '60 godina škole Binovce i Kalabovce',
    author: '',
    pdfPath: 'poreklo:binovce',
    thumbnail: '/images/pdf-thumbs/binovce.jpg',
    brigadeName: '',
    description: 'Učesnici NOR-a iz Binovca i Kalabovca kod Surdulice (str. 24–25), samo imena, uneti kao učesnici, i pet poginulih boraca (str. 26). Interniranci, žrtve terora i civilne žrtve nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'kremna',
    title: 'Hronika sela Kremna',
    author: '',
    pdfPath: 'poreklo:kremna',
    thumbnail: '/images/pdf-thumbs/kremna.jpg',
    brigadeName: '',
    description: 'Poginuli borci partizani iz Kremne kod Prnjavora i sa spomen-ploče u Podvučjaku (str. 134–147), samo imena, nosioci Partizanske spomenice 1941. i komandanti partizanskih jedinica sa prnjavorskog područja (str. 171–172). Spiskovi četnika i žrtava iz iste knjige nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'komani',
    title: 'Pleme Komani (Bandići – Bezdanovići i Radulovići) kroz vjekove',
    author: '',
    pdfPath: 'poreklo:komani',
    thumbnail: '/images/pdf-thumbs/komani.jpg',
    brigadeName: '',
    description: 'Bandići poginuli u NOB, sa spomen-ploče u Zagaraču (str. 223–224), i redovi spiskova bratstava o istim borcima. Streljani i žrtve sa iste ploče i poginuli u ranijim ratovima nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'gornja-jablanica',
    title: 'Gornja Jablanica kroz istoriju',
    author: '',
    pdfPath: 'poreklo:gornja-jablanica',
    thumbnail: '/images/pdf-thumbs/gornja-jablanica.jpg',
    brigadeName: '',
    description: 'Narodni heroji i drugi poginuli prvoborci NOR-a iz Gornje Jablanice, po selima (str. 663–669), i nosioci Partizanske spomenice 1941. (str. 669–673), samo imena. Nosioci Albanske spomenice i Karađorđeve zvezde nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: '2-korpus-stabovi',
    title: 'Drugi udarni korpus',
    author: 'Radovan Vukanović',
    pdfPath: '/pdfs/2-korpus-stabovi.pdf',
    thumbnail: '/images/pdf-thumbs/2-korpus-stabovi.jpg',
    brigadeName: '',
    description: 'Spisak komandnog sastava štabova divizija i štaba 2. udarnog korpusa (str. 463–465): komandanti, politički komesari, zamenici i načelnici štabova korpusa, 2. proleterske, 3. udarne, 29. i 37. udarne divizije, Primorske operativne grupe, italijanske divizije »Garibaldi« i artiljerijske brigade korpusa, sa mesecima na dužnosti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'moslavina-spomenica-1941',
    title: 'Moslavački partizanski odred',
    author: 'Vukašin Karanović',
    pdfPath: '/pdfs/moslavina-spomenica-1941.pdf',
    thumbnail: '/images/pdf-thumbs/moslavina-spomenica-1941.jpg',
    brigadeName: '',
    description: 'Pregled nosilaca Partizanske spomenice 1941. s područja Moslavine (str. 629–632), samo imena i nadimci: rođeni u Moslavini ili su tu duže živeli, među njima i rukovodioci KP, SKOJ-a, AFŽ-a i NOO-a. Odred nije na sajtu; ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'knezica',
    title: 'Knežica u Knešpolju',
    author: 'Milivoj Rodić',
    pdfPath: 'poreklo:knezica',
    thumbnail: '/images/pdf-thumbs/knezica.jpg',
    brigadeName: '',
    description: 'Prilozi knjige o knežičkim selima pod Kozarom: poginuli borci NOR-a, po selima (str. 451–463), sa godinom rođenja i pogibije i mestom smrti, nosioci Partizanske spomenice 1941. (str. 501–502) i preživeli borci NOR-a mesnog područja Knežica (str. 503–508), samo imena. Spisak žrtava fašističkog terora iz iste knjige nije unet. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'kordunski-rekvijem',
    title: 'Kordunski rekvijem',
    author: 'Svetozar Livada i drugi',
    pdfPath: 'poreklo:kordunski-rekvijem',
    thumbnail: '/images/pdf-thumbs/kordunski-rekvijem.jpg',
    brigadeName: '',
    description: 'Spisak poginulih boraca bivše opštine Primišlje 1941–1945. koji je sastavio general Dušan Livada (str. 176–191), po selima, sa kratkom biografijom; članovi Partije i SKOJ-a, odbornici i članice AFŽ-a koje spisak broji uneti su kao aktivisti. Uneto je i 102 nosioca Partizanske spomenice 1941. koji su iz Slunja preseljeni u Vojvodinu (str. 338–347). Spiskovi žrtava terora i umrlih od tifusa nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'sencur-padli-borci',
    title: 'Šenčursko območje med nemško okupacijo in narodnoosvobodilnim bojem II',
    author: 'Franc Benedik (ur.)',
    pdfPath: '/pdfs/sencur-padli-borci.pdf',
    thumbnail: '/images/pdf-thumbs/sencur-padli-borci.jpg',
    brigadeName: '',
    description: 'Spisak poginulih boraca, aktivista i drugih žrtava fašističkog nasilja sa područja opštine Šenčur kod Kranja, po selima, sa biografijom (str. 359–368), i spisak boraca Kokrške čete, decembar 1941 – proleće 1942, sa poslednjim prebivalištem i danom dolaska u četu (str. 381–384). Uneti su borci i, označeni kao aktivisti, ljudi OF-a i Partije; taoci, iseljeni i drugi ubijeni bez udela u pokretu nisu. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'klanjscek-komandni-sastav',
    title: 'Narodnooslobodilački rat u Sloveniji 1941–1945.',
    author: 'Zdravko Klanjšček',
    pdfPath: '/pdfs/klanjscek-komandni-sastav.pdf',
    thumbnail: '/images/pdf-thumbs/klanjscek-komandni-sastav.jpg',
    brigadeName: '',
    description: 'Prilog 1, „Spisak komandnog sastava viših jedinica NOV i PO Slovenije” (str. 393–400): komandanti, politički komesari, njihovi zamenici i načelnici štabova Glavnog štaba, pokrajinskih štabova, grupa odreda, operativnih zona, korpusa i divizija, sa danima na dužnosti i mestom pogibije. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu.'
  },
  {
    id: 'rogatica',
    title: 'Rogatica',
    author: 'Jusuf Žiga i drugi',
    pdfPath: 'poreklo:rogatica',
    thumbnail: '/images/pdf-thumbs/rogatica.jpg',
    brigadeName: '',
    description: 'Monografija Rogatice (Sarajevo 2009): „Istaknuti prvoborci Narodnooslobodilačkog rata” (str. 235–254), 48 boraca iz rogatičkog kraja, svaki sa biografijom. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'grahovo-podjele',
    title: 'Grahovo u vrijeme rata 1941–1945: grahovske podjele',
    author: 'Mlađen Jovanov Vučetić',
    pdfPath: 'poreklo:grahovo-podjele',
    thumbnail: '/images/pdf-thumbs/grahovo-podjele.jpg',
    brigadeName: '',
    description: 'Prilozi knjige o Grahovu kod Nikšića: partizanski pozadinski radnici ubijeni i streljani od odlaska partizana u Bosnu 1942. do njihovog povratka 1943. (str. 237–238) i Grahovljani nosioci Partizanske spomenice 1941. (str. 252–255). Spisak četnika poginulih u ratu iz iste knjige nije unet. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'sutorina',
    title: 'Sutorina - hronika područja i naselja sa rodoslovljem',
    author: '',
    pdfPath: 'poreklo:sutorina',
    thumbnail: '/images/pdf-thumbs/sutorina.jpg',
    brigadeName: '',
    description: 'Prilozi hronike Sutorine kod Herceg Novog: Sutorinska partizanska četa, njena komanda i četiri voda po selima, sa godinom rođenja i dužnošću (str. 405–409), pali borci NOR-a 1941–1945. (str. 410–414) i Sutorani nosioci Partizanske spomenice 1941, sa biografijom (str. 416–418). Spiskovi žrtava terora, poginulih u ratu 1991–1995. i dobrovoljaca ranijih ratova iz iste knjige nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'doboj3',
    title: 'Od ustanka do pobjede: zbornik sjećanja učesnika NOR-a i socijalističke revolucije na dobojskoj opštini, knjiga III',
    author: 'Rizah Biser (ur.)',
    pdfPath: 'poreklo:doboj3',
    thumbnail: '/images/pdf-thumbs/doboj3.jpg',
    brigadeName: '',
    description: 'Spisak poginulih boraca narodnooslobodilačkog rata dobojske opštine po selima (str. 366–422), sa rođenjem, stupanjem u NOB, jedinicom i pogibijom. Uneti su borci i, označeni kao aktivisti, aktivni saradnici NOP-a, odbornici i ilegalci koje spisak broji. Spisak žrtava fašističkog terora iz iste knjige nije unet. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'ljesnjani',
    title: 'Lješnjani u borbi za slobodu',
    author: 'Mitar Đurišić, Miomir Radunović, Miloš T. Uskoković',
    pdfPath: 'poreklo:ljesnjani',
    thumbnail: '/images/pdf-thumbs/ljesnjani.jpg',
    brigadeName: '',
    description: 'Spiskovi uz poglavlje o Lješanskoj nahiji kod Podgorice u NOR-u: poginuli u NOR-u (str. 184–199), sa rođenjem, mestom i danom pogibije, narodni heroji (str. 201) i nosioci Partizanske spomenice 1941. (str. 202–203). Spiskovi poginulih u Aprilskom ratu, žrtava fašističkog terora i četnika iz iste knjige nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'milesevski',
    title: 'Mileševski kraj 1912–1945.',
    author: 'Milorad T. Divac',
    pdfPath: 'poreklo:milesevski',
    thumbnail: '/images/pdf-thumbs/milesevski.jpg',
    brigadeName: '',
    description: 'Prilog „Učesnici narodnooslobodilačkog pokreta iz Mileševskog sreza poginuli u toku Drugog svetskog rata” (str. 153–197), po tadašnjim opštinama, sa rođenjem, stupanjem u jedinicu i pogibijom. Uneti su borci i, označeni kao aktivisti, ljudi pokreta koje spisak broji. Spiskovi žrtava fašističkog terora i stradalih na drugoj strani iz iste knjige nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'secanja-prijepolje',
    title: 'Sećanja učesnika NOR-a i NOP-a prijepoljskog kraja',
    author: 'Opštinski odbor SUBNOR-a Prijepolje',
    pdfPath: 'poreklo:secanja-prijepolje',
    thumbnail: '/images/pdf-thumbs/secanja-prijepolje.jpg',
    brigadeName: '',
    description: 'Spisak „Poginuli borci narodnooslobodilačkog rata” (str. 443–448), po selima opštine Prijepolje: prezime, ime oca i ime, bez drugih podataka. Gotovo svi su i u knjizi Mileševski kraj 1912–1945. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'prijevor',
    title: 'Prijevor kod Herceg-Novog (1427–1997)',
    author: 'Jovo N. Vlahović',
    pdfPath: 'poreklo:prijevor',
    thumbnail: '/images/pdf-thumbs/prijevor.jpg',
    brigadeName: '',
    description: 'Pali borci NOR-a iz sela Prijevor (str. 397–403): trinaest fotografija, uz svaku ime, ime oca i godine rođenja i pogibije. Žrtve fašističkog terora i poginuli 1991–1995. iz iste knjige nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'stanisic-19-sdud',
    title: 'Borci 19. severnodalmatinske udarne divizije i učesnici NOR-a sa područja SO Obrovac nastanjeni u Stanišiću',
    author: 'Sekcija 19. divizije Udruženja boraca NOR-a Stanišić',
    pdfPath: 'poreklo:stanisic-19-sdud',
    thumbnail: '/images/pdf-thumbs/stanisic-19-sdud.jpg',
    brigadeName: '',
    description: 'Upitnici i kratke biografije 132 borca i učesnika NOB-a iz Bukovice i Sinjske krajine naseljenih u Stanišiću, iz 1982: borci 5, 6, 7. i 14. brigade i prištapskih jedinica 19. divizije, borci 2. dalmatinske proleterske brigade, nosioci Spomenice 1941, učesnici NOB-a u pozadini i komandama mesta i žene Sinjske krajine. Iz sadržaja smo uneli ime, ime oca i jedinicu, a za borce divizije sa spomen-ploče i datum rođenja, dan stupanja u NOR i dužnost. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'sentjur',
    title: 'Šentjur skozi borbo v svobodo',
    author: 'Občinski odbor Zveze borcev Šentjur pri Celju',
    pdfPath: 'https://www.dlib.si/details/URN:NBN:SI:DOC-DGPTPYGN',
    thumbnail: '/images/pdf-thumbs/sentjur.jpg',
    brigadeName: '',
    description: 'Spisak „Za svobodo so dali svoja življenja” (str. 19–26): 130 poginulih sa područja Šentjura kod Celja, uz svakog rođenje, zanimanje, učešće u ratu i smrt. Uneti su borci i, označeni kao aktivisti, saradnici NOP-a, kuriri i članovi SKOJ-a; taoci, internirani i streljani za koje spisak ne kaže da su učestvovali u pokretu nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica. Knjiga je u Digitalnoj biblioteci Slovenije.'
  },
  {
    id: 'skofja-loka-spomenica-1941',
    title: 'Nosilci »Partizanskega znaka 1941« v škofjeloški občini',
    author: 'Franc Vidmar',
    pdfPath: 'https://www.dlib.si/details/URN:NBN:SI:DOC-KUBC4DEE',
    thumbnail: '/images/pdf-thumbs/skofja-loka-spomenica-1941.jpg',
    brigadeName: '',
    description: 'Članak iz zbornika Loški razgledi 21 (1974, str. 165–172): kratke biografije 29 nosilaca Partizanske spomenice 1941 rođenih u opštini Škofja Loka ili nastanjenih u njoj. Članak nije vezan za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što članak piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica. Članak je u Digitalnoj biblioteci Slovenije.'
  },
  {
    id: 'gabrovica',
    title: 'Ko so v Gabrovici zorele češnje',
    author: 'Miloš Ivančič',
    pdfPath: 'https://www.dlib.si/details/URN:NBN:SI:DOC-SFFO3BY5',
    thumbnail: '/images/pdf-thumbs/gabrovica.jpg',
    brigadeName: '',
    description: 'Spisak žrtava iz sela Gabrovica kod Črnog Kala (str. 108–113): ime, ime oca, rođenje, zanimanje, učešće u pokretu i smrt. Uneti su poginuli borci i, označeni kao aktivisti, aktivisti Osvobodilne fronte i slovenačke omladine, pripadnici VOS-a i Narodne zaštite i kuriri; meštani spaljeni i streljani kod kuće 28. maja 1944. i zatočenici za koje spisak ne kaže da su učestvovali u pokretu nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica. Knjiga je u Digitalnoj biblioteci Slovenije.'
  },
  {
    id: 'pohorski-partizani-1943',
    title: 'Pohorski partizani 1943',
    author: 'Mirko Fajdiga',
    pdfPath: 'https://www.dlib.si/details/URN:NBN:SI:DOC-PP6NT9BC',
    thumbnail: '/images/pdf-thumbs/pohorski-partizani-1943.jpg',
    brigadeName: '',
    description: 'Spisak boraca pohorskih jedinica od 5. aprila 1943. do 8. januara 1944, od propasti Pohorskog bataljona do formiranja Zidanškove brigade (str. 442–453): 336 imena, uz svako godina rođenja, mesto i šta je s borcem bilo. Dezerteri i izdajnici sa spiska nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica. Knjiga je u Digitalnoj biblioteci Slovenije.'
  },
  {
    id: 'kamnik-zbornik',
    title: 'Zbornik žrtev 2. svetovne vojne v občini Kamnik',
    author: 'Milan Šuštar (ur.)',
    pdfPath: 'https://www.dlib.si/details/URN:NBN:SI:DOC-QOV8O1ZW',
    thumbnail: '/images/pdf-thumbs/kamnik-zbornik.jpg',
    brigadeName: '',
    description: 'Spisak „Žrtve po župnijah in krajih” (str. 10–57) sa popravkama i dopunama sa kraja knjige (str. 144–149): poginuli u ratu iz opštine Kamnik, po župama i selima, uz svakog rođenje, smrt, kako je i od koga poginuo, učešće u ratu i zanimanje. Spisak broji i civile, mobilisane u nemačku vojsku i domobrane; uneti su partizani, partizanke i prekomorci i, označeni kao aktivisti, jedan kurir, jedan aktivista Osvobodilne fronte i jedna ilegalka. Dezerteri nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica. Knjiga je u Digitalnoj biblioteci Slovenije.'
  },
  {
    id: 'uzicka-gimnazija',
    title: 'Užička gimnazija 1839–1989',
    author: 'Stevan Ignjić, Milutin Pašić, Vojislav Lazović, Dragutin Korać',
    pdfPath: 'poreklo:uzicka-gimnazija',
    thumbnail: '/images/pdf-thumbs/uzicka-gimnazija.jpg',
    brigadeName: '',
    description: 'Spisak „Učenici, profesori i bivši učenici užičke Gimnazije poginuli u narodnooslobodilačkoj borbi od 1941. do 1945. godine” (str. 297–317): profesori i drugi radnici Gimnazije i njeni učenici i bivši učenici, sa kratkom biografijom. Spisak broji i one koje su okupator i njegovi pomagači streljali ili koji su umrli u logorima; uneti su i oni koji nisu bili borci, označeni kao aktivisti ili učesnici. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'grahovski-kovacevici',
    title: 'Grahovski Kovačevići kroz vekove i ratove',
    author: '',
    pdfPath: 'poreklo:grahovski-kovacevici',
    thumbnail: '/images/pdf-thumbs/grahovski-kovacevici.jpg',
    brigadeName: '',
    description: 'Hronika bratstva Kovačevića iz Grahova kod Nikšića: Kovačevići poginuli u Drugom svetskom ratu (str. 278–286), sa rođenjem, jedinicom i pogibijom, narodni heroji (str. 286–287) i nosioci Partizanske spomenice 1941. (str. 287). Spisak poginulih broji i četnike, one koje su streljali organi NOP-a i civilne žrtve; uneti su borci i, označeni kao aktivista i učesnik, pozadinski radnik i čovek koji je poginuo prikupljajući oružje 1941. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'piskavica',
    title: 'Piskavica, moj zavičaj i moji doživljaji',
    author: 'Nikola Pavić',
    pdfPath: 'poreklo:piskavica',
    thumbnail: '/images/pdf-thumbs/piskavica.jpg',
    brigadeName: '',
    description: 'Spisak „Poginuli i preživjeli borci u Drugom svjetskom ratu iz Piskavice” (str. 37–53), koji je autor preuzeo iz knjige Timar u Bosanskoj krajini, po selima Piskavica, Radosavska i Niševići kod Ivanjske: poginuli borci sa godinama rođenja i pogibije i jedinicom, preživeli sa godinom rođenja i jedinicom ili dužnošću. Uneti su borci i, označeni kao aktivisti, odbornici NOO-a, skojevci i članice AFŽ-a koje spisak broji. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'ostruznica',
    title: 'Ostružnica',
    author: '',
    pdfPath: 'poreklo:ostruznica',
    thumbnail: '/images/pdf-thumbs/ostruznica.jpg',
    brigadeName: '',
    description: 'Hronika sela Ostružnice kod Beograda, spiskovi njenih boraca (str. 260–264): prvoborci, izginuli u borbama 1943–1945, sa godinom stupanja u borbu i mestom pogibije, i preživeli borci, sa mesecom i godinom stupanja i činom. Uneti su borci i, označeni kao aktivisti, politički radnici i oni koji su pomagali NOP. Spiskovi onih koje su streljali okupatori i zaklali četnici iz iste knjige nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'srbi-duvna',
    title: 'Srbi Duvna, život i stradanja',
    author: '',
    pdfPath: 'poreklo:srbi-duvna',
    thumbnail: '/images/pdf-thumbs/srbi-duvna.jpg',
    brigadeName: '',
    description: 'Tri spiska boraca iz Duvna: borci bitke na Sutjesci rodom iz Duvna, preuzeti iz knjige Viktora Kučana Borci Sutjeske (str. 369–377), sa biografijom, oficiri i podoficiri NOV-a iz registra SUBNOR-a Duvna (str. 417–418), sa godinom rođenja, danom stupanja u NOV i činom, i tabela poginulih Srba iz Duvna u NOR-u 1941–1945. po selima (str. 421–424), sa godinom i mestom pogibije i jedinicom. Borac koji stoji u dva ili tri spiska jedan je zapis. Spiskovi žrtava fašističkog terora iz iste knjige nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'vilusi',
    title: 'Vilusi (zajednica sela: Balosave, Broćanac, Dolovi, Okolišta, Podbožur, Riječani, Spila)',
    author: '',
    pdfPath: 'poreklo:vilusi',
    thumbnail: '/images/pdf-thumbs/vilusi.jpg',
    brigadeName: '',
    description: 'Hronika sela Vilusa kod Grahova, spisak „Poginuli i stradali u Drugom svjetskom ratu 1941–1945. godine” (str. 262–273), sa selom, zanimanjem, učešćem u NOB-u i pogibijom. Spisak broji i četnike, one koje su streljali organi NOP-a i žrtve fašističkog terora; uneti su borci i, označeni kao aktivisti, ljudi pokreta koje spisak broji. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'krusevice',
    title: 'Kruševice (Svrčuge – Petijevići – Bijelići)',
    author: 'Vojin S. Murišić',
    pdfPath: 'poreklo:krusevice',
    thumbnail: '/images/pdf-thumbs/krusevice.jpg',
    brigadeName: '',
    description: 'Hronika sela Kruševica kod Herceg Novog: sastav Kruševičke partizanske čete pri formiranju 1941, komanda i pet vodova (str. 175–180), poginuli u NOR-u po selima Kruševice, Svrčuge, Petijevići i Bijelići, sa biografijom (str. 240–249), i nosioci Spomenice 1941. (str. 251–252). Borac koji stoji u dva spiska jedan je zapis. Žrtve fašističkog terora iz istog poglavlja nisu unete. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'istocna-tamnava',
    title: 'Istočna Tamnava – Brgule i okolina',
    author: '',
    pdfPath: 'poreklo:istocna-tamnava',
    thumbnail: '/images/pdf-thumbs/istocna-tamnava.jpg',
    brigadeName: '',
    description: 'Hronika osam sela kod Uba (Brgule, Radljevo, Kalenić, Šarbane, Liso Polje, Stublenica, Mali Borak, Skobalj): od spiska poginulih građana 1941–1945. po selima (str. 537–543) uneti su oni koji su poginuli na frontovima NOVJ 1944–1945. (Srem, Slavonija, put do Zagreba i Maribora), i nosioci Partizanske spomenice 1941. (str. 546). Ostali iz istog spiska (taoci, internirci, deca, poginuli kod kuće 1941–1943. za koje se ne kaže na čijoj strani) nisu uneti, kao ni nosioci Albanske spomenice i ratni zarobljenici iz 1941. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'vodice',
    title: 'Hronika sela Vodice u Donjoj Jasenici',
    author: 'Nikola Vladisavljević',
    pdfPath: 'poreklo:vodice',
    thumbnail: '/images/pdf-thumbs/vodice.jpg',
    brigadeName: '',
    description: 'Hronika sela Vodice kod Smederevske Palanke: prvoborci sela, sa biografijom (str. 252–254), i borci koji su stupili u NOVJ u jesen 1944. i poginuli ili umrli od rana i bolesti u borbama za konačno oslobođenje (str. 257–262), sa rođenjem, danom stupanja, jedinicom i pogibijom. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'guca',
    title: 'Guča kroz vekove',
    author: '',
    pdfPath: 'poreklo:guca',
    thumbnail: '/images/pdf-thumbs/guca.jpg',
    brigadeName: '',
    description: 'Spisak poginulih Gučana po godinama, 1941–1945. (str. 109–115), preuzet iz knjige Gorana Davidovića i Miloša Timotijevića Zatamnjena prošlost, sa godinom rođenja, načinom pogibije i stranom na kojoj je ko poginuo. Uneti su oni koje spisak naziva partizanima, borcima NOP-a i NOVJ, i, označeni kao učesnici, simpatizeri NOP-a. Civili, pripadnici JVuO, ZBOR-a, Srpske državne straže i Vojske Kraljevine Jugoslavije iz istog spiska nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'ekonomska-skola',
    title: '100 godina Prve ekonomske škole „Vladimir Perić Valter” u Beogradu',
    author: '',
    pdfPath: 'poreklo:ekonomska-skola',
    thumbnail: '/images/pdf-thumbs/ekonomska-skola.jpg',
    brigadeName: '',
    description: 'Spiskovi učenika i nastavnika Državne trgovačke akademije u Beogradu, sa kratkom biografijom: poginuli u Aprilskom ratu 1941, NOB-u, streljani i umrli u fašističkim logorima (str. 187–195) i preživeli učesnici Aprilskog rata i NOB-a (str. 196–212). Uneti su borci i, označeni kao aktivisti, članovi KPJ i SKOJ-a, ilegalci i oni koji su pomagali NOP. Oni koje spisak beleži samo za Aprilski rat i zarobljeništvo, žrtve okupatora za koje ne kaže da su bili u pokretu i učesnici ratova do 1918. iz iste knjige nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'crna-trava',
    title: 'Crna Trava i Crnotravci',
    author: 'Radomir Kostadinović',
    pdfPath: 'poreklo:crna-trava',
    thumbnail: '/images/pdf-thumbs/crna-trava.jpg',
    brigadeName: '',
    description: 'Spiskovi na kraju knjige o Crnoj Travi: narodni heroji ponikli iz Crnotravskog (Drugog južnomoravskog) odreda (str. 524), poginuli „Oni koji su u naše danas i sutra ugradili svoje živote” po selima (str. 525–538), sa godinom i mestom pogibije, od koga su poginuli i jedinicom, i nosioci Spomenice 1941. (str. 539). Žrtve fašističkog terora, koje spisak poginulih po selima navodi posebno, nisu unete. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'trepca',
    title: 'Trepča kod Andrijevice',
    author: '',
    pdfPath: 'poreklo:trepca',
    thumbnail: '/images/pdf-thumbs/trepca.jpg',
    brigadeName: '',
    description: 'Hronika sela Trepče kod Andrijevice: Trepčani u jedinicama Narodnooslobodilačke vojske, po jedinicama u kojima su se borili (str. 273–275), i poginuli borci NOV (str. 275–276), sa zanimanjem, jedinicom, mestom i danom pogibije. Borac koji stoji u oba spiska jedan je zapis. Poginuli od bombardovanja u Aprilskom ratu i taoci koje su streljali Nemci, Italijani i četnici iz iste knjige nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'krbavica',
    title: 'Krbavica u prošlosti i sadašnjosti',
    author: '',
    pdfPath: 'poreklo:krbavica',
    thumbnail: '/images/pdf-thumbs/krbavica.jpg',
    brigadeName: '',
    description: 'U članku Roka Franića Barbe „Prva dalmatinska”: borci Prve dalmatinske čete (Treće čete bataljona „Marko Orešković”), 118 partizana severne Dalmacije koji su u novembru i decembru 1941. otišli u Liku, po grupama i mestima odakle su pošli (str. 357–362), sa imenom oca, nadimkom i dužnošću. Spisak je utvrdio Roko Franić Barba sa SUBNOR-om Šibenika. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'grabovica',
    title: 'Grabovica u Drobnjaku i porodice u njoj',
    author: 'Todor Janjić',
    pdfPath: 'poreklo:grabovica',
    thumbnail: '/images/pdf-thumbs/grabovica.jpg',
    brigadeName: '',
    description: 'U poglavlju „Grabovica u NOR-u 1941–1945” (str. 123–133) ljudi sela Grabovice kod Šavnika koji su učestvovali u NOB-u, po porodicama Janjić, Janković i Lasica, sa kratkom biografijom: učešćem u Trinaestojulskom ustanku, jedinicama, dužnostima i pogibijom. Uneti su borci i, označeni kao aktivisti, odbornici i oni koji su pomagali NOP. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'velika-mostanica',
    title: 'Velika Moštanica',
    author: 'Duhomir Cvetković',
    pdfPath: 'poreklo:velika-mostanica',
    thumbnail: '/images/pdf-thumbs/velika-mostanica.jpg',
    brigadeName: '',
    description: 'Hronika sela Velike Moštanice kod Beograda: prvoborci sela, osam koji su u oktobru 1941. stupili u Ostružničku četu i četvorica koji su kasnije otišli u Drugi posavski bataljon (str. 166), i pali borci sela od 1941. do 1945. godine, s godinom rođenja i pogibije (str. 185–187). Prvoborac koji stoji i među palima jedan je zapis. Meštani poginuli kod Lapova u Aprilskom ratu nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'ovsiste',
    title: 'Ovsište do 2000.',
    author: 'Vera Grujić-Sotirović',
    pdfPath: 'poreklo:ovsiste',
    thumbnail: '/images/pdf-thumbs/ovsiste.jpg',
    brigadeName: '',
    description: 'U poglavlju „Ovsištani u ratu od 1941–1945” (str. 354–364) ljudi sela Ovsišta kod Topole po vojsci u kojoj su bili: dobrovoljci koji su 1941. otišli u partizane, mobilisani u partizane 1942–1944, mobilisani i u četnike i u partizane, Ovsištani u Drugoj krajiškoj brigadi i oni koji su otišli u partizane na kraju rata, sa imenom oca i godinom rođenja, i spisak poginulih po zaseocima, koji kaže kako je ko stradao. Čovek koji stoji u više spiskova jedan je zapis. Spiskovi vojske Kraljevine, Srpske državne straže i četnika nisu uneti, kao ni oni koji su poginuli u četnicima. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'bocar',
    title: 'Bočar kroz seobe',
    author: '',
    pdfPath: 'poreklo:bocar',
    thumbnail: '/images/pdf-thumbs/bocar.jpg',
    brigadeName: '',
    description: 'Monografija banatskog sela Bočara, koje su 1945–1946. naselile porodice iz kraja oko Bosanske Krupe. Iz priloga: spisak prvoboraca nosilaca Partizanske spomenice 1941, svaki s kratkom biografijom (str. 294–298), i spisak poginulih boraca u Drugom svetskom ratu, iz kolonizovanih porodica i iz Bočara, s početnim slovom imena oca (str. 299–300). Spisak žrtava rata nije unet. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'ducina',
    title: 'Dučina - hronika sela',
    author: 'Miloje M. Radojević',
    pdfPath: 'poreklo:ducina',
    thumbnail: '/images/pdf-thumbs/ducina.jpg',
    brigadeName: '',
    description: 'Hronika sela Dučine kod Sopota: tabela onih koji su 1941. i 1942. stupili u Kosmajski i Požarevački partizanski odred, s godinom rođenja, stupanja i smrti (str. 47), saradnici NOP-a koji su stradali u ratu i borci mobilisani 1944. koji su poginuli (str. 50), i priča o prvoborcu Stevanu Milijanoviću Badžaku (str. 51–52). Imena iz tabele 1941–1942, koja su na skenu nečitka, pročitana su prema drugim tabelama knjige. Saradnici NOP-a i terenci uneti su kao aktivisti. Poginuli u četnicima nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'rakova',
    title: 'Rakova - selo kraj Morave',
    author: 'Žarko Krupež',
    pdfPath: 'poreklo:rakova',
    thumbnail: '/images/pdf-thumbs/rakova.jpg',
    brigadeName: '',
    description: 'Hronika sela Rakove kod Čačka: aktivni borci koji su preživeli rat, među njima dva nosioca Spomenice 1941, i poginuli čija su imena na spomeniku ispred seoskog doma, s imenom oca, mestom i danom pogibije (str. 251–254). Od imena sa spomenika uneti su borci koji su pali u borbi ili umrli od rana; taoci koje su Nemci streljali u Čačku, umrli u logorima i oni koje su ubili u selu nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'zarkovac',
    title: 'Žarkovac (Solnok)',
    author: '',
    pdfPath: 'poreklo:zarkovac',
    thumbnail: '/images/pdf-thumbs/zarkovac.jpg',
    brigadeName: '',
    description: 'Monografija sela Žarkovca kod Rume, koje su između dva rata naselile porodice s Korduna i Banije i čiji su Srbi 1941. proterani u Mačvu i sremska sela. Iz poglavlja o ratu: borci NOR-a iz Žarkovca od 1941. do 1943. i od 1944. do 1945. godine, i poginuli borci, svaki s kratkom biografijom (str. 307–309). Poginuli borac koji stoji i u spisku jedan je zapis. Žrtve fašističkog terora nisu unete. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'bajkove-krusevice',
    title: 'Bajkove Kruševice',
    author: 'Milan R. Milanović',
    pdfPath: 'poreklo:bajkove-krusevice',
    thumbnail: '/images/pdf-thumbs/bajkove-krusevice.jpg',
    brigadeName: '',
    description: 'Monografija sela Kruševica kod Herceg Novog: Kruševičani poginuli kao borci u ratu 1941–1945, s početnim slovom imena oca, mestom i vremenom pogibije (str. 241). Žrtve fašističkog terora iz istog priloga nisu unete. Spisak Kruševičke čete 1941–1942 iz ove knjige je na sajtu već iz knjige Kruševice. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'secanja-bombasi',
    title: 'Sećanja na ljude i događaje',
    author: '',
    pdfPath: 'poreklo:secanja-bombasi',
    thumbnail: '/images/pdf-thumbs/secanja-bombasi.jpg',
    brigadeName: '',
    description: 'Sećanja starešine Druge proleterske divizije. U poglavlju „Legenda o bombašima Druge proleterske brigade i pogibija Boška Buhe” (str. 205) imena 44 mlada bombaša i kurira Druge proleterske brigade, od 15 do 17 godina, „većina su junački poginuli u toku NOR-a”. Ko je od njih poginuo, stranica ne kaže; za dvojicu poslednjih kaže da su doživeli oslobođenje. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'budimlja',
    title: 'Budimlja',
    author: 'Radomir P. Guberinić',
    pdfPath: 'poreklo:budimlja',
    thumbnail: '/images/pdf-thumbs/budimlja.jpg',
    brigadeName: '',
    description: 'Hronika sela Budimlje kod Berana. Iz „Rekapitulacije pogibija” (str. 230–232): poginuli u ustanku protiv okupatora jula 1941. i poginuli pod zastavom KPJ i Tita, s imenom oca, godinama rođenja i smrti, mestom pogibije i brigadom. Poginuli na strani četnika nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'vucetici',
    title: 'Vučetići kroz vjekove',
    author: '',
    pdfPath: 'poreklo:vucetici',
    thumbnail: '/images/pdf-thumbs/vucetici.jpg',
    brigadeName: '',
    description: 'Rodoslov bratstva Vučetića iz Grahovskog kraja: Vučetići iz Viluse koji su u Drugom svetskom ratu poginuli kao borci NOR-a, s imenom oca (str. 131). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'perusic',
    title: 'Genocid nad srpskim narodom sreza Perušić (Lika) 1941–1945. i 1991.–?',
    author: 'Dane Lastavica',
    pdfPath: 'poreklo:perusic',
    thumbnail: '/images/pdf-thumbs/perusic.jpg',
    brigadeName: '',
    description: 'Iz popisa Srba opštine Kosinj stradalih u ratu, većinom civila: poginuli kao pripadnici Narodnooslobodilačkog pokreta (partizani) 1941–1945, po selima (Duboki, Studenci, Krš-Gradina, Mlakva, Docina Draga, Lipovo Polje), svaki s kratkom biografijom (str. 572–590), i borci NOV i POJ rođeni van Kosinja koji su poginuli u Kosinju (str. 610–612). Žrtve rata, vojnici Kraljevine i četnici nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'bistrica',
    title: 'Bistrica kroz vreme',
    author: '',
    pdfPath: 'poreklo:bistrica',
    thumbnail: '/images/pdf-thumbs/bistrica.jpg',
    brigadeName: '',
    description: 'Hronika sela Bistrice kod Nove Varoši: Bistričani poginuli u partizanima u Drugom svetskom ratu, s tim kako je ko poginuo (str. 132–133). Spiskovi poginulih u četnicima i žrtava rata nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'setka',
    title: 'Selo Šetka kod Ražnja',
    author: 'Stanimir Nikolić i saradnici',
    pdfPath: 'poreklo:setka',
    thumbnail: '/images/pdf-thumbs/setka.jpg',
    brigadeName: '',
    description: 'Hronika sela Šetke kod Ražnja. Iz sedamnaeste glave (str. 201–205): sastav Ražanjske grupe Ozrenskog partizanskog odreda 1942, s nadimcima, zanimanjima i mestima odakle su borci, Šetkarci po jedinicama u koje su stupili (brigade 23. i 45. srpske divizije, artiljerijska brigada, brigada veze 45. divizije i komande mesta) i žrtve rata. Od žrtava su uneti oni koje knjiga broji među poginulim partizanima; četnički komandant sela i dvojica koji su stradali u četnicima nisu uneti, a učitelj kog su četnici ubili zato što je pozivao u partizane unet je kao aktivista. Čovek koji stoji u više spiskova jedan je zapis. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'vasojevici',
    title: 'Vasojevići od Komova do Tifrana i od Nožica do Lješnice',
    author: 'Novo B. Delević',
    pdfPath: 'poreklo:vasojevici',
    thumbnail: '/images/pdf-thumbs/vasojevici.jpg',
    brigadeName: '',
    description: 'Knjiga o plemenu Vasojevića kod Berana i Andrijevice: partizanski narodni heroji iz Vasojevića, s godinom i mestom rođenja i pogibije (str. 48–49), i spisak generala NOVJ iz Vasojevića, Andrijevice, Berana i Lijeve Rijeke (str. 50). Heroj koji je i u spisku generala jedan je zapis. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'jasenica',
    title: 'Odlikovanja i odlikovani u Donjoj Jasenici',
    author: 'Nikola Vladisavljević',
    pdfPath: 'poreklo:jasenica',
    thumbnail: '/images/pdf-thumbs/jasenica.jpg',
    brigadeName: '',
    description: 'Leksikon odlikovanih iz Donje Jasenice (Smederevska Palanka i Velika Plana). Iz njega: nosioci Ordena narodnog heroja iz bivšeg Sreza jaseničkog i nosioci Partizanske spomenice 1941, svaki s kratkom biografijom (str. 41–61). Nosioci Spomenice čija biografija ne govori o borbi uneti su kao aktivisti ili učesnici NOP-a. Spiskovi odlikovanih u ratovima do 1918. i nosilaca ostalih odlikovanja SFRJ nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'ljubinje',
    title: 'Ljubinje i Popovo Polje 1941–1945.',
    author: '',
    pdfPath: 'poreklo:ljubinje',
    thumbnail: '/images/pdf-thumbs/ljubinje.jpg',
    brigadeName: '',
    description: 'Hronika ljubinjskog kraja u Narodnooslobodilačkom ratu: poginuli borci 1941–1945, po opštinama Bobani, Popovo Polje, Ljubinje i Ravno, svaki sa selom, danom i mestom pogibije i dužnošću (str. 355–369). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'velikooraska',
    title: 'Velikooraška crkva i parohija',
    author: '',
    pdfPath: 'poreklo:velikooraska',
    thumbnail: '/images/pdf-thumbs/velikooraska.jpg',
    brigadeName: '',
    description: 'Monografija crkve i parohije Veliko Orašje kod Velike Plane. Iz poglavlja o ratu (str. 223–234): poginuli Velikoorašani i Kruševljani 1944. i 1945. godine i borci iz spiskova SUBNOR-a Veliko Orašje (umrli od 1945. do 1983. i spisak iz 1985), s godinama, zanimanjem, danom stupanja i jedinicom. Ratni zarobljenici iz Aprilskog rata, solunci i oni koji su se doselili posle rata nisu uneti; oni koji nisu bili u jedinicama uneti su kao aktivisti ili učesnici NOP-a. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'ticevo',
    title: 'Tičevo – između planina Šatora i Jadovnika',
    author: '',
    pdfPath: 'poreklo:ticevo',
    thumbnail: '/images/pdf-thumbs/ticevo.jpg',
    brigadeName: '',
    description: 'Hronika sela Veliko i Malo Tičevo kod Bosanskog Grahova. Iz priloga: spisak poginulih boraca 1941–1945, po selima, svaki s godinom rođenja, zanimanjem, danom stupanja u NOB, jedinicama i dužnostima, i kako je i gde poginuo (str. 371–376). Spisak žrtava fašističkog terora nije unet. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'pester',
    title: 'Peštersko-štavički vihori',
    author: '',
    pdfPath: 'poreklo:pester',
    thumbnail: '/images/pdf-thumbs/pester.jpg',
    brigadeName: '',
    description: 'Knjiga o Pešteru i Štavici (srez Tutin) u ratu. Iz nje: poginuli i umrli (od posledica ratovanja) borci NOR-a iz tutinskog sreza, svaki sa selom, danom stupanja u NOV i kako je i gde poginuo (str. 353–357). Spisak žrtava fašističkog terora nije unet. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'vujovici',
    title: 'Bratstvo Vujovića iz Ubala Čevskih',
    author: 'Nikola M. Vujović',
    pdfPath: 'poreklo:vujovici',
    thumbnail: '/images/pdf-thumbs/vujovici.jpg',
    brigadeName: '',
    description: 'Rodoslov bratstva Vujovića iz Ubala kod Čeva. Iz njega: starešine i borci Ubaljske partizanske čete 1941–1942, nosioci odlikovanja za hrabrost, nosioci Spomenice 1941. koji su preživeli rat i Vujovići poginuli u Narodnooslobodilačkom ratu (str. 420–438). Čovek koji stoji u više spiskova jedan je zapis; dvojica iz čete koji su kasnije prešli na drugu stranu nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'glavicice',
    title: 'Glavičice ’81',
    author: '',
    pdfPath: 'poreklo:glavicice',
    thumbnail: '/images/pdf-thumbs/glavicice.jpg',
    brigadeName: '',
    description: 'Spomenica sela Glavičice kod Bijeljine. Iz nje: tabela „Poginuli borci u NOR-u iz sela Glavičice”, koja beleži sve učesnike NOP-a iz sela, s godinom stupanja i godinom smrti, u ratu ili posle njega, i napomenom (str. 53–57). Oni čija napomena ne govori o borbi uneti su kao aktivisti ili učesnici NOP-a. Spisak interniranih u Jasenovac nije unet. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'bosut',
    title: 'Selo Bosut u Sremu (1706–2006.)',
    author: '',
    pdfPath: 'poreklo:bosut',
    thumbnail: '/images/pdf-thumbs/bosut.jpg',
    brigadeName: '',
    description: 'Monografija sela Bosut kod Sremske Mitrovice. Iz poglavlja o ratu (str. 133–139): Bosućani partizani po jedinicama, po zvaničnim spiskovima (Bosutska četa, Druga, Treća, Četvrta i Šesta vojvođanska brigada, Mačvanski partizanski odred), svaki s kratkom biografijom, i borci iz knjige „Selo Bosut u ratu” kojih nema u zvaničnim spiskovima, po godini stupanja u partizane. Oni koji su 1942. napustili četu i otišli u četnike nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'pukovac',
    title: 'Pukovac',
    author: '',
    pdfPath: 'poreklo:pukovac',
    thumbnail: '/images/pdf-thumbs/pukovac.jpg',
    brigadeName: '',
    description: 'Hronika sela Pukovac kod Doljevca. Iz nje: tabela učesnika Narodnooslobodilačkog rata od 1941. do 1945, s danom rođenja i stupanja, dužnošću i napomenom o odlikovanjima i pogibiji (str. 115–123). Spisak žrtava rata nije unet. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'surduk',
    title: 'Hronika Surduka',
    author: '',
    pdfPath: 'poreklo:surduk',
    thumbnail: '/images/pdf-thumbs/surduk.jpg',
    brigadeName: '',
    description: 'Hronika sela Surduk kod Stare Pazove. Iz nje: spisak poginulih boraca iz Surduka 1941–1945, svaki s godinom rođenja, zanimanjem, jedinicom i danom i mestom pogibije (str. 245–250). Spisak žrtava fašističkog terora nije unet. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'garavice',
    title: 'Prvi okrugli sto „Garavice 1941.”',
    author: '',
    pdfPath: 'poreklo:garavice',
    thumbnail: '/images/pdf-thumbs/garavice.jpg',
    brigadeName: '',
    description: 'Zbornik saopštenja, svedočenja i dokumenata sa okruglog stola o Garavicama kod Bihaća. Iz rada o Jevrejima Bihaća: Jevreji Bihaća koji su pristupili Narodnooslobodilačkom pokretu, svaki s kratkom biografijom (str. 223–229). Oni koji se nisu borili uneti su kao aktivisti. Jevreji Bihaća koji su bili ratni zarobljenici i spisak bihaćkih Jevreja stradalih u Holokaustu nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'bolman',
    title: 'Bolman je bio Bolman',
    author: 'Jovan M. Nešić',
    pdfPath: 'poreklo:bolman',
    thumbnail: '/images/pdf-thumbs/bolman.jpg',
    brigadeName: '',
    description: 'Monografija sela Bolman i Majške Međe u Baranji. Iz poglavlja o ratu i spomenicima (str. 215–220): pali borci NOR-a iz Bolmana i Majških Međa sa spomenika, poginuli i nestali borci rođeni u Bolmanu po knjigama Nade Lazić i Marinka Petrova, bolmanski borci po kazivanju samih boraca i članovi bolmanskog Udruženja boraca NOR-a 1986. godine. Čovek koji stoji u više spiskova jedan je zapis. Žrtve fašističkog terora nisu unete. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'kalna',
    title: 'Kalna crnotravska',
    author: '',
    pdfPath: 'poreklo:kalna',
    thumbnail: '/images/pdf-thumbs/kalna.jpg',
    brigadeName: '',
    description: 'Monografija sela Kalna kod Crne Trave. Iz nje: preživeli borci NOR-a 1941–1945, svaki s godinom rođenja, dužnošću, jedinicom i činom (str. 408–412). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'verni',
    title: 'Verni otadžbini i pozivu: Aktivne starešine Jugoslovenske vojske u Narodnooslobodilačkom ratu',
    author: 'Ivan Matović',
    pdfPath: 'poreklo:verni',
    thumbnail: '/images/pdf-thumbs/verni.jpg',
    brigadeName: '',
    description: 'Knjiga o aktivnim starešinama predratne Jugoslovenske vojske u Narodnooslobodilačkom ratu. Iz njenog petog dela, „Poginuli na ratnim zadacima” (str. 177–201): oficiri i podoficiri koji su poginuli u NOR-u, svaki s kratkom biografijom, i autorov dopunski spisak starešina rodom iz današnje opštine Podgorica poginulih na ratnim dužnostima. Piloti i oficiri poginuli u Aprilskom ratu i oni koji su umrli u zarobljeničkim logorima nisu uneti; dvojica zarobljenika koji su u logoru bili uz NOB uneti su kao aktivisti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'grmljani',
    title: 'Vrijeme trajanja i korijeni opstajanja: Selo Grmljani',
    author: '',
    pdfPath: 'poreklo:grmljani',
    thumbnail: '/images/pdf-thumbs/grmljani.jpg',
    brigadeName: '',
    description: 'Knjiga o selu Grmljani kod Trebinja. Iz nje (str. 141–143): Grmljani u NOVJ i POJ, poginuli borci, nosioci Partizanske spomenice 1941, devojke omladinke aktivisti NOP-a i pripadnici NOP-a koji su delovali u selu. Čovek koji stoji u više spiskova jedan je zapis gde je to sigurno. Umrli od gladi nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'sipacno',
    title: 'Šipačno kod Nevesinja',
    author: '',
    pdfPath: 'poreklo:sipacno',
    thumbnail: '/images/pdf-thumbs/sipacno.jpg',
    brigadeName: '',
    description: 'Hronika sela Šipačno kod Nevesinja. Iz nje (str. 66–68): spisak boraca Šipačke udarne čete 1941. godine i poginuli borci na strani partizana u ratu 1941–1945. Čovek koji je u oba spiska jedan je zapis. Kolonisti koje su balisti streljali na Kosovu 1941. i žrtve italijanskog bombardovanja i ustaša nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'ljubanje',
    title: 'Ljubanje i Zbojštica',
    author: 'Danilo Stanojević',
    pdfPath: 'poreklo:ljubanje',
    thumbnail: '/images/pdf-thumbs/ljubanje.jpg',
    brigadeName: '',
    description: 'Knjiga o selima Ljubanje i Zbojštica kod Užica. Iz poglavlja o ratu: mesni narodnooslobodilački odbor Ljubanja iz oktobra 1944, učesnici NOB-a 1944–1945. i poginuli u Drugom svetskom ratu iz Ljubanja i Zbojštice, svaki s kratkom biografijom. Od poginulih su uneti borci i ljudi pokreta; četnici, vojnici stare vojske poginuli u Aprilskom ratu, civili i saradnici okupatora nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'kuci',
    title: 'Pleme Kuči, etnička istorija',
    author: 'Miljan Jokanović',
    pdfPath: 'poreklo:kuci',
    thumbnail: '/images/pdf-thumbs/kuci.jpg',
    brigadeName: '',
    description: 'Knjiga o plemenu Kuči kod Podgorice. Iz poglavlja o ratu (str. 886–903): poginuli Kuči u NOR-u 1941–1945 (narodni heroji i borci i starešine), s rođenjem, selom i danom i mestom pogibije; Kuči u Prvoj proleterskoj brigadi na dan njenog formiranja i oni koji su u nju ušli iz Prekomorske brigade; i Kuči nosioci Partizanske spomenice 1941, svaki s kratkom biografijom. Čovek koji stoji u više spiskova jedan je zapis. Žrtve fašističkog terora nisu unete. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'cetina',
    title: 'Cetina na vetrometini',
    author: '',
    pdfPath: 'poreklo:cetina',
    thumbnail: '/images/pdf-thumbs/cetina.jpg',
    brigadeName: '',
    description: 'Knjiga o selu Cetina na izvoru Cetine (Civljane kod Vrlike). Iz nje: spisak palih boraca u toku NOR-a sa područja Mesne zajednice Cetina, svaki s godinom rođenja i godinom i mestom pogibije (str. 36–38). Spisak žrtava fašističkog terora nije unet. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'krajinska',
    title: 'Krajinska naselja Donjeg Timoka',
    author: '',
    pdfPath: 'poreklo:krajinska',
    thumbnail: '/images/pdf-thumbs/krajinska.jpg',
    brigadeName: '',
    description: 'Hronika sela Rogljevo, Smedovac i Veljkovo kod Negotina. Iz nje: spisak poginulih učesnika NOR-a 1941–1945, po selima, svaki s kratkom biografijom (str. 282–285). Oni za koje biografija ne kaže da su bili borci uneti su kao aktivisti ili učesnici NOP-a. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'glavinci',
    title: 'Glavinci: hronika i rodoslovi',
    author: '',
    pdfPath: 'poreklo:glavinci',
    thumbnail: '/images/pdf-thumbs/glavinci.jpg',
    brigadeName: '',
    description: 'Hronika sela Glavinci kod Jagodine. Iz nje: meštani koji su kao borci učestvovali u završnim operacijama Jugoslovenske armije do 15. maja 1945. i oni koji su izgubili život u ratu (str. 81–82). Od poginulih su uneti oni za koje knjiga kaže da su bili borci. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'miliva',
    title: 'Miliva',
    author: '',
    pdfPath: 'poreklo:miliva',
    thumbnail: '/images/pdf-thumbs/miliva.jpg',
    brigadeName: '',
    description: 'Hronika sela Miliva kod Despotovca. Iz nje: poginuli Milivci, mobilisani u partizane krajem 1944, po arhivu grada Niša, s godinom rođenja i danom i mestom pogibije (str. 214). Ostali koje taj spisak navodi (civil koga su streljali Nemci, čovek koga su streljali partizani i četnički saradnik) nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'vodanj',
    title: 'Vodanj – selo kod Smedereva',
    author: '',
    pdfPath: 'poreklo:vodanj',
    thumbnail: '/images/pdf-thumbs/vodanj.jpg',
    brigadeName: '',
    description: 'Hronika sela Vodanj kod Smedereva. Iz nje: Vodnjani koji su izgubili život u ratu, svaki s kratkom biografijom (str. 45–48). Uneti su borci i seoski stražari koje su četnici streljali 13. aprila 1944. (kao učesnici NOP-a); vojnik poginuo u Aprilskom ratu i civili nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'kalenderovci',
    title: 'Kalenderovci',
    author: '',
    pdfPath: 'poreklo:kalenderovci',
    thumbnail: '/images/pdf-thumbs/kalenderovci.jpg',
    brigadeName: '',
    description: 'Knjiga o Kalenderovcima kod Dervente. Iz nje: imena sa spomenika palim borcima sa područja nekadašnje opštine Kalenderovci (str. 36–37). Spisak civilnih žrtava rata nije unet. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'smoluca',
    title: 'Smoluća i njeni ljudi',
    author: '',
    pdfPath: 'poreklo:smoluca',
    thumbnail: '/images/pdf-thumbs/smoluca.jpg',
    brigadeName: '',
    description: 'Knjiga o Smolući i Gornjim Lukavcima kod Lukavca. Iz nje: Smolućani i Gornjolukavčani učesnici NOB-a koji su poginuli, s godinom rođenja i pogibije (str. 31–32). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'rujista',
    title: 'Rujišta kod Zrmanje',
    author: '',
    pdfPath: 'poreklo:rujista',
    thumbnail: '/images/pdf-thumbs/rujista.jpg',
    brigadeName: '',
    description: 'Knjiga o selu Rujišta kod Gračaca. Iz poglavlja o ratu (str. 103–117): borci sa Rujišta s jedinicom u kojoj su najduže ratovali, mladi Rujišćani, članovi SKOJ-a i pionirske organizacije, po godištima, aktivisti narodne vlasti, nosioci Partizanske spomenice 1941, prvoborci i pozadinci bez Spomenice i poginuli u ratnim okršajima. Čovek koji stoji u više spiskova jedan je zapis. Domaćinstva koja su davala hranu i konak vojsci, žrtve fašističkog terora i umrli od tifusa i ratnih nedaća nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'despotovac',
    title: 'Banatski Despotovac',
    author: '',
    pdfPath: 'poreklo:despotovac',
    thumbnail: '/images/pdf-thumbs/despotovac.jpg',
    brigadeName: '',
    description: 'Monografija sela Banatski Despotovac kod Zrenjanina. Iz nje: spisak porodica kolonizovanih u Banatski Despotovac 1945–1946. iz Kupresa, Glamoča, Šipova, Livna i okoline, po mestu odakle su došle (str. 395–442). Uneti su članovi porodica za koje spisak kaže da su bili učesnici NOR-a ili nosioci Partizanske spomenice 1941, s mestom odakle je porodica došla kao mestom rođenja; godine u zagradi su godine starosti pri kolonizaciji. Oni koje spisak beleži kao žrtve fašističkog terora nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'svojdrug',
    title: 'Svojdruški rodoslov',
    author: '',
    pdfPath: 'poreklo:svojdrug',
    thumbnail: '/images/pdf-thumbs/svojdrug.jpg',
    brigadeName: '',
    description: 'Rodoslov sela Svojdrug i Rogačica kod Bajine Bašte. Iz njega: izginuli i nestali u Drugom svetskom ratu u Svojdrugu i Rogačici (str. 28–31). Uneti su borci NOV i ljudi pokreta; četnici, dobrovoljci, žrtve rata i nestali za koje se ne zna na kojoj su strani bili nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'svetozarevo',
    title: 'Sedam decenija Učiteljske škole u Svetozarevu',
    author: '',
    pdfPath: 'poreklo:svetozarevo',
    thumbnail: '/images/pdf-thumbs/svetozarevo.jpg',
    brigadeName: '',
    description: 'Spomenica Učiteljske škole u Svetozarevu (Jagodini). Iz nje: učenici škole pali za slobodu u Drugom svetskom ratu, svaki s rođenjem i kako je stradao (str. 241–243). Oni za koje spisak ne kaže da su se borili uneti su kao učesnici NOP-a. Učenici prvih generacija poginuli u ratovima 1912–1918. nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'komren',
    title: 'Donji Komren',
    author: '',
    pdfPath: 'poreklo:komren',
    thumbnail: '/images/pdf-thumbs/komren.jpg',
    brigadeName: '',
    description: 'Hronika sela Donji Komren kod Niša. Iz priloga: poginuli Donjokomrenčani u Drugom svetskom ratu. Uneti su oni koji su poginuli u NOB-u; žene i deca poginuli u bombardovanju 1941. i 1944. i drugi civili nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'srebrenik',
    title: 'Naselja uz stari grad Srebrenik',
    author: '',
    pdfPath: 'poreklo:srebrenik',
    thumbnail: '/images/pdf-thumbs/srebrenik.jpg',
    brigadeName: '',
    description: 'Knjiga o naseljima Čojluk, Donji i Gornji Srebrenik. Njen spisak stradalih u ratu, prepisan iz matičnih knjiga, meša partizane s pripadnicima drugih vojski i civilima a da ne kaže ko je ko; iz njega je unet samo onaj koga spisak naziva partizanom, a iz biografija imama jedan koji je bio borac NOR-a (str. 178–184). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'umcari',
    title: 'Umčari',
    author: '',
    pdfPath: 'poreklo:umcari',
    thumbnail: '/images/pdf-thumbs/umcari.jpg',
    brigadeName: '',
    description: 'Hronika sela Umčari kod Grocke. Iz nje: imena sa dve spomen-ploče Saveza boraca Umčari, palim borcima u Narodnooslobodilačkom ratu 1941–1945. i palim žrtvama u NOR-u (str. 144–145). Od žrtava su uneti oni koje ploča beleži kao učesnike NOP-a; ostali, među njima i taoci streljani u Požarevcu, nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'medeno-polje',
    title: 'Medeno Polje: Naše selo u petrovačkom kraju',
    author: '',
    pdfPath: 'poreklo:medeno-polje',
    thumbnail: '/images/pdf-thumbs/medeno-polje.jpg',
    brigadeName: '',
    description: 'Monografija sela Medeno Polje kod Bosanskog Petrovca. Iz priloga sa spiskovima meštana po kategorijama: osobe koje su bile učesnici partizanskog pokreta kao borci u Drugom svetskom ratu, s godinama rođenja i smrti i kratkom napomenom. Ostali spiskovi (civili koje su ubile razne vojske, umrli od tifusa, zarobljenici, četnici) nisu uneti, a ni jedan borac koji je dva puta pobegao iz partizana. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'vidusevac',
    title: 'Selo i župa Viduševac',
    author: '',
    pdfPath: 'poreklo:vidusevac',
    thumbnail: '/images/pdf-thumbs/vidusevac.jpg',
    brigadeName: '',
    description: 'Monografija sela i župe Viduševac kod Gline. Iz spiska žrtava Drugog svetskog rata iz župe (str. 484–527), u kome je većina poginulih bila u jedinicama NDH: uneti su samo oni za koje matične knjige, sudske odluke ili popis iz 1964. kažu da su bili borci NOB-a ili pripadnici NOV. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'zmajevo',
    title: 'Zmajevo: Prilozi za monografiju',
    author: '',
    pdfPath: 'poreklo:zmajevo',
    thumbnail: '/images/pdf-thumbs/zmajevo.jpg',
    brigadeName: '',
    description: 'Prilozi za monografiju sela Zmajevo kod Vrbasa. Iz poglavlja o ratu (str. 145–149): Zmajevčani u oružanim jedinicama NOVJ i partizanskim odredima, među njima i odvedeni na prinudni rad koji su 1943. pobegli i priključili se sovjetskim partizanima, i aktivisti NOP-a koje je okupator ubio. Ratni zarobljenici iz Aprilskog rata i žrtve racija nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'gojmanovac',
    title: 'Gojmanovac',
    author: '',
    pdfPath: 'poreklo:gojmanovac',
    thumbnail: '/images/pdf-thumbs/gojmanovac.jpg',
    brigadeName: '',
    description: 'Hronika sela Gojmanovac kod Svrljiga. Iz nje: spisak lica koja su bila u ratu i zarobljeništvu u Drugom svetskom ratu (str. 44–45). Uneti su borci Sremskog fronta, Niškog vojnog područja i brigada NOV; ratni zarobljenici i graničari odvedeni u Nemačku 1941. nisu uneti, kao ni spiskovi palih i preživelih iz ratova 1912–1918. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'matura',
    title: 'Na maturi revolucije II',
    author: '',
    pdfPath: 'poreklo:matura',
    thumbnail: '/images/pdf-thumbs/matura.jpg',
    brigadeName: '',
    description: 'Zbornik sećanja gimnazijalaca Kragujevca i Šumadije na rat. Iz njega: autori knjige koje spisak autora navodi kao nosioce Partizanske spomenice 1941 (str. 424–430). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'janjatovici',
    title: 'Janjatovići i Janjetovići: Prezimena na području Vojne krajine i Bosne',
    author: '',
    pdfPath: 'poreklo:janjatovici',
    thumbnail: '/images/pdf-thumbs/janjatovici.jpg',
    brigadeName: '',
    description: 'Knjiga o prezimenima Janjatović i Janjetović u Vojnoj krajini i Bosni. Iz nje: Janjetovići iz Svodne kod Novog Grada među borcima NOR-a, po ranijem istraživanju, svaki s rođenjem, danom stupanja, jedinicom i sudbinom (str. 109–111). Dvojica vojnika Kraljevine koji su se 1945. vratili kući nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'bogutovo',
    title: 'Bogutovo Selo – selo koje o(p)staje',
    author: '',
    pdfPath: 'poreklo:bogutovo',
    thumbnail: '/images/pdf-thumbs/bogutovo.jpg',
    brigadeName: '',
    description: 'Knjiga o selu Bogutovo Selo kod Ugljevika. Iz spiskova poginulih Bogutovaca: partizani poginuli u antifašističkom ratu 1941–1945, s godinom rođenja i pogibije (str. 130–131). Spiskovi interniranih u Jasenovac, žrtava fašističkog terora i četnika iz sela nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'pirot',
    title: 'Pirotska gimnazija 1879–1979',
    author: '',
    pdfPath: 'poreklo:pirot',
    thumbnail: '/images/pdf-thumbs/pirot.jpg',
    brigadeName: '',
    description: 'Spomenica Gimnazije u Pirotu. Iz nje: imena bivših učenika gimnazije poginulih u Narodnooslobodilačkom ratu sa spomen-ploče iz 1951. u auli škole, uz kratke biografije nekih od njih (str. 291–294). Profesori i učenici koje su ubili četnici, navedeni kao žrtve, nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'brusnica',
    title: 'Brusnica pod Rudnikom',
    author: '',
    pdfPath: 'poreklo:brusnica',
    thumbnail: '/images/pdf-thumbs/brusnica.jpg',
    brigadeName: '',
    description: 'Hronika sela Brusnica kod Gornjeg Milanovca. Iz nje: poginuli, umrli i nestali građani Brusnice u Drugom svetskom ratu. Uneti su borci NOVJ; civili, ratni zarobljenici, četnici i vojnici Aprilskog rata nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'hum',
    title: 'Selo Hum',
    author: 'Miodrag Stevanović',
    pdfPath: 'poreklo:hum',
    thumbnail: '/images/pdf-thumbs/hum.jpg',
    brigadeName: '',
    description: 'Hronika sela Hum kod Niša. Iz nje: spisak Humljana partizana od 1944. godine (97 imena; uz ime stoji porodica kako je selo zove, ne prezime), spisak 17 Humljana mobilisanih u novembru 1944. za Sremski front i poginuli u ratu po porodicama sela (str. 60–62, 102–115, 143–144). Uneti su borci i, označeni kao aktivisti, članovi seoskog aktiva NOP-a, naoružane desetine i SKOJ-a koje knjiga imenuje. Ubijeni kao saradnici četnika, vojnici poginuli u Aprilskom ratu 1941. i civilne žrtve nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'lipar',
    title: 'Lipar: srpska dobrovoljačka kolonija u Bačkoj',
    author: 'Đorđe Stanić i saradnici',
    pdfPath: 'poreklo:lipar',
    thumbnail: '/images/pdf-thumbs/lipar.jpg',
    brigadeName: '',
    description: 'Monografija sela Lipar kod Kule, do 1941. dobrovoljačke kolonije Sokolac. Iz nje: 42 Liparčana poginula u Oslobodilačkom ratu 1941–1945, većina s godinom i mestom pogibije, nosioci Partizanske spomenice 1941. iz Lipara, s kratkim biografijama, i aktivni učesnici NOP-a od 1941. (str. 371–379). Učesnici NOP-a za koje knjiga ne kaže da su bili borci označeni su kao učesnici. Žrtve fašističkog terora iz iste knjige nisu unete. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'koceljeva',
    title: 'Spomen-obeležja opštine Koceljeva',
    author: 'Zoran A. Živanović',
    pdfPath: 'poreklo:koceljeva',
    thumbnail: '/images/pdf-thumbs/koceljeva.jpg',
    brigadeName: '',
    description: 'Katalog izložbe o spomen-obeležjima opštine Koceljeva, s tekstom svakog spomenika i ploče, selo po selo. Iz njega: imena palih boraca NOB-a sa spomenika iz 1952. u Koceljevi i sa spomen-ploča i spomenika sela (str. 14–62). Uneti su borci i, označeni kao aktivisti, ilegalni radnici iz Batalage streljani 1944. Imena sa ploča koje uz borce navode i žrtve rata, ili ne kažu ko je bio borac, uzeta su samo kao reference. Žrtve rata, streljani u logorima i poginuli u Prvom svetskom i u Aprilskom ratu nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'laktasi',
    title: 'Laktaška župa: prošlost i sadašnjost',
    author: 'Živko Vujić',
    pdfPath: 'poreklo:laktasi',
    thumbnail: '/images/pdf-thumbs/laktasi.jpg',
    brigadeName: '',
    description: 'Monografija Laktaške župe, 22 sela kod Laktaša. Iz nje: poginuli borci NOV iz 20 sela, većina s godinama rođenja i pogibije, i aktivisti NOP-a koje knjiga imenuje. Uneti su borci i, označeni kao aktivisti, aktivisti NOP-a. Imena za koja knjiga ne kaže u kojoj su vojsci bili uzeta su samo kao reference. Žrtve ustaškog terora i pripadnici Jugoslovenske vojske u otadžbini nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'ugljarevo',
    title: 'Ugljarevo: od oca do sukurdova',
    author: 'Vlastimir – Lale B. Terzić',
    pdfPath: 'poreklo:ugljarevo',
    thumbnail: '/images/pdf-thumbs/ugljarevo.jpg',
    brigadeName: '',
    description: 'Hronika sela Ugljarevo kod Trstenika. Iz nje: učesnici NOR-a iz sela u tri spiska, oni koji su iz rata izašli živi, odseljeni i poginuli ili nestali, svaki s godinom rođenja, godinom stupanja u NOR i jedinicom (str. 135–139). Uneti su borci i ljudi radnog bataljona i, označeni kao aktivisti, članovi mesnog NOO-a i ilegalni radnici; čovek Komande mesta Trstenik bez navedene dužnosti označen je kao učesnik. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'sehovci',
    title: 'Šehovci, selo koje nestaje',
    author: 'Slavko Ćuranović',
    pdfPath: 'poreklo:sehovci',
    thumbnail: '/images/pdf-thumbs/sehovci.jpg',
    brigadeName: '',
    description: 'Monografija sela Šehovci kod Mrkonjić Grada. Iz nje: 14 boraca iz Šehovaca u 1. četi 3. bataljona Sedme krajiške brigade, svaki s godinom rođenja, dužnošću i godinom stupanja u NOB, devetoro s danom i mestom pogibije u bici na Sutjesci (str. 48–49). Žrtve ustaškog terora 1941. sa ploče na partizanskom groblju nisu unete. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'cesko-selo',
    title: 'Češko Selo nekad i sad',
    author: 'Ozren M. Radosavljević (prir.)',
    pdfPath: 'poreklo:cesko-selo',
    thumbnail: '/images/pdf-thumbs/cesko-selo.jpg',
    brigadeName: '',
    description: 'Prilozi i građa za istoriju Češkog Sela kod Bele Crkve, na srpskom i češkom. Iz nje: 21 meštanin koji je posle oslobođenja 1944. stupio u NOVJ, s godinom rođenja, zanimanjem i danom stupanja, i meštani koji su kao borci NOVJ položili živote (str. 69–70). Uneti su borci i, označen kao aktivista, sekretar partijske ćelije sela u ratu. Meštanin koji je umro u nacističkom logoru nije unet. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'curug',
    title: 'Čurug kroz istoriju',
    author: 'Živko Blagojev (ur.)',
    pdfPath: 'poreklo:curug',
    thumbnail: '/images/pdf-thumbs/curug.jpg',
    brigadeName: '',
    description: 'Monografija Čuruga u Šajkaškoj. Iz nje: borci iz Čuruga u Prvom šajkaškom partizanskom odredu, razbijenom u Žabaljskom ritu 4. januara 1942, sa sudbinom svakog, osnivači prve čuruške partizanske čete i štab odreda (str. 128–130). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'putnikovo',
    title: 'Bata – Putnikovo 1924–2004',
    author: '',
    pdfPath: 'poreklo:putnikovo',
    thumbnail: '/images/pdf-thumbs/putnikovo.jpg',
    brigadeName: '',
    description: 'Spomenica o osamdeset godina od doseljenja Srba iz Bate u Mađarskoj u Putnikovo kod Uzdina. Iz nje: tri borca iz Putnikova poginula 1944. na Sremskom frontu (str. 111). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'ognjena-marija',
    title: 'Ognjena Marija Livanjska',
    author: 'Budo Simonović',
    pdfPath: 'poreklo:ognjena-marija',
    thumbnail: '/images/pdf-thumbs/ognjena-marija.jpg',
    brigadeName: '',
    description: 'Knjiga o ustaškom pokolju Srba iz Čelebića kod Livna u jami Bikuši 1941. Iz nje: preživeli iz jame za koje knjiga kaže da su kasnije bili borci, s onim što ih je zadesilo (str. 89–90). Ostali preživeli, kao žrtve, nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'pantici',
    title: 'Pantići: rodoslov, Brusnica na Savi',
    author: 'Mihailo Pantić i Đorđe Pantić',
    pdfPath: 'poreklo:pantici',
    thumbnail: '/images/pdf-thumbs/pantici.jpg',
    brigadeName: '',
    description: 'Rodoslov porodice Pantić iz Brusnice na Savi kod Bosanskog Broda. Iz njega: šestorica Pantića koji su iz Jugoslovenske vojske u otadžbini prešli u NOV (str. 34). Dvojica poginula u borbi 1945, za koje knjiga ne kaže u kojoj su vojsci bili, uzeta su samo kao reference; žrtve logora i pripadnik Jugoslovenske vojske u otadžbini nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'treca-gimnazija',
    title: 'Sto godina Treće beogradske gimnazije',
    author: 'Dušan Pantelić (ur.)',
    pdfPath: 'poreklo:treca-gimnazija',
    thumbnail: '/images/pdf-thumbs/treca-gimnazija.jpg',
    brigadeName: '',
    description: 'Spomenica stogodišnjice Treće beogradske gimnazije. Iz nje: dva učenika Treće muške gimnazije poginula u partizanskim redovima 1942–1943. (str. 94). Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'botic',
    title: 'Savez bankarskih, osiguravajućih, trgovačkih i industrijskih činovnika Jugoslavije (BOTIČ) 1902–1941',
    author: 'Milorad Ašković, Jerko Radmilović i Novica Petrović',
    pdfPath: 'poreklo:botic',
    thumbnail: '/images/pdf-thumbs/botic.jpg',
    brigadeName: '',
    description: 'Istorija sindikata bankarskih i trgovačkih činovnika. Iz nje: članovi Saveza pali u NOB-u i streljani aktivisti, s kratkim životopisom u registru imena (str. 555–570), i spisak palih članova koji u knjizi nisu pomenuti, po podružnicama: Beograd, Zagreb, Novi Sad (str. 570–576). Za umrle u logorima i one za koje knjiga ne kaže kako su stradali njen je tekst dodat samo zapisima koji su već na sajtu; žrtve fašizma i poginuli u aprilskom ratu nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'ulice-beograda',
    title: 'Znamenite ličnosti na ulicama Beograda',
    author: 'Dušan Pavlović',
    pdfPath: 'poreklo:ulice-beograda',
    thumbnail: '/images/pdf-thumbs/ulice-beograda.jpg',
    brigadeName: '',
    description: 'Životopisi ljudi po kojima su nazvane ulice Beograda, Zemuna, Batajnice, Surčina, Borče, Krnjače, Železnika, Žarkova, Rakovice i Resnika, stanje iz 1998. Iz knjige je uzeto oko pet stotina učesnika NOB-a (str. 19–359): narodni heroji, borci, i, označeni kao aktivisti, ilegalci i članovi KPJ i SKOJ-a streljani na Banjici i u Jajincima. Duži životopisi su skraćeni. Ljudi poznati po onome što su radili pre ili posle rata, žrtve i poginuli u aprilskom ratu nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    id: 'ulice-zrenjanina',
    title: 'Nazivi ulica grada Zrenjanina',
    author: 'Petar Subić',
    pdfPath: 'poreklo:ulice-zrenjanina',
    thumbnail: '/images/pdf-thumbs/ulice-zrenjanina.jpg',
    brigadeName: '',
    description: 'Životopisi ljudi po kojima su nazvane ulice Zrenjanina (Velikog Bečkereka, Petrovgrada). Iz knjige je uzeto 112 učesnika NOB-a: narodni heroji, borci banatskih odreda i, označeni kao aktivisti, ilegalci i članovi KPJ i SKOJ-a iz grada i okoline, streljani 1941–1944. na Bagljašu, u Melencima, Kumanu, Dragutinovu i Novom Miloševu. Duži životopisi su skraćeni. Strana u zapisu je strana skena. Ljudi poznati po onome što su radili pre ili posle rata nisu uneti. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica.'
  },
  {
    // Trajkovski's survey of Macedonia's memorials (archive.org, CC BY-NC-ND 4.0): its second part's names, read from
    // archive.org's scan, which stays there (nothing derived from it on the site but the entries)
    id: 'trajkovski-1986',
    title: 'Pregled na spomenicite i spomen-obeležjata vo SR Makedonija',
    author: 'Đorgi Trajkovski',
    pdfPath: 'https://archive.org/details/1986_20240821',
    thumbnail: '/images/pdf-thumbs/trajkovski-1986.jpg',
    brigadeName: '',
    description: 'Pregled spomenika i spomen-obeležja u Makedoniji iz 1986, s opisom svakog od njih. Iz drugog dela knjige, „Spisak palih boraca u NOR-u i revoluciji napisanih na spomen-obeležjima” (str. 135–181): imena palih boraca sa spomenika, spomen-ploča, česama i kosturnica, po krajevima, kako su na njima napisana, često s očevim inicijalom, selom i godinama rođenja i smrti. Žrtve fašističkog terora, poginuli u Ilindenskom ustanku, balkanskim ratovima i Prvom svetskom ratu i piloti poginuli u Aprilskom ratu nisu uneti; streljani aktivisti uneti su kao aktivisti. Imena sa spomenika koji borce i žrtve terora navode zajedno, ne razlikujući ih, i imena onih koji su umrli posle rata, a sahranjeni su u partizanskim grobljima, dodali smo samo zapisima boraca koji su već na sajtu. Knjiga nije vezana za jednu jedinicu. Gde je sigurno da je reč o borcu koji je već na sajtu, ono što knjiga piše o njemu dodali smo njegovom zapisu. Ostali su među Borcima drugih jedinica. Knjiga je na archive.org, pod licencom CC BY-NC-ND 4.0.'
  },
  {
    id: 'porodicna-arhiva',
    title: 'Porodična arhiva',
    author: '',
    pdfPath: 'porodica:',
    thumbnail: '/images/pdf-thumbs/porodicna-arhiva.jpg',
    brigadeName: '',
    description: 'Borci kojih nema ni u jednom spisku na sajtu, a za koje su porodice poslale podatke iz svojih dokumenata: vojne knjižice, rešenja, fotografije. Podatke prenosimo kako stoje u dokumentu. Nalaze se među Borcima drugih jedinica.'
  },
  {
    // what visitors who are not of the family sent (a researcher's messages, 2026-11-20): named, never linked, as the
    // family's papers (lib/records.ts isFamily)
    id: 'poruke-posetilaca',
    title: 'Poruke posetilaca',
    author: '',
    pdfPath: 'posetioci:',
    thumbnail: '/images/pdf-thumbs/poruke-posetilaca.jpg',
    brigadeName: '',
    description: 'Podaci o borcima i aktivistima koje su nam poslali posetioci sajta koji nisu iz njihovih porodica, na primer istraživači lokalne istorije. Gde je sigurno da je reč o borcu koji je već na sajtu, poruku smo dodali njegovom zapisu. Ostali se nalaze među Borcima drugih jedinica.'
  },
  {
    // a fighter's article on the Serbian Wikipedia, as a visitor pointed us to it (2026-11-20): each entry links its article
    id: 'vikipedija',
    title: 'Vikipedija',
    author: '',
    pdfPath: 'https://sr.wikipedia.org/wiki/',
    thumbnail: '/images/pdf-thumbs/vikipedija.jpg',
    brigadeName: '',
    description: 'Članci o borcima i aktivistima na Vikipediji na srpskom jeziku. Iz članka smo preneli podatke o rođenju, radu u pokretu, borbi i smrti; svaki zapis vodi na svoj članak. Gde je sigurno da je reč o borcu koji je već na sajtu, dodali smo ih njegovom zapisu. Ostali se nalaze među Borcima drugih jedinica.'
  },
  {
    // a man's article in the Hrvatski biografski leksikon, as a visitor pointed us to it (2026-11-28, the user's word: Ante
    // Marković): each entry links its article
    id: 'hrvatski-biografski-leksikon',
    title: 'Hrvatski biografski leksikon',
    author: 'Leksikografski zavod „Miroslav Krleža”',
    pdfPath: 'https://hbl.lzmk.hr/clanak/',
    thumbnail: '/images/pdf-thumbs/hrvatski-biografski-leksikon.jpg',
    brigadeName: '',
    description: 'Članci Hrvatskog biografskog leksikona, mrežnog izdanja Leksikografskog zavoda „Miroslav Krleža”, o borcima i aktivistima. Iz članka smo preneli podatke o rođenju, radu u pokretu, borbi i smrti; svaki zapis vodi na svoj članak. Gde je sigurno da je reč o borcu koji je već na sajtu, dodali smo ih njegovom zapisu. Ostali se nalaze među Borcima drugih jedinica.'
  }
]
