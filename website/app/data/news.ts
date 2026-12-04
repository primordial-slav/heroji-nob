import type { Lang } from '@/app/i18n/config'
import { toCyrillic } from '@/app/i18n/cyrillic'

// "Šta je novo" on the home page: the site's recent changes, newest first. A big one has a title and a sentence or
// two; a small one is one line. Changes of a few days may stand as one. Each text in Serbo-Croatian (Latin; the
// Cyrillic is made from it), Slovene, Macedonian and English, written as VOICE.md says: plain, short, no pathos.

type Text = Record<'sr' | 'sl' | 'mk' | 'en', string>

export interface NewsItem {
  date: string // YYYY-MM-DD
  title?: Text // the big ones
  text: Text
}

export const NEWS: NewsItem[] = [
  {
    date: '2026-12-04',
    title: {
      sr: 'Osam novih knjiga',
      sl: 'Osem novih knjig',
      mk: 'Осум нови книги',
      en: 'Eight new books',
    },
    text: {
      sr: 'Dodali smo osam knjiga o krajevima i selima, među njima hroniku Ćuprije i spisak pohorskih partizana iz 1943, sa oko 1.500 boraca i aktivista. Oko 700 njih već je bilo na sajtu, pa sada u njihovom zapisu stoji još jedna knjiga. Ostali su novi i nalaze se među Borcima drugih jedinica, a one iz pet najnovijih knjiga dodaćemo ovih dana.',
      sl: 'Na stran smo dodali osem knjig o krajih in vaseh, med njimi kroniko Ćuprije in seznam pohorskih partizanov iz leta 1943, v katerih je okoli 1.500 borcev in aktivistov. Okoli 700 jih je že bilo na strani, zato imajo zdaj v zapisu še eno knjigo. Ostali so novi in jih najdete med Borci drugih enot, tiste iz petih najnovejših knjig pa bomo dodali v prihodnjih dneh.',
      mk: 'Додадовме осум книги за краевите и селата, меѓу нив хрониката на Ќуприја и списокот на похорските партизани од 1943 година, во кои има околу 1.500 борци и активисти. Околу 700 од нив веќе беа на сајтот, па сега во нивниот запис има уште една книга. Останатите се нови и ќе ги најдете меѓу Борците од други единици, а оние од петте најнови книги ќе ги додадеме во наредните денови.',
      en: 'We have added eight books on regions and villages, among them the chronicle of Ćuprija and the 1943 roll of the Pohorje Partisans, with some 1,500 fighters and activists. About 700 of them were already on the site, so their records now show one more book. The rest are new; you will find them under Fighters of other units, and those from the five most recent books will follow in the coming days.',
    },
  },
  {
    date: '2026-12-04',
    title: {
      sr: 'Nove fotografije boraca',
      sl: 'Nove fotografije borcev',
      mk: 'Нови фотографии на борците',
      en: 'New photographs of Partisans',
    },
    text: {
      sr: 'Uz zapise 82 poginula borca sada stoje njihove fotografije iz hronike Ćuprije i knjige o Prijevoru kod Herceg-Novog. Oko 90 fotografija koje su nam poslale porodice sada se vide i na početnoj strani i na stranici „Fotografije boraca”, i kad nisu snimljene u ratu.',
      sl: 'Pri zapisih 82 padlih borcev so zdaj njihove fotografije iz kronike Ćuprije in knjige o Prijevoru pri Herceg Novem. Okoli 90 fotografij, ki so nam jih poslale družine, je zdaj tudi na naslovni strani in na strani »Fotografije borcev«, tudi kadar niso nastale med vojno.',
      mk: 'Покрај записите на 82 загинати борци сега стојат нивните фотографии од хрониката на Ќуприја и од книгата за Пријевор кај Херцег Нови. Околу 90 фотографии што ни ги испратија семејствата сега се гледаат и на почетната страница и на страницата „Фотографии на борците“, и кога не се снимени во војната.',
      en: 'The records of 82 fallen Partisans now show their photographs from the chronicle of Ćuprija and the book on Prijevor near Herceg Novi. About 90 photographs sent to us by families now also appear on the home page and on the Partisans’ photographs page, including those not taken during the war.',
    },
  },
  {
    date: '2026-12-04',
    title: {
      sr: 'Slova koja je skeniranje izgubilo',
      sl: 'Črke, ki so se pri skeniranju izgubile',
      mk: 'Букви што се изгубија при скенирањето',
      en: 'Letters the scanning lost',
    },
    text: {
      sr: 'Kod oko 5.000 boraca ispravili smo slova koja je skeniranje izgubilo ili pomešalo. Imena sela i gradova u zapisima, mestima rođenja i pogibije sada imaju svoja č, ć, š, ž i đ, a reči koje su bile spojene ili iskrivljene čitaju se kako treba.',
      sl: 'Pri okoli 5.000 borcih smo popravili črke, ki so se pri skeniranju izgubile ali pomešale. Imena vasi in mest v zapisih ter v krajih rojstva in smrti imajo zdaj svoje č, ć, š, ž in đ, besede, ki so bile zlepljene ali popačene, pa se berejo pravilno.',
      mk: 'Кај околу 5.000 борци ги поправивме буквите што се изгубија или се измешаа при скенирањето. Имињата на селата и градовите во записите и во местата на раѓање и смрт сега ги имаат своите č, ć, š, ž и đ, а зборовите што беа споени или искривени сега се читаат правилно.',
      en: 'For about 5,000 fighters we have restored letters the scanning lost or mixed up. The names of villages and towns in the entries, and in the places of birth and death, now have their č, ć, š, ž and đ, and words that had run together or been garbled now read properly.',
    },
  },
  {
    date: '2026-12-04',
    text: {
      sr: 'Spisak Četvrte srpske brigade pročitali smo ponovo, od prve do poslednje strane, i ispravili oko 1.100 zapisa koje je skeniranje pokvarilo.',
      sl: 'Seznam Četrte srbske brigade smo znova pregledali od prve do zadnje strani in popravili okoli 1.100 zapisov, ki so se pri skeniranju popačili.',
      mk: 'Списокот на Четвртата српска бригада повторно го прегледавме од првата до последната страница и поправивме околу 1.100 записи што беа искривени при скенирањето.',
      en: 'We have read the roll of the 4th Serbian Brigade again, from the first page to the last, and corrected about 1,100 entries the scanning had spoiled.',
    },
  },
  {
    date: '2026-11-23',
    title: {
      sr: 'Ispravke po vašim prijavama',
      sl: 'Popravki po vaših prijavah',
      mk: 'Поправки според вашите пријави',
      en: 'Corrections from your reports',
    },
    text: {
      sr: 'Po vašim prijavama ispravili smo zapise oko 90 boraca: mesta rođenja, imena očeva i prezimena koja je skeniranje pokvarilo. Spojili smo i zapise boraca za koje ste nam javili da se nalaze u više knjiga. Iste greške u imenima sela i ljudi našli smo kod još oko 170 boraca i ispravili ih. Ono što nam je javila porodica označeno je na kartici malom kućicom.',
      sl: 'Po vaših prijavah smo popravili zapise okoli 90 borcev: kraje rojstva, očetova imena in priimke, ki so se pri skeniranju popačili. Združili smo tudi zapise borcev, za katere ste nam sporočili, da so v več knjigah. Enake napake v imenih vasi in ljudi smo našli še pri okoli 170 borcih in jih popravili. Kar nam je sporočila družina, je na kartici označeno z majhno hišico.',
      mk: 'Според вашите пријави ги поправивме записите на околу 90 борци: места на раѓање, имиња на татковци и презимиња што беа искривени при скенирањето. Ги споивме и записите на борците за кои ни јавивте дека ги има во повеќе книги. Истите грешки во имињата на селата и луѓето ги најдовме и кај уште околу 170 борци и ги поправивме. Она што ни го јави семејството е означено на картичката со мала куќичка.',
      en: 'Following your reports, we have corrected the records of about 90 fighters: places of birth, fathers’ names and surnames that the scanning had spoiled. We have also joined the records of fighters you told us appear in more than one book. We found the same mistakes in the names of villages and people for about 170 more fighters and corrected them too. What a family has told us is marked on the card with a small house.',
    },
  },
  {
    date: '2026-11-23',
    text: {
      sr: 'Kod oko 7.000 boraca popis poginulih iz 1964. daje drugačiju godinu rođenja od knjige, pa su sada na kartici obe. Ako knjiga ima tačan datum rođenja ili je godinu javila porodica, druga godina se ne navodi.',
      sl: 'Pri okoli 7.000 borcih navaja popis padlih iz leta 1964 drugačno leto rojstva kot knjiga, zato sta zdaj na kartici obe letnici. Če knjiga navaja točen datum rojstva ali je letnico sporočila družina, druge letnice ne navajamo.',
      mk: 'Кај околу 7.000 борци пописот на загинатите од 1964 година дава поинаква година на раѓање од книгата, па сега на картичката стојат двете. Ако книгата го дава точниот датум на раѓање или годината ја јавило семејството, другата година не се наведува.',
      en: 'For about 7,000 fighters, the 1964 census of the fallen gives a different year of birth from the book, so both years now show on the card. Where the book gives the exact date of birth, or the family has told us the year, the other year is left out.',
    },
  },
  {
    date: '2026-11-23',
    text: {
      sr: 'U spiskovima slovenačkih jedinica neki borci su upisani dva ili više puta: u više bataljona, ili i među živima i među poginulima. Spojili smo oko 130 takvih zapisa, pa sada svaki od tih boraca ima jednu karticu sa svime što spiskovi o njemu kažu.',
      sl: 'V seznamih slovenskih enot so nekateri borci vpisani dvakrat ali večkrat: v več bataljonih ali med živimi in med padlimi. Združili smo okoli 130 takih zapisov, zato ima zdaj vsak od teh borcev eno kartico z vsem, kar seznami pišejo o njem.',
      mk: 'Во списоците на словенечките единици некои борци се запишани двапати или повеќе пати: во повеќе баталјони или и меѓу живите и меѓу загинатите. Споивме околу 130 такви записи, па сега секој од тие борци има една картичка со сè што списоците пишуваат за него.',
      en: 'In the rolls of the Slovene units, some fighters are entered twice or more: in several battalions, or among both the living and the fallen. We have joined about 130 such records, so each of these fighters now has one card with everything the rolls say about him.',
    },
  },
  {
    date: '2026-11-19',
    title: {
      sr: 'Porodice mogu da pošalju šta znaju o borcu',
      sl: 'Svojci lahko pošljejo, kar vedo o borcu',
      mk: 'Семејствата можат да испратат што знаат за борецот',
      en: 'Families can send what they know about a fighter',
    },
    text: {
      sr: 'Sa kartice borca, preko „Znam ovog borca”, možete poslati priču, fotografije i dokumente. Za borca kojeg nema ni u jednoj knjizi na sajtu služi obrazac ispod pretrage. Desetak kartica već ima beleške porodica, a neke i album fotografija i dokumenata.',
      sl: 'Na kartici borca lahko prek gumba »Vem kaj o tem borcu« pošljete zgodbo, fotografije in dokumente. Za borca, ki ga ni v nobeni knjigi na strani, je pod iskalnikom obrazec. Okoli deset kartic že ima zapise družin, nekatere tudi album fotografij in dokumentov.',
      mk: 'Од картичката на борецот, преку „Знам нешто за овој борец“, можете да испратите приказна, фотографии и документи. За борец што го нема во ниту една книга на сајтот, под пребарувањето има образец. Десетина картички веќе имаат белешки од семејствата, а некои и албум со фотографии и документи.',
      en: 'From a fighter’s card, under “I know about this Partisan”, you can send a story, photographs and documents. For a fighter who is in none of the books here, there is a form below the search. About ten cards already carry notes from families, and some an album of photographs and documents.',
    },
  },
  {
    date: '2026-11-19',
    title: {
      sr: 'Godina rođenja u pretrazi',
      sl: 'Leto rojstva pri iskanju',
      mk: 'Година на раѓање во пребарувањето',
      en: 'Year of birth in the search',
    },
    text: {
      sr: 'Upišite godinu rođenja ako je znate. Zapisi bez godine ostaju u rezultatima, iza onih s godinom, a jednim dugmetom ih sklanjate.',
      sl: 'Vpišite leto rojstva, če ga poznate. Zapisi brez letnice ostanejo med zadetki, za tistimi z letnico, z enim gumbom pa jih skrijete.',
      mk: 'Внесете ја годината на раѓање ако ја знаете. Записите без година остануваат во резултатите, по оние со година, а со едно копче ги тргате.',
      en: 'Enter the year of birth if you know it. Records without a year stay in the results, after those with one, and a single button hides them.',
    },
  },
  {
    date: '2026-11-19',
    text: {
      sr: 'U popisu poginulih iz 1964. ispravili smo opštinu kod 6.734 zapisa, po prijavi jednog čitaoca: selo Bogorojca je u opštini Gevgelija, a ne Demir Hisar.',
      sl: 'V popisu padlih iz leta 1964 smo po prijavi bralca popravili občino pri 6.734 zapisih: vas Bogorodica je v občini Gevgelija, ne Demir Hisar.',
      mk: 'Во пописот на загинатите од 1964 година ја поправивме општината кај 6.734 записи, по пријава од еден читател: селото Богородица е во општина Гевгелија, а не во Демир Хисар.',
      en: 'In the 1964 census of the fallen we have corrected the municipality of 6,734 entries, after a reader’s report: the village of Bogorodica is in Gevgelija, not Demir Hisar.',
    },
  },
  {
    date: '2026-11-19',
    text: {
      sr: 'Tekst sajta na slovenačkom i makedonskom smo pročitali ponovo i ispravili oko 140 rečenica koje su zvučale kao prevod.',
      sl: 'Besedilo strani v slovenščini smo znova pregledali in popravili okoli 140 stavkov, ki so zveneli kot prevod.',
      mk: 'Текстот на сајтот на македонски повторно го прегледавме и поправивме околу 140 реченици што звучеа како превод.',
      en: 'We have read the site’s Slovene and Macedonian text again and corrected about 140 sentences that read like a translation.',
    },
  },
  {
    date: '2026-11-05',
    text: {
      sr: 'Borac koji je bio u više jedinica sada u zapisu ima red za svaku, s bataljonom i dužnošću. Zapisi iz knjiga stoje na jednom mestu, a duži se otvaraju u celini.',
      sl: 'Borec, ki je bil v več enotah, ima zdaj v zapisu vrstico za vsako, z bataljonom in dolžnostjo. Zapisi iz knjig so zdaj zbrani na enem mestu, daljše pa lahko odprete v celoti.',
      mk: 'Борец што бил во повеќе единици сега во записот има ред за секоја, со баталјонот и должноста. Записите од книгите сега се на едно место, а подолгите можете да ги отворите во целост.',
      en: 'A fighter who served in several units now has a line for each in his record, with his battalion and duty. Entries from the books stand in one place, and longer ones open in full.',
    },
  },
  {
    date: '2026-11-05',
    text: {
      sr: 'U spisku Treće vojvođanske brigade ispravili smo oko 250 imena koja je skeniranje pokvarilo. Neki od tih boraca sada uz svoj zapis imaju i zapis iz popisa poginulih ili druge knjige.',
      sl: 'V seznamu Tretje vojvodinske brigade smo popravili okoli 250 imen, ki so se pri skeniranju popačila. Zato smo nekatere od teh borcev zdaj našli tudi v popisu padlih ali v drugi knjigi.',
      mk: 'Во списокот на Третата војводинска бригада поправивме околу 250 имиња што беа искривени при скенирањето. Затоа некои од овие борци сега ги најдовме и во пописот на загинатите или во друга книга.',
      en: 'In the roll of the 3rd Vojvodina Brigade we have corrected about 250 names the scanning had spoiled. Some of these fighters now also have their entry from the census of the fallen or another book.',
    },
  },
  {
    date: '2026-11-04',
    text: {
      sr: 'Razdvojili smo oko 35 imenjaka koje smo greškom vodili kao istog čoveka. Neki borci koji su preživeli rat zato više ne stoje kao poginuli.',
      sl: 'Ločili smo okoli 35 soimenjakov, ki smo jih pomotoma imeli za isto osebo. Zato nekateri borci, ki so vojno preživeli, niso več navedeni med padlimi.',
      mk: 'Раздвоивме околу 35 имењаци што по грешка ги сметавме за ист човек. Затоа некои борци што ја преживеаја војната повеќе не се наведени како загинати.',
      en: 'We have separated about 35 namesakes we had wrongly taken for the same man. Some fighters who survived the war are therefore no longer listed as fallen.',
    },
  },
  {
    date: '2026-11-04',
    text: {
      sr: 'Kod još oko 2.000 boraca sada piše gde su poginuli, a kod oko 800 i kada. Knjige su to navodile, ali ranije nismo pročitali.',
      sl: 'Pri še okoli 2.000 borcih je zdaj navedeno, kje so padli, pri okoli 800 pa tudi kdaj. Knjige so to navajale, a tega doslej nismo vnesli.',
      mk: 'Кај уште околу 2.000 борци сега пишува каде загинале, а кај околу 800 и кога. Книгите го наведуваа тоа, но досега не го внесовме.',
      en: 'For about 2,000 more fighters, the record now says where they fell, and for about 800 also when. The books gave it, but we had not read it before.',
    },
  },
  {
    date: '2026-11-04',
    text: {
      sr: 'Kod još oko 12.000 boraca sada piše i mesto rođenja. Knjige su ga navodile, ali ga ranije nismo pročitali.',
      sl: 'Pri še okoli 12.000 borcih je zdaj naveden tudi kraj rojstva. Knjige so ga navajale, a ga doslej nismo vnesli.',
      mk: 'Кај уште околу 12.000 борци сега пишува и местото на раѓање. Книгите го наведуваа, но досега не го внесовме.',
      en: 'For about 12,000 more fighters, the place of birth now shows. The books gave it, but we had not read it before.',
    },
  },
  {
    date: '2026-10-28',
    text: {
      sr: 'Dodali smo još sedam knjiga o krajevima i selima, među njima o Doboju i Mileševskom kraju, sa oko 1.700 boraca i nosilaca Partizanske spomenice 1941. Oko 190 njih već je bilo na sajtu, pa sada u njihovom zapisu stoji još jedna knjiga. Ostali su novi i nalaze se među Borcima drugih jedinica.',
      sl: 'Dodali smo še sedem knjig o krajih in vaseh, med njimi o Doboju in Mileševskem kraju, v katerih je okoli 1.700 borcev in nosilcev Partizanske spomenice 1941. Okoli 190 jih je že bilo na strani, zato imajo zdaj v zapisu še eno knjigo. Ostali so novi in jih najdete med Borci drugih enot.',
      mk: 'Додадовме уште седум книги за краевите и селата, меѓу нив за Добој и Милешевскиот крај, во кои има околу 1.700 борци и носители на Партизанската споменица 1941. Околу 190 од нив веќе беа на сајтот, па сега во нивниот запис има уште една книга. Останатите се нови и ќе ги најдете меѓу Борците од други единици.',
      en: 'We have added seven more books on regions and villages, among them books on Doboj and the Mileševa region, with some 1,700 fighters and holders of the 1941 Partisan Commemorative Medal. About 190 of them were already on the site, so their records now show one more book. The rest are new; you will find them under Fighters of other units.',
    },
  },
  {
    date: '2026-10-28',
    text: {
      sr: 'Dodali smo šesnaest knjiga, uglavnom o selima i opštinama, sa oko 4.200 boraca, aktivista i nosilaca Partizanske spomenice 1941. Oko 600 njih već je bilo na sajtu, pa sada u njihovom zapisu stoji još jedna knjiga. Ostali su novi i nalaze se među Borcima drugih jedinica.',
      sl: 'Dodali smo šestnajst knjig, večinoma o vaseh in občinah, v katerih je okoli 4.200 borcev, aktivistov in nosilcev Partizanske spomenice 1941. Okoli 600 jih je že bilo na strani, zato imajo zdaj v zapisu še eno knjigo. Ostali so novi in jih najdete med Borci drugih enot.',
      mk: 'Додадовме шеснаесет книги, главно за селата и општините, во кои има околу 4.200 борци, активисти и носители на Партизанската споменица 1941. Околу 600 од нив веќе беа на сајтот, па сега во нивниот запис има уште една книга. Останатите се нови и ќе ги најдете меѓу Борците од други единици.',
      en: 'We have added sixteen books, most of them on villages and municipalities, with some 4,200 fighters, activists and holders of the 1941 Partisan Commemorative Medal. About 600 of them were already on the site, so their records now show one more book. The rest are new; you will find them under Fighters of other units.',
    },
  },
  {
    date: '2026-10-21',
    text: {
      sr: 'Kod još oko 7.900 boraca uz ime oca sada piše Miloš, a ne „Miloša“ kako ga knjiga navodi.',
      sl: 'Pri še okoli 7.900 borcih zdaj kot očetovo ime piše Miloš, ne »Miloša«, kot ga navaja knjiga.',
      mk: 'Кај уште околу 7.900 борци како име на таткото сега пишува Miloš, а не „Miloša“ како што го наведува книгата.',
      en: 'For about 7,900 more fighters, the father’s name now reads Miloš, not “Miloša” as the book gives it.',
    },
  },
  {
    date: '2026-10-21',
    text: {
      sr: 'Borci rođeni u istom selu sada su zajedno u delu „Saborci i zemljaci“, i kad knjige različito pišu ime sela.',
      sl: 'Borci, rojeni v isti vasi, so zdaj skupaj v razdelku »Soborci in rojaki«, tudi če knjige ime vasi pišejo različno.',
      mk: 'Борците родени во исто село сега се заедно во делот „Соборци и земјаци“, дури и кога книгите различно го пишуваат името на селото.',
      en: 'Fighters born in the same village are now together under “Comrades and neighbours”, even where the books spell the village differently.',
    },
  },
  {
    date: '2026-10-21',
    text: {
      sr: 'Kod oko 8.000 boraca kao mesto rođenja stajala je dužnost ili jedinica. Ispravili smo to.',
      sl: 'Pri okoli 8.000 borcih je bila kot kraj rojstva zapisana dolžnost ali enota. To smo popravili.',
      mk: 'Кај околу 8.000 борци наместо местото на раѓање стоеше должност или единица. Тоа го поправивме.',
      en: 'For about 8,000 fighters, a duty or a unit stood where the place of birth should be. We have fixed that.',
    },
  },
  {
    date: '2026-10-21',
    text: {
      sr: 'Dodali smo borce iz sedam knjiga o selima i krajevima: Han Pijesak, Skakavac, Žitorađe, Brod kod Crne Trave, Grahovo kod Nikšića, Kolašin i Božiće.',
      sl: 'Dodali smo borce iz sedmih knjig o vaseh in krajih: Han Pijesak, Skakavac, Žitorađe, Brod pri Crni Travi, Grahovo pri Nikšiću, Kolašin in Božiće.',
      mk: 'Додадовме борци од седум книги за села и краишта: Хан Пијесак, Скакавац, Житораѓе, Брод кај Црна Трава, Грахово кај Никшиќ, Колашин и Божиќе.',
      en: 'We have added the fighters from seven books on villages and districts: Han Pijesak, Skakavac, Žitorađe, Brod near Crna Trava, Grahovo near Nikšić, Kolašin and Božiće.',
    },
  },
  {
    date: '2026-10-20',
    text: {
      sr: 'Stari Majdan: dodali smo pale borce iz ostalih sela, nosioce Partizanske spomenice 1941 i spiskove boraca i učesnika rata iz 1983. godine, ukupno oko 1.200 imena. Spiskovi iz 1983. ne kažu ko je bio borac, a ko je pomagao pokretu, pa su ti ljudi označeni kao učesnici. Iz tri druga spiska dodali smo i 82 aktivista NOP-a koji su izgubili život van vojske.',
      sl: 'Stari Majdan: dodali smo padle borce iz drugih vasi, nosilce Partizanske spomenice 1941 ter sezname borcev in udeležencev vojne iz leta 1983, skupaj okoli 1.200 imen. Seznami iz leta 1983 ne povedo, kdo je bil borec in kdo je pomagal gibanju, zato so ti ljudje označeni kot udeleženci. Iz treh drugih seznamov smo dodali še 82 aktivistov NOG, ki so izgubili življenje zunaj vojske.',
      mk: 'Стари Мајдан: ги додадовме загинатите борци од другите села, носителите на Партизанската споменица 1941 и списоците на борците и учесниците во војната од 1983 година, вкупно околу 1.200 имиња. Списоците од 1983 година не кажуваат кој бил борец, а кој му помагал на движењето, па овие луѓе се означени како учесници. Од три други списоци ги додадовме и 82 активисти на НОД што го загубиле животот надвор од војската.',
      en: 'Stari Majdan: we have added the fallen of its other villages, the holders of the 1941 Partisan Commemorative Medal and the 1983 lists of the war’s fighters and participants, some 1,200 names in all. The 1983 lists don’t say who fought and who helped the movement, so those people are marked as participants. From three other lists we have also added 82 of the movement’s activists who lost their lives outside the army.',
    },
  },
  {
    date: '2026-10-19',
    title: {
      sr: 'Spiskovi koji su bili samo slike',
      sl: 'Seznami, ki so bili le slike',
      mk: 'Списоци што беа само слики',
      en: 'Lists that were only images',
    },
    text: {
      sr: 'Četiri spiska postojala su samo kao skenirane slike, pa ih pretraga nije nalazila. Sada se mogu pretraživati: ceo spisak 1. bokeljske brigade, pali borci Nikšićkog i Lovćenskog odreda i borci iz opštine Teslić.',
      sl: 'Štirje seznami so obstajali le kot skenirane slike, zato jih iskanje ni našlo. Zdaj je po njih mogoče iskati: celoten seznam 1. bokeljske brigade, padli borci Nikšićkega in Lovćenskega odreda ter borci iz občine Teslić.',
      mk: 'Четири списоци постоеја само како скенирани слики, па пребарувањето не ги наоѓаше. Сега може да се пребарува и низ нив: целиот список на 1-ва бокељска бригада, загинатите борци на Никшиќкиот и Ловќенскиот одред и борците од општината Теслиќ.',
      en: 'Four lists existed only as scanned images, so search could not find them. Now they can be searched: the 1st Boka Brigade’s whole roll, the fallen of the Nikšić and Lovćen detachments, and the fighters from the Teslić municipality.',
    },
  },
  {
    date: '2026-10-19',
    text: {
      sr: 'Neki spiskovi uz borce navode i ljude koji su pomagali pokretu van vojske. Iz jedanaest takvih spiskova dodali smo i njih, oko 7.200 članova KPJ i SKOJ-a, odbornika i terenskih radnika. Na sajtu su označeni kao aktivisti.',
      sl: 'Nekateri seznami poleg borcev navajajo tudi ljudi, ki so gibanju pomagali zunaj vojske. Iz enajstih takih seznamov smo dodali tudi njih, okoli 7.200 članov KPJ in SKOJ, odbornikov in terenskih delavcev. Na strani so označeni kot aktivisti.',
      mk: 'Некои списоци покрај борците ги наведуваат и луѓето што му помагале на движењето надвор од војската. Од единаесет такви списоци ги додадовме и нив, околу 7.200 членови на КПЈ и СКОЈ, одборници и теренски работници. На сајтот се означени како активисти.',
      en: 'Some lists name, besides the fighters, the people who helped the movement outside the army. From eleven such lists we have added them too, some 7,200 party and youth league members, committee members and field workers. On the site they are marked as activists.',
    },
  },
  {
    date: '2026-10-19',
    text: {
      sr: 'Dodali smo borce i aktiviste iz osam knjiga o selima Like, Otočca i Brinja, Bosanskog Grahova i Starog Majdana, oko 5.800 palih i preživelih. Njih 710 već je bilo na sajtu, pa sada u njihovom zapisu stoji još jedna knjiga.',
      sl: 'Dodali smo borce in aktiviste iz osmih knjig o vaseh Like, Otočca in Brinja, Bosanskega Grahova in Starega Majdana, okoli 5.800 padlih in preživelih. 710 jih je že bilo na strani, zato je zdaj v njihovem zapisu še ena knjiga.',
      mk: 'Додадовме борци и активисти од осум книги за селата во Лика, Оточац и Бриње, Босанско Грахово и Стари Мајдан, околу 5.800 загинати и преживеани. 710 од нив веќе беа на сајтот, па сега во нивниот запис стои уште една книга.',
      en: 'We have added the fighters and activists from eight books on the villages of Lika, Otočac and Brinje, Bosansko Grahovo and Stari Majdan, some 5,800 fallen and surviving. 710 of them were already on the site, so their records now show one more book.',
    },
  },
  {
    date: '2026-10-17',
    text: {
      sr: 'Druga lička brigada: u 15 zapisa nedostajao je drugi red iz knjige. Sada je vraćen.',
      sl: 'Druga liška brigada: v 15 zapisih je manjkala druga vrstica iz knjige. Zdaj je vrnjena.',
      mk: 'Втора личка бригада: во 15 записи недостасуваше вториот ред од книгата. Сега е вратен.',
      en: '2nd Lika Brigade: 15 entries were missing their second line from the book. It is back now.',
    },
  },
  {
    date: '2026-10-16',
    title: {
      sr: 'Jedan borac, jedan zapis',
      sl: 'En borec, en zapis',
      mk: 'Еден борец, еден запис',
      en: 'One fighter, one record',
    },
    text: {
      sr: 'Ako se isti borac pominje u više knjiga iste jedinice, sada ima samo jedan zapis, u kome su sve te knjige. Ako je bio u dve jedinice, njegovi zapisi su povezani.',
      sl: 'Če isti borec nastopa v več knjigah iste enote, ima zdaj en sam zapis, v katerem so zbrane vse te knjige. Če je bil v dveh enotah, sta njegova zapisa povezana.',
      mk: 'Ако истиот борец се спомнува во повеќе книги на една единица, сега има само еден запис, во кој се собрани сите тие книги. Ако бил во две единици, неговите записи се поврзани.',
      en: 'If the same fighter appears in several books of one unit, he now has a single record with all those books in it. If he served in two units, his records are linked.',
    },
  },
  {
    date: '2026-10-16',
    title: {
      sr: 'Starešine jedinica',
      sl: 'Starešine enot',
      mk: 'Старешини на единиците',
      en: 'The units’ officers',
    },
    text: {
      sr: 'Iz knjiga dvadesetak jedinica dodali smo njihove komandante, komesare i druge starešine, sa datumima kada su bili na dužnosti.',
      sl: 'Iz knjig kakih dvajsetih enot smo dodali njihove komandante, komisarje in druge starešine, z datumi, ko so bili na dolžnosti.',
      mk: 'Од книгите на дваесетина единици ги додадовме нивните команданти, комесари и други старешини, со датумите кога биле на должност.',
      en: 'From the books of some twenty units we have added their commanders, commissars and other officers, with the dates they held each post.',
    },
  },
  {
    date: '2026-10-16',
    text: {
      sr: 'Prva proleterska brigada dobila je dopunski spisak i spisak bataljona „Garibaldi“ iz četvrte knjige, a 3. krajiška brigada spisak svojih boraca iz novembra 1942.',
      sl: 'Prva proletarska brigada je dobila dopolnilni seznam in seznam bataljona »Garibaldi« iz četrte knjige, 3. krajiška brigada pa seznam svojih borcev iz novembra 1942.',
      mk: 'Прва пролетерска бригада го доби дополнителниот список и списокот на баталјонот „Гарибалди“ од четвртата книга, а 3-та краишка бригада списокот на своите борци од ноември 1942.',
      en: 'The 1st Proletarian Brigade now has its supplementary list and the list of the Garibaldi battalion from the fourth book, and the 3rd Krajina Brigade its list of fighters of November 1942.',
    },
  },
  {
    date: '2026-10-16',
    text: {
      sr: 'Oko 300 imena se pri čitanju skenova raspalo na delove ili spojilo sa susednim rečima. Ponovo smo ih pročitali sa strana knjiga.',
      sl: 'Okoli 300 imen je pri branju skenov razpadlo na dele ali se zlepilo s sosednjimi besedami. Znova smo jih prebrali s strani knjig.',
      mk: 'Околу 300 имиња при читањето на скеновите се распаднаа на делови или се споија со соседните зборови. Повторно ги прочитавме од страниците на книгите.',
      en: 'About 300 names had fallen apart or run into the words next to them when the scans were read. We have read them again from the books’ pages.',
    },
  },
  {
    date: '2026-10-15',
    text: {
      sr: 'U oko 1.200 zapisa uz mesto rođenja ili pogibije pri čitanju su ostale reči koje tu ne spadaju. Sada su uklonjene.',
      sl: 'V okoli 1.200 zapisih so ob kraju rojstva ali smrti pri branju ostale besede, ki tja ne spadajo. Zdaj so odstranjene.',
      mk: 'Во околу 1.200 записи покрај местото на раѓање или загинување при читањето останале зборови што не спаѓаат таму. Сега се отстранети.',
      en: 'In about 1,200 records, words that don’t belong there had stuck to the place of birth or death in reading. They are gone now.',
    },
  },
  {
    date: '2026-10-14',
    title: {
      sr: 'Trideset novih jedinica',
      sl: 'Trideset novih enot',
      mk: 'Триесет нови единици',
      en: 'Thirty new units',
    },
    text: {
      sr: 'Među njima su 18. srpska brigada, prekomorske brigade, eskadrile NOVJ, Kokrški odred i Cankarjev bataljon iz Dražgoša. Uz njih je stiglo i oko 900 novih fotografija boraca.',
      sl: 'Med njimi so 18. srbska brigada, prekomorske brigade, eskadrilji NOVJ, Kokrški odred in Cankarjev bataljon iz Dražgoš. Dodali smo tudi okoli 900 novih fotografij borcev.',
      mk: 'Меѓу нив се 18-та српска бригада, прекуморските бригади, ескадрилите на НОВЈ, Кокршкиот одред и Канкаревиот баталјон од Дражгоше. Додадовме и околу 900 нови фотографии на борци.',
      en: 'Among them are the 18th Serbian Brigade, the overseas brigades, the NOVJ squadrons, the Kokra Detachment and the Cankar Battalion of Dražgoše. We have also added about 900 new photographs of fighters.',
    },
  },
]

/** An item's text in the page's language (the Cyrillic made from the Latin) */
export function newsText(text: Text, lang: Lang): string {
  return lang === 'sr-cyrl' ? toCyrillic(text.sr) : text[lang]
}
