import { dateNumbers, formatNumber, plural } from '../format'
import type { WarEvent } from '../../lib/types'

// The site's own text in Serbo-Croatian (ekavica, Latin script). VOICE.md says how it is written.
// Text in [brackets] becomes a link or a button where the page puts one.

const n = (x: number) => formatNumber('sr', x)

const MONTHS_GENITIVE = [
  'januara', 'februara', 'marta', 'aprila', 'maja', 'juna',
  'jula', 'avgusta', 'septembra', 'oktobra', 'novembra', 'decembra',
]
const MONTHS = ['januar', 'februar', 'mart', 'april', 'maj', 'jun', 'jul', 'avgust', 'septembar', 'oktobar', 'novembar', 'decembar']

const borci = (x: number) => `${n(x)} ${plural('sr', x, { one: 'borac', few: 'borca', other: 'boraca' })}`
const godine = (x: number) => plural('sr', x, { one: 'godina', few: 'godine', other: 'godina' })

export const sr = {
  site: {
    name: 'Knjiga boraca',
    description: 'Spiskovi boraca partizanskih jedinica, pretraživi po imenu, sa stranom iz knjige uz svaki zapis.',
  },
  nav: { label: 'Glavna navigacija', home: 'Početna', units: 'Jedinice', gallery: 'Fotografije boraca', sources: 'Izvori' },
  theme: { label: 'Tema', light: 'Svetla tema', dark: 'Tamna tema', system: 'Sistemska tema' },
  language: { label: 'Jezik' },
  /** The foot of every page: where to write (the sources are named on Izvori alone) */
  footer: {
    contact: 'Kontakt',
    records: 'Grešku u zapisu ili nešto što znate o borcu možete poslati i iz samog zapisa.',
    /** "Ako borca nema na sajtu, pošaljite nam šta znate o njemu.": the link opens the form on the home page */
    missingAsk: 'Ako borca nema na sajtu,',
    missingLink: 'pošaljite nam šta znate o njemu ili njoj',
    /** "Sajt je besplatan i bez reklama. Ako želite da pomognete da tako ostane, podržite ga na Ko-fi.": the link
     * opens the site's Ko-fi page */
    support: 'Podrška',
    supportText: 'Sajt je besplatan i bez reklama. Ako želite da pomognete da tako ostane,',
    supportLink: 'podržite ga na Ko-fi',
  },
  notFound: {
    title: 'Ova strana ne postoji',
    text: 'Adresa je možda stara ili pogrešno upisana. Borca potražite po imenu na početnoj strani.',
  },

  /** "15 boraca" */
  borci,
  /** "Pronađeno 15 boraca" */
  found: (x: number) => `${plural('sr', x, { one: 'Pronađen', few: 'Pronađena', other: 'Pronađeno' })} ${borci(x)}`,

  home: {
    title: 'Pretraga boraca',
    fieldLabel: 'Prezime, ime ili mesto',
    /** "110.430 imena": under the search field */
    total: (x: number) => `${n(x)} ${plural('sr', x, { one: 'ime', other: 'imena' })}`,
    loadFailedTitle: 'Spiskovi se nisu učitali',
    loadFailedText: 'Proverite internet vezu i osvežite stranu.',
    noneTitle: (q: string) => `Nema boraca za „${q}“`,
    noneText:
      'Pokušajte samo prezime, ili ime i prezime bez očevog imena. Knjige često beleže očevo ime u genitivu, na primer „Milorada“ umesto „Milorad“.',
    /** After "Na današnji dan": the ways into the archive, each a door to its own page */
    doors: {
      title: 'Istražite',
      units: 'Jedinice',
      unitsText: 'Brigade, divizije i odredi po godini formiranja, svaka sa spiskom svojih boraca.',
      unitsCount: (x: number) => `${n(x)} ${plural('sr', x, { one: 'jedinica', few: 'jedinice', other: 'jedinica' })}`,
      photos: 'Fotografije',
      photosText: 'Lica boraca iz knjiga njihovih jedinica, sa znaci.org i iz porodičnih albuma.',
      photosCount: (x: number) => `${n(x)} ${plural('sr', x, { one: 'fotografija', few: 'fotografije', other: 'fotografija' })}`,
      books: 'Knjige',
      booksText: 'Knjige i spiskovi iz kojih su imena, sa skeniranim stranama.',
      booksCount: (x: number) => `${n(x)} ${plural('sr', x, { one: 'izvor', other: 'izvora' })}`,
    },
    /** "Dopune" under the doors: the site's recent changes (data/news.ts) */
    news: {
      title: 'Dopune',
      date: (d: number, m: number, y: number) => `${d}. ${m}. ${y}.`,
    },
    otherUnits: 'Ostale jedinice',
    noUnit: 'Bez jedinice',
    /** Under "Bez jedinice", beside the Borci drugih jedinica card: the 1964 census's parts, a region and its count each */
    census: 'Popis žrtava rata 1964',
    censusLead: 'Poginuli i umrli borci čija jedinica još nije na sajtu, po republikama i pokrajinama.',
    /** The wartime portraits in the home page's margins */
    rails: 'Borci na fotografijama iz rata',
    /** The switch at the top of the right margin: it stops the drifting portraits, then starts them again */
    railsStop: 'Zaustavi portrete',
    railsStart: 'Pokreni portrete',
    bandCredit: 'Na fotografiji:',
  },

  filters: {
    toggle: 'Filteri',
    active: (x: number) => `(${x} uključeno)`,
    birthYear: 'Godina rođenja',
    range: 'Odstupanje od godine rođenja',
    exact: 'tačno',
    /** In the empty year field: the year is optional */
    yearHint: 'ako je znate',
    /** The switch under a typed year: the year alone, or also the records whose entries print none */
    yearOnly: (from: number, to: number) => (from === to ? `Samo rođeni ${from}` : `Samo rođeni ${from}–${to}`),
    yearAny: 'I bez godine rođenja',
    undatedLabel: 'Zapisi bez godine rođenja',
    place: 'Mesto',
    placeHint: 'selo ili grad',
    unit: 'Jedinica',
    allUnits: 'Sve jedinice',
    fate: 'Sudbina',
    allFates: 'Svi',
    fates: { poginuli: 'Poginuli', umrli: 'Umrli', nestali: 'Nestali' },
    wholeWords: 'Samo cele reči',
    clear: 'Ukloni filtere',
    noneTitle: (q: string) => (q ? `Nema boraca za „${q}“ s ovim filterima` : 'Nema boraca s ovim filterima'),
    noneText: 'Proverite filtere ili ih [uklonite].',
  },

  share: { search: 'Podeli pretragu', copied: 'Link je kopiran', failed: 'Kopirajte adresu stranice' },

  results: {
    pageOf: (page: number, total: number) => `strana ${page} od ${total}`,
    /** While a search runs */
    searching: 'Pretraga…',
    perPage: 'Po strani',
    pages: 'Strane rezultata',
    previous: 'Prethodna',
    next: 'Sledeća',
    /** The count line when no record has every word typed, as typed */
    noExact: 'Nema tačnog poklapanja',
    /** After the count, "još 52 slična zapisa"; alone, "64 slična zapisa" */
    similar: (x: number, more: boolean) =>
      `${more ? 'još ' : ''}${n(x)} ${plural('sr', x, { one: 'sličan zapis', few: 'slična zapisa', other: 'sličnih zapisa' })}`,
    /** Over the similar records in the list: spelled differently, or without one of the words */
    similarTitle: 'Slični zapisi',
    /** With a birth year set: the records whose entries print none, which the year leaves out */
    undated: (x: number) => `još ${n(x)} bez godine rođenja`,
    undatedIn: (x: number) => `od toga ${n(x)} bez godine rođenja`,
    undatedHide: 'skloni ih',
    undatedShow: (x: number) => `Prikaži ${n(x)} bez godine rođenja`,
  },

  onThisDay: {
    title: (day: number, month: number) => `Poginuli, umrli ili nestali dana ${day}. ${MONTHS_GENITIVE[month - 1]}`,
    loading: 'Učitavanje',
    deathTitle: 'Godina i mesto smrti',
    missingTitle: 'Godina i mesto nestanka',
    death: 'Smrt:',
    missing: (female: boolean): string => (female ? 'Nestala' : 'Nestao'),
    /** "23 godine", "22/23 godine" */
    age: (from: number, to: number) => (from === to ? `${to} ${godine(to)}` : `${from}/${to} ${godine(to)}`),
    showLess: 'Prikaži manje',
    showAll: (x: number) => `Prikaži sve za ovaj dan (${x})`,
  },

  medals: { heroj: 'Narodni heroj', spomenica: 'Nosilac Partizanske spomenice 1941' },

  // The record's facts and its line of dated steps (scripts/extract_life_events.py). A step's own words (a duty, a
  // transfer, an illness) are the book's; printedLabels: the step shows them alone, without a label of its own.
  life: {
    title: 'Životni put',
    show: 'Pokaži u knjizi',
    /** "Iz zapisa na str. 57": where the steps of a soldier with one entry come from */
    source: (page: number | string) => `Iz zapisa na str. ${page}`,
    printedLabels: true,
    born: (woman: boolean): string => (woman ? 'Rođena' : 'Rođen'),
    skoj: 'Član SKOJ-a',
    kpj: 'Član KPJ',
    /** the record's row "Partija": "SKOJ od 1942, KPJ od 1944", "KPJ" */
    party: (items: [string, string][]): string =>
      items.map(([org, year]) => org + (year ? ` od ${year}` : '')).join(', '),
    nob: 'U NOB',
    /** came to the unit: a brigade, division, detachment (odred) or another unit */
    unit: (kind: string): string => ({ brigade: 'U brigadi', division: 'U diviziji', detachment: 'U odredu', battalion: 'U bataljonu', company: 'U četi' } as Record<string, string>)[kind] ?? 'U jedinici',
    duty: 'Dužnost',
    moved: 'Prekomandovan',
    ill: 'Oboleo',
    left: 'Otpušten',
    wounded: (woman: boolean): string => (woman ? 'Ranjena' : 'Ranjen'),
    captured: (woman: boolean): string => (woman ? 'Zarobljena' : 'Zarobljen'),
    exchanged: (woman: boolean): string => (woman ? 'Razmenjena' : 'Razmenjen'),
    /** the steps of the war's events his unit was part of (lib/warEvents.ts) */
    igman: 'Igmanski marš',
    kozara: 'Bitka na Kozari',
    neretva: 'Bitka na Neretvi',
    drvar: 'Desant na Drvar',
    beograd: 'Oslobođenje Beograda',
    srem: 'Sremski front',
    trst: 'Borbe za Trst',
    sutjeska: 'Bitka na Sutjesci',
    /** the death as the record has it (death_type): poginuo, umro, nestao, streljan, ubijen */
    fate: (type: string | undefined, woman: boolean): string => {
      const words: Record<string, [string, string]> = {
        poginuo: ['Poginuo', 'Poginula'], umro: ['Umro', 'Umrla'], nestao: ['Nestao', 'Nestala'],
        streljan: ['Streljan', 'Streljana'], ubijen: ['Ubijen', 'Ubijena'], zarobljen: ['Zarobljen', 'Zarobljena'],
      }
      return (words[type ?? ''] ?? ['Smrt', 'Smrt'])[woman ? 1 : 0]
    },
    /** a step's day or month under its year: "11. 7.", "decembar" */
    day: (d: number, m: number) => dateNumbers(d, m),
    month: (m: number) => MONTHS[m - 1],
    /** where a fact leads, with its count */
    sameDay: (x: number) => `istog dana još ${n(x)}`,
    sameDayShort: 'istog dana',
    /** a death the record gives without a date or a place */
    undated: 'datum nije naveden',
    /** a survivor who has died since, with no year ("† po osvoboditvi") */
    afterWar: 'posle rata',
  },

  record: {
    close: 'Zatvori',
    photo: 'Fotografija:',
    openPhoto: 'Otvori fotografiju',
    closePhoto: 'Zatvori fotografiju',
    /** Where a photograph comes from: "znaci.org, br. 13283", "znaci.org, knjiga o jedinici" */
    photoCredit: (credit: string) => credit,
    photoUnknown: 'Fotografija ovog borca nije poznata',
    entries: 'Zapisi u knjigama',
    page: (p: number | string) => `str. ${p}`,
    nameInBook: 'Ime u knjizi:',
    /** The record's other books, folded under its own entry: "Još 6 zapisa u drugim knjigama" */
    moreEntries: (count: number) =>
      count === 1 ? 'Još jedan zapis u drugoj knjizi' : `Još ${n(count)} ${plural('sr', count, { one: 'zapis', other: 'zapisa' })} u drugim knjigama`,
    showPage: 'Prikaži stranu u knjizi',
    references: 'Reference',
    book: 'Knjiga',
    loadingPage: 'Učitavanje strane…',
    /** The 1964 census, whose volumes are PDFs on the Museum of Genocide Victims' site: the volume's title */
    /** A book whose scan is not on the site: its title and page */
    steps: 'Susedni zapisi u spisku',
    /** Going through a search's results: the same bar, and where the record is among them */
    stepsFound: 'Susedni rezultati pretrage',
    wholePage: 'Cela strana izvora',
    /** the printed entry opened whole, where its cut-out shows only the start */
    wholeEntry: 'Ceo zapis',
    stepOf: (at: number, total: number) => `${n(at)} od ${n(total)}`,
    previous: 'Prethodni',
    next: 'Sledeći',
    fields: {
      father: 'Otac',
      /** the parent a book names where the father is unknown (the census's "Ajduk (Ruža) Joze") */
      mother: 'Majka',
      ethnicity: 'Narodnost',
      occupation: 'Zanimanje',
      /** what he was in the unit, apart from the sub-unit: "Dužnost: komandant brigade" */
      duty: 'Dužnost',
      /** a man of several units: one row of them */
      units: 'Jedinice',
      /** SKOJ, the party or both, with the years: "Partija: SKOJ od 1941, KPJ od 1944" */
      party: 'Partija',
    },
    /** between what two books give otherwise: "Rođen: 1915 ili 1918", "Poginuo: 05.03.1943, kod Gornjeg Vakufa ili 06.1943, Sutjeska" */
    or: 'ili',
    /** The mark after a row a family's report set (the user's choice of 2026-11-23): its tooltip */
    fromFamily: 'Ispravka po podacima porodice',
    /** The card's dot after the name, a family having added to it (the user's choice of 2026-11-23): its tooltip */
    familyDot: 'Dopunjeno podacima porodice',
    /**
     * The Igman march (lib/warEvents.ts): "Kao pripadnik 2. čete 1. bataljona, učestvovao je u Igmanskom maršu
     * 27–28. januara 1942."; "najverovatnije" where his company is not certainly in the column (the Posavska četa)
     */
    igman: (e: WarEvent, woman: boolean) => {
      const where = e.c && e.b ? `${e.c}. čete ${e.b}. bataljona`
        : e.s === 'bstab' ? `štaba ${e.b}. bataljona` : e.s === 'bsanitet' ? `saniteta ${e.b}. bataljona`
        : e.s === 'posavska' ? 'Posavske čete 6. bataljona' : e.s === 'stab' ? 'štaba brigade'
        : e.s === 'sanitet' ? 'saniteta brigade' : e.s === 'odeljenje' ? 'sanitetskog odeljenja brigade'
        : e.s === 'hirurska' ? 'hirurške ekipe brigade' : ''
      // the clitic second: "učestvovao je", "najverovatnije je učestvovao"
      const verb = woman ? 'učestvovala' : 'učestvovao'
      const did = `${e.sure ? `${verb} je` : `najverovatnije je ${verb}`} u Igmanskom maršu 27–28. januara 1942.`
      return where ? `Kao ${woman ? 'pripadnica' : 'pripadnik'} ${where}, ${did}` : `${woman ? 'Učestvovala' : 'Učestvovao'} je u Igmanskom maršu 27–28. januara 1942.`
    },
    /** The battle of the Neretva (lib/warEvents.ts): an entry of his says he was in it */
    neretva: (woman: boolean) => `${woman ? 'Učestvovala' : 'Učestvovao'} je u bici na Neretvi, februara i marta 1943.`,
    kozara: (woman: boolean) => `${woman ? 'Učestvovala' : 'Učestvovao'} je u bici na Kozari, juna i jula 1942.`,
    drvar: (woman: boolean) => `${woman ? 'Bila' : 'Bio'} je u Drvaru za vreme nemačkog desanta 25. maja 1944.`,
    beograd: (woman: boolean) => `${woman ? 'Učestvovala' : 'Učestvovao'} je u oslobođenju Beograda, oktobra 1944.`,
    srem: (woman: boolean) => `${woman ? 'Borila' : 'Borio'} se na Sremskom frontu, 1944–1945.`,
    trst: (woman: boolean) => `${woman ? 'Učestvovala' : 'Učestvovao'} je u borbama za Trst, aprila i maja 1945.`,
    /** The battle of the Sutjeska (lib/warEvents.ts): everyone Borci Sutjeske lists */
    sutjeska: (woman: boolean) => `${woman ? 'Učestvovala' : 'Učestvovao'} je u bici na Sutjesci, maja i juna 1943.`,
    /** ... and the small children it lists, who marched with their mothers (the event whole, since the Cyrillic marks a
     *  string it is given) */
    sutjeskaChild: (e: WarEvent, woman: boolean) => {
      const where = { brigada: 'brigadu', bolnica: 'Centralnu bolnicu', stab: 'Vrhovni štab' }[e.child ?? 'brigada']
      return `${woman ? 'Bila' : 'Bio'} je dete uz ${where} u bici na Sutjesci, maja i juna 1943.`
    },
    /** "Petrović Milan. Prva lička proleterska brigada, Rajko Šarenac (ur.), str. 42. Knjiga boraca, zapis 0002000042." */
    citation: (name: string, where: string, page: number | null, id: string) =>
      `${name}. ${where}${page != null ? `, str. ${page}` : ''}. Knjiga boraca, zapis ${id}.`,
  },

  actions: {
    share: 'Podeli zapis',
    card: 'Spomen-kartica',
    cite: 'Citiraj',
    linkCopied: 'Link je kopiran.',
    link: 'Link do zapisa',
    copy: 'Kopiraj',
    copied: 'Kopirano',
  },

  report: {
    open: 'Vidite grešku u ovom zapisu? Prijavite je',
    label: 'Šta nije tačno?',
    hint: 'Na primer: prezime je u knjizi Adžić, a ovde piše Adzić.',
    send: 'Pošalji prijavu',
    cancel: 'Otkaži',
    sending: 'Slanje…',
    sent: 'Hvala, prijava je poslata. Proverićemo zapis u knjizi.',
    failed: 'Prijava nije poslata. Proverite internet vezu i [pokušajte ponovo].',
    /** The sender's address, optional: to thank and answer them (the user, 2026-11-23); the tick is on by default */
    email: 'Vaš email',
    optional: '(nije obavezno)',
    emailHint: 'Adresa nam služi samo da vam zahvalimo i odgovorimo. Ne objavljujemo je, ne delimo ni sa kim i neće biti nikakvog spama.',
    mayReply: 'Smete da mi odgovorite na ovu adresu',
    willReply: 'Javićemo vam se na adresu koju ste ostavili.',
  },

  know: {

    /** the form says what is missing when sent incomplete, and gives the address when it can't reach us (2026-11-23) */

    required: '(obavezno)',

    needName: 'Upišite vaše ime i prezime.',

    needStory: 'Napišite šta znate o borcu ili dodajte fotografiju.',

    fallback: (address: string) => `Ako i dalje ne ide, pošaljite isto mejlom na ${address}.`,

    openMail: 'Otvori mejl sa ovim tekstom',
    prompt: 'Imate fotografiju ili znate nešto o ovom borcu?',
    open: 'Znam ovog borca',
    title: 'Znam ovog borca',
    relation: 'Ko ste vi ovom borcu?',
    relationHint: 'Na primer: unuka, sin, rođak, komšija',
    story: 'Šta znate o ovom borcu',
    storyHint: 'Šta porodica pamti, gde je grob, šta je bilo posle rata, ili šta u zapisu nije tačno.',
    photo: 'Fotografija',
    optional: '(nije obavezno)',
    choosePhoto: 'Izaberite fotografiju',
    chooseOther: 'Izaberite drugu',
    remove: 'Ukloni',
    notImage: 'Mogu samo fotografije (JPG ili PNG) i dokumenti (PDF).',
    files: 'Fotografije i dokumenti',
    filesHint: (n: number) => `Fotografije borca i njegovih dokumenata (vojna knjižica, rešenja, pisma) slikane telefonom ili skenirane; mogu i PDF-ovi. Do ${n} fajlova.`,
    chooseFiles: 'Izaberite fajlove',
    addMore: 'Dodajte još',
    tooMany: (n: number) => `Najviše ${n} fajlova.`,
    fileTooLarge: (name: string) => `${name} je prevelik. Pošaljite manji (do 9 MB).`,
    filesLost: (names: string) => `Ovi fajlovi nisu stigli: ${names}.`,
    sendAgain: 'Pošalji ih ponovo',
    sendingFile: (n: number, of: number) => `Šalje se fajl ${n} od ${of}…`,
    name: 'Vaše ime i prezime',
    email: 'Email',
    emailHint: 'Email nam služi samo da vam se javimo, a ako ostavite adresu, javićemo vam kad kartica borca bude dopunjena. Ne objavljujemo ga, ne delimo ni sa kim i neće biti nikakvog spama.',
    /** Over the two ticks: what each permission covers and what happens without it */
    consentTitle: 'Šta smemo da objavimo',
    consentHint: 'Pitamo za dve stvari odvojeno: za sadržaj i za vaše ime. Bez prve dozvole ništa od poslatog ne objavljujemo; možemo samo da ispravimo podatke na kartici (godinu, mesto). Bez druge objavljujemo bez potpisa.',
    consent: 'Objava sadržaja: tekst i fotografije koje šaljem smeju da se objave na kartici ovog borca.',
    consentName: 'Objava imena: uz objavu sme da piše ko je poslao, kao prvo slovo imena, prezime i srodstvo (npr. „M. Petrović, unuka”).',
    error: 'Nije poslato. Proverite vezu sa internetom i pokušajte ponovo.',
    send: 'Pošalji',
    sending: 'Šalje se…',
    cancel: 'Otkaži',
    thanks: 'Hvala vam. Pogledaćemo ono što ste poslali.',
    willReply: 'Ako nešto ne bude jasno, javićemo vam se.',
    photoLost: 'Fotografija nije stigla zbog prekida veze; pošaljite je, molimo, još jednom.',
  },

  /** A fighter not on the site: the form under an empty search and under the results (MissingSoldierForm) */
  missing: {
    /** the form says what is missing when sent incomplete, and gives the address when it can't reach us (2026-11-23) */
    required: '(obavezno)',
    needName: 'Upišite vaše ime i prezime.',
    needSoldier: 'Upišite ime i prezime borca.',
    needSomething: 'Dodajte bar nešto o borcu: šta znate, jedinicu, mesto rođenja ili fotografiju.',
    fallback: (address: string) => `Ako i dalje ne ide, pošaljite isto mejlom na ${address}.`,
    openMail: 'Otvori mejl sa ovim tekstom',
    prompt: 'Borca nema u knjigama na sajtu? Pošaljite nam šta znate o njemu ili njoj.',
    /** Under the home search field, after the count: "508.897 imena · Nema vašeg borca? Pošaljite nam šta znate o njemu" */
    ask: 'Nema vašeg borca?',
    askLink: 'Pošaljite nam šta znate o njemu ili njoj',
    open: 'Pošaljite podatke o borcu',
    title: 'Borac kojeg nema na sajtu',
    intro: 'Napišite šta znate i dodajte fotografije i dokumente. Ništa se ne objavljuje samo od sebe: borca dodajemo ručno, kad proverimo šta ste poslali.',
    soldier: 'Ime i prezime borca',
    father: 'Ime oca',
    born: 'Godina rođenja',
    bornHint: 'npr. 1921',
    birthplace: 'Mesto rođenja',
    unit: 'Jedinica',
    unitHint: 'brigada, odred ili bataljon, ako znate',
    fate: 'Sudbina',
    fates: { unknown: 'Ne znam', fell: 'Poginuo ili poginula', died: 'Umro ili umrla u ratu', missing: 'Nestao ili nestala', survived: 'Preživeo ili preživela rat' },
    story: 'Šta znate o njemu ili njoj',
    storyHint: 'Šta porodica pamti: jedinica i saborci, mesto pogibije ili život posle rata.',
    files: 'Fotografije i dokumenti',
    filesHint: (n: number) => `Fotografije i dokumenti (vojna knjižica, rešenja, pisma), slikani telefonom ili skenirani. Do ${n} fajlova.`,
    chooseFiles: 'Izaberite fajlove',
    addMore: 'Dodajte još',
    remove: 'Ukloni',
    notImage: 'Mogu samo fotografije i snimci dokumenata (JPG ili PNG).',
    tooMany: (n: number) => `Najviše ${n} fajlova.`,
    tooLarge: (name: string) => `${name} je prevelik. Pošaljite manji (do 9 MB).`,
    name: 'Vaše ime i prezime',
    relation: 'U kakvom ste srodstvu?',
    relationHint: 'npr. unuka, sin, rođak',
    email: 'Email',
    optional: '(nije obavezno)',
    emailHint: 'Email nam služi samo da vam se javimo, a ako ostavite adresu, javićemo vam kad kartica borca bude dopunjena. Ne objavljujemo ga, ne delimo ni sa kim i neće biti nikakvog spama.',
    consentTitle: 'Šta smemo da objavimo',
    consentHint: 'Pitamo za dve stvari odvojeno: za sadržaj i za vaše ime. Bez prve dozvole ne objavljujemo fotografije ni vašu priču, a borca dodajemo samo sa podacima o njemu (rođenje, jedinice, sudbina). Bez druge objavljujemo bez potpisa.',
    consent: 'Objava sadržaja: ono što pišem i fotografije koje šaljem smeju da se objave na sajtu.',
    consentName: 'Objava imena: uz objavu sme da piše ko je poslao, kao prvo slovo imena, prezime i srodstvo (npr. „M. Petrović, unuka”).',
    error: 'Nije poslato. Proverite vezu sa internetom i pokušajte ponovo.',
    send: 'Pošalji',
    sending: 'Šalje se…',
    cancel: 'Otkaži',
    thanks: 'Hvala vam. Pogledaćemo šta ste poslali.',
    willReply: 'Ako nešto ne bude jasno, javićemo vam se.',
    filesLost: (names: string) => `Ovi fajlovi nisu stigli: ${names}.`,
    sendAgain: 'Pošalji ih ponovo',
    sendingFile: (n: number, of: number) => `Šalje se fajl ${n} od ${of}…`,
  },

  family: {
    title: 'Od porodice',
    /** The heading over photos that came from a public page, not from the family (FamilyContribution.origin) */
    titleFacebook: 'Sa Facebook stranice',
    /** The heading over what a visitor who is not of the family sent (a researcher, a neighbour: FamilyContribution.origin
     * 'visitor'), and over a family's and a visitor's together */
    titleVisitor: 'Od posetilaca',
    titleMixed: 'Od porodice i posetilaca',
    /** The link under a note to the fighter's article on Wikipedia (FamilyContribution.wikipedia) */
    wikipedia: 'Članak na Vikipediji',
    /** The link under a note to a video that tells of him, set to start where it does (FamilyContribution.video) */
    video: 'Video',
    sent: (year: number, month?: number) => (month ? `${MONTHS[month - 1]} ${year}.` : `${year}.`),
    /** A family's photos and documents (components/FamilyStory.tsx) */
    kind: { photo: 'fotografija', document: 'dokument' },
    pages: (n: number) => `${n} str.`,
    page: (page: number, of: number) => `strana ${page} od ${of}`,
    transcript: 'Prepis',
    previous: 'Prethodna',
    next: 'Sledeća',
    close: 'Zatvori',
    open: (what: string) => `Otvori: ${what}`,
  },

  kin: {
    label: 'Saborci i zemljaci',
    comrades: 'Saborci',
    neighbours: 'Zemljaci',
    unit: 'Jedinica',
    birthplace: 'Mesto rođenja',
    sameDay: 'Stradali istog dana',
    samePlaceTag: 'isto mesto',
    sameDayTag: 'isti dan',
    thisRecord: 'ovaj zapis',
    more: (x: number) => `još ${n(x)}`,
    count: (x: number) => n(x),
    day: (d: number, m: number, y: number) => dateNumbers(d, m, y),
    // Sub-units, as the books name them
    battalion: (x: number) => `${x}. bataljon`,
    company: (x: number) => `${x}. četa`,
    platoon: (x: number) => `${x}. vod`,
    squad: (x: number) => `${x}. desetina`,
    staff: 'prištapske jedinice',
    noBattalion: 'bataljon nije naveden',
  },

  viewer: {
    failed: 'Strana iz knjige trenutno ne može da se prikaže.',
    previous: 'Prethodna strana',
    next: 'Sledeća strana',
    page: (p: number, total: number | null) => `str. ${p}${total ? ` / ${total}` : ''}`,
    back: 'Nazad na zapis',
    zoomOut: 'Umanji',
    zoomIn: 'Uvećaj',
    wholeBook: 'Cela knjiga na strani Izvori',
  },

  crop: {
    failed: 'Isečak iz knjige ne može da se prikaže.',
    loading: 'Učitavanje isečka iz knjige',
    alt: 'Zapis kako je odštampan u knjizi',
  },

  card: {
    title: 'Spomen-kartica',
    description: 'Zapis borca iz knjige boraca, za štampu.',
    loading: 'Učitava se zapis…',
    missingTitle: 'Ovaj zapis ne postoji',
    missingText: 'Link je možda nepotpun. Potražite borca na početnoj stranici.',
    failedTitle: 'Zapis se nije učitao',
    failedText: 'Proverite vezu sa internetom i osvežite stranicu.',
    back: 'Nazad na zapis',
    print: 'Odštampaj ili sačuvaj kao PDF',
    preparing: 'Priprema se isečak iz knjige…',
    entry: 'Zapis u knjizi',
    webText: 'tekst objavljen na znaci.org',
    museumText: 'popis na sajtu Muzeja žrtava genocida',
  },

  unit: {
    notFound: 'Jedinica nije pronađena',
    backHome: 'Nazad na početnu',
    allUnits: 'Sve jedinice',
    search: 'Pretraga u ovoj jedinici',
    placeholder: 'Prezime, ime ili mesto',
    loadFailedTitle: 'Spisak se nije učitao',
    loadFailedText: 'Proverite internet vezu i osvežite stranu.',
    noneTitle: (q: string) => `Nema boraca za „${q}“ u ovoj jedinici`,
    noneText: 'Pokušajte samo prezime, ili potražite na [početnoj strani] u svim jedinicama.',
    /** The page opens with the unit's photos, then where its list comes from, then the names, by letter if wanted */
    faces: 'Fotografije boraca',
    allFaces: (x: number) => `Prikaži sve (${n(x)})`,
    fewerFaces: 'Prikaži manje',
    books: 'Odakle je spisak',
    letters: 'Prezimena po slovu',
    everyone: 'Svi',
  },

  /** The Prva proleterska's men on the Igman march, /mapa/igman */
  igmanPage: {
    title: 'Igmanski marš',
    description: 'Borci Prve proleterske brigade koji su u noći 27. na 28. januara 1942. prešli Igman, po bataljonima.',
    /** The link under the brigade's description on its page */
    link: 'Igmanski marš: spisak boraca koji su prešli Igman',
    lead: 'U noći 27. na 28. januara 1942. brigada je od Grabljive Njive prešla Sarajevsko polje, prugu i most na Bosni kod Reljeva i Igman do Presjenice: 19 časova hoda, na mrazu od oko 30 stepeni ispod nule. U koloni su bili 1. bataljon u prethodnici, 2. bataljon, 5. bataljon i sanitet, a 3. bataljon u zaštitnici, sa štabom brigade. Mraz je iz stroja izbacio 158 boraca; šest promrzlih umrlo je posle marša, najviše od tetanusa u bolnici u Foči.',
    how: 'Kako je spisak sastavljen: borci koji su 21. decembra 1941. stajali u stroju u Rudom u tim bataljonima, bez 3. čete 2. bataljona i Užičke čete 5. bataljona (bile su s Vrhovnim štabom na Jahorini, kao i 4. i 6. bataljon), i bez onih koji su poginuli pre marša, na Pjenovcu i Bijelim Vodama. Posavska četa 6. bataljona bila je sa 5. bataljonom na Pjenovcu; knjiga je ne pominje u koloni, ali je njen borac Avram Pijade umro u Foči posle marša, pa su njeni borci posebno. Ko je u brigadu došao posle Ruda, ili je do marša bio ranjen ili upućen drugde, stroj ne kaže, zato je spisak približan; od kasnijih su tu samo oni čiji zapis pominje marš. Izvor: Miloš Vuksanović, Prva proleterska brigada (1981), poglavlja „Igmanski marš“ i „Liječenje promrzlih Igmanaca“, i spisak boraca brigade.',
    show: 'Prikaži',
    filters: {
      svi: 'Svi', mars: 'Zapis pominje marš', umrli: 'Umrli posle marša', rat: 'Poginuli ili umrli kasnije u ratu',
      ziv: 'Preživeli rat',
    },
    groups: {
      stab: 'Štab i sanitet brigade', 1: '1. bataljon (prethodnica)', 2: '2. bataljon, bez 3. čete',
      5: '5. bataljon, bez Užičke čete', 3: '3. bataljon (zaštitnica)',
      posavska: 'Posavska četa 6. bataljona, sa 5. bataljonom', kasnije: 'Došli posle Ruda',
    },
  },

  /** The Jedinice page, /jedinice: every unit under the year it was formed */
  unitsPage: {
    title: 'Jedinice',
    description: 'Sve jedinice na sajtu po godini formiranja: brigade, divizije i odredi, svaka sa spiskom svojih boraca.',
    lead: (x: number) =>
      `${n(x)} ${plural('sr', x, { one: 'jedinica', few: 'jedinice', other: 'jedinica' })} po godini formiranja, svaka sa spiskom svojih boraca.`,
    years: 'Godina formiranja',
    allYears: 'Sve',
    find: 'Naziv jedinice',
    partOf: 'U sastavu',
    none: (q: string) => `Nijedna jedinica ne odgovara upitu „${q}“`,
    noneText: 'Pokušajte deo naziva: broj, kraj ili ime, na primer „lička“ ili „13.“.',
    /** The filters by kind and by the republic the unit came from (data/unitKinds.ts) */
    kinds: 'Vrsta jedinice',
    kind: { brigada: 'Brigade', divizija: 'Divizije', odred: 'Odredi', ostalo: 'Ostale' },
    lands: 'Republika',
    land: {
      bih: 'Bosna i Hercegovina', 'crna-gora': 'Crna Gora', hrvatska: 'Hrvatska', makedonija: 'Makedonija',
      slovenija: 'Slovenija', srbija: 'Srbija',
    },
    noneChosen: 'Nijedna jedinica ne odgovara ovom izboru',
    noneChosenText: 'Uklonite neki filter ili izaberite drugu godinu.',
  },
  gallery: {
    title: 'Fotografije boraca',
    description: 'Fotografije boraca: lica iz knjiga jedinica i iz fotogalerije znaci.org.',
    label: (x: number) => `Fotografije boraca (${n(x)})`,
  },

  sources: {
    metaTitle: 'Izvori',
    metaDescription: 'Izvorni dokumenti korišćeni za bazu podataka boraca NOB-a.',
    title: 'Izvorni dokumenti',
    intro:
      'Podaci o borcima prikupljeni su iz monografija brigada i spiskova boraca objavljenih u izdanjima Vojnoistorijskog instituta. Ovde možete pregledati i preuzeti originalne PDF dokumente.',
    openPdf: 'Otvori PDF',
    /** opens the rest of a book's description on its card */
    fullDescription: 'Ceo opis',
    download: 'Preuzmi',
    openList: 'Otvori spisak',
    medalsTitle: 'Slike odlikovanja',
    hero:
      'Orden narodnog heroja: fotografija [Pinki, Wikimedia Commons], licenca [CC BY-SA 4.0]. Isečak i crtež ordena na ovom sajtu napravljeni su od te fotografije i objavljeni pod istom licencom.',
    heroLicense: 'https://creativecommons.org/licenses/by-sa/4.0/deed.sr-latn',
    spomenica:
      'Partizanska spomenica 1941: slika iz registra državnih znakova Svetske organizacije za intelektualnu svojinu (WIPO), [javno dobro].',
    placesTitle: 'Mesta',
    places:
      'Mesta rođenja i pogibije prepoznata su po bazi geografskih imena [GeoNames], licenca [CC BY 4.0]. Po njoj su u stablu „Saborci i zemljaci“ zajedno borci iz istog sela, kako god ga knjige pisale, a mesto koje je u knjizi u padežu („u Užicu“) ovde stoji u nominativu.',
    placesLicense: 'https://creativecommons.org/licenses/by/4.0/deed.sr-latn',
  },

  /** The month by name in running text: "8. jula 1942.", "u septembru 1943." */
  date: (day: number | undefined, month: number, year: number) =>
    day ? `${day}. ${MONTHS_GENITIVE[month - 1]} ${year}.` : `${MONTHS[month - 1]} ${year}.`,
}

export type Messages = typeof sr
