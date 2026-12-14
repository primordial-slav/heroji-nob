export interface Unit {
  id: string
  name: string
  nameEn: string
  description: string
  image: string
  soldierCount: number
  dataFile: string
  pdfFiles: string[]
}

export const units: Unit[] = [
  {
    id: 'prva-licka-brigada',
    name: 'Prva lička proleterska brigada "Marko Orešković"',
    nameEn: '1st Lika Proletarian Brigade "Marko Orešković"',
    description: 'Formirana 8. jula 1942. kod vrela Mrežnice. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/prva-licka-brigada.jpg',
    soldierCount: 10028,
    dataFile: '/soldiers.json',
    pdfFiles: ['/pdfs/prva-licka-proleterska.pdf']
  },
  {
    id: 'prva-proleterska-brigada',
    name: 'Prva proleterska narodnooslobodilačka udarna brigada',
    nameEn: '1st Proletarian People\'s Liberation Assault Brigade',
    description: 'Formirana 21. decembra 1941. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/prva-proleterska-brigada.jpg',
    soldierCount: 16819,
    dataFile: '/prva-proleterska-soldiers.json',
    pdfFiles: ['/pdfs/prva-proleterska-1.pdf', '/pdfs/prva-proleterska-2.pdf', '/pdfs/prva-proleterska-3.pdf', '/pdfs/borci-sutjeske-prva-proleterska.pdf', '/pdfs/prva-proleterska-stroj-u-rudom.pdf', '/pdfs/beogradski-bataljon.pdf', '/pdfs/dalmatinci-prva-proleterska.pdf', '/pdfs/crnogorski-bataljon.pdf', '/pdfs/rudarska-ceta.pdf', '/pdfs/prva-proleterska-dopunski.pdf', '/pdfs/prva-proleterska-garibaldi.pdf']
  },
  {
    id: 'ljubljanska-brigada',
    name: '10. slovenska narodnoosvobodilna udarna brigada "Ljubljanska"',
    nameEn: '10th Slovenian People\'s Liberation Assault Brigade "Ljubljana"',
    description: 'Formirana 11. septembra 1943.',
    image: '/images/ljubljanska-brigada.jpg',
    soldierCount: 3175,
    dataFile: '/ljubljanska-soldiers.json',
    pdfFiles: ['/pdfs/ljubljanska-brigada.pdf']
  },
  {
    id: 'druga-licka-brigada',
    name: 'Druga lička proleterska brigada',
    nameEn: '2nd Lika Proletarian Brigade',
    description: 'Formirana 18. avgusta 1942. u Laudonovom gaju. Poginuli, umrli i nestali borci, oni koji su preživeli rat, i starešine štaba brigade i bataljona. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/druga_licka.jpg',
    soldierCount: 7665,
    dataFile: '/druga-licka-soldiers.json',
    pdfFiles: ['/pdfs/druga-licka-spisak.pdf', '/pdfs/druga-licka-sjecanja-prezivjeli.pdf', '/pdfs/druga-licka-sjecanja-poginuli.pdf', '/pdfs/druga-licka-staresine.pdf']
  },
  {
    id: 'treca-proleterska-brigada',
    name: 'Treća proleterska (sandžačka) brigada',
    nameEn: '3rd Proletarian (Sandžak) Brigade',
    description: 'Formirana 5. juna 1942. Spisak je sa dana kad je brigada formirana. Uz njega i borci brigade iz drugih knjiga.',
    image: '/images/treca-proleterska-brigada.jpg',
    soldierCount: 2616,
    dataFile: '/treca-proleterska-soldiers.json',
    pdfFiles: ['/pdfs/treca-proleterska-brigada.pdf', '/pdfs/treca-proleterska-poginuli-knj3.pdf', '/pdfs/treca-proleterska-formiranje.pdf', '/pdfs/borci-sutjeske-treca-proleterska.pdf']
  },
  {
    id: '13-proleterska-brigada',
    name: '13. proleterska udarna brigada "Rade Končar"',
    nameEn: '13th Proletarian Assault Brigade "Rade Končar"',
    description: 'Formirana 7. novembra 1942. Poginuli i preživeli borci.',
    image: '/images/13-proleterska-brigada.jpg',
    soldierCount: 8283,
    dataFile: '/13-proleterska-soldiers.json',
    pdfFiles: ['/pdfs/13-proleterska-spisak.pdf']
  },
  {
    id: '2-dalmatinska-brigada',
    name: '2. dalmatinska proleterska udarna brigada',
    nameEn: '2nd Dalmatian Proletarian Assault Brigade',
    description: 'Formirana 3. oktobra 1942. Borci brigade i štabovi i komande brigade, bataljona i četa. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/2-dalmatinska-brigada.jpg',
    soldierCount: 5933,
    dataFile: '/2-dalmatinska-soldiers.json',
    pdfFiles: ['/pdfs/2-dalmatinska-proleterska.pdf', '/pdfs/borci-sutjeske-2-dalmatinska.pdf', '/pdfs/2-dalmatinska-stabovi.pdf']
  },
  {
    id: '4-splitska-brigada',
    name: '4. splitska udarna brigada',
    nameEn: '4th Split Assault Brigade',
    description: 'Formirana u septembru 1943. Poginuli i preživeli borci. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/4-splitska-brigada.jpg',
    soldierCount: 3122,
    dataFile: '/4-splitska-soldiers.json',
    pdfFiles: ['/pdfs/4-splitska-brigada.pdf']
  },
  {
    id: 'prva-vojvodjanska-brigada',
    name: 'Prva vojvođanska brigada',
    nameEn: '1st Vojvodina Brigade',
    description: 'Formirana 11. aprila 1943. u Brđanima na Majevici. Borci brigade. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/prva-vojvodjanska-brigada.jpg',
    soldierCount: 1612,
    dataFile: '/prva-vojvodjanska-soldiers.json',
    pdfFiles: ['/pdfs/prva-vojvodjanska.pdf']
  },
  {
    id: '5-kozaracka-brigada',
    name: '5. krajiška (kozaračka) udarna brigada',
    nameEn: '5th Krajina (Kozara) Assault Brigade',
    description: 'Formirana 23. septembra 1942. na Kozari. Poginuli, nestali i umrli borci i starešine. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/peta-kozaracka-brigada.jpg',
    soldierCount: 1038,
    dataFile: '/5-kozaracka-soldiers.json',
    pdfFiles: ['/pdfs/5-kozaracka.pdf']
  },
  {
    id: '2-vojvodjanska-brigada',
    name: '2. vojvođanska udarna brigada',
    nameEn: '2nd Vojvodina Assault Brigade',
    description: 'Formirana 20. aprila 1943. na Majevici. Borci i starešine od formiranja do kraja rata. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/druga-vojvodjanska-brigada.jpg',
    soldierCount: 2162,
    dataFile: '/2-vojvodjanska-soldiers.json',
    pdfFiles: ['/pdfs/2-vojvodjanska.pdf']
  },
  {
    id: '8-krajiska-brigada',
    name: '8. krajiška udarna brigada',
    nameEn: '8th Krajina Assault Brigade',
    description: 'Formirana 28. decembra 1942. u Cazinu. Borci koji su poginuli ili umrli u ratu. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/osma-krajiska-brigada.jpg',
    soldierCount: 1250,
    dataFile: '/8-krajiska-soldiers.json',
    pdfFiles: ['/pdfs/8-krajiska.pdf', '/pdfs/8-krajiska-sjecanja-poginuli.pdf']
  },
  {
    id: '6-krajiska-brigada',
    name: '6. krajiška udarna brigada',
    nameEn: '6th Krajina Assault Brigade',
    description: 'Formirana 14. oktobra 1942. od jedinica Prvog krajiškog odreda. Poginuli i umrli borci i starešine, starešine brigade 1942–1943. i borci koji su preživeli rat. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/sesta-krajiska-brigada.jpg',
    soldierCount: 4157,
    dataFile: '/6-krajiska-soldiers.json',
    pdfFiles: ['/pdfs/6-krajiska.pdf', '/pdfs/6-krajiska-prezivjeli.pdf', '/pdfs/6-krajiska-kadar.pdf']
  },
  {
    id: '4-krajiska-brigada',
    name: '4. krajiška udarna brigada',
    nameEn: '4th Krajina Assault Brigade',
    description: 'Formirana 9. septembra 1942. u Tičevu kod Bosanskog Grahova. Poginuli, umrli i nestali borci i starešine. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/cetvrta-krajiska-brigada.jpg',
    soldierCount: 1795,
    dataFile: '/4-krajiska-soldiers.json',
    pdfFiles: ['/pdfs/4-krajiska.pdf']
  },
  {
    id: '3-krajiska-proleterska-brigada',
    name: '3. krajiška proleterska udarna brigada',
    nameEn: '3rd Krajina Proletarian Assault Brigade',
    description: 'Formirana 22. avgusta 1942. u Kamenici kod Drvara. Borci brigade od formiranja do kraja rata. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/treca-krajiska-brigada.jpg',
    soldierCount: 7170,
    dataFile: '/3-krajiska-proleterska-soldiers.json',
    pdfFiles: ['/pdfs/3-krajiska-proleterska.pdf', '/pdfs/borci-sutjeske-3-krajiska.pdf', '/pdfs/3-krajiska-spisak-boraca.pdf']
  },
  {
    id: '17-slavonska-brigada',
    name: '17. slavonska udarna brigada',
    nameEn: '17th Slavonia Assault Brigade',
    description: 'Formirana 30. decembra 1942. kod Voćina. Poginuli i preživeli borci, po opštinama. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/17-slavonska-brigada.jpg',
    soldierCount: 3660,
    dataFile: '/17-slavonska-soldiers.json',
    pdfFiles: ['/pdfs/17-slavonska-poginuli.pdf', '/pdfs/17-slavonska-prezivjeli.pdf']
  },
  {
    id: '25-srpska-divizija',
    name: '25. srpska udarna divizija',
    nameEn: '25th Serbian Assault Division',
    description: 'Formirana 21. juna 1944. kod Jošanice u Pustoj reci. Poginuli borci i starešine 16, 18. i 19. srpske brigade. Uz njih i borci divizije iz drugih knjiga.',
    image: '/images/25-srpska-divizija.jpg',
    soldierCount: 954,
    dataFile: '/25-srpska-divizija-soldiers.json',
    pdfFiles: ['/pdfs/25-srpska-divizija.pdf']
  },
  {
    id: '1-sumadijska-brigada',
    name: '1. šumadijska brigada',
    nameEn: '1st Šumadija Brigade',
    description: 'Formirana 5. oktobra 1943. Poginuli borci i starešine, i borci koji su preživeli rat.',
    image: '/images/1-sumadijska-brigada.jpg',
    soldierCount: 329,
    dataFile: '/1-sumadijska-soldiers.json',
    pdfFiles: ['/pdfs/1-sumadijska.pdf']
  },
  {
    id: '18-slavonska-brigada',
    name: '18. slavonska udarna brigada',
    nameEn: '18th Slavonia Assault Brigade',
    description: 'Formirana 11. februara 1943. u Mijači kod Pakraca. Poginuli, umrli i preživeli borci.',
    image: '/images/18-slavonska-brigada.jpg',
    soldierCount: 1552,
    dataFile: '/18-slavonska-soldiers.json',
    pdfFiles: ['/pdfs/18-slavonska.pdf']
  },
  {
    id: '4-banijska-brigada',
    name: '4. banijska brigada',
    nameEn: '4th Banija Brigade',
    description: 'Formirana 30. juna 1943. u Obijaju na Baniji. Brigada 7. divizije. Starešine štabova i borci brigade.',
    image: '/images/4-banijska-brigada.jpg',
    soldierCount: 2156,
    dataFile: '/4-banijska-soldiers.json',
    pdfFiles: ['/pdfs/4-banijska.pdf', '/pdfs/4-banijska-starjesine.pdf']
  },
  {
    id: '4-srpska-brigada',
    name: '4. srpska udarna brigada',
    nameEn: '4th Serbian Assault Brigade',
    description: 'Formirana 20. novembra 1943. u Bucima kod Kruševca. Borci brigade, među njima i stranci i borci čije ime nije utvrđeno. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/4-srpska-brigada.jpg',
    soldierCount: 6336,
    dataFile: '/4-srpska-soldiers.json',
    pdfFiles: ['/pdfs/4-srpska.pdf']
  },
  {
    id: '7-vojvodjanska-brigada',
    name: '7. vojvođanska udarna brigada',
    nameEn: '7th Vojvodina Assault Brigade',
    description: 'Formirana 2. jula 1944. na salašu Mušickog kod Batrovaca. Preživeli, poginuli i borci umrli posle rata, i borci 4. (ruskog) bataljona.',
    image: '/images/7-vojvodjanska-brigada.jpg',
    soldierCount: 3584,
    dataFile: '/7-vojvodjanska-soldiers.json',
    pdfFiles: ['/pdfs/7-vojvodjanska.pdf']
  },
  {
    id: '19-bircanska-brigada',
    name: '19. birčanska brigada',
    nameEn: '19th Birač Brigade',
    description: 'Formirana 24. oktobra 1943. u Vlasenici. Borci brigade. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/19-bircanska-brigada.jpg',
    soldierCount: 2045,
    dataFile: '/19-bircanska-soldiers.json',
    pdfFiles: ['/pdfs/19-bircanska.pdf']
  },
  {
    id: '2-krajiska-brigada',
    name: '2. krajiška udarna brigada',
    nameEn: '2nd Krajina Assault Brigade',
    description: 'Formirana 2. avgusta 1942. Poginuli i umrli borci i starešine. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/2-krajiska-brigada.jpg',
    soldierCount: 1712,
    dataFile: '/2-krajiska-soldiers.json',
    pdfFiles: ['/pdfs/2-krajiska.pdf']
  },
  {
    id: 'tuzlanski-odred',
    name: 'Tuzlanski NOP odred',
    nameEn: 'Tuzla Partisan Detachment',
    description: 'Formiran 24. oktobra 1943. u Tuzli. Borci odreda, mnogi i sa fotografijom. Uz njih i borci odreda iz drugih knjiga.',
    image: '/images/tuzlanski-odred.jpg',
    soldierCount: 1172,
    dataFile: '/tuzlanski-odred-soldiers.json',
    pdfFiles: ['/pdfs/tuzlanski-odred.pdf']
  },
  {
    id: 'uzicki-odred',
    name: 'Užički NOP odred „Dimitrije Tucović“',
    nameEn: 'Užice Partisan Detachment',
    description: 'Formiran 7. jula 1941. u Užicu. Borci odreda poginuli u ratu 1941–1945.',
    image: '/images/uzicki-odred.jpg',
    soldierCount: 1636,
    dataFile: '/uzicki-odred-soldiers.json',
    pdfFiles: ['/pdfs/uzicki-odred.pdf', '/pdfs/pozega-cete.pdf']
  },
  {
    id: '14-srpska-brigada',
    name: '14. srpska udarna brigada',
    nameEn: '14th Serbian Assault Brigade',
    description: 'Formirana 17. juna 1944. u Ribarima kod Đunisa. Poginuli borci i starešine Niškog odreda i 14. srpske brigade. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/14-srpska-brigada.jpg',
    soldierCount: 1051,
    dataFile: '/14-srpska-soldiers.json',
    pdfFiles: ['/pdfs/14-srpska.pdf']
  },
  {
    id: '7-crnogorska-brigada',
    name: '7. crnogorska omladinska brigada „Budo Tomović“',
    nameEn: '7th Montenegrin Youth Brigade',
    description: 'Formirana 30. decembra 1943. u Kolašinu. Poginuli borci brigade. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/7-crnogorska-omladinska-brigada.jpg',
    soldierCount: 625,
    dataFile: '/7-crnogorska-soldiers.json',
    pdfFiles: ['/pdfs/7-crnogorska-omladinska.pdf', '/pdfs/7-crnogorska-zbornik-poginuli.pdf']
  },
  {
    id: '17-majevicka-brigada',
    name: '17. majevička brigada',
    nameEn: '17th Majevica Brigade',
    description: 'Formirana 10. oktobra 1943. u okolini Tuzle. Poginuli i umrli borci Trećeg majevičkog odreda i 17. majevičke brigade. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/17-majevicka-brigada.jpg',
    soldierCount: 958,
    dataFile: '/17-majevicka-soldiers.json',
    pdfFiles: ['/pdfs/17-majevicka.pdf']
  },
  {
    id: '25-brodska-brigada',
    name: '25. brodska brigada',
    nameEn: '25th Brod Brigade',
    description: 'Formirana 1. oktobra 1943. kod Slavonske Orahovice. Poginuli borci, i svi borci i starešine brigade u oktobru 1943.',
    image: '/images/25-brodska-brigada.jpg',
    soldierCount: 818,
    dataFile: '/25-brodska-soldiers.json',
    pdfFiles: ['/pdfs/25-brodska-poginuli.pdf', '/pdfs/25-brodska-sastav.pdf']
  },
  {
    id: '25-srpska-brigada',
    name: '25. srpska brigada',
    nameEn: '25th Serbian Brigade',
    description: 'Formirana 1. septembra 1944. u Strelcu kod Pirota. Poginuli i ranjeni borci i starešine, po ratnim spiskovima brigade.',
    image: '/images/25-srpska-brigada.jpg',
    soldierCount: 372,
    dataFile: '/25-srpska-brigada-soldiers.json',
    pdfFiles: ['/pdfs/25-srpska-brigada.pdf']
  },
  {
    id: '21-tuzlanska-brigada',
    name: '21. tuzlanska brigada',
    nameEn: '21st Tuzla Brigade',
    description: 'Formirana 19. septembra 1944. u Pašabunaru kod Tuzle. Poginuli borci i starešine.',
    image: '/images/21-tuzlanska-brigada.jpg',
    soldierCount: 211,
    dataFile: '/21-tuzlanska-soldiers.json',
    pdfFiles: ['/pdfs/21-tuzlanska.pdf']
  },
  {
    id: '53-srednjobosanska-divizija',
    name: '53. srednjobosanska divizija',
    nameEn: '53rd Central Bosnian Division',
    description: 'Formirana 23. jula 1944. u srednjoj Bosni. Poginuli, zarobljeni i nestali borci 14, 18. i 19. brigade i Prnjavorskog i Motajičkog odreda. Uz njih i borci divizije iz drugih knjiga.',
    image: '/images/53-srednjobosanska-divizija.jpg',
    soldierCount: 803,
    dataFile: '/53-srednjobosanska-soldiers.json',
    pdfFiles: ['/pdfs/53-srednjobosanska-divizija.pdf']
  },
  {
    id: '21-slavonska-brigada',
    name: '21. slavonska brigada',
    nameEn: '21st Slavonian Brigade',
    description: 'Formirana 17. maja 1943. u Orljavcu kod Slavonske Požege. Poginuli, umrli i nestali borci i starešine.',
    image: '/images/21-slavonska-brigada.jpg',
    soldierCount: 1140,
    dataFile: '/21-slavonska-soldiers.json',
    pdfFiles: ['/pdfs/21-slavonska.pdf']
  },
  {
    id: '32-zagorska-divizija',
    name: '32. zagorska divizija',
    nameEn: '32nd Zagorje Division',
    description: 'Formirana 12. decembra 1943. na Kalniku. Borci divizije i Zapadne grupe odreda, i borci štaba i brigada divizije, s podacima o svakom, i komandni sastav.',
    image: '/images/32-zagorska-divizija.jpg',
    soldierCount: 18147,
    dataFile: '/32-divizija-soldiers.json',
    pdfFiles: ['/pdfs/32-divizija.pdf', '/pdfs/32-divizija-borci.pdf', '/pdfs/32-divizija-kadar.pdf']
  },
  {
    id: '1-dalmatinska-brigada',
    name: '1. dalmatinska proleterska brigada',
    nameEn: '1st Dalmatian Proletarian Brigade',
    description: 'Formirana 6. septembra 1942. u selu Dobro kod Livna. Borci poginuli u ratu, borci na Sutjesci, žene borci 1944–1945, komandiri i komesari četa i komandni sastav brigade i bataljona. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/1-dalmatinska-brigada.jpg',
    soldierCount: 3204,
    dataFile: '/1-dalmatinska-soldiers.json',
    pdfFiles: ['/pdfs/borci-sutjeske-1-dalmatinska.pdf', '/pdfs/1-dalmatinska-monografija.pdf', '/pdfs/zene-1-dalmatinska.pdf', '/pdfs/1-dalmatinska-komandni-sastav.pdf', '/pdfs/1-dalmatinska-formiranje.pdf']
  },
  {
    id: '16-slavonska-omladinska-brigada',
    name: '16. slavonska omladinska brigada „Jože Vlahović“',
    nameEn: '16th Slavonian Youth Brigade "Jože Vlahović"',
    description: 'Formirana 29. decembra 1942. u Gornjim Borkima kod Daruvara. Poginuli borci i starešine, poginuli u Pokuplju i na Žumberku, i rukovodioci brigade od formiranja do kraja rata. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/16-slavonska-omladinska-brigada.jpg',
    soldierCount: 1122,
    dataFile: '/16-slavonska-omladinska-soldiers.json',
    pdfFiles: ['/pdfs/16-slavonska-omladinska.pdf']
  },
  {
    id: '8-crnogorska-brigada',
    name: '8. crnogorska brigada',
    nameEn: '8th Montenegrin Brigade',
    description: 'Formirana 25. februara 1944. u Beranama. Poginuli borci i starešine, i dopunski spisak poginulih iz Uba. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/8-crnogorska-brigada.jpg',
    soldierCount: 782,
    dataFile: '/8-crnogorska-soldiers.json',
    pdfFiles: ['/pdfs/8-crnogorska.pdf']
  },
  {
    id: 'druga-proleterska-brigada',
    name: 'Druga proleterska brigada',
    nameEn: '2nd Proletarian Brigade',
    description: 'Formirana 1. marta 1942. u Čajniču. Poginuli, umrli i nestali borci, po mestu i danu pogibije, od Sutjeske do Sremskog fronta. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/druga-proleterska-brigada.jpg',
    soldierCount: 2326,
    dataFile: '/druga-proleterska-soldiers.json',
    pdfFiles: ['/pdfs/druga-proleterska.pdf', '/pdfs/borci-sutjeske-druga-proleterska.pdf', '/pdfs/pozega-cete.pdf']
  },
  {
    id: '4-proleterska-brigada',
    name: '4. proleterska crnogorska brigada',
    nameEn: '4th Proletarian Montenegrin Brigade',
    description: 'Formirana 10. juna 1942. Borci na dan formiranja i u bici na Sutjesci, starešine brigade i narodni heroji, i borci i starešine poginuli od 1942. do 1945. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/4-proleterska-brigada.jpg',
    soldierCount: 4077,
    dataFile: '/4-proleterska-soldiers.json',
    pdfFiles: ['/pdfs/borci-sutjeske-4-proleterska.pdf', '/pdfs/4-proleterska-poginuli.pdf', '/pdfs/4-proleterska-formiranje.pdf']
  },
  {
    id: '5-proleterska-brigada',
    name: '5. proleterska crnogorska brigada',
    nameEn: '5th Proletarian Montenegrin Brigade',
    description: 'Formirana 12. juna 1942. u Smriječnu kod Šavnika. Borci brigade u bici na Sutjesci, maja i juna 1943, i partizanke brigade. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/5-proleterska-brigada.jpg',
    soldierCount: 2145,
    dataFile: '/5-proleterska-soldiers.json',
    pdfFiles: ['/pdfs/borci-sutjeske-5-proleterska.pdf']
  },
  {
    id: '6-istocnobosanska-brigada',
    name: '6. istočnobosanska proleterska brigada',
    nameEn: '6th East Bosnian Proletarian Brigade',
    description: 'Formirana 2. avgusta 1942. u Šekovićima kod Vlasenice. Borci brigade u bici na Sutjesci, maja i juna 1943. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/6-istocnobosanska-brigada.jpg',
    soldierCount: 1257,
    dataFile: '/6-istocnobosanska-soldiers.json',
    pdfFiles: ['/pdfs/borci-sutjeske-6-istocnobosanska.pdf', '/pdfs/6-istocnobosanska-dopuna.pdf']
  },
  {
    id: '10-hercegovacka-brigada',
    name: '10. hercegovačka brigada',
    nameEn: '10th Herzegovina Brigade',
    description: 'Formirana 10. avgusta 1942. kod Kupresa. Borci brigade u bici na Sutjesci, maja i juna 1943. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/10-hercegovacka-brigada.jpg',
    soldierCount: 1662,
    dataFile: '/10-hercegovacka-soldiers.json',
    pdfFiles: ['/pdfs/borci-sutjeske-10-hercegovacka.pdf']
  },
  {
    id: '7-banijska-brigada',
    name: '7. banijska brigada „Vasilj Gaćeša“',
    nameEn: '7th Banija Brigade "Vasilj Gaćeša"',
    description: 'Formirana 2. septembra 1942. Borci brigade u bici na Sutjesci, maja i juna 1943. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/7-banijska-brigada.jpg',
    soldierCount: 1540,
    dataFile: '/7-banijska-soldiers.json',
    pdfFiles: ['/pdfs/borci-sutjeske-7-banijska.pdf', '/pdfs/7-banijska-poginuli.pdf']
  },
  {
    id: '8-banijska-brigada',
    name: '8. banijska brigada',
    nameEn: '8th Banija Brigade',
    description: 'Formirana 7. septembra 1942. u Obljaju kod Gline. Borci brigade u bici na Sutjesci, maja i juna 1943, poginuli i umrli borci brigade i komandni sastav. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/8-banijska-brigada.jpg',
    soldierCount: 1627,
    dataFile: '/8-banijska-soldiers.json',
    pdfFiles: ['/pdfs/borci-sutjeske-8-banijska.pdf', '/pdfs/8-banijska-poginuli.pdf', '/pdfs/8-banijska-kadar.pdf']
  },
  {
    id: '3-dalmatinska-brigada',
    name: '3. dalmatinska brigada',
    nameEn: '3rd Dalmatian Brigade',
    description: 'Formirana 12. novembra 1942. u Vrbi kod Sinja. Borci brigade u bici na Sutjesci, maja i juna 1943. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/3-dalmatinska-brigada.jpg',
    soldierCount: 1578,
    dataFile: '/3-dalmatinska-soldiers.json',
    pdfFiles: ['/pdfs/borci-sutjeske-3-dalmatinska.pdf', '/pdfs/3-dalmatinska-poginuli.pdf']
  },
  {
    id: '9-dalmatinska-divizija',
    name: '9. dalmatinska divizija',
    nameEn: '9th Dalmatian Division',
    description: 'Formirana 11. februara 1943. od 3, 4. i 5. dalmatinske brigade, rasformirana u aprilu iste godine. Poginuli i nestali borci divizije od februara do aprila 1943. Uz njih i borci divizije iz drugih knjiga.',
    image: '/images/9-dalmatinska-divizija.jpg',
    soldierCount: 570,
    dataFile: '/9-dalmatinska-divizija-soldiers.json',
    pdfFiles: ['/pdfs/9-dalmatinska-divizija.pdf']
  },
  {
    id: '16-banijska-brigada',
    name: '16. banijska brigada',
    nameEn: '16th Banija Brigade',
    description: 'Formirana 26. decembra 1942. u Klasniću. Borci brigade u bici na Sutjesci, maja i juna 1943, i borci i starešine poginuli do kraja juna 1943. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/16-banijska-brigada.jpg',
    soldierCount: 930,
    dataFile: '/16-banijska-soldiers.json',
    pdfFiles: ['/pdfs/borci-sutjeske-16-banijska.pdf']
  },
  {
    id: '7-krajiska-brigada',
    name: '7. krajiška brigada',
    nameEn: '7th Krajina Brigade',
    description: 'Formirana 27. decembra 1942. u Orahovljanima kod Ključa. Preživeli i poginuli borci i starešine, od formiranja do kraja rata.',
    image: '/images/7-krajiska-brigada.jpg',
    soldierCount: 4211,
    dataFile: '/7-krajiska-soldiers.json',
    pdfFiles: ['/pdfs/borci-sutjeske-7-krajiska.pdf', '/pdfs/7-krajiska-spisak.pdf']
  },
  {
    id: '15-majevicka-brigada',
    name: '15. majevička brigada',
    nameEn: '15th Majevica Brigade',
    description: 'Formirana 11. aprila 1943. Borci brigade, tada 1. majevičke, u bici na Sutjesci, maja i juna 1943. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/15-majevicka-brigada.jpg',
    soldierCount: 2225,
    dataFile: '/15-majevicka-soldiers.json',
    pdfFiles: ['/pdfs/borci-sutjeske-15-majevicka.pdf', '/pdfs/15-majevicka-spisak.pdf']
  },
  {
    id: '12-dalmatinska-brigada',
    name: '12. dalmatinska (1. otočka) brigada',
    nameEn: '12th Dalmatian (1st Island) Brigade',
    description: 'Formirana 15. septembra 1943. na ostrvima Braču, Hvaru, Visu i Šolti. Poginuli borci i starešine, po borbama u kojima su pali, i rukovodeći kadar štaba brigade i bataljona. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/12-dalmatinska-brigada.jpg',
    soldierCount: 447,
    dataFile: '/12-dalmatinska-soldiers.json',
    pdfFiles: ['/pdfs/12-dalmatinska.pdf']
  },
  {
    id: '3-makedonska-brigada',
    name: '3. makedonska brigada',
    nameEn: '3rd Macedonian Brigade',
    description: 'Formirana 26. februara 1944. u selu Žegljane kod Kumanova. Poginuli borci. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/3-makedonska-brigada.jpg',
    soldierCount: 235,
    dataFile: '/3-makedonska-soldiers.json',
    pdfFiles: ['/pdfs/3-makedonska.pdf']
  },
  {
    id: '18-hrvatska-brigada',
    name: '18. hrvatska istočnobosanska brigada',
    nameEn: '18th Croatian East Bosnian Brigade',
    description: 'Formirana 10. oktobra 1943. kod Tuzle, a proglašena 17. oktobra u Husinu. Borci i starešine brigade. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/18-hrvatska-brigada.jpg',
    soldierCount: 1872,
    dataFile: '/18-hrvatska-soldiers.json',
    pdfFiles: ['/pdfs/18-hrvatska.pdf', '/pdfs/18-hrvatska-starjesine.pdf']
  },
  {
    id: '11-dalmatinska-brigada',
    name: '11. dalmatinska brigada',
    nameEn: '11th Dalmatian Brigade',
    description: 'Formirana 2. oktobra 1943. na Biokovu. Poginuli, nestali i preživeli borci i starešine štabova i komandi. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/11-dalmatinska-brigada.jpg',
    soldierCount: 3570,
    dataFile: '/11-dalmatinska-soldiers.json',
    pdfFiles: ['/pdfs/11-dalmatinska.pdf', '/pdfs/zene-11-dalmatinska.pdf', '/pdfs/11-dalmatinska-stabovi.pdf']
  },
  {
    id: '12-krajiska-brigada',
    name: '12. krajiška brigada',
    nameEn: '12th Krajina Brigade',
    description: 'Formirana 19. februara 1943. u Driniću. Poginuli i preživeli borci i starešine.',
    image: '/images/12-krajiska-brigada.jpg',
    soldierCount: 3855,
    dataFile: '/12-krajiska-soldiers.json',
    pdfFiles: ['/pdfs/12-krajiska-poginuli.pdf', '/pdfs/12-krajiska-prezivjeli.pdf']
  },
  {
    id: '17-srpska-brigada',
    name: '17. srpska brigada',
    nameEn: '17th Serbian Brigade',
    description: 'Formirana 2. juna 1944. u Mehanama kod Kuršumlije. Preživeli i poginuli borci.',
    image: '/images/17-srpska-brigada.jpg',
    soldierCount: 991,
    dataFile: '/17-srpska-soldiers.json',
    pdfFiles: ['/pdfs/17-srpska.pdf']
  },
  {
    id: '14-srednjobosanska-brigada',
    name: '14. srednjobosanska brigada',
    nameEn: '14th Central Bosnian Brigade',
    description: 'Formirana 17. oktobra 1943. na Ceru kod Prnjavora. Poginuli, umrli i nestali borci, i borci koji su preživeli rat. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/14-srednjobosanska-brigada.jpg',
    soldierCount: 2630,
    dataFile: '/14-srednjobosanska-soldiers.json',
    pdfFiles: ['/pdfs/14-srednjobosanska.pdf']
  },
  {
    id: '3-vojvodjanska-brigada',
    name: '3. vojvođanska brigada',
    nameEn: '3rd Vojvodina Brigade',
    description: 'Formirana 15. maja 1943. u Sremu. Poginuli borci i starešine, oni čija je sudbina ostala neutvrđena, i preživeli. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/3-vojvodjanska-brigada.jpg',
    soldierCount: 4256,
    dataFile: '/3-vojvodjanska-soldiers.json',
    pdfFiles: ['/pdfs/3-vojvodjanska.pdf']
  },
  {
    id: 'kalnicki-odred',
    name: 'Kalnički partizanski odred',
    nameEn: 'Kalnik Partisan Detachment',
    description: 'Formiran 10. oktobra 1942. u Bijeloj kod Daruvara. Borci odreda, poginuli i preživeli, i rukovodioci odreda i njegovih jedinica.',
    image: '/images/kalnicki-odred.jpg',
    soldierCount: 3310,
    dataFile: '/kalnicki-odred-soldiers.json',
    pdfFiles: ['/pdfs/kalnicki-odred.pdf', '/pdfs/kalnicki-odred-kadar.pdf']
  },
  {
    id: 'posavsko-trebavski-odred',
    name: 'Posavsko-trebavski partizanski odred',
    nameEn: 'Posavina-Trebava Partisan Detachment',
    description: 'Formiran 4. februara 1944. kod Gradačca, od Posavskog i Trebavskog odreda. Borci odreda.',
    image: '/images/posavsko-trebavski-odred.jpg',
    soldierCount: 1966,
    dataFile: '/posavsko-trebavski-odred-soldiers.json',
    pdfFiles: ['/pdfs/posavsko-trebavski-odred.pdf']
  },
  {
    id: '8-kordunaska-divizija',
    name: '8. kordunaška divizija',
    nameEn: '8th Kordun Division',
    description: 'Formirana 22. novembra 1942. u Crevarskoj Strani na Petrovoj gori. Štabovi divizije, brigada i bataljona i poginuli borci divizije. Uz njih i borci divizije iz drugih knjiga.',
    image: '/images/8-kordunaska-divizija.jpg',
    soldierCount: 3144,
    dataFile: '/8-kordunaska-divizija-soldiers.json',
    pdfFiles: ['/pdfs/8-kordunaska-divizija.pdf', '/pdfs/8-kordunaska-divizija-kadar.pdf']
  },
  {
    id: 'cankarjeva-brigada',
    name: 'Cankarjeva brigada',
    nameEn: 'Cankar Brigade',
    description: 'Formirana 28. septembra 1942. kod Lapinja na Kočevskom. Štabovi brigade i bataljona, poginuli i preživeli borci.',
    image: '/images/cankarjeva-brigada.jpg',
    soldierCount: 2903,
    dataFile: '/cankarjeva-soldiers.json',
    pdfFiles: ['/pdfs/cankarjeva.pdf', '/pdfs/cankarjeva-kader.pdf']
  },
  {
    id: 'gubceva-brigada',
    name: 'Gubčeva brigada',
    nameEn: 'Gubec Brigade',
    description: 'Formirana 4. septembra 1942. kod Trebelnog iznad Mokronoga. Štabovi brigade i bataljona, poginuli i preživeli borci.',
    image: '/images/gubceva-brigada.jpg',
    soldierCount: 3002,
    dataFile: '/gubceva-soldiers.json',
    pdfFiles: ['/pdfs/gubceva.pdf', '/pdfs/gubceva-kader.pdf']
  },
  {
    id: 'dvanajsta-brigada',
    name: '12. slovenačka brigada',
    nameEn: '12th Slovene Brigade',
    description: 'Formirana 24. septembra 1943. u Mokronogu. Štabovi brigade i bataljona, poginuli i preživeli borci.',
    image: '/images/dvanajsta-brigada.jpg',
    soldierCount: 1669,
    dataFile: '/dvanajsta-soldiers.json',
    pdfFiles: ['/pdfs/dvanajsta.pdf', '/pdfs/dvanajsta-kader.pdf']
  },
  {
    id: 'gradnikova-brigada',
    name: 'Gradnikova brigada',
    nameEn: 'Gradnik Brigade',
    description: 'Formirana u aprilu 1943. na Golobaru kod Bovca. Poginuli borci i ostali borci brigade, njen štab i narodni heroji.',
    image: '/images/gradnikova-brigada.jpg',
    soldierCount: 3635,
    dataFile: '/gradnikova-soldiers.json',
    pdfFiles: ['/pdfs/gradnikova.pdf', '/pdfs/gradnikova-kader.pdf']
  },
  {
    id: 'zidanskova-brigada',
    name: 'Zidanškova brigada',
    nameEn: 'Zidanšek Brigade',
    description: 'Formirana 8. januara 1944. kod Svetog Primoža na Pohorju. Štab brigade, borci brigade, poginuli i preživeli.',
    image: '/images/zidanskova-brigada.jpg',
    soldierCount: 1151,
    dataFile: '/zidanskova-soldiers.json',
    pdfFiles: ['/pdfs/zidanskova.pdf', '/pdfs/zidanskova-kader.pdf']
  },
  {
    id: 'skofjeloski-odred',
    name: 'Škofjeloški odred',
    nameEn: 'Škofja Loka Detachment',
    description: 'Formiran po naredbi od 30. jula 1944, u brdima oko Škofje Loke. Imena boraca odreda.',
    image: '/images/skofjeloski-odred.jpg',
    soldierCount: 518,
    dataFile: '/skofjeloski-odred-soldiers.json',
    pdfFiles: ['/pdfs/skofjeloski-odred.pdf']
  },
  {
    id: 'istrski-odred',
    name: 'Istarski odred',
    nameEn: 'Istrian Detachment',
    description: 'Formiran 7. oktobra 1943. u Brkinima. Štabovi odreda, bataljona i četa, poginuli i ostali borci odreda.',
    image: '/images/istrski-odred.jpg',
    soldierCount: 1289,
    dataFile: '/istrski-odred-soldiers.json',
    pdfFiles: ['/pdfs/istrski-odred.pdf', '/pdfs/istrski-odred-kader.pdf']
  },
  {
    id: 'zapadnodolenjski-odred',
    name: 'Zapadnodolenjski odred',
    nameEn: 'West Lower Carniola Detachment',
    description: 'Formiran krajem juna 1942. na Dolenjskom. Poginuli i ostali borci odreda.',
    image: '/images/zapadnodolenjski-odred.jpg',
    soldierCount: 827,
    dataFile: '/zapadnodolenjski-odred-soldiers.json',
    pdfFiles: ['/pdfs/zapadnodolenjski-odred.pdf']
  },
  {
    id: 'braciceva-brigada',
    name: 'Bračičeva brigada',
    nameEn: 'Bračič Brigade',
    description: 'Formirana 23. septembra 1943. u Kneževoj Njivi u Loškoj dolini. Poginuli i preživeli borci.',
    image: '/images/braciceva-brigada.jpg',
    soldierCount: 2205,
    dataFile: '/braciceva-soldiers.json',
    pdfFiles: ['/pdfs/braciceva.pdf']
  },
  {
    id: 'tomsiceva-brigada',
    name: 'Tomšičeva brigada',
    nameEn: 'Tomšič Brigade',
    description: 'Formirana 16. jula 1942. na Cesti na Kočevskom. Borci jedinica iz kojih je nastala i borci brigade do kraja rata. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/tomsiceva-brigada.jpg',
    soldierCount: 5946,
    dataFile: '/tomsiceva-soldiers.json',
    pdfFiles: ['/pdfs/tomsiceva-2.pdf', '/pdfs/tomsiceva-3.pdf', '/pdfs/tomsiceva-4.pdf', '/pdfs/tomsiceva-1.pdf']
  },
  {
    id: '1-slovenska-artilerijska-brigada',
    name: '1. slovenačka artiljerijska brigada',
    nameEn: '1st Slovene Artillery Brigade',
    description: 'Formirana 6. maja 1944. u Laščama kod Dvora. Starešine i artiljerci brigade i poginuli borci.',
    image: '/images/1-slovenska-artilerijska-brigada.jpg',
    soldierCount: 772,
    dataFile: '/1-slovenska-artilerijska-soldiers.json',
    pdfFiles: ['/pdfs/1-slovenska-artilerijska.pdf']
  },
  {
    id: 'artilerija-9-korpusa',
    name: 'Artiljerija 9. korpusa',
    nameEn: '9th Corps Artillery',
    description: 'Formirana 14. juna 1944. u Gornjem Lokovcu. Borci artiljerije i poginuli.',
    image: '/images/artilerija-9-korpusa.jpg',
    soldierCount: 414,
    dataFile: '/artilerija-9-korpusa-soldiers.json',
    pdfFiles: ['/pdfs/artilerija-9-korpusa.pdf']
  },
  {
    id: '19-srpska-brigada',
    name: '19. srpska brigada',
    nameEn: '19th Serbian Brigade',
    description: 'Formirana 12. juna 1944. u Gornjoj Jošanici. Poginuli, nestali i umrli borci, oni koji su preživeli rat i štabovi brigade i bataljona.',
    image: '/images/19-srpska-brigada.jpg',
    soldierCount: 3595,
    dataFile: '/19-srpska-soldiers.json',
    pdfFiles: ['/pdfs/19-srpska.pdf']
  },
  {
    id: '22-srpska-brigada',
    name: '22. srpska kosmajska brigada',
    nameEn: '22nd Serbian (Kosmaj) Brigade',
    description: 'Formirana 12. septembra 1944. na Brdnjaku kod Drugovca. Poginuli i preživeli borci i starešine.',
    image: '/images/22-srpska-brigada.jpg',
    soldierCount: 1321,
    dataFile: '/22-srpska-soldiers.json',
    pdfFiles: ['/pdfs/22-srpska.pdf']
  },
  {
    id: '12-vojvodjanska-brigada',
    name: '12. vojvođanska brigada',
    nameEn: '12th Vojvodina Brigade',
    description: 'Formirana 8. oktobra 1944. u Vojlovici kod Pančeva. Borci brigade, po mestima u kojima su živeli, i poginuli.',
    image: '/images/12-vojvodjanska-brigada.jpg',
    soldierCount: 2544,
    dataFile: '/12-vojvodjanska-soldiers.json',
    pdfFiles: ['/pdfs/12-vojvodjanska.pdf']
  },
  {
    id: '4-vojvodjanska-brigada',
    name: '4. vojvođanska brigada',
    nameEn: '4th Vojvodina Brigade',
    description: 'Formirana 7. oktobra 1943. u šumi Varadin kod Višnjićeva. Borci prvog sastava brigade i poginuli.',
    image: '/images/4-vojvodjanska-brigada.jpg',
    soldierCount: 1241,
    dataFile: '/4-vojvodjanska-soldiers.json',
    pdfFiles: ['/pdfs/4-vojvodjanska.pdf']
  },
  {
    id: '1-kosovsko-metohijska-brigada',
    name: '1. kosovsko-metohijska brigada',
    nameEn: '1st Kosovo-Metohija Brigade',
    description: 'Formirana 24. juna 1944. u selu Zbaždi u zapadnoj Makedoniji. Borci brigade, poginuli i ranjeni.',
    image: '/images/1-kosovsko-metohijska-brigada.jpg',
    soldierCount: 1068,
    dataFile: '/1-kosovsko-metohijska-soldiers.json',
    pdfFiles: ['/pdfs/1-kosovsko-metohijska.pdf']
  },
  {
    id: '8-vojvodjanska-brigada',
    name: '8. vojvođanska brigada',
    nameEn: '8th Vojvodina Brigade',
    description: 'Formirana 12. septembra 1944. na proplanku Jabuka na Fruškoj gori. Poginuli i nestali borci i starešine. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/8-vojvodjanska-brigada.jpg',
    soldierCount: 1125,
    dataFile: '/8-vojvodjanska-soldiers.json',
    pdfFiles: ['/pdfs/8-vojvodjanska.pdf']
  },
  {
    id: '19-sjevernodalmatinska-divizija',
    name: '19. severnodalmatinska divizija',
    nameEn: '19th North Dalmatian Division',
    description: 'Formirana 11. oktobra 1943. u Biovičinom Selu u Bukovici. Komandanti i komesari divizije i brigada, narodni heroji i poginuli i umrli borci divizije. Uz njih i borci divizije iz drugih knjiga.',
    image: '/images/19-sjevernodalmatinska-divizija.jpg',
    soldierCount: 2113,
    dataFile: '/19-sjevernodalmatinska-soldiers.json',
    pdfFiles: ['/pdfs/19-sjevernodalmatinska.pdf', '/pdfs/19-sjevernodalmatinska-kadar.pdf']
  },
  {
    id: '21-srpska-brigada',
    name: '21. srpska brigada',
    nameEn: '21st Serbian Brigade',
    description: 'Formirana 10. maja 1944. u Trebežu kod Darosave. Poginuli i preživeli borci i drugi koji su se borili u brigadi.',
    image: '/images/21-srpska-brigada.jpg',
    soldierCount: 1432,
    dataFile: '/21-srpska-soldiers.json',
    pdfFiles: ['/pdfs/21-srpska.pdf']
  },
  {
    id: '14-hercegovacka-brigada',
    name: '14. hercegovačka brigada',
    nameEn: '14th Herzegovina Brigade',
    description: 'Formirana 4. septembra 1944. kod Ljubinja, kao omladinska brigada. Svi borci koji su prošli kroz brigadu, poginuli i komandni sastav. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/14-hercegovacka-brigada.jpg',
    soldierCount: 1360,
    dataFile: '/14-hercegovacka-soldiers.json',
    pdfFiles: ['/pdfs/14-hercegovacka.pdf', '/pdfs/14-hercegovacka-komandni-sastav.pdf']
  },
  {
    id: '5-vojvodjanska-brigada',
    name: '5. vojvođanska brigada',
    nameEn: '5th Vojvodina Brigade',
    description: 'Formirana 15. novembra 1943. u Obršinama na Majevici. Borci i starešine brigade.',
    image: '/images/5-vojvodjanska-brigada.jpg',
    soldierCount: 4336,
    dataFile: '/5-vojvodjanska-soldiers.json',
    pdfFiles: ['/pdfs/5-vojvodjanska.pdf']
  },
  {
    id: '6-vojvodjanska-brigada',
    name: '6. vojvođanska brigada',
    nameEn: '6th Vojvodina Brigade',
    description: 'Formirana 17. januara 1944. na Jabučju kod Sremske Rače. Poginuli borci i rukovodioci brigade i članovi štabova i komandi četa. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/6-vojvodjanska-brigada.jpg',
    soldierCount: 590,
    dataFile: '/6-vojvodjanska-soldiers.json',
    pdfFiles: ['/pdfs/6-vojvodjanska.pdf', '/pdfs/6-vojvodjanska-stabovi.pdf']
  },
  {
    id: '13-vojvodjanska-brigada',
    name: '13. vojvođanska brigada',
    nameEn: '13th Vojvodina Brigade',
    description: 'Formirana 14. oktobra 1944. u Kikindi. Borci brigade, poimence.',
    image: '/images/13-vojvodjanska-brigada.jpg',
    soldierCount: 2750,
    dataFile: '/13-vojvodjanska-soldiers.json',
    pdfFiles: ['/pdfs/13-vojvodjanska.pdf']
  },
  {
    id: '7-srpska-brigada',
    name: '7. srpska brigada',
    nameEn: '7th Serbian Brigade',
    description: 'Formirana 4. februara 1944. u Jabukoviku kod Crne Trave, kao 5. južnomoravska. Borci u maju 1944. i poginuli, umrli i nestali. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/7-srpska-brigada.jpg',
    soldierCount: 1221,
    dataFile: '/7-srpska-soldiers.json',
    pdfFiles: ['/pdfs/7-srpska.pdf']
  },
  {
    id: '15-srpska-brigada',
    name: '15. srpska brigada',
    nameEn: '15th Serbian Brigade',
    description: 'Formirana 2. juna 1944. u Retkoceru, u Gornjoj Jablanici. Borci i rukovodioci brigade, poginuli i ranjeni.',
    image: '/images/15-srpska-brigada.jpg',
    soldierCount: 902,
    dataFile: '/15-srpska-soldiers.json',
    pdfFiles: ['/pdfs/15-srpska.pdf']
  },
  {
    id: '8-srpska-brigada',
    name: '8. srpska brigada',
    nameEn: '8th Serbian Brigade',
    description: 'Formirana 8. marta 1944. u Trgovištu, kao 6. južnomoravska. Poginuli borci brigade. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/8-srpska-brigada.jpg',
    soldierCount: 566,
    dataFile: '/8-srpska-soldiers.json',
    pdfFiles: ['/pdfs/8-srpska.pdf']
  },
  {
    id: '10-srpska-brigada',
    name: '10. srpska brigada',
    nameEn: '10th Serbian Brigade',
    description: 'Formirana 8. maja 1944. u Jabukoviku kod Crne Trave. Poginuli, umrli i nestali borci i rukovodioci brigade. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/10-srpska-brigada.jpg',
    soldierCount: 385,
    dataFile: '/10-srpska-soldiers.json',
    pdfFiles: ['/pdfs/10-srpska.pdf']
  },
  {
    id: '23-srpska-brigada',
    name: '23. srpska brigada',
    nameEn: '23rd Serbian Brigade',
    description: 'Formirana 2. septembra 1944. u Šuman Topli kod Knjaževca. Poginuli i umrli borci i rukovodioci brigade. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/23-srpska-brigada.jpg',
    soldierCount: 514,
    dataFile: '/23-srpska-soldiers.json',
    pdfFiles: ['/pdfs/23-srpska.pdf']
  },
  {
    id: '12-srpska-brigada',
    name: '12. srpska brigada',
    nameEn: '12th Serbian Brigade',
    description: 'Formirana 22. maja 1944. na Ostrozubu, južno od Bistrice. Poginuli i umrli borci i rukovodioci brigade. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/12-srpska-brigada.jpg',
    soldierCount: 434,
    dataFile: '/12-srpska-soldiers.json',
    pdfFiles: ['/pdfs/12-srpska.pdf']
  },
  {
    id: '20-srpska-brigada',
    name: '20. srpska brigada',
    nameEn: '20th Serbian Brigade',
    description: 'Formirana 19. avgusta 1944. iznad sela Bučja kod Knjaževca. Poginuli i umrli borci i rukovodioci brigade. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/20-srpska-brigada.jpg',
    soldierCount: 637,
    dataFile: '/20-srpska-soldiers.json',
    pdfFiles: ['/pdfs/20-srpska.pdf']
  },
  {
    id: '1-konjicka-brigada',
    name: '1. konjička brigada',
    nameEn: '1st Cavalry Brigade',
    description: 'Formirana 15. septembra 1944. u Slavkovici kod Ljiga. Ratni spisak starešina i boraca brigade i poginuli.',
    image: '/images/1-konjicka-brigada.jpg',
    soldierCount: 577,
    dataFile: '/1-konjicka-soldiers.json',
    pdfFiles: ['/pdfs/1-konjicka.pdf']
  },
  {
    id: 'toplicki-odred',
    name: 'Toplički NOP odred',
    nameEn: 'Toplica Partisan Detachment',
    description: 'Formiran 3. avgusta 1941. u Ajdanovcu kod Prokuplja. Borci na dan formiranja, poginuli i umrli, narodni heroji odreda.',
    image: '/images/toplicki-odred.jpg',
    soldierCount: 278,
    dataFile: '/toplicki-odred-soldiers.json',
    pdfFiles: ['/pdfs/toplicki-odred.pdf']
  },
  {
    id: 'karlovacka-brigada',
    name: 'Karlovačka udarna brigada',
    nameEn: 'Karlovac Assault Brigade',
    description: 'Formirana 5. marta 1944. u Hrašću kod Ozlja. Borci brigade na dan formiranja, poginuli i komandni sastav.',
    image: '/images/karlovacka-brigada.jpg',
    soldierCount: 983,
    dataFile: '/karlovacka-soldiers.json',
    pdfFiles: ['/pdfs/karlovacka.pdf', '/pdfs/karlovacka-kadar.pdf']
  },
  {
    id: '14-primorsko-goranska',
    name: '14. primorsko-goranska brigada',
    nameEn: '14th Primorje–Gorski Kotar Brigade',
    description: 'Formirana 26. novembra 1942. u Drežnici. Poginuli borci brigade. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/14-primorsko-goranska.jpg',
    soldierCount: 708,
    dataFile: '/14-primorsko-goranska-soldiers.json',
    pdfFiles: ['/pdfs/14-primorsko-goranska.pdf']
  },
  {
    id: '22-divizija',
    name: '22. divizija',
    nameEn: '22nd Division',
    description: 'Formirana maja 1944. na desnoj obali Južne Morave. Poginuli borci 8., 10. i 12. srpske brigade. Uz njih i borci divizije iz drugih knjiga.',
    image: '/images/22-divizija.jpg',
    soldierCount: 1014,
    dataFile: '/22-divizija-soldiers.json',
    pdfFiles: ['/pdfs/22-divizija.pdf']
  },
  {
    id: '34-divizija',
    name: '34. divizija',
    nameEn: '34th Division',
    description: 'Formirana 30. januara 1944. na Žumberku i u Pokuplju. Poginuli borci i rukovodioci divizije i njenih brigada, i komandni sastav. Uz njih i borci divizije iz drugih knjiga.',
    image: '/images/34-divizija.jpg',
    soldierCount: 1855,
    dataFile: '/34-divizija-soldiers.json',
    pdfFiles: ['/pdfs/34-divizija.pdf', '/pdfs/34-divizija-kadar.pdf']
  },
  {
    id: '4-sandzacka-brigada',
    name: '4. sandžačka brigada',
    nameEn: '4th Sandžak Brigade',
    description: 'Formirana 1. decembra 1943. u Pljevljima. Poginuli i ranjeni borci brigade. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/4-sandzacka-brigada.jpg',
    soldierCount: 905,
    dataFile: '/4-sandzacka-soldiers.json',
    pdfFiles: ['/pdfs/4-sandzacka.pdf']
  },
  {
    id: '3-primorsko-goranska',
    name: '3. primorsko-goranska brigada',
    nameEn: '3rd Primorje–Gorski Kotar Brigade',
    description: 'Formirana 15. septembra 1943. u Škrljevu u Hrvatskom primorju. Štabovi brigade i bataljona, starešine i četni bolničari brigade i poginuli.',
    image: '/images/3-primorsko-goranska.jpg',
    soldierCount: 856,
    dataFile: '/3-primorsko-goranska-soldiers.json',
    pdfFiles: ['/pdfs/3-primorsko-goranska.pdf', '/pdfs/3-primorsko-goranska-stabovi.pdf']
  },
  {
    id: '13-hercegovacka-brigada',
    name: '13. hercegovačka brigada',
    nameEn: '13th Herzegovina Brigade',
    description: 'Formirana 14. maja 1944. u Hercegovini. Poginuli borci i starešine brigade, svi koji su se borili u njoj i starešinski sastav.',
    image: '/images/13-hercegovacka-brigada.jpg',
    soldierCount: 2100,
    dataFile: '/13-hercegovacka-soldiers.json',
    pdfFiles: ['/pdfs/13-hercegovacka.pdf', '/pdfs/13-hercegovacka-starjesine.pdf']
  },
  {
    id: '12-hercegovacka-brigada',
    name: '12. hercegovačka brigada',
    nameEn: '12th Herzegovina Brigade',
    description: 'Formirana 16. novembra 1943. u Hercegovini, od grupa bataljona 10. hercegovačke. Poginuli borci i starešine brigade. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/12-hercegovacka-brigada.jpg',
    soldierCount: 295,
    dataFile: '/12-hercegovacka-soldiers.json',
    pdfFiles: ['/pdfs/12-hercegovacka.pdf']
  },
  {
    id: '1-bokeljska-brigada',
    name: '1. bokeljska brigada',
    nameEn: '1st Boka Brigade',
    description: 'Formirana 5. oktobra 1944. u Konjskom kod Trebinja. Svi borci i starešine brigade po jedinicama, i poginuli, umrli i nestali.',
    image: '/images/1-bokeljska-brigada.jpg',
    soldierCount: 3283,
    dataFile: '/1-bokeljska-soldiers.json',
    pdfFiles: ['/pdfs/1-bokeljska.pdf', '/pdfs/1-bokeljska-spisak.pdf']
  },
  {
    id: '6-dalmatinska-brigada',
    name: '6. dalmatinska brigada',
    nameEn: '6th Dalmatian Brigade',
    description: 'Formirana 8. oktobra 1943. u Erveniku, kao 2. brigada 19. divizije. Štabovi brigade i bataljona i poginuli borci brigade.',
    image: '/images/6-dalmatinska-brigada.jpg',
    soldierCount: 435,
    dataFile: '/6-dalmatinska-soldiers.json',
    pdfFiles: ['/pdfs/6-dalmatinska.pdf', '/pdfs/6-dalmatinska-kadar.pdf']
  },
  {
    id: 'osjecka-brigada',
    name: 'Osječka udarna brigada',
    nameEn: 'Osijek Assault Brigade',
    description: 'Formirana 1. marta 1944. kod Slobodne Vlasti blizu Đakova. Poginuli i umrli borci brigade i preživeli, po opštinama, i njene starešine.',
    image: '/images/osjecka-brigada.jpg',
    soldierCount: 2001,
    dataFile: '/osjecka-soldiers.json',
    pdfFiles: ['/pdfs/osjecka.pdf', '/pdfs/osjecka-zene.pdf', '/pdfs/osjecka-rukovodioci.pdf']
  },
  {
    id: '4-brigada-slavonije',
    name: '4. brigada Slavonije',
    nameEn: '4th Slavonia Brigade',
    description: 'Formirana 28. septembra 1944. u Podravskoj Slatini kao 4. brigada 12. divizije, zvana Druga brodska. Poginuli i ranjeni borci brigade i njeni rukovodioci.',
    image: '/images/4-brigada-slavonije.jpg',
    soldierCount: 654,
    dataFile: '/4-brigada-slavonije-soldiers.json',
    pdfFiles: ['/pdfs/4-brigada-slavonije.pdf', '/pdfs/4-brigada-slavonije-rukovodioci.pdf']
  },
  {
    id: '12-slavonska-brigada',
    name: '12. proleterska slavonska brigada',
    nameEn: '12th Proletarian Slavonian Brigade',
    description: 'Formirana 11. oktobra 1942. u Budićima kod Pakraca kao 1. slavonska brigada, proleterska od 26. oktobra 1944. Žene borci brigade, poginule, umrle i preživele. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/12-slavonska-brigada.jpg',
    soldierCount: 145,
    dataFile: '/12-slavonska-soldiers.json',
    pdfFiles: []
  },
  {
    id: 'zagrebacki-odred',
    name: 'Zagrebački partizanski odred',
    nameEn: 'Zagreb Partisan Detachment',
    description: 'Formiran 13. septembra 1943. na Zagrebačkoj gori. Popis boraca odreda: selo, opština i sudbina. Uz njih i borci odreda iz drugih knjiga.',
    image: '/images/zagrebacki-odred.jpg',
    soldierCount: 1300,
    dataFile: '/zagrebacki-odred-soldiers.json',
    pdfFiles: ['/pdfs/zagrebacki-odred.pdf']
  },
  {
    id: 'mosorski-odred',
    name: 'Mosorski partizanski odred',
    nameEn: 'Mosor Partisan Detachment',
    description: 'Formiran 21. februara 1942. na Mosoru, ponovo 11. oktobra 1943, rasformiran 10. novembra 1944. Svi borci odreda 1942–1944, s kratkim životopisima, i rukovodeći kadar odreda. Uz njih i borci odreda iz drugih knjiga.',
    image: '/images/mosorski-odred.jpg',
    soldierCount: 3714,
    dataFile: '/mosorski-odred-soldiers.json',
    pdfFiles: ['/pdfs/mosorski-odred.pdf', '/pdfs/mosorski-odred-2.pdf', '/pdfs/mosorski-odred-kader.pdf']
  },
  {
    id: 'turopoljsko-posavski-odred',
    name: 'Turopoljsko-posavski partizanski odred',
    nameEn: 'Turopolje-Posavina Partisan Detachment',
    description: 'Formiran 8. avgusta 1943. kod Čičke Poljane. Poginuli borci odreda i oni koje su neprijatelji streljali ili su umrli u ratu.',
    image: '/images/turopoljsko-posavski-odred.jpg',
    soldierCount: 115,
    dataFile: '/turopoljsko-posavski-odred-soldiers.json',
    pdfFiles: ['/pdfs/turopoljsko-posavski-odred.pdf']
  },
  {
    id: 'zascitni-bataljon-vpv',
    name: 'Zaščitni bataljon IOOF in CK KPS',
    nameEn: 'Protection Battalion of the Slovene Partisan Leadership',
    description: 'Formiran u aprilu 1944. od četa koje su od 1942. čuvale baze i članove političkog rukovodstva Slovenije. Preživeli i poginuli pripadnici.',
    image: '/images/zascitni-bataljon-vpv.jpg',
    soldierCount: 404,
    dataFile: '/zascitna-enota-soldiers.json',
    pdfFiles: ['/pdfs/zascitna-enota-vpv.pdf']
  },
  {
    id: '1-zagorska-brigada',
    name: '1. zagorska brigada',
    nameEn: '1st Zagorje Brigade',
    description: 'Formirana 8. maja 1944. u Selnici pod Ivančicom. Poginuli borci i rukovodioci brigade.',
    image: '/images/1-zagorska-brigada.jpg',
    soldierCount: 246,
    dataFile: '/1-zagorska-soldiers.json',
    pdfFiles: ['/pdfs/1-zagorska.pdf']
  },
  {
    id: '6-crnogorska-brigada',
    name: '6. crnogorska brigada',
    nameEn: '6th Montenegrin Brigade',
    description: 'Formirana 14. novembra 1943. u Drijenku kod Kolašina. Poginuli i umrli borci i starešine brigade.',
    image: '/images/6-crnogorska-brigada.jpg',
    soldierCount: 246,
    dataFile: '/6-crnogorska-soldiers.json',
    pdfFiles: ['/pdfs/6-crnogorska.pdf']
  },
  {
    id: '11-krajiska-brigada',
    name: '11. krajiška (kozaračka) brigada',
    nameEn: '11th Krajina (Kozara) Brigade',
    description: 'Formirana 23. avgusta 1943. na Kozari, od Kozarskog NOP odreda. Poginuli borci brigade, po opštinama, i spisak žena boraca. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/11-krajiska-brigada.jpg',
    soldierCount: 726,
    dataFile: '/11-krajiska-soldiers.json',
    pdfFiles: ['/pdfs/11-krajiska-poginuli.pdf', '/pdfs/11-krajiska-zene.pdf']
  },
  {
    id: '3-banijska-brigada',
    name: '3. banijska brigada',
    nameEn: '3rd Banija Brigade',
    description: 'Formirana 1. maja 1943. u Komogovini kao 4. banijska brigada; od septembra 1943. 3. brigada 7. banijske divizije. Rukovodioci i borci brigade.',
    image: '/images/3-banijska-brigada.jpg',
    soldierCount: 1160,
    dataFile: '/3-banijska-soldiers.json',
    pdfFiles: ['/pdfs/3-banijska.pdf']
  },
  {
    id: 'macvanski-odred',
    name: 'Mačvanski (Podrinski) NOP odred',
    nameEn: 'Mačva (Podrinje) Partisan Detachment',
    description: 'Formiran 16. jula 1941. na Bubanji kod Glušaca u Mačvi; od avgusta Podrinski NOP odred. Borci odreda od jula 1941. do marta 1942, po mestima iz kojih su došli. Uz njih i borci odreda iz drugih knjiga.',
    image: '/images/macvanski-odred.jpg',
    soldierCount: 1611,
    dataFile: '/macvanski-odred-soldiers.json',
    pdfFiles: []
  },
  {
    id: 'posavski-odred',
    name: 'Posavski partizanski odred',
    nameEn: 'Posavina Partisan Detachment',
    description: 'Formiran 31. jula 1941. odlukom Glavnog štaba za Srbiju, od dve posavske čete i Tamnavske čete. Borci odreda 1941, po bataljonima.',
    image: '/images/posavski-odred.jpg',
    soldierCount: 2493,
    dataFile: '/posavski-odred-soldiers.json',
    pdfFiles: ['/pdfs/posavski-odred.pdf']
  },
  {
    id: '51-divizija',
    name: '51. vojvođanska divizija',
    nameEn: '51st Vojvodina Division',
    description: 'Formirana 31. oktobra 1944. u Novom Sadu, od 7, 8. i 12. vojvođanske brigade. Borci divizije poginuli od formiranja do kraja rata, maja 1945, i nestali u Batinskoj bici. Uz njih i borci divizije iz drugih knjiga.',
    image: '/images/51-divizija.jpg',
    soldierCount: 2110,
    dataFile: '/51-divizija-soldiers.json',
    pdfFiles: ['/pdfs/51-divizija.pdf', '/pdfs/51-divizija-savic.pdf']
  },
  {
    id: 'vrhovni-stab',
    name: 'Vrhovni štab NOV i POJ',
    nameEn: 'Supreme Headquarters of the NOV and POJ',
    description: 'Formiran 27. juna 1941. u Beogradu, kao Glavni štab partizanskih odreda Jugoslavije. Pripadnici Vrhovnog štaba, njegovih službi, Pratećeg bataljona i britanske vojne misije u bici na Sutjesci, maja i juna 1943, i radnici njegove vojnotehničke radionice u Grmeču 1942–1943.',
    image: '/images/vrhovni-stab.jpg',
    soldierCount: 647,
    dataFile: '/vrhovni-stab-soldiers.json',
    pdfFiles: ['/pdfs/borci-sutjeske-vrhovni-stab.pdf', '/pdfs/vtr-grmec.pdf']
  },
  {
    id: '1-proleterska-divizija',
    name: '1. proleterska divizija',
    nameEn: '1st Proletarian Division',
    description: 'Formirana 1. novembra 1942. u Bosanskom Petrovcu. Štab divizije, njegove službe i prateće jedinice u bici na Sutjesci, maja i juna 1943.',
    image: '/images/1-proleterska-divizija.jpg',
    soldierCount: 204,
    dataFile: '/1-proleterska-divizija-soldiers.json',
    pdfFiles: ['/pdfs/borci-sutjeske-1-proleterska-divizija.pdf']
  },
  {
    id: '2-proleterska-divizija',
    name: '2. proleterska divizija',
    nameEn: '2nd Proletarian Division',
    description: 'Formirana 1. novembra 1942. u Tičevu. Štab divizije, njegove službe i prateće jedinice u bici na Sutjesci, maja i juna 1943.',
    image: '/images/2-proleterska-divizija.jpg',
    soldierCount: 139,
    dataFile: '/2-proleterska-divizija-soldiers.json',
    pdfFiles: ['/pdfs/borci-sutjeske-2-proleterska-divizija.pdf']
  },
  {
    id: '3-udarna-divizija',
    name: '3. udarna divizija',
    nameEn: '3rd Assault Division',
    description: 'Formirana 1. novembra 1942. u Tičevu. Štab divizije, njegove službe i prateće jedinice u bici na Sutjesci, maja i juna 1943.',
    image: '/images/3-udarna-divizija.jpg',
    soldierCount: 170,
    dataFile: '/3-udarna-divizija-soldiers.json',
    pdfFiles: ['/pdfs/borci-sutjeske-3-udarna-divizija.pdf']
  },
  {
    id: '7-banijska-divizija',
    name: '7. banijska divizija',
    nameEn: '7th Banija Division',
    description: 'Formirana 22. novembra 1942. Štab divizije, njegove službe i prateće jedinice u bici na Sutjesci, maja i juna 1943.',
    image: '/images/7-banijska-divizija.jpg',
    soldierCount: 179,
    dataFile: '/7-banijska-divizija-soldiers.json',
    pdfFiles: ['/pdfs/borci-sutjeske-7-banijska-divizija.pdf']
  },
  {
    id: 'centralna-bolnica',
    name: 'Centralna bolnica',
    nameEn: 'Central Hospital',
    description: 'Formirana u novembru 1941. u zapadnoj Srbiji. Osoblje bolnice i ranjenici čija se jedinica nije mogla utvrditi, u bici na Sutjesci, maja i juna 1943.',
    image: '/images/centralna-bolnica.jpg',
    soldierCount: 698,
    dataFile: '/centralna-bolnica-soldiers.json',
    pdfFiles: ['/pdfs/borci-sutjeske-centralna-bolnica.pdf']
  },
  {
    id: '3-licka-brigada',
    name: '3. lička proleterska brigada',
    nameEn: '3rd Lika Proletarian Brigade',
    description: 'Formirana 9. septembra 1942. u Mogoriću kod Gospića kao 9. brigada Hrvatske. Poginuli, umrli i nestali borci brigade i njeni narodni heroji. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/3-licka-brigada.jpg',
    soldierCount: 1406,
    dataFile: '/3-licka-soldiers.json',
    pdfFiles: []
  },
  {
    id: 'pozarevacki-odred',
    name: 'Požarevački NOP odred',
    nameEn: 'Požarevac Partisan Detachment',
    description: 'Formiran u avgustu 1941. u Požarevačkom okrugu. Svi borci odreda od 1941. do oktobra 1944, kad je ušao u NOVJ.',
    image: '/images/pozarevacki-odred.jpg',
    soldierCount: 1336,
    dataFile: '/pozarevacki-odred-soldiers.json',
    pdfFiles: []
  },
  {
    id: '1-proleterski-bataljon-hrvatske',
    name: '1. proleterski bataljon Hrvatske',
    nameEn: '1st Proletarian Battalion of Croatia',
    description: 'Formiran 7. maja 1942. u Korenici. Borci bataljona, do njegovog ulaska u 13. proletersku brigadu „Rade Končar“.',
    image: '/images/1-proleterski-bataljon-hrvatske.jpg',
    soldierCount: 488,
    dataFile: '/1-proleterski-bataljon-soldiers.json',
    pdfFiles: []
  },
  {
    id: 'pionirska-ceta-divoselo',
    name: 'Prva naoružana pionirska partizanska četa',
    nameEn: 'First Armed Pioneer Partisan Company',
    description: 'Formirana 7. novembra 1942. u Divoselu kod Gospića. Borci čete, deca iz Divosela i okolnih sela.',
    image: '/images/pionirska-ceta-divoselo.jpg',
    soldierCount: 78,
    dataFile: '/pionirska-ceta-soldiers.json',
    pdfFiles: []
  },
  {
    id: '1-krajiska-brigada',
    name: '1. krajiška proleterska udarna brigada',
    nameEn: '1st Krajina Proletarian Assault Brigade',
    description: 'Formirana 21. maja 1942. u Lamoviti kod Prijedora. Poginuli, umrli i nestali borci brigade. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/1-krajiska-brigada.jpg',
    soldierCount: 2190,
    dataFile: '/1-krajiska-soldiers.json',
    pdfFiles: ['/pdfs/1-krajiska.pdf']
  },
  {
    id: '13-krajiska-brigada',
    name: '13. krajiška brigada',
    nameEn: '13th Krajina Brigade',
    description: 'Formirana 23. avgusta 1943. od Ribničkog partizanskog odreda. Borci brigade u avgustu i septembru 1943. i njeni članovi KPJ u maju 1945. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/13-krajiska-brigada.jpg',
    soldierCount: 1098,
    dataFile: '/13-krajiska-soldiers.json',
    pdfFiles: ['/pdfs/13-krajiska.pdf']
  },
  {
    id: 'mostarski-bataljon',
    name: 'Mostarski bataljon',
    nameEn: 'Mostar Battalion',
    description: 'Formiran u septembru 1941. kao Konjički bataljon, Mostarski od 21. juna 1942. Borci bataljona do maja 1944, s kratkim životopisima.',
    image: '/images/mostarski-bataljon.jpg',
    soldierCount: 822,
    dataFile: '/mostarski-bataljon-soldiers.json',
    pdfFiles: ['/pdfs/mostarski-bataljon.pdf']
  },
  {
    id: 'cacanski-odred',
    name: 'Čačanski NOP odred „Dr Dragiša Mišović“',
    nameEn: 'Čačak Partisan Detachment “Dr Dragiša Mišović”',
    description: 'Formiran 6. jula 1941. u Kulinovcima kod Čačka. Pali borci odreda, po krajevima i selima. Uz njih i borci odreda iz drugih knjiga.',
    image: '/images/cacanski-odred.jpg',
    soldierCount: 1348,
    dataFile: '/cacanski-odred-soldiers.json',
    pdfFiles: ['/pdfs/cacanski-odred.pdf']
  },
  {
    id: '5-srpska-brigada',
    name: '5. srpska brigada',
    nameEn: '5th Serbian Brigade',
    description: 'Formirana 14. januara 1944. u Velikoj Plani kod Prokuplja kao 3. južnomoravska brigada. Poginuli i umrli borci i rukovodioci brigade. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/5-srpska-brigada.jpg',
    soldierCount: 925,
    dataFile: '/5-srpska-soldiers.json',
    pdfFiles: ['/pdfs/5-srpska.pdf']
  },
  {
    id: '18-srpska-brigada',
    name: '18. srpska brigada',
    nameEn: '18th Serbian Brigade',
    description: 'Formirana u junu 1944. pod Velikim Jastrepcem. Svi borci i rukovodioci brigade, s godinom i mestom rođenja i time kako su pali ili ranjeni.',
    image: '/images/18-srpska-brigada.jpg',
    soldierCount: 5076,
    dataFile: '/18-srpska-soldiers.json',
    pdfFiles: ['/pdfs/18-srpska.pdf']
  },
  {
    id: 'eskadrile-novj',
    name: '1. i 2. eskadrila NOVJ',
    nameEn: '1st and 2nd Squadrons of the Yugoslav Army (RAF 352 and 351)',
    description: 'Prva formirana 22. aprila 1944. na aerodromu Benina u Libiji, druga 1. jula 1944. Piloti, mehaničari i ostalo ljudstvo obe eskadrile.',
    image: '/images/eskadrile-novj.jpg',
    soldierCount: 511,
    dataFile: '/eskadrile-novj-soldiers.json',
    pdfFiles: ['/pdfs/eskadrile-novj.pdf']
  },
  {
    id: '42-vazduhoplovna-divizija',
    name: '42. vazduhoplovna divizija',
    nameEn: '42nd Air Division',
    description: 'Formirana 29. decembra 1944. u Zemunu. Ljudstvo divizije po pukovima i radionicama: čin i dužnost.',
    image: '/images/42-vazduhoplovna-divizija.jpg',
    soldierCount: 1182,
    dataFile: '/42-vazduhoplovna-soldiers.json',
    pdfFiles: ['/pdfs/42-vazduhoplovna.pdf']
  },
  {
    id: 'sercerjeva-brigada',
    name: 'Šercerjeva brigada',
    nameEn: 'Šercer Brigade',
    description: 'Formirana 6. oktobra 1942. na Mokrcu. Dobrovoljci do kraja februara 1943. i poginuli do kraja 1943, po mestu i danu pogibije.',
    image: '/images/sercerjeva-brigada.jpg',
    soldierCount: 638,
    dataFile: '/sercerjeva-soldiers.json',
    pdfFiles: ['/pdfs/sercerjeva.pdf']
  },
  {
    id: 'kosovelova-brigada',
    name: 'Kosovelova brigada',
    nameEn: 'Kosovel Brigade',
    description: 'Formirana 23. septembra 1943. na Krasu. Poginuli, nestali i umrli od rana, i komandni kadar brigade i bataljona.',
    image: '/images/kosovelova-brigada.jpg',
    soldierCount: 583,
    dataFile: '/kosovelova-soldiers.json',
    pdfFiles: ['/pdfs/kosovelova.pdf']
  },
  {
    id: '5-prekomorska-brigada',
    name: '5. prekomorska brigada',
    nameEn: '5th Overseas Brigade',
    description: 'Formirana 23. decembra 1944. u Splitu, od Slovenaca koji su prešli iz savezničkih armija i zarobljeništva. Poginuli i komandni kadar.',
    image: '/images/5-prekomorska-brigada.jpg',
    soldierCount: 345,
    dataFile: '/5-prekomorska-soldiers.json',
    pdfFiles: ['/pdfs/5-prekomorska.pdf']
  },
  {
    id: '1-2-prekomorska-brigada',
    name: '1. i 2. prekomorska brigada',
    nameEn: '1st and 2nd Overseas Brigades',
    description: 'Formirane oktobra 1943. u Italiji, u logorima Carbonara i Gravina, od Primoraca i Istrana iz italijanske vojske, zatvora i internacije. Poginuli i komandni kadar. Uz njih i borci brigada iz drugih knjiga.',
    image: '/images/1-2-prekomorska-brigada.jpg',
    soldierCount: 498,
    dataFile: '/1-2-prekomorska-soldiers.json',
    pdfFiles: ['/pdfs/1-2-prekomorska.pdf']
  },
  {
    id: '3-diverzantski-odred',
    name: 'Treći diverzantski odred',
    nameEn: '3rd Sabotage Detachment',
    description: 'Formiran 7. septembra 1944. u Pobjeniku kod Čazme, od 3. diverzantskog bataljona. Svi borci i starešine diverzantske grupe, čete, bataljona i odreda.',
    image: '/images/3-diverzantski-odred.jpg',
    soldierCount: 404,
    dataFile: '/3-diverzantski-odred-soldiers.json',
    pdfFiles: ['/pdfs/3-diverzantski-odred.pdf']
  },
  {
    id: '1-tenkovski-bataljon',
    name: 'Prvi tenkovski bataljon',
    nameEn: '1st Tank Battalion',
    description: 'Formiran 21. septembra 1943. u Lici, od Tenkovske čete 1. korpusa. Pripadnici tenkovskog voda, čete i bataljona Glavnog štaba Hrvatske.',
    image: '/images/1-tenkovski-bataljon.jpg',
    soldierCount: 251,
    dataFile: '/1-tenkovski-bataljon-soldiers.json',
    pdfFiles: ['/pdfs/1-tenkovski-bataljon.pdf']
  },
  {
    id: 'proleterski-bataljon-bk',
    name: 'Proleterski bataljon Bosanske krajine',
    nameEn: 'Proletarian Battalion of the Bosnian Krajina',
    description: 'Formiran 25. marta 1942. u Čelincu, od Kozaračke i Grmečke proleterske čete i Drvarskog proleterskog voda. Biografije boraca, uz fotografiju svakog.',
    image: '/images/proleterski-bataljon-bk.jpg',
    soldierCount: 314,
    dataFile: '/proleterski-bataljon-bk-soldiers.json',
    pdfFiles: ['/pdfs/proleterski-bataljon-bk.pdf']
  },
  {
    id: 'kozjanski-odred',
    name: 'Kozjanski odred',
    nameEn: 'Kozjansko Detachment',
    description: 'Formiran 27. aprila 1944. na Kozjanskom, od Kozjanskog bataljona. Svi borci i borkinje odreda do njegovog rasformiranja: rođenje, dolazak u NOV, zanimanje i sudbina.',
    image: '/images/pdf-thumbs/kozjanski-odred.jpg',
    soldierCount: 3490,
    dataFile: '/kozjanski-odred-soldiers.json',
    pdfFiles: ['/pdfs/kozjanski-odred.pdf']
  },
  {
    id: '9-srpska-brigada',
    name: '9. srpska brigada',
    nameEn: '9th Serbian Brigade',
    description: 'Formirana 11. marta 1944. u Rečici. Borci u stroju na dan formiranja, komandni sastav brigade, bataljona i četa i bolničarke i borkinje. Uz njih i borci brigade iz drugih knjiga.',
    image: '/images/9-srpska-brigada.jpg',
    soldierCount: 605,
    dataFile: '/9-srpska-soldiers.json',
    pdfFiles: ['/pdfs/9-srpska.pdf']
  },
  {
    id: '4-prekomorska-brigada',
    name: '4. prekomorska brigada',
    nameEn: '4th Overseas Brigade',
    description: 'Formirana 7. septembra 1944. u Italiji, pri bazi NOVJ u Bariju: utovar i prevoz savezničke pomoći. Poginuli i umrli i komandni kadar.',
    image: '/images/4-prekomorska-brigada.jpg',
    soldierCount: 125,
    dataFile: '/4-prekomorska-soldiers.json',
    pdfFiles: ['/pdfs/4-prekomorska.pdf']
  },
  {
    id: 'deveta-brigada',
    name: 'Deveta brigada (Kočevska)',
    nameEn: 'Ninth (Kočevje) Brigade',
    description: 'Formirana 14. septembra 1943. od bataljona Zapadnodolenjskog odreda, u sastavu 18. divizije. Štabovi brigade i bataljona; borci brigade: godina i mesto rođenja, a poginuli i gde su pali.',
    image: '/images/pdf-thumbs/deveta.jpg',
    soldierCount: 2327,
    dataFile: '/deveta-soldiers.json',
    pdfFiles: ['/pdfs/deveta.pdf', '/pdfs/deveta-kader.pdf']
  },
  {
    id: '4-pomorski-sektor',
    name: 'IV pomorski obalni sektor',
    nameEn: '4th Naval Coastal Sector',
    description: 'Formiran 30. oktobra 1943. u Hvaru, sektor Mornarice NOVJ za srednju Dalmaciju i ostrva. Svi borci sektora i odakle je ko, a poginuli i umrli i gde su pali, i štab sektora.',
    image: '/images/4-pomorski-sektor.jpg',
    soldierCount: 4702,
    dataFile: '/4-pomorski-sektor-soldiers.json',
    pdfFiles: ['/pdfs/4-pomorski-sektor.pdf', '/pdfs/4-pomorski-sektor-stab.pdf']
  },
  {
    id: 'novosadski-odred',
    name: 'Novosadski partizanski odred',
    nameEn: 'Novi Sad Partisan Detachment',
    description: 'Formiran 1941, a ponovo 28. avgusta 1944. na Palenkaševom salašu kod Bačkog Petrovca. Pripadnici odreda 1941. i 1944. godine.',
    image: '/images/pdf-thumbs/novosadski-odred.jpg',
    soldierCount: 122,
    dataFile: '/novosadski-odred-soldiers.json',
    pdfFiles: ['/pdfs/novosadski-odred.pdf']
  },
  {
    id: 'cankarjev-bataljon',
    name: 'Cankarjev bataljon',
    nameEn: 'Cankar Battalion',
    description: 'Formiran 5. avgusta 1941. na Vodiškoj planini na Jelovici; u januaru 1942. bitka za Dražgoše. Poginuli borci bataljona i preživeli učesnici dražgoške bitke.',
    image: '/images/pdf-thumbs/cankarjev-bataljon.jpg',
    soldierCount: 211,
    dataFile: '/cankarjev-bataljon-soldiers.json',
    pdfFiles: ['/pdfs/cankarjev-bataljon.pdf']
  },
  {
    id: 'kokrski-odred',
    name: 'Kokrški odred',
    nameEn: 'Kokra Detachment',
    description: 'Formiran 18. juna 1942. na Kališču pod Storžičem, a drugi put 27. avgusta 1944. u Dragi kod Begunja. Borci prvog odreda s biografijama i spisak drugog po štabovima, službama i četama. Uz njih i borci odreda iz drugih knjiga.',
    image: '/images/kokrski-odred.jpg',
    soldierCount: 1257,
    dataFile: '/kokrski-odred-soldiers.json',
    pdfFiles: ['/pdfs/kokrski-odred.pdf', '/pdfs/kokrski-odred-1.pdf']
  },
  {
    id: 'viski-bataljon',
    name: 'Viški dobrovoljački bataljon',
    nameEn: 'Vis Volunteer Battalion',
    description: 'Formiran u januaru 1944. na Visu za odbranu ostrva, rasformiran krajem aprila 1944. Borci bataljona po četama i vodovima, krajem januara 1944.',
    image: '/images/pdf-thumbs/viski-bataljon.jpg',
    soldierCount: 123,
    dataFile: '/viski-bataljon-soldiers.json',
    pdfFiles: ['/pdfs/viski-bataljon.pdf']
  },
  {
    id: 'ernst-telman',
    name: 'Njemačka partizanska četa „Ernest Telman“',
    nameEn: 'German Partisan Company "Ernst Thälmann"',
    description: 'Formirana 15. avgusta 1943. u Slatinskom Drenovcu, od Nemaca iz Slavonije i vojnika koji su prebegli iz Vermahta, rasformirana 14. novembra 1944. Borci čete koje pominje priča o njoj.',
    image: '/images/pdf-thumbs/telmanovci.jpg',
    soldierCount: 61,
    dataFile: '/ernst-telman-soldiers.json',
    pdfFiles: ['/pdfs/telmanovci.pdf']
  },
  {
    // not a unit: the soldiers of the books across units who have no record of a unit (build_ostali_borci.py)
    id: 'ostali-borci',
    name: 'Borci drugih jedinica',
    nameEn: 'Fighters of other units',
    description: 'Borci iz spomen-knjiga, hronika sela i zbornika narodnih heroja čija jedinica još nije na sajtu.',
    image: '/images/ostali-borci.jpg',
    soldierCount: 72908,
    dataFile: '/ostali-borci.json',
    pdfFiles: []
  },
  {
    // not a unit: the census's fallen partisans who have no record of a unit, a part per volume (build_ostali_borci.py)
    id: 'ostali-borci-slovenija',
    name: 'Borci drugih jedinica – Slovenija',
    nameEn: 'Fighters of other units – Slovenia',
    description: 'Poginuli i umrli borci iz popisa žrtava rata iz 1964, sa područja Slovenije, čija jedinica još nije na sajtu.',
    image: '/images/ostali-borci.jpg',
    soldierCount: 14638,
    dataFile: '/ostali-borci-slovenija.json',
    pdfFiles: []
  },
  {
    // not a unit: the census's fallen partisans who have no record of a unit, a part per volume (build_ostali_borci.py)
    id: 'ostali-borci-hrvatska',
    name: 'Borci drugih jedinica – Hrvatska',
    nameEn: 'Fighters of other units – Croatia',
    description: 'Poginuli i umrli borci iz popisa žrtava rata iz 1964, sa područja Hrvatske, čija jedinica još nije na sajtu.',
    image: '/images/ostali-borci.jpg',
    soldierCount: 48202,
    dataFile: '/ostali-borci-hrvatska.json',
    pdfFiles: []
  },
  {
    // not a unit: the census's fallen partisans who have no record of a unit, a part per volume (build_ostali_borci.py)
    id: 'ostali-borci-bih',
    name: 'Borci drugih jedinica – Bosna i Hercegovina',
    nameEn: 'Fighters of other units – Bosnia and Herzegovina',
    description: 'Poginuli i umrli borci iz popisa žrtava rata iz 1964, sa područja Bosne i Hercegovine, čija jedinica još nije na sajtu.',
    image: '/images/ostali-borci.jpg',
    soldierCount: 29036,
    dataFile: '/ostali-borci-bih.json',
    pdfFiles: []
  },
  {
    // not a unit: the census's fallen partisans who have no record of a unit, a part per volume (build_ostali_borci.py)
    id: 'ostali-borci-crna-gora',
    name: 'Borci drugih jedinica – Crna Gora',
    nameEn: 'Fighters of other units – Montenegro',
    description: 'Poginuli i umrli borci iz popisa žrtava rata iz 1964, sa područja Crne Gore, čija jedinica još nije na sajtu.',
    image: '/images/ostali-borci.jpg',
    soldierCount: 3961,
    dataFile: '/ostali-borci-crna-gora.json',
    pdfFiles: []
  },
  {
    // not a unit: the census's fallen partisans who have no record of a unit, a part per volume (build_ostali_borci.py)
    id: 'ostali-borci-makedonija',
    name: 'Borci drugih jedinica – Makedonija',
    nameEn: 'Fighters of other units – Macedonia',
    description: 'Poginuli i umrli borci iz popisa žrtava rata iz 1964, sa područja Makedonije, čija jedinica još nije na sajtu.',
    image: '/images/ostali-borci.jpg',
    soldierCount: 4602,
    dataFile: '/ostali-borci-makedonija.json',
    pdfFiles: []
  },
  {
    // not a unit: the census's fallen partisans who have no record of a unit, a part per volume (build_ostali_borci.py)
    id: 'ostali-borci-srbija',
    name: 'Borci drugih jedinica – Srbija',
    nameEn: 'Fighters of other units – Serbia',
    description: 'Poginuli i umrli borci iz popisa žrtava rata iz 1964, sa područja uže Srbije, čija jedinica još nije na sajtu.',
    image: '/images/ostali-borci.jpg',
    soldierCount: 30697,
    dataFile: '/ostali-borci-srbija.json',
    pdfFiles: []
  },
  {
    // not a unit: the census's fallen partisans who have no record of a unit, a part per volume (build_ostali_borci.py)
    id: 'ostali-borci-kosovo',
    name: 'Borci drugih jedinica – Kosovo i Metohija',
    nameEn: 'Fighters of other units – Kosovo and Metohija',
    description: 'Poginuli i umrli borci iz popisa žrtava rata iz 1964, sa područja Kosova i Metohije, čija jedinica još nije na sajtu.',
    image: '/images/ostali-borci.jpg',
    soldierCount: 2606,
    dataFile: '/ostali-borci-kosovo.json',
    pdfFiles: []
  },
  {
    // not a unit: the census's fallen partisans who have no record of a unit, a part per volume (build_ostali_borci.py)
    id: 'ostali-borci-vojvodina',
    name: 'Borci drugih jedinica – Vojvodina',
    nameEn: 'Fighters of other units – Vojvodina',
    description: 'Poginuli i umrli borci iz popisa žrtava rata iz 1964, sa područja Vojvodine, čija jedinica još nije na sajtu.',
    image: '/images/ostali-borci.jpg',
    soldierCount: 9405,
    dataFile: '/ostali-borci-vojvodina.json',
    pdfFiles: []
  }
  // Add more units here as you get more data
]
