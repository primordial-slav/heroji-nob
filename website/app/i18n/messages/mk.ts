import { dateNumbers, formatNumber, plural } from '../format'
import type { WarEvent } from '../../lib/types'
import type { Messages } from './sr'

// Македонски. Written for Macedonian readers, not translated word for word: the Macedonian words for the
// war (загинати, починати, исчезнати, соборци, земјаци), the definite article and the doubled object
// ("проверете ја врската"), ordinals as Macedonian writes them ("13-та бригада", "1-ви баталјон") and dates
// without a full stop after the day ("8 јули 1942"). Names from the books stay as the books print them.
// VOICE.md, section "Македонски".

const n = (x: number) => formatNumber('mk', x)

const MONTHS = ['јануари', 'февруари', 'март', 'април', 'мај', 'јуни', 'јули', 'август', 'септември', 'октомври', 'ноември', 'декември']

/** "1-ви", "2-ри", "7-ми", "13-ти"; feminine "1-ва", "2-ра", "13-та" */
export function mkOrdinal(x: number, feminine = false): string {
  const mod100 = x % 100
  const mod10 = x % 10
  let ending = 'ти'
  if (mod100 < 11 || mod100 > 19) {
    if (mod10 === 1) ending = 'ви'
    else if (mod10 === 2) ending = 'ри'
    else if (mod10 === 7 || mod10 === 8) ending = 'ми'
  }
  return `${x}-${feminine ? ending.replace(/и$/, 'а') : ending}`
}

/** The definite form: "1-виот баталјон", "2-рата чета" */
export function mkOrdinalDefinite(x: number, feminine = false): string {
  return `${mkOrdinal(x, feminine)}${feminine ? 'та' : 'от'}`
}

const borci = (x: number) => `${n(x)} ${plural('mk', x, { one: 'борец', other: 'борци' })}`
const godini = (x: number) => plural('mk', x, { one: 'година', other: 'години' })

export const mk: Messages = {
  site: {
    name: 'Книга на борците',
    description: 'Списоци на борците од партизанските единици. Можете да пребарувате по име, а покрај секој запис е и страницата од книгата.',
  },
  nav: { label: 'Главна навигација', home: 'Почетна', units: 'Единици', gallery: 'Фотографии на борците', sources: 'Извори' },
  theme: { label: 'Изглед', light: 'Светла тема', dark: 'Темна тема', system: 'Според системот' },
  language: { label: 'Јазик' },
  footer: {
    contact: 'Контакт',
    records: 'Од самиот запис можете да пријавите грешка или да ни испратите нешто што го знаете за борецот.',
    missingAsk: 'Ако борецот го нема на сајтот,',
    missingLink: 'испратете ни што знаете за него или за неа',
    support: 'Поддршка',
    supportText: 'Сајтот е бесплатен и без реклами. Ако сакате да помогнете да остане таков,',
    supportLink: 'поддржете го на Ko-fi',
  },
  notFound: {
    title: 'Оваа страница не постои',
    text: 'Адресата можеби е стара или погрешно внесена. Побарајте го борецот по име на почетната страница.',
  },

  borci,
  found: (x: number) => `${plural('mk', x, { one: 'Најден', other: 'Најдени' })} ${borci(x)}`,

  home: {
    title: 'Пребарување борци',
    fieldLabel: 'Презиме, име или место',
    total: (x: number) => `${n(x)} ${plural('mk', x, { one: 'име', other: 'имиња' })}`,
    loadFailedTitle: 'Списоците не се вчитаа',
    loadFailedText: 'Проверете ја интернет-врската и освежете ја страницата.',
    noneTitle: (q: string) => `Нема резултати за „${q}“`,
    noneText:
      'Обидете се само со презимето, или со име и презиме без татковото име. Книгите често го пишуваат татковото име со падежна наставка, на пример „Milorada“ наместо „Milorad“.',
    doors: {
      title: 'Истражете',
      units: 'Единици',
      unitsText: 'Бригади, дивизии и одреди по годината на формирање, со списоците на нивните борци.',
      unitsCount: (x: number) => `${n(x)} ${plural('mk', x, { one: 'единица', other: 'единици' })}`,
      photos: 'Фотографии',
      photosText: 'Лица на борци од книгите на нивните единици, од znaci.org и од семејните албуми.',
      photosCount: (x: number) => `${n(x)} ${plural('mk', x, { one: 'фотографија', other: 'фотографии' })}`,
      books: 'Книги',
      booksText: 'Книгите и списоците од кои се земени имињата, со скенираните страници.',
      booksCount: (x: number) => `${n(x)} ${plural('mk', x, { one: 'извор', other: 'извори' })}`,
    },
    news: {
      title: 'Дополнувања',
      date: (d: number, m: number, y: number) => `${d}. ${m}. ${y}`,
    },
    otherUnits: 'Други единици',
    noUnit: 'Без единица',
    census: 'Попис на жртвите на војната од 1964 година',
    censusLead: 'Загинати и починати борци чија единица сè уште ја нема на сајтот, по републики и покраини.',
    /** The wartime portraits in the home page's margins */
    rails: 'Борци на фотографии од војната',
    /** The switch at the top of the right margin: it stops the drifting portraits, then starts them again */
    railsStop: 'Запри ги портретите',
    railsStart: 'Пушти ги портретите',
    bandCredit: 'На фотографијата:',
  },

  filters: {
    toggle: 'Филтри',
    active: (x: number) => `(вклучени: ${x})`,
    birthYear: 'Година на раѓање',
    range: 'Отстапување од годината на раѓање',
    exact: 'точно',
    /** In the empty year field: the year is optional */
    yearHint: 'ако ја знаете',
    /** The switch under a typed year: the year alone, or also the records whose entries print none */
    yearOnly: (from: number, to: number) => (from === to ? `Само родени ${from}` : `Само родени ${from}–${to}`),
    yearAny: 'И без година на раѓање',
    undatedLabel: 'Записи без година на раѓање',
    place: 'Место',
    placeHint: 'село или град',
    unit: 'Единица',
    allUnits: 'Сите единици',
    fate: 'Судбина',
    allFates: 'Сите',
    fates: { poginuli: 'Загинати', umrli: 'Починати', nestali: 'Исчезнати' },
    wholeWords: 'Само цели зборови',
    clear: 'Отстрани ги филтрите',
    noneTitle: (q: string) => (q ? `Нема резултати за „${q}“ со овие филтри` : 'Нема резултати со овие филтри'),
    noneText: 'Проверете ги филтрите или [отстранете ги].',
  },

  share: { search: 'Сподели го пребарувањето', copied: 'Врската е копирана', failed: 'Копирајте ја адресата на страницата' },

  results: {
    pageOf: (page: number, total: number) => `страница ${page} од ${total}`,
    searching: 'Се пребарува…',
    perPage: 'По страница',
    pages: 'Страници со резултати',
    previous: 'Претходна',
    next: 'Следна',
    noExact: 'Нема точно совпаѓање',
    similar: (x: number, more: boolean) =>
      `${more ? 'уште ' : ''}${n(x)} ${plural('mk', x, { one: 'сличен запис', other: 'слични записи' })}`,
    similarTitle: 'Слични записи',
    /** With a birth year set: the records whose entries print none, which the year leaves out */
    undated: (x: number) => `уште ${n(x)} без година на раѓање`,
    undatedIn: (x: number) => `од нив ${n(x)} без година на раѓање`,
    undatedHide: 'скриј ги',
    undatedShow: (x: number) => `Прикажи ${n(x)} без година на раѓање`,
  },

  onThisDay: {
    title: (day: number, month: number) => `Загинати, починати или исчезнати на ${day} ${MONTHS[month - 1]}`,
    loading: 'Се вчитува',
    deathTitle: 'Година и место на смртта',
    missingTitle: 'Година и место на исчезнувањето',
    death: 'Смрт:',
    missing: (female: boolean) => (female ? 'Исчезната' : 'Исчезнат'),
    age: (from: number, to: number) => (from === to ? `${to} ${godini(to)}` : `${from} или ${to} ${godini(to)}`),
    showLess: 'Прикажи помалку',
    showAll: (x: number) => `Прикажи ги сите за овој ден (${x})`,
  },

  medals: { heroj: 'Народен херој', spomenica: 'Носител на Партизанската споменица 1941' },

  life: {
    title: 'Животен пат',
    show: 'Покажи во книгата',
    source: (page: number | string) => `Од записот на стр. ${page}`,
    printedLabels: false,
    born: (woman: boolean) => (woman ? 'Родена' : 'Роден'),
    skoj: 'Член на СКОЈ',
    kpj: 'Член на КПЈ',
    party: (items: [string, string][]) =>
      items.map(([org, year]) => (({ SKOJ: 'СКОЈ', KPJ: 'КПЈ', KPH: 'КПХ', KPS: 'КПС' } as Record<string, string>)[org] ?? org) +
        (year ? ` од ${year}` : '')).join(', '),
    nob: 'Во НОБ',
    unit: (kind: string) => ({ brigade: 'Во бригадата', division: 'Во дивизијата', detachment: 'Во одредот', battalion: 'Во баталјонот', company: 'Во четата' } as Record<string, string>)[kind] ?? 'Во единицата',
    duty: 'Должност',
    moved: 'Преместен',
    ill: 'Заболел',
    left: 'Отпуштен',
    wounded: (woman: boolean) => (woman ? 'Ранета' : 'Ранет'),
    captured: (woman: boolean) => (woman ? 'Заробена' : 'Заробен'),
    exchanged: (woman: boolean) => (woman ? 'Разменета' : 'Разменет'),
    /** the steps of the war's events his unit was part of (lib/warEvents.ts) */
    igman: 'Игмански марш',
    kozara: 'Битка на Козара',
    neretva: 'Битка на Неретва',
    drvar: 'Десант на Дрвар',
    beograd: 'Ослободување на Белград',
    srem: 'Сремски фронт',
    trst: 'Борби за Трст',
    sutjeska: 'Битка на Сутјеска',
    fate: (type: string | undefined, woman: boolean) => {
      const words: Record<string, [string, string]> = {
        poginuo: ['Загинал', 'Загинала'], umro: ['Починал', 'Починала'], nestao: ['Исчезнат', 'Исчезната'],
        streljan: ['Стрелан', 'Стрелана'], ubijen: ['Убиен', 'Убиена'], zarobljen: ['Заробен', 'Заробена'],
      }
      return (words[type ?? ''] ?? ['Смрт', 'Смрт'])[woman ? 1 : 0]
    },
    day: (d: number, m: number) => dateNumbers(d, m),
    month: (m: number) => MONTHS[m - 1],
    sameDay: (x: number) => `истиот ден уште ${n(x)}`,
    sameDayShort: 'истиот ден',
    undated: 'датумот не е наведен',
    afterWar: 'по војната',
  },

  record: {
    close: 'Затвори',
    photo: 'Фотографија:',
    openPhoto: 'Отвори ја фотографијата',
    closePhoto: 'Затвори ја фотографијата',
    /** Where a photograph comes from: "znaci.org, br. 13283", "znaci.org, knjiga o jedinici" */
    photoCredit: (credit: string) => credit.replace(', br. ', ', бр. ').replace(', knjiga o jedinici', ', книга за единицата'),
    photoUnknown: 'Фотографијата на овој борец не е позната',
    entries: 'Записи во книгите',
    page: (p: number | string) => `стр. ${p}`,
    nameInBook: 'Името во книгата:',
    moreEntries: (count: number) =>
      count === 1 ? 'Уште еден запис во друга книга' : `Уште ${n(count)} ${plural('mk', count, { one: 'запис', other: 'записи' })} во други книги`,
    showPage: 'Прикажи ја страницата во книгата',
    references: 'Референци',
    book: 'Книга',
    loadingPage: 'Се вчитува страницата…',
    steps: 'Соседни записи во списокот',
    stepsFound: 'Соседни резултати од пребарувањето',
    wholePage: 'Целата страница од изворот',
    wholeEntry: 'Целиот запис',
    stepOf: (at: number, total: number) => `${n(at)} од ${n(total)}`,
    previous: 'Претходен',
    next: 'Следен',
    fields: {
      father: 'Татко',
      mother: 'Мајка',
      ethnicity: 'Националност',
      duty: 'Должност',
      units: 'Единици',
      occupation: 'Занимање',
      party: 'Партија',
    },
    or: 'или',
    fromFamily: 'Исправено според податоците на семејството',
    /** The card's dot after the name, a family having added to it (the user's choice of 2026-11-23): its tooltip */
    familyDot: 'Дополнето со податоци од семејството',
    /** The Igman march: "Како припадник на 2-рата чета од 1-виот баталјон, учествувал во Игманскиот марш на 27 и 28 јануари 1942." */
    igman: (e: WarEvent, woman: boolean) => {
      const where = e.c && e.b ? `${mkOrdinalDefinite(e.c, true)} чета од ${mkOrdinalDefinite(e.b)} баталјон`
        : e.s === 'bstab' && e.b ? `штабот на ${mkOrdinalDefinite(e.b)} баталјон` : e.s === 'bsanitet' && e.b ? `санитетот на ${mkOrdinalDefinite(e.b)} баталјон`
        : e.s === 'posavska' ? 'Посавската чета од 6-тиот баталјон' : e.s === 'stab' ? 'штабот на бригадата'
        : e.s === 'sanitet' ? 'санитетот на бригадата' : e.s === 'odeljenje' ? 'санитетското одделение на бригадата'
        : e.s === 'hirurska' ? 'хируршката екипа на бригадата' : ''
      const did = `${e.sure ? '' : 'најверојатно '}${woman ? 'учествувала' : 'учествувал'} во Игманскиот марш на 27 и 28 јануари 1942.`
      return where ? `Како ${woman ? 'припадничка' : 'припадник'} на ${where}, ${did}` : `${woman ? 'Учествувала' : 'Учествувал'} во Игманскиот марш на 27 и 28 јануари 1942.`
    },
    /** The battle of the Sutjeska: everyone Borci Sutjeske lists */
    neretva: (woman: boolean) => `${woman ? 'Учествувала' : 'Учествувал'} во битката на Неретва во февруари и март 1943.`,
    kozara: (woman: boolean) => `${woman ? 'Учествувала' : 'Учествувал'} во битката на Козара во јуни и јули 1942.`,
    drvar: (woman: boolean) => `За време на германскиот десант на 25 мај 1944 ${woman ? 'била' : 'бил'} во Дрвар.`,
    beograd: (woman: boolean) => `${woman ? 'Учествувала' : 'Учествувал'} во ослободувањето на Белград во октомври 1944.`,
    srem: (woman: boolean) => `Се ${woman ? 'борела' : 'борел'} на Сремскиот фронт 1944–1945.`,
    trst: (woman: boolean) => `${woman ? 'Учествувала' : 'Учествувал'} во борбите за Трст во април и мај 1945.`,
    sutjeska: (woman: boolean) => `${woman ? 'Учествувала' : 'Учествувал'} во битката на Сутјеска во мај и јуни 1943.`,
    sutjeskaChild: (e: WarEvent, woman: boolean) => {
      const where = { brigada: 'бригадата', bolnica: 'Централната болница', stab: 'Врховниот штаб' }[e.child ?? 'brigada']
      return `Како дете ${woman ? 'била' : 'бил'} со ${where} во битката на Сутјеска во мај и јуни 1943.`
    },
    citation: (name: string, where: string, page: number | null, id: string) =>
      `${name}. ${where}${page != null ? `, стр. ${page}` : ''}. Книга на борците, запис ${id}.`,
  },

  actions: {
    share: 'Сподели го записот',
    card: 'Спомен-картичка',
    cite: 'Цитирај',
    linkCopied: 'Врската е копирана.',
    link: 'Врска до записот',
    copy: 'Копирај',
    copied: 'Копирано',
  },

  report: {
    open: 'Забележавте грешка во овој запис? Пријавете ја',
    label: 'Што не е точно?',
    hint: 'На пример: во книгата презимето е Adžić, а тука пишува Adzić.',
    send: 'Испрати пријава',
    cancel: 'Откажи',
    sending: 'Се испраќа…',
    sent: 'Ви благодариме, пријавата е испратена. Ќе го провериме записот во книгата.',
    failed: 'Пријавата не е испратена. Проверете ја интернет-врската и [обидете се повторно].',
    email: 'Ваша е-пошта',
    optional: '(не е задолжително)',
    emailHint: 'Адресата ни треба само за да ви се заблагодариме и да ви одговориме. Нема да ја објавиме ниту да ја дадеме на никого и нема да ви праќаме несакани пораки.',
    mayReply: 'Може да ми одговорите на оваа адреса',
    willReply: 'Ќе ви се јавиме на адресата што ја оставивте.',
  },

  know: {

    /** the form says what is missing when sent incomplete, and gives the address when it can't reach us (2026-11-23) */

    required: '(задолжително)',

    needName: 'Внесете го вашето име и презиме.',

    needStory: 'Напишете што знаете за борецот или додајте фотографија.',

    fallback: (address: string) => `Ако и понатаму не оди, испратете го истото по е-пошта на ${address}.`,

    openMail: 'Отвори е-пошта со овој текст',
    prompt: 'Имате фотографија или знаете нешто за овој борец?',
    open: 'Знам нешто за овој борец',
    title: 'Знам нешто за овој борец',
    relation: 'Која е вашата врска со борецот?',
    relationHint: 'На пример: внука, син, роднина, сосед',
    story: 'Што знаете за овој борец',
    storyHint: 'Што се памети во семејството, каде е гробот, што било по војната или што не е точно во записот.',
    photo: 'Фотографија',
    optional: '(не е задолжително)',
    choosePhoto: 'Изберете фотографија',
    chooseOther: 'Изберете друга',
    remove: 'Отстрани',
    notImage: 'Може да испратите само фотографии (JPG или PNG) и документи (PDF).',
    files: 'Фотографии и документи',
    filesHint: (n: number) => `Фотографии од борецот и од неговите документи (воена книшка, решенија, писма), фотографирани со телефон или скенирани; може и PDF. До ${n} датотеки.`,
    chooseFiles: 'Изберете датотеки',
    addMore: 'Додајте уште',
    tooMany: (n: number) => `Најмногу ${n} датотеки.`,
    fileTooLarge: (name: string) => `Датотеката ${name} е преголема. Испратете помала (до 9 MB).`,
    filesLost: (names: string) => `Овие датотеки не стигнаа: ${names}.`,
    sendAgain: 'Испрати ги повторно',
    sendingFile: (n: number, of: number) => `Се испраќа датотека ${n} од ${of}…`,
    name: 'Вашето име и презиме',
    email: 'Е-пошта',
    emailHint: 'Е-поштата ни треба само за да ви одговориме: ако ја оставите, ќе ви се јавиме кога картичката на борецот ќе биде дополнета. Нема да ја објавиме ниту да ја дадеме на никого и нема да ви праќаме несакани пораки.',
    consentTitle: 'Што смееме да објавиме',
    consentHint: 'Прашуваме одделно за две работи: за содржината и за вашето име. Без првата дозвола не објавуваме ништо од испратеното; можеме само да ги поправиме податоците на картичката (година, место). Без втората објавуваме без потпис.',
    consent: 'Објава на содржината: текстот и фотографиите што ги испраќам смеат да се објават на картичката на овој борец.',
    consentName: 'Објава на името: покрај објавата смее да пишува кој го испратил, со првата буква од името, презимето и сродството (на пр. „М. Петровска, внука“).',
    error: 'Пораката не е испратена. Проверете ја интернет-врската и обидете се повторно.',
    send: 'Испрати',
    sending: 'Се испраќа…',
    cancel: 'Откажи',
    thanks: 'Ви благодариме. Ќе го прегледаме она што го испративте.',
    willReply: 'Ако нешто не е јасно, ќе ви се јавиме.',
    photoLost: 'Фотографијата не пристигна поради прекин на врската; ве молиме, испратете ја уште еднаш.',
  },

  /** A fighter not on the site: the form under an empty search and under the results (MissingSoldierForm) */
  missing: {
    /** the form says what is missing when sent incomplete, and gives the address when it can't reach us (2026-11-23) */
    required: '(задолжително)',
    needName: 'Внесете го вашето име и презиме.',
    needSoldier: 'Внесете го името и презимето на борецот.',
    needSomething: 'Додајте барем нешто за борецот: што знаете, единицата, местото на раѓање или фотографија.',
    fallback: (address: string) => `Ако и понатаму не оди, испратете го истото по е-пошта на ${address}.`,
    openMail: 'Отвори е-пошта со овој текст',
    prompt: 'Борецот го нема во книгите на сајтот? Испратете ни што знаете за него или за неа.',
    ask: 'Не го наоѓате својот борец?',
    askLink: 'Испратете ни што знаете за него или за неа',
    open: 'Испратете податоци за борецот',
    title: 'Борец што го нема на сајтот',
    intro: 'Напишете што знаете и додајте фотографии и документи. Ништо не се објавува автоматски: борецот го додаваме самите, откако ќе провериме што сте испратиле.',
    soldier: 'Име и презиме на борецот',
    father: 'Татково име',
    born: 'Година на раѓање',
    bornHint: 'на пр. 1921',
    birthplace: 'Место на раѓање',
    unit: 'Единица',
    unitHint: 'бригада, одред или баталјон, ако знаете',
    fate: 'Судбина',
    fates: { unknown: 'Не знам', fell: 'Загинал или загинала', died: 'Починал или починала во војната', missing: 'Исчезнат или исчезната', survived: 'Ја преживеал или преживеала војната' },
    story: 'Што знаете за него или за неа',
    storyHint: 'Што памети семејството: единицата и соборците, местото на загинување или животот по војната.',
    files: 'Фотографии и документи',
    filesHint: (n: number) => `Фотографии и документи (воена книшка, решенија, писма), фотографирани со телефон или скенирани. До ${n} датотеки.`,
    chooseFiles: 'Изберете датотеки',
    addMore: 'Додајте уште',
    remove: 'Отстрани',
    notImage: 'Може да испратите само фотографии и снимки од документи (JPG или PNG).',
    tooMany: (n: number) => `Најмногу ${n} датотеки.`,
    tooLarge: (name: string) => `Датотеката ${name} е преголема. Испратете помала (до 9 MB).`,
    name: 'Вашето име и презиме',
    relation: 'Во какво сродство сте?',
    relationHint: 'на пр. внука, син, роднина',
    email: 'Е-пошта',
    optional: '(не е задолжително)',
    emailHint: 'Е-поштата ни треба само за да ви одговориме: ако ја оставите, ќе ви се јавиме кога картичката на борецот ќе биде дополнета. Нема да ја објавиме ниту да ја дадеме на никого и нема да ви праќаме несакани пораки.',
    consentTitle: 'Што смееме да објавиме',
    consentHint: 'Прашуваме одделно за две работи: за содржината и за вашето име. Без првата дозвола не ги објавуваме ни фотографиите ни вашата приказна, а борецот го додаваме само со податоците за него (раѓање, единици, судбина). Без втората објавуваме без потпис.',
    consent: 'Објава на содржината: она што го пишувам и фотографиите што ги испраќам смеат да се објават на сајтот.',
    consentName: 'Објава на името: покрај објавата смее да пишува кој го испратил, со првата буква од името, презимето и сродството (на пр. „М. Петровска, внука“).',
    error: 'Пораката не е испратена. Проверете ја интернет-врската и обидете се повторно.',
    send: 'Испрати',
    sending: 'Се испраќа…',
    cancel: 'Откажи',
    thanks: 'Ви благодариме. Ќе го прегледаме она што го испративте.',
    willReply: 'Ако нешто не е јасно, ќе ви се јавиме.',
    filesLost: (names: string) => `Овие датотеки не стигнаа: ${names}.`,
    sendAgain: 'Испрати ги повторно',
    sendingFile: (n: number, of: number) => `Се испраќа датотека ${n} од ${of}…`,
  },

  family: {
    title: 'Од семејството',
    titleFacebook: 'Од Facebook страница',
    titleVisitor: 'Од посетители',
    titleMixed: 'Од семејството и посетители',
    wikipedia: 'Статија на Википедија',
    video: 'Видео',
    sent: (year: number, month?: number) => (month ? `${MONTHS[month - 1]} ${year}` : `${year}`),
    /** A family's photos and documents (components/FamilyStory.tsx) */
    kind: { photo: 'фотографија', document: 'документ' },
    pages: (n: number) => `${n} стр.`,
    page: (page: number, of: number) => `страница ${page} од ${of}`,
    transcript: 'Препис',
    previous: 'Претходна',
    next: 'Следна',
    close: 'Затвори',
    open: (what: string) => `Отвори: ${what}`,
  },

  kin: {
    label: 'Соборци и земјаци',
    comrades: 'Соборци',
    neighbours: 'Земјаци',
    unit: 'Единица',
    birthplace: 'Место на раѓање',
    sameDay: 'Загинати истиот ден',
    samePlaceTag: 'исто место',
    sameDayTag: 'ист ден',
    thisRecord: 'овој запис',
    more: (x: number) => `уште ${n(x)}`,
    count: (x: number) => n(x),
    day: (d: number, m: number, y: number) => dateNumbers(d, m, y),
    battalion: (x: number) => `${mkOrdinal(x)} баталјон`,
    company: (x: number) => `${mkOrdinal(x, true)} чета`,
    platoon: (x: number) => `${mkOrdinal(x)} вод`,
    squad: (x: number) => `${mkOrdinal(x, true)} десетина`,
    staff: 'единици при штабот',
    noBattalion: 'баталјонот не е наведен',
  },

  viewer: {
    failed: 'Страницата од книгата моментално не може да се прикаже.',
    previous: 'Претходна страница',
    next: 'Следна страница',
    page: (p: number, total: number | null) => `стр. ${p}${total ? ` / ${total}` : ''}`,
    back: 'Назад кон записот',
    zoomOut: 'Намали',
    zoomIn: 'Зголеми',
    wholeBook: 'Целата книга е меѓу изворите',
  },

  crop: {
    failed: 'Исечокот од книгата не може да се прикаже.',
    loading: 'Се вчитува исечокот од книгата',
    alt: 'Записот како што е отпечатен во книгата',
  },

  card: {
    title: 'Спомен-картичка',
    description: 'Запис за борец од книгата, подготвен за печатење.',
    loading: 'Се вчитува записот…',
    missingTitle: 'Овој запис не постои',
    missingText: 'Врската можеби е нецелосна. Побарајте го борецот на почетната страница.',
    failedTitle: 'Записот не се вчита',
    failedText: 'Проверете ја интернет-врската и освежете ја страницата.',
    back: 'Назад кон записот',
    print: 'Отпечати или зачувај како PDF',
    preparing: 'Се подготвува исечокот од книгата…',
    entry: 'Запис во книгата',
    webText: 'текст објавен на znaci.org',
    museumText: 'попис на веб-страницата на Музејот на жртвите на геноцидот',
  },

  unit: {
    notFound: 'Единицата не е пронајдена',
    backHome: 'Назад на почетната страница',
    allUnits: 'Сите единици',
    search: 'Пребарување во оваа единица',
    placeholder: 'Презиме, име или место',
    loadFailedTitle: 'Списокот не се вчита',
    loadFailedText: 'Проверете ја интернет-врската и освежете ја страницата.',
    noneTitle: (q: string) => `Нема резултати за „${q}“ во оваа единица`,
    noneText: 'Обидете се само со презимето или пребарајте ги сите единици на [почетната страница].',
    faces: 'Фотографии на борците',
    allFaces: (x: number) => `Прикажи ги сите (${n(x)})`,
    fewerFaces: 'Прикажи помалку',
    books: 'Од каде е списокот',
    letters: 'Презимиња по буква',
    everyone: 'Сите',
  },

  igmanPage: {
    title: 'Игмански марш',
    description: 'Борците на Првата пролетерска бригада што ноќта меѓу 27 и 28 јануари 1942 го преминаа Игман, по баталјони.',
    link: 'Игмански марш: список на борците што го преминаа Игман',
    lead: 'Ноќта меѓу 27 и 28 јануари 1942 бригадата тргна од Грабљива Њива и преку Сараевското поле, пругата и мостот на Босна кај Рељево го премина Игман до Пресјеница: 19 часа одење, на мраз од околу 30 степени под нулата. Во колоната беа 1-виот баталјон во претходница, 2-риот баталјон, 5-тиот баталјон и санитетот, а 3-тиот баталјон во заштитница, со штабот на бригадата. Мразот исфрли од строј 158 борци; шестмина измрзнати починаа по маршот, најмногу од тетанус во болницата во Фоча.',
    how: 'Како е составен списокот: борците што на 21 декември 1941 стоеја во строј во Рудо во тие баталјони, без 3-тата чета на 2-риот баталјон и Ужичката чета на 5-тиот баталјон (беа со Врховниот штаб на Јахорина, како и 4-тиот и 6-тиот баталјон), и без оние што загинаа пред маршот, на Пјеновац и на Бијеле Воде. Посавската чета на 6-тиот баталјон беше со 5-тиот баталјон на Пјеновац; книгата не ја споменува во колоната, но нејзиниот борец Аврам Пијаде почина во Фоча по маршот, па нејзините борци се посебно. Кој дошол во бригадата по Рудо, или до маршот бил ранет или упатен на друго место, стројот не кажува, затоа списокот е приближен; од подоцнежните тука се само оние чиј запис го споменува маршот. Извор: Miloš Vuksanović, Prva proleterska brigada (1981), поглавјата „Igmanski marš“ и „Liječenje promrzlih Igmanaca“, и списокот на борците на бригадата.',
    show: 'Прикажи',
    filters: {
      svi: 'Сите', mars: 'Записот го споменува маршот', umrli: 'Починати по маршот', rat: 'Загинати или починати подоцна во војната',
      ziv: 'Ја преживеале војната',
    },
    groups: {
      stab: 'Штабот и санитетот на бригадата', 1: '1-ви баталјон (претходница)', 2: '2-ри баталјон, без 3-тата чета',
      5: '5-ти баталјон, без Ужичката чета', 3: '3-ти баталјон (заштитница)',
      posavska: 'Посавската чета на 6-тиот баталјон, со 5-тиот баталјон', kasnije: 'Дошле по Рудо',
    },
  },

  unitsPage: {
    title: 'Единици',
    description: 'Сите единици на сајтот по годината на формирање: бригади, дивизии и одреди, секоја со списокот на своите борци.',
    lead: (x: number) =>
      `${n(x)} ${plural('mk', x, { one: 'единица', other: 'единици' })} по годината на формирање, секоја со списокот на своите борци.`,
    years: 'Година на формирање',
    allYears: 'Сите',
    find: 'Име на единицата',
    partOf: 'Во составот на',
    none: (q: string) => `Ниту една единица не одговара на „${q}“`,
    noneText: 'Обидете се со дел од името: број, место или име, на пример „личка“ или „13.“.',
    kinds: 'Вид на единица',
    kind: { brigada: 'Бригади', divizija: 'Дивизии', odred: 'Одреди', ostalo: 'Други' },
    lands: 'Република',
    land: {
      bih: 'Босна и Херцеговина', 'crna-gora': 'Црна Гора', hrvatska: 'Хрватска', makedonija: 'Македонија',
      slovenija: 'Словенија', srbija: 'Србија',
    },
    noneChosen: 'Ниту една единица не одговара на овој избор',
    noneChosenText: 'Отстранете некој филтер или изберете друга година.',
  },
  gallery: {
    title: 'Фотографии на борците',
    description: 'Фотографии на борците: лица од книгите на единиците и од фотогалеријата на znaci.org.',
    label: (x: number) => `Фотографии на борците (${n(x)})`,
  },

  sources: {
    metaTitle: 'Извори',
    metaDescription: 'Книгите од кои се земени списоците на борците, со скен од секоја книга.',
    title: 'Изворни документи',
    intro:
      'Податоците за борците се собрани од монографиите на бригадите и од списоците на борци што ги објавил Воено-историскиот институт во Белград. Тука можете да ги прегледате и да ги преземете оригиналните документи во PDF.',
    openPdf: 'Отвори PDF',
    fullDescription: 'Целиот опис',
    download: 'Преземи',
    openList: 'Отвори го списокот',
    medalsTitle: 'Слики од одликувањата',
    hero:
      'Орден на народен херој: фотографија [Pinki, Wikimedia Commons], лиценца [CC BY-SA 4.0]. Исечокот и цртежот на орденот на оваа страница се направени од таа фотографија и се објавени под истата лиценца.',
    heroLicense: 'https://creativecommons.org/licenses/by-sa/4.0/deed.mk',
    spomenica:
      'Партизанска споменица 1941: слика од регистарот на државни знаци на Светската организација за интелектуална сопственост (WIPO), [јавен домен].',
    placesTitle: 'Места',
    places:
      'Местата на раѓање и загинување ги препознавме со помош на базата на географски имиња [GeoNames], лиценца [CC BY 4.0]. Затоа во стеблото „Соборци и земјаци“ борците од исто село се заедно, како и да го пишуваат книгите, а местото што книгата го наведува во падеж („u Užicu“) тука е во основна форма.',
    placesLicense: 'https://creativecommons.org/licenses/by/4.0/deed.mk',
  },

  date: (day: number | undefined, month: number, year: number) =>
    day ? `${day} ${MONTHS[month - 1]} ${year}` : `${MONTHS[month - 1]} ${year}`,
}
