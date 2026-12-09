"""Title-card thumbnails for Sources entries whose scans are in the Poreklo library, which only its members can open (as
knjazevac-pomenik.jpg): 843 x 1193, beige, Georgia, the title's lines, a red rule, the author, place and year at the
foot. Usage: python scripts/make_title_cards.py [key ...] (website/public/images/pdf-thumbs/<key>.jpg)"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / 'website' / 'public' / 'images' / 'pdf-thumbs'
W, H = 843, 1193
BG, INK, RED = (238, 230, 218), (40, 32, 30), (160, 40, 30)
FONT = 'C:/Windows/Fonts/georgia.ttf'

CARDS = {
    'ostrvica': (['ОСТРВИЦА', 'СЕЛО ОСТРВИЦА', 'КОД ГОСПИЋА'], ['Јован Д. Панџић'], 'Београд\n2003.'),
    'divoselo': (['ДИВОСЕЛО,', 'ЧИТЛУК И ОРНИЦЕ', 'У ВРЕМЕНУ', 'И ТРАЈАЊУ'], [], ''),
    'mogoric': (['МОГОРИЋ', '(ЛИКА)'], [], ''),
    'vrebac': (['ВРЕБАЦ', 'ЗАВОЂЕ', 'ПАВЛОВАЦ', 'Корени вековног трајања'], [], ''),
    'licko-petrovo-selo': (['DA SE NE PONOVI', 'Ratna kronika ranije', 'općine', 'LIČKO PETROVO SELO'], ['Miloš Pužić'], '1985.'),
    'bosansko-grahovo': (['БОСАНСКО ГРАХОВО', 'У НОР-у', '1941–1945'], [], ''),
    'staromajdansko': (['STAROMAJDANSKO', 'PODRUČJE U NOB', '1941–1945. godine'], [], ''),
    'otocac-brinje': (['OTOČAC I BRINJE', 'U NOB', '1941–1945'], [], ''),
    'han-pijesak': (['ХАН ПИЈЕСАК', 'простор – вријеме – људи'], [], ''),
    'skakavac': (['СКАКАВАЦ', 'И СКАКАВЧАНИ', 'код Петровца'], [], ''),
    'zitoradje': (['ЖИТОРАЂЕ', 'кроз историју'], [], ''),
    'brod-crna-trava': (['БРОД', 'село код Црне Траве'], [], ''),
    'revolucionarno-grahovo': (['РЕВОЛУЦИОНАРНО', 'ГРАХОВО'], [], ''),
    'kolasin': (['КОЛАШИН'], [], ''),
    'bozice': (['ВАСОЈЕВИЋКО СЕЛО', 'БОЖИЋЕ', 'И БОЖИЋАНИ'], ['Владимир Радованов Дубак'], ''),
    'kotor-varos': (['OPŠTINA KOTOR-VAROŠ', 'I SKENDER-VAKUF', 'U NOB-u', '1941–1945'], [], ''),
    'sokolac': (['СОКОЛАЦ', 'путевима Романије', 'и историје'], ['Јово Илије Крсмановић'], ''),
    'popovo-polje': (['POPOVO POLJE', 'u Narodnooslobodilačkoj', 'borbi'], [], ''),
    'bijelo-polje': (['БИЈЕЛО ПОЉЕ'], [], ''),
    'lezimir': (['ГОДИШЊАК', 'ЗА ИСТРАЖИВАЊЕ', 'ГЕНОЦИДА', 'св. 12/1'], ['Стево Дапчевић', 'Жртве села Лежимира 1941–1945.'], '2020.'),
    'prva-niska-gimnazija': (['ПРВА НИШКА', 'ГИМНАЗИЈА', '1878–1969.'], [], ''),
    'binovce': (['60 ГОДИНА ШКОЛЕ', 'БИНОВЦЕ', 'И КАЛАБОВЦЕ'], [], ''),
    'kremna': (['ХРОНИКА', 'СЕЛА КРЕМНА'], [], ''),
    'komani': (['ПЛЕМЕ КОМАНИ', 'Бандићи – Бездановићи', 'и Радуловићи', 'кроз вјекове'], [], ''),
    'gornja-jablanica': (['ГОРЊА', 'ЈАБЛАНИЦА', 'кроз историју'], [], ''),
    'knezica': (['КНЕЖИЦА', 'У КНЕШПОЉУ'], ['Миливој Родић'], 'Лакташи'),
    'kordunski-rekvijem': (['KORDUNSKI', 'REKVIJEM'], ['Svetozar Livada', 'i drugi'], 'Euroknjiga'),
    'porodicna-arhiva': (['PORODIČNA', 'ARHIVA'], ['Podaci i fotografije', 'iz porodičnih dokumenata'], ''),
    'poruke-posetilaca': (['PORUKE', 'POSETILACA'], ['Podaci koje su poslali', 'posetioci sajta'], ''),
    'vikipedija': (['VIKIPEDIJA'], ['Članci o borcima', 'na srpskom jeziku'], ''),
    'hrvatski-biografski-leksikon': (['HRVATSKI', 'BIOGRAFSKI', 'LEKSIKON'], ['Leksikografski zavod', '„Miroslav Krleža”'], 'mrežno izdanje'),
    'rogatica': (['ROGATICA'], ['Jusuf Žiga i drugi'], 'Sarajevo\n2009.'),
    'sutorina': (['СУТОРИНА', 'хроника подручја и насеља', 'са родословљем'], [], ''),
    'grahovo-podjele': (['GRAHOVO', 'U VRIJEME RATA', '1941–1945', 'grahovske podjele'], ['Mlađen Jovanov Vučetić'], 'Beograd\n2020.'),
    'doboj3': (['OD USTANKA', 'DO POBJEDE', 'zbornik sjećanja', 'knjiga III'], ['Rizah Biser (ur.)'], 'Doboj\n1986.'),
    'uzicka-gimnazija': (['УЖИЧКА ГИМНАЗИЈА', '1839–1989'], ['Стеван Игњић, Милутин Пашић', 'Војислав Лазовић, Драгутин Кораћ'], 'Титово Ужице\n1989.'),
    'milesevski': (['МИЛЕШЕВСКИ КРАЈ', '1912–1945.'], ['Милорад Т. Дивац'], ''),
    'secanja-prijepolje': (['СЕЋАЊА', 'УЧЕСНИКА НОР-а', 'И НОП-а', 'ПРИЈЕПОЉСКОГ КРАЈА'], ['Општински одбор СУБНОР-а'],
                           'Пријепоље\n1986.'),
    'prijevor': (['ПРИЈЕВОР', 'КОД ХЕРЦЕГ-НОВОГ', '(1427–1997)'], ['Јово Н. Влаховић'], 'Београд\n1997.'),
    'stanisic-19-sdud': (['BORCI 19.', 'SEVERODALMATINSKE', 'UDARNE DIVIZIJE', 'nastanjeni u Stanišiću'],
                         ['Udruženje boraca NOR-a Stanišić'], 'Stanišić\n1982.'),
    'ljesnjani': (['ЉЕШЊАНИ', 'У БОРБИ', 'ЗА СЛОБОДУ'], ['Митар Ђуришић', 'Миомир Радуновић', 'Милош Т. Ускоковић'], ''),
    'grahovski-kovacevici': (['ГРАХОВСКИ', 'КОВАЧЕВИЋИ', 'кроз векове и ратове'], [], ''),
    'piskavica': (['ПИСКАВИЦА', 'мој завичај', 'и моји доживљаји'], ['Никола Павић'], 'Нови Сад\n2015.'),
    'ostruznica': (['ОСТРУЖНИЦА'], ['Библиотека „Хроника села”'], ''),
    'srbi-duvna': (['SRBI DUVNA', 'život i stradanja'], [], ''),
    'grabovica': (['ГРАБОВИЦА', 'У ДРОБЊАКУ', 'и породице у њој'], ['Тодор Јањић'], ''),
    'krbavica': (['KRBAVICA', 'u prošlosti', 'i sadašnjosti'], [], ''),
    'crna-trava': (['ЦРНА ТРАВА', 'И ЦРНОТРАВЦИ'], ['Радомир Костадиновић'], ''),
    'trepca': (['ТРЕПЧА', 'код Андријевице'], ['Библиотека „Хроника села”'], ''),
    'ekonomska-skola': (['100 ГОДИНА', 'ПРВЕ ЕКОНОМСКЕ', 'ШКОЛЕ', '„Владимир Перић Валтер”', 'у Београду'], [], ''),
    'guca': (['ГУЧА', 'кроз векове'], [], ''),
    'vodice': (['ХРОНИКА СЕЛА', 'ВОДИЦЕ', 'у Доњој Јасеници'], ['Никола Владисављевић'], 'Чачак\n1991.'),
    'istocna-tamnava': (['ИСТОЧНА ТАМНАВА', 'Бргуле и околина'], ['Библиотека „Хроника села”'], ''),
    'krusevice': (['КРУШЕВИЦЕ', 'Сврчуге – Петијевићи –', 'Бијелићи'], ['Војин С. Муришић'], ''),
    'vilusi': (['ВИЛУСИ', 'заједница села', 'Балосаве, Броћанац, Долови,', 'Околишта, Подбожур,', 'Ријечани, Спила'],
               ['Библиотека „Хроника села”'], ''),
    'velika-mostanica': (["ВЕЛИКА", "МОШТАНИЦА"], ["Духомир Цветковић"], ""),
    'ovsiste': (["ОВСИШТЕ", "до 2000."], ["Вера Грујић-Сотировић"], ""),
    'bocar': (["БОЧАР", "кроз сеобе"], [], ""),
    'ducina': (["ДУЧИНА", "хроника села"], ["Милоје М. Радојевић"], ""),
    'rakova': (["РАКОВА", "село крај Мораве"], ["Жарко Крупеж"], ""),
    'zarkovac': (["ЖАРКОВАЦ", "(СОЛНОК)"], [], ""),
    'bajkove-krusevice': (["БАЈКОВЕ", "КРУШЕВИЦЕ"], ["Милан Р. Милановић"], ""),
    'secanja-bombasi': (["SEĆANJA", "NA LJUDE", "I DOGAĐAJE"], [], ""),
    'budimlja': (["БУДИМЉА"], ["Радомир П. Губеринић"], ""),
    'vucetici': (["ВУЧЕТИЋИ", "кроз вјекове"], [], ""),
    'perusic': (["ГЕНОЦИД", "НАД СРПСКИМ НАРОДОМ", "СРЕЗА ПЕРУШИЋ", "(Лика)", "1941–1945. и 1991.–?"], ["Дане Ластавица"], ""),
    'bistrica': (["БИСТРИЦА", "кроз време"], [], "Нова Варош\n2004."),
    'setka': (["СЕЛО ШЕТКА", "КОД РАЖЊА"], ["Станимир Николић", "и сарадници"], "Београд\n2004."),
    'vasojevici': (["ВАСОЈЕВИЋИ", "од Комова до Тифрана", "и од Ножица до Љешнице"], ["Ново Б. Делевић"], "Београд\n2009."),
    'jasenica': (["ОДЛИКОВАЊА", "И ОДЛИКОВАНИ", "У ДОЊОЈ ЈАСЕНИЦИ"], ["Никола Владисављевић"], "Београд – Смедеревска Паланка\n2013."),
    'ljubinje': (["ЉУБИЊЕ", "И ПОПОВО ПОЉЕ", "1941–1945."], [], ""),
    'velikooraska': (["ВЕЛИКООРАШКА", "ЦРКВА И ПАРОХИЈА"], [], ""),
    'ticevo': (["ТИЧЕВО", "између планина", "Шатора и Јадовника"], [], ""),
    'pester': (["ПЕШТЕРСКО-ШТАВИЧКИ", "ВИХОРИ"], [], ""),
    'vujovici': (["БРАТСТВО ВУЈОВИЋА", "ИЗ УБАЛА ЧЕВСКИХ"], ["Никола М. Вујовић"], ""),
    'glavicice': (["ГЛАВИЧИЦЕ", "’81"], [], ""),
    'bosut': (["СЕЛО БОСУТ", "У СРЕМУ", "(1706–2006.)"], [], ""),
    'pukovac': (["ПУКОВАЦ"], [], ""),
    'surduk': (["ХРОНИКА", "СУРДУКА"], [], ""),
    'garavice': (["ПРВИ ОКРУГЛИ СТО", "„ГАРАВИЦЕ 1941.”"], [], ""),
    'bolman': (["БОЛМАН", "ЈЕ БИО БОЛМАН"], ["Јован М. Нешић"], ""),
    'kalna': (["КАЛНА", "ЦРНОТРАВСКА"], [], ""),
    'verni': (["ВЕРНИ ОТАЏБИНИ", "И ПОЗИВУ"], ["Иван Матовић"], ""),
    'grmljani': (["ВРИЈЕМЕ ТРАЈАЊА", "И КОРИЈЕНИ ОПСТАЈАЊА", "Село Грмљани"], [], ""),
    'sipacno': (["ШИПАЧНО", "КОД НЕВЕСИЊА"], [], ""),
    'ljubanje': (["ЉУБАЊЕ", "И ЗБОЈШТИЦА"], ["Данило Станојевић"], ""),
    'kuci': (["ПЛЕМЕ КУЧИ", "етничка историја"], ["Миљан Јокановић"], ""),
    'cetina': (["ЦЕТИНА", "НА ВЕТРОМЕТИНИ"], [], ""),
    'krajinska': (["КРАЈИНСКА НАСЕЉА", "ДОЊЕГ ТИМОКА"], [], ""),
    'glavinci': (["ГЛАВИНЦИ", "хроника и родослови"], [], ""),
    'miliva': (["МИЛИВА"], [], ""),
    'vodanj': (["ВОДАЊ", "село код Смедерева"], [], ""),
    'kalenderovci': (["КАЛЕНДЕРОВЦИ"], [], ""),
    'smoluca': (["СМОЛУЋА", "И ЊЕНИ ЉУДИ"], [], ""),
    'rujista': (["РУЈИШТА", "КОД ЗРМАЊЕ"], [], ""),
    'despotovac': (["БАНАТСКИ", "ДЕСПОТОВАЦ"], [], ""),
    'svojdrug': (["СВОЈДРУШКИ", "РОДОСЛОВ"], [], ""),
    'svetozarevo': (["СЕДАМ ДЕЦЕНИЈА", "УЧИТЕЉСКЕ ШКОЛЕ", "У СВЕТОЗАРЕВУ"], [], ""),
    'komren': (["ДОЊИ КОМРЕН"], [], ""),
    'srebrenik': (["НАСЕЉА УЗ", "СТАРИ ГРАД СРЕБРЕНИК"], [], ""),
    'umcari': (["УМЧАРИ"], [], ""),
    'medeno-polje': (["МЕДЕНО ПОЉЕ", "Наше село у петровачком крају"], [], ""),
    'vidusevac': (["СЕЛО И ЖУПА", "ВИДУШЕВАЦ"], [], ""),
    'zmajevo': (["ЗМАЈЕВО", "Прилози за монографију"], [], ""),
    'gojmanovac': (["ГОЈМАНОВАЦ"], [], ""),
    'matura': (["НА МАТУРИ", "РЕВОЛУЦИЈЕ", "II"], [], ""),
    'janjatovici': (["ЈАЊАТОВИЋИ", "И ЈАЊЕТОВИЋИ"], [], ""),
    'bogutovo': (["БОГУТОВО СЕЛО", "село које о(п)стаје"], [], ""),
    'pirot': (["ПИРОТСКА ГИМНАЗИЈА", "1879–1979"], [], ""),
    'brusnica': (["БРУСНИЦА", "ПОД РУДНИКОМ"], [], ""),
    'hum': (["СЕЛО ХУМ", "историја и хроника села", "до половине 20. века"], ["Миодраг Стевановић"], "2014."),
    'lipar': (["ЛИПАР", "Српска добровољачка", "колонија у Бачкој"], ["Ђорђе Станић и сарадници"], "Београд\n1998."),
    'koceljeva': (["СПОМЕН-ОБЕЛЕЖЈА", "општине Коцељева"], ["Зоран А. Живановић"], "Коцељева\n2014."),
    'laktasi': (["ЛАКТАШКА ЖУПА", "прошлост и садашњост"], ["Живко Вујић"], "Лакташи\n2013."),
    'ugljarevo': (["УГЉАРЕВО", "од оца до сукурдова"], ["Властимир – Лале Б. Терзић"], "Београд\n2002."),
    'sehovci': (["ШЕХОВЦИ", "село које нестаје"], ["Славко Ћурановић"], "Бања Лука\n2015."),
    'cesko-selo': (["ČEŠKO SELO", "NEKAD I SAD", "Prilozi i građa za istoriju"], ["Ozren M. Radosavljević"], "Češko Selo\n2015."),
    'curug': (["ЧУРУГ", "кроз историју"], ["Месна заједница Чуруг"], "Нови Сад"),
    'putnikovo': (["БАТА – ПУТНИКОВО", "1924–2004", "80 година од исељавања"], [], "2004."),
    'ognjena-marija': (["ОГЊЕНА МАРИЈА", "ЛИВАЊСКА"], ["Будо Симоновић"], ""),
    'pantici': (["ПАНТИЋИ", "родослов", "Брусница на Сави"], ["Михаило Пантић", "Ђорђе Пантић"], "Београд\n1998."),
    'treca-gimnazija': (["СТО ГОДИНА", "ТРЕЋЕ БЕОГРАДСКЕ", "ГИМНАЗИЈЕ"], [], "Београд"),
    # on archive.org under CC BY-NC-ND: a card of our own rather than a copy of its cover
    'trajkovski-1986': (["ПРЕГЛЕД", "НА СПОМЕНИЦИТЕ", "И СПОМЕН-ОБЕЛЕЖЈАТА", "ВО СР МАКЕДОНИЈА"], ["Ѓорги Трајковски"],
                        "Скопје\n1986."),
}


def card(key, title, authors, foot):
    img = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(img)
    sizes = [62 if i == 0 or line.isupper() and len(line) < 14 else 42 for i, line in enumerate(title)]
    fonts = [ImageFont.truetype(FONT, s) for s in sizes]
    y = 330
    for line, f in zip(title, fonts):
        while d.textlength(line, font=f) > W - 120:
            f = ImageFont.truetype(FONT, f.size - 2)
        d.text(((W - d.textlength(line, font=f)) / 2, y), line, font=f, fill=INK)
        y += f.size + 30
    y += 20
    d.line([(W / 2 - 90, y), (W / 2 + 90, y)], fill=RED, width=4)
    y += 50
    fa = ImageFont.truetype(FONT, 36)
    for a in authors:
        d.text(((W - d.textlength(a, font=fa)) / 2, y), a, font=fa, fill=INK)
        y += 50
    ff = ImageFont.truetype(FONT, 32)
    fy = H - 90 - 45 * foot.count('\n')
    for line in foot.split('\n'):
        if line:
            d.text(((W - d.textlength(line, font=ff)) / 2, fy), line, font=ff, fill=INK)
        fy += 45
    img.save(OUT / f'{key}.jpg', quality=88)
    print('wrote', key)


if __name__ == '__main__':
    for key in sys.argv[1:] or CARDS:
        card(key, *CARDS[key])
