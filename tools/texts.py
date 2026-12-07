"""Game texts of «Бюро находок» / "Lost & Found": universe names, item tags and riddles, places and client letters.

Each universe is written in both languages side by side below and folded into TEXTS:
    TEXTS[u][lang] = {"name": str, "items": {id: [name, riddle]}, "scenes": {scene: {"place": str, "clients": [[who, letter], ...]}}}
The town universe "station" holds the scenes station, attic and market.

    python tools/texts.py        # self-check: every universe, item and scene in both languages
"""

TEXTS = {}


def _add(u, name, items, scenes):
    """name = (ru, en); items = {id: (ru name, ru riddle, en name, en riddle)};
    scenes = {scene: (ru place, en place, [(ru who, ru letter, en who, en letter), ...])}."""
    for k, lang in enumerate(("ru", "en")):
        TEXTS[u] = TEXTS.get(u, {})
        TEXTS[u][lang] = {
            "name": name[k],
            "items": {i: [v[2 * k], v[2 * k + 1]] for i, v in items.items()},
            "scenes": {s: {"place": p[k], "clients": [[c[2 * k], c[2 * k + 1]] for c in p[2]]} for s, p in scenes.items()},
        }


# --- the bureau's own town ---------------------------------------------------------------------------------
_add("station", ("Наш старый город", "Our Old Town"), {
    "watch": ("карманные часы", "тикает в кармане, но это не сердце", "pocket watch", "ticks in my pocket, but it isn't my heart"),
    "key": ("старый ключ", "маленький, железный, а без него не войти", "old iron key", "small and iron, and every door listens to it"),
    "glasses": ("очки для чтения", "без них все буквы разбегаются", "reading glasses", "without them the letters wander off"),
    "teacup": ("чашка в цветочек", "фарфоровая, с розочками, бабушкина", "flowery teacup", "porcelain, with roses, Granny's best"),
    "sailboat": ("деревянный кораблик", "под парусом, а плавал только в ванне", "wooden sailboat", "has a sail, but has only crossed a bathtub"),
    "harmonica": ("губная гармошка", "помещается в кулаке, а поёт на весь двор", "harmonica", "fits in a fist, sings to the whole street"),
    "knight": ("белый конь", "ходит буквой «Г» и всегда за белых", "white chess knight", "moves in an L and always plays white"),
    "pear": ("зелёная груша", "зелёная, сладкая, берёг к обеду", "green pear", "green, sweet, and saved for after lunch"),
    "compass": ("латунный компас", "всегда знает, где север", "brass compass", "always knows which way is north"),
    "pen": ("перьевая ручка", "пишет чернилами и немножко капризничает", "fountain pen", "writes in ink and blots when it sulks"),
    "mitten": ("красная варежка", "красная, вязаная, осталась без пары", "red mitten", "red, knitted, and missing its twin"),
    "bell": ("медный колокольчик", "звякнешь – и все бегут к столу", "brass hand bell", "one ring and everyone comes to dinner"),
    "shell": ("морская ракушка", "приложишь к уху – шумит море", "scallop shell", "hold it to your ear and hear the sea"),
    "thread": ("синие нитки", "на катушке, а в боку иголка", "spool of blue thread", "blue, wound tight, a needle in its side"),
    "car": ("жестяная машинка", "без мотора, а по полу так и носится", "tin toy car", "no engine, still zooms across the floor"),
    "fan": ("бумажный веер", "сложишь – палочка, раскроешь – ветерок", "paper fan", "folded it's a stick, opened it's a breeze"),
}, {
    "station": ("Камера хранения вокзала", "The Station Left-Luggage Room", [
        ("Проводница ночного поезда", "Между рейсами сдала саквояж в камеру хранения, а забрала его вдвое легче. Посмотрите, пожалуйста, среди чемоданов!",
         "A night-train conductor", "I left my bag in left luggage between shifts and got it back half as heavy. Could you have a look among the suitcases?"),
        ("Петя, девять лет", "Мы с дедушкой встречали тётю, я сел на чемодан – а у меня всё высыпалось из карманов. Дедушка сказал, что вы что угодно найдёте!",
         "Peter, aged nine", "Grandpa and I were meeting my aunt, I sat on a trunk and my pockets emptied themselves. Grandpa says you find everything."),
    ]),
    "attic": ("Чердак старого дома", "The Old House Attic", [
        ("Внучка прежних хозяев", "Бабушкин дом продали, а на чердаке остались её мелочи. Новые жильцы разрешили поискать – может, вы с Барсуком поможете?",
         "The former owners' granddaughter", "We sold Granny's house, but her little things are still up in the attic. The new family says we may look – would you and Badger help?"),
        ("Трубочист с Липовой улицы", "Заглянул на чердак передохнуть между трубами – и всё выпало из куртки. Там пыльно и темно, а у вас глаз зоркий.",
         "The chimney sweep from Linden Street", "I stopped in the attic for a breather between chimneys and everything slipped out of my jacket. It's dusty up there, and your eyes are sharp."),
    ]),
    "market": ("Барахолка на площади", "The Square Flea Market", [
        ("Старьёвщик Семёныч", "Разложил товар у фонтана, отвернулся к покупателю – а мелочи разбрелись по чужим прилавкам. Найдите, пока не продали!",
         "Old Sid the junk dealer", "I laid out my wares by the fountain, turned to a customer, and my bits wandered off to other stalls. Please find them before someone buys them!"),
        ("Тётушка с геранью", "Так торговалась за горшок для герани, что оставила сумочку раскрытой на прилавке. Мои вещи где-то там, точно знаю.",
         "The lady with the geranium", "I haggled so hard over a flowerpot that I left my handbag wide open on the stall. My things are in there somewhere, I'm sure of it."),
    ]),
})

# --- films ---------------------------------------------------------------------------------------------------
_add("workshop", ("Мастерская на крыше", "The Rooftop Workshop"), {
    "wrench": ("гаечный ключ", "блестящий, ни одна гайка не отвертится", "small wrench", "shiny, and no nut can say no to it"),
    "bolt": ("болт с гайкой", "шесть граней, одна гайка, держит всё", "hex bolt", "six sides, one nut, holds things together"),
    "tube": ("радиолампа", "стеклянная, светится, а не лампочка", "vacuum tube", "glass, glows warm, older than any chip"),
    "goggles": ("сварочные очки", "чтобы искры не слепили", "welding goggles", "keep the sparks out of the way"),
    "chip": ("микросхема", "зелёная, на ножках, думает быстрее меня", "circuit chip", "green, on tiny legs, thinks faster than me"),
    "screwdriver": ("красная отвёртка", "с красной ручкой, крутит винтики", "red screwdriver", "red handle, turns tiny screws all day"),
    "glove": ("сварочная перчатка", "толстая, кожаная, огня не боится", "welding glove", "thick leather, not afraid of sparks"),
    "mug": ("кофейная кружка", "без неё ночью ничего не изобретается", "coffee mug", "nothing gets invented at night without it"),
    "magnet": ("подкова-магнит", "красная подкова, к ней всё липнет", "horseshoe magnet", "a red horseshoe that everything clings to"),
    "bulb": ("старая лампочка", "стеклянная груша, загорается от идеи", "old light bulb", "a glass pear that lights up with ideas"),
    "drone": ("мини-дрон", "жужжит, летает, а ростом с ладошку", "tiny drone", "buzzes, flies, no bigger than my palm"),
    "spring": ("пружинка", "сожмёшь – она тут же обратно", "metal spring", "squeeze it and it bounces right back"),
    "tape": ("серебристый скотч", "серебристый, чинит всё на свете", "duct tape", "silver, and fixes absolutely everything"),
    "blueprint": ("синий чертёж", "синий свиток, а на нём завтрашнее чудо", "rolled blueprint", "a blue roll with tomorrow's invention on it"),
    "donut": ("пончик в глазури", "сладкий, с дыркой, мой ночной перекус", "glazed donut", "sweet, with a hole, my midnight fuel"),
    "headphones": ("наушники", "с ними и паять веселее", "headphones", "make the soldering go to music"),
}, {
    "workshop": ("Лаборатория под крышей", "The Top-Floor Lab", [
        ("Ассистентка изобретателя", "Шеф собирал новый костюм до трёх ночи, я подавала инструменты – а к утру половины нет. Рассеянный он, а виновата я. Помогите!",
         "The inventor's assistant", "The boss built a new suit until 3 a.m., I passed him tools, and by morning half of them had vanished. He's the absent-minded one, but I get the blame!"),
        ("Ночной уборщик небоскрёба", "Собирал мелочи с верстаков в ведро, а механическая рука взяла и опрокинула его. Теперь всё по углам.",
         "The night cleaner, top floor", "I was tidying the workbenches into a bucket, and the big robot arm knocked it over. Now everything's in the corners."),
    ]),
    "workshop_2": ("Гараж под небоскрёбом", "The Garage Lab Below", [
        ("Пилот-испытатель", "Готовились к пробному полёту, я таскал ящики с деталями и по дороге растерял все свои вещи. Без них не взлечу.",
         "The test pilot", "We were prepping a test flight, I was hauling parts crates, and somewhere along the way I shed half my things. Can't take off without them."),
        ("Курьер с запчастями", "Привёз коробку болтов, а в гараже как раз запустили летающий костюм. Меня сдуло вместе с посылкой. Посмотрите, что уцелело?",
         "A parts courier", "I brought a box of bolts just as they fired up the flying suit. The blast blew me and the parcel across the garage. Could you see what's left?"),
    ]),
    "workshop_3": ("Оранжерея у вертолётной площадки", "The Helipad Greenhouse", [
        ("Распорядительница праздника", "Отмечали на крыше новое изобретение. Гости разошлись, а их мелочи остались среди пальм. Поможете вернуть хозяевам?",
         "The party planner", "We threw a rooftop party for the new invention. The guests went home, their bits stayed among the palms. Could you help me return them?"),
        ("Астроном-любитель", "Хозяин пустил меня к телескопу посмотреть на закат. Я так засмотрелся, что выложил всё из карманов на диваны и забыл.",
         "An amateur stargazer", "I was allowed a sunset look through the big telescope and got so carried away I emptied my pockets onto every sofa."),
    ]),
})

_add("smugglers", ("Звёздные контрабандисты", "Starlane Smugglers"), {
    "cube": ("куб-послание", "светится и хранит чужой голос", "message cube", "glows and keeps someone's voice inside"),
    "canteen": ("мятая фляга", "вся во вмятинах, но воду держит", "dented canteen", "battered, but still holds water"),
    "dice": ("странные кости", "по десять граней, вся команда на них играет", "ten-sided dice", "ten sides each, the whole crew's game"),
    "spanner": ("двойной ключ", "крутит сразу с двух концов", "double wrench", "turns things from both ends at once"),
    "ration": ("паёк в обёртке", "невкусный, но выручал не раз", "ration bar", "tastes of nothing, saved me plenty"),
    "helmet": ("пилотский шлем", "маленький, а голову бережёт", "pilot helmet", "small, but has kept my head safe"),
    "credit": ("квадратные монеты", "звенят как деньги, а с углами", "square coins", "jingle like money but have corners"),
    "crystal": ("синий кристалл", "осколок, светится синим, как звезда", "blue crystal shard", "a sliver of something that glows blue"),
    "goggles": ("лётные очки", "для пыльных посадок и открытых люков", "aviator goggles", "for dusty landings and open hatches"),
    "scanner": ("ручной сканер", "пищит, когда рядом что-то интересное", "hand scanner", "beeps when something interesting is near"),
    "cup": ("железная кружка", "звенит о стол, когда мы смеёмся", "metal cup", "clinks on the table when we laugh"),
    "fuse": ("предохранитель", "стеклянный, а без него гаснет свет", "glass fuse", "glass, and without it the lights go out"),
    "map": ("звёздная карта", "круглая, а в ней весь путь домой", "star chart disc", "round, and holds the whole way home"),
    "plant": ("инопланетный росток", "зелёный, капризный, поливаю по вторникам", "alien seedling", "green, fussy, watered every Tuesday"),
    "bolt": ("ржавый болт", "ржавый, но весь трюм на нём держится", "rusty bolt", "rusty, but holds the hold together"),
    "gear": ("латунная шестерня", "зубастая, а не кусается", "brass gear", "has teeth but never bites"),
}, {
    "smugglers": ("Трюм старого звездолёта", "An Old Starship's Hold", [
        ("Юнга с «Ржавой кометы»", "Капитан велел навести порядок в трюме, а я сел доигрывать партию и всё растерял между ящиками. Найдите, пока он не вернулся!",
         "Cabin boy of the Rusty Comet", "The captain told me to tidy the hold, I sat down to finish a game instead and lost everything between the crates. Please, before he's back!"),
        ("Механик-ворчун", "Нас тряхнуло на прыжке, и мой ящик с мелочами раскрылся. Сорок лет летаю – такого бардака не видел.",
         "A grumpy ship's mechanic", "We hit a bump mid-jump and my odds-and-ends box burst open. Forty years flying, never seen such a mess."),
    ]),
    "smugglers_2": ("Рынок под двумя солнцами", "The Market of Two Suns", [
        ("Торговец под жёлтым навесом", "Налетел песчаный ветер, я спешно закрывал лавку и сгрёб свои вещи вперемешку с чужими. Половина моих теперь у соседей.",
         "The trader under the yellow awning", "A sandstorm blew in, I packed up in a hurry and scooped my things in with everyone else's. Half of mine are at the neighbours' now."),
        ("Гонщица на летучем мопеде", "Приземлилась за водой, и пока торговалась, ветер раскидал всё из багажника по рынку. Под двумя солнцами одной искать жарко.",
         "A hover-bike racer", "I stopped for water, and while I haggled the wind emptied my luggage box across the market. Too hot under two suns to search alone."),
    ]),
    "smugglers_3": ("Бар космопорта", "The Spaceport Cantina", [
        ("Музыкант из местного оркестра", "Играли до утра, я раскланивался со сцены, и всё из карманов вылетело прямо в зал. Бармен только руками развёл.",
         "A musician in the house band", "We played till dawn, I took a deep bow and everything tumbled out of my pockets into the crowd. The barman only shrugged."),
        ("Старый штурман", "Зашёл выпить чаю, разговорился с незнакомцем о дальних маршрутах и ушёл без половины вещей. Сам виноват, но вдруг они ещё там?",
         "An old navigator", "Popped in for a cup of tea, got chatting about far-off routes and walked out without half my things. My fault, but maybe they're still there?"),
    ]),
})

_add("potions", ("Башня зельеваров", "The Potion Tower"), {
    "vial": ("пузырёк с зельем", "внутри зелёное, сверху пробка – не пить!", "green potion vial", "green inside, corked tight, do not sip"),
    "quill": ("гусиное перо", "белое, скрипучее, делает со мной уроки", "white quill", "white, scratchy, does my homework with me"),
    "wand": ("волшебная палочка", "тонкая, деревянная, слушается не всегда", "wooden wand", "slender, wooden, obeys me most days"),
    "mortar": ("ступка с пестиком", "толку в ней травы на весь класс", "mortar and pestle", "I grind herbs in it, rather loudly"),
    "toad": ("глиняная жаба", "зелёная, глиняная, сидит на учебниках", "ceramic toad", "clay, green, sits on my textbooks"),
    "crystalball": ("хрустальный шар", "круглый, а будущее в нём туманится", "crystal ball", "round and foggy with tomorrow"),
    "scroll": ("свиток с лентой", "перевязан ленточкой, внутри рецепт", "scroll with a ribbon", "tied with a ribbon, a recipe inside"),
    "hourglass": ("песочные часы", "пересыпают время сверху вниз", "brass hourglass", "pours time from top to bottom"),
    "mushroom": ("мухомор", "красный в белый горошек, только для зелий", "spotted toadstool", "red with white spots, for brewing only"),
    "ink": ("чернильница", "тёмная бутылочка, пачкает пальцы", "bottle of ink", "a dark little bottle, stains my fingers"),
    "key": ("резной ключик", "латунный, с завитками, от моего сундучка", "ornate brass key", "curly brass, opens my little chest"),
    "candle": ("огарок свечи", "оплыл, а читать при нём уютно", "candle stub", "melted short, still good for reading"),
    "feather": ("огненное перо", "длинное, алое и чуть тёплое", "red firebird feather", "long, scarlet, and a little warm"),
    "spoon": ("серебряная ложка", "длинная, помешивает зелье только по часовой", "long silver spoon", "stirs potions clockwise, never the other way"),
    "book": ("книжка заклинаний", "крошечная, кожаная, вся в закладках", "tiny spell book", "small, leather, full of bookmarks"),
    "owl": ("латунная сова", "сидит на полке и никогда не ухает", "brass owl", "perches on a shelf, never hoots"),
}, {
    "potions": ("Класс зельеварения", "The Potions Classroom", [
        ("Ученица первого года", "На уроке котёл зашипел, все кинулись врассыпную, а мои вещи так и остались лежать по всему классу. Учитель строгий – найдите до звонка!",
         "A first-year pupil", "A cauldron hissed in class, we all scattered, and my things stayed behind all over the room. The master is strict – please find them before the bell!"),
        ("Профессор травоведения", "Одолжила коллеге свой ящик, а вернулся он полупустым. Коллега клянётся, что всё на полках, но среди тысячи банок разве разглядишь?",
         "The herbology professor", "I lent a colleague my kit and got it back half empty. He swears it's all on the shelves – but who can spot anything among a thousand jars?"),
    ]),
    "potions_2": ("Совятня под крышей", "The Owl Loft", [
        ("Ученик, который ждёт письма", "Полез в совятню проверить почту, а сова взлетела и смахнула крылом всё, что я держал. Теперь мои вещи где-то в соломе.",
         "A pupil waiting for a letter", "I climbed up to check the post and an owl took off and swept everything out of my arms. My things are in the straw somewhere."),
        ("Смотритель совятни", "Совы тащат сюда всё блестящее со всего замка. У моей двери уже очередь из учеников – может, разберёте завалы?",
         "The owl-keeper", "The owls bring every shiny thing in the castle up here. There's a queue of pupils at my door – could you dig through the straw?"),
    ]),
    "potions_3": ("Библиотека замка", "The Castle Library", [
        ("Старшекурсник перед экзаменом", "Готовился всю ночь и уснул прямо на книгах. Проснулся – а мои вещи разбрелись по полкам, будто сами пошли читать.",
         "A senior before exams", "I studied all night and fell asleep on the books. When I woke, my things had wandered off along the shelves as if to do some reading."),
        ("Библиотекарша", "Ученики забывают мелочи между страниц и на стремянках, а спрашивают потом с меня. Тишина у нас строгая, так что ищите шёпотом.",
         "The librarian", "Pupils leave their bits between pages and on the ladders, then come asking me. We keep strict silence here, so search on tiptoe."),
    ]),
})

_add("dinosaurs", ("Остров гигантов", "Island of Giants"), {
    "fossil": ("аммонит", "каменная спиралька, старше всех прабабушек", "ammonite fossil", "a stone spiral older than anyone's granny"),
    "brush": ("мягкая кисточка", "смахиваю ею пыль с миллионов лет", "soft dig brush", "dusts off a few million years at a time"),
    "egg": ("пятнистое яйцо", "большое, в крапинку, вдруг кто вылупится", "speckled egg", "big, freckled, might hatch any day"),
    "tooth": ("окаменелый зуб", "длинный, острый, но давно не кусается", "fossil tooth", "long and sharp, but done biting long ago"),
    "amber": ("кусочек янтаря", "медовый камушек с комариком внутри", "piece of amber", "a honey-coloured pebble with a gnat inside"),
    "radio": ("рация", "шипит и всё время говорит «приём»", "walkie-talkie", "crackles and says \"over\" a lot"),
    "hammer": ("молоток геолога", "стучит по камням, пока те не раскроются", "rock hammer", "taps rocks until they tell their secrets"),
    "flashlight": ("жёлтый фонарик", "жёлтый, для тёмных пещер и палаток", "yellow flashlight", "yellow, for dark caves and tents"),
    "hat": ("панама", "широкие поля – хоть от солнца, хоть от дождя", "safari hat", "wide brim, sun or rain"),
    "canteen": ("армейская фляга", "булькает на поясе при каждом шаге", "army canteen", "sloshes on my belt as I walk"),
    "feather": ("полосатое перо", "большое, в полоску, и точно не куриное", "striped feather", "big and striped, no chicken grew this"),
    "claw": ("окаменелый коготь", "изогнутый, как серп, и очень старый", "fossil claw", "curved like a sickle, very, very old"),
    "binoculars": ("бинокль", "приближает то, к чему лучше не подходить", "binoculars", "bring close what's best kept far"),
    "compass": ("полевой компас", "без него в джунглях ходишь кругами", "field compass", "without it the jungle walks you in circles"),
    "leaf": ("отпечаток листа", "камень, а в нём древний листик", "fossil leaf", "a stone with an ancient leaf pressed in"),
    "syringe": ("дротик со снотворным", "чтобы большие звери немножко вздремнули", "tranquiliser dart", "helps very big animals take a nap"),
}, {
    "dinosaurs": ("Хижина в джунглях", "The Jungle Field Hut", [
        ("Студентка-палеонтолог", "Первый сезон на раскопках, а я уже растеряла в хижине половину снаряжения. Руководитель пока не знает – выручите?",
         "A palaeontology student", "First season on the dig and I've already lost half my kit in the hut. My supervisor doesn't know yet – could you help?"),
        ("Водитель экспедиционного джипа", "Затащил ящики в хижину, тут хлынул ливень, все забегали, и мои вещи перемешались с костями. Где моё, а где ископаемое?",
         "The expedition jeep driver", "I hauled the crates in, a downpour hit, everyone rushed about, and my things got mixed up with the bones. Now I can't tell mine from the fossils."),
    ]),
    "dinosaurs_2": ("Заросший центр для туристов", "The Overgrown Visitor Centre", [
        ("Бывший экскурсовод", "Когда-то я водил здесь экскурсии, а в день закрытия второпях оставил свои вещи. Джунгли всё оплели, но вдруг они ещё там.",
         "A former tour guide", "I used to run tours here, and on closing day I left my things behind in the rush. The jungle has moved in since, but they might still be there."),
        ("Фотограф журнала о природе", "Снимала огромный скелет, пятилась, чтобы влез целиком, и уронила сумку в лианы. Без своих мелочей домой не поеду.",
         "A nature-magazine photographer", "I was shooting the giant skeleton, kept backing up to fit it all in, and dropped my bag into the vines."),
    ]),
    "dinosaurs_3": ("Ясли для детёнышей", "The Hatchling Nursery", [
        ("Ночная нянька детёнышей", "Малыши вылупились все разом, я металась от одного к другому и раскидала вещи по всей лаборатории. Поищите, пока они спят.",
         "The hatchling night nanny", "They all hatched at once, I dashed from one to the next and scattered my things across the lab. Please look while they're asleep."),
        ("Ветеринар экспедиции", "Детёныши утаскивают всё, что блестит или пахнет, и прячут под лампами. Рук мне уже не хватает – и вещей тоже.",
         "The expedition vet", "The little ones drag off anything shiny or smelly and hide it under the warm lamps. I'm running out of hands – and things."),
    ]),
})

_add("forge", ("Подгорное королевство", "The Under-Mountain Realm"), {
    "ring": ("перстень с камнем", "серебряный, а камень синий, как озеро", "silver ring", "silver, with a stone as blue as a lake"),
    "gem": ("рубин", "красный, гранёный, горит без огня", "red gem", "cut red, glows with no fire"),
    "hammer": ("кузнечный молоток", "маленький, а звенит по железу, как колокол", "smith's hammer", "small, but rings like a bell on iron"),
    "tongs": ("клещи", "держат горячее, чтобы мне не пришлось", "iron tongs", "hold the hot stuff so I don't have to"),
    "horn": ("питьевой рог", "резной, полный – по праздникам", "drinking horn", "carved, and full on feast days"),
    "pipe": ("длинная трубка", "длинная, пускает дым колечками", "long pipe", "long, puffs little rings"),
    "lantern": ("шахтёрский фонарь", "светит там, куда солнце не заглядывает", "miner's lantern", "shines where the sun never gets to"),
    "map": ("старая карта", "сложена вчетверо, ведёт к жиле", "folded old map", "folded in four, leads to a seam"),
    "coin": ("золотая монета", "большая, круглая, звонко падает на камень", "big gold coin", "big, round, rings loud on stone"),
    "key": ("тяжёлый ключ", "железный, тяжёлый, от кладовой", "heavy iron key", "heavy iron, opens the storeroom"),
    "pick": ("маленькая кирка", "весь день стучит по скале", "small pickaxe", "knocks on rock all day long"),
    "helmet": ("железный шлем", "круглый и гудит, если постучать", "iron helmet", "round, and hums if you knock it"),
    "mug": ("оловянная кружка", "тяжёлая, а пиво в ней пенится", "pewter mug", "heavy, and the ale foams in it"),
    "chain": ("моток цепи", "звено к звену, сама сковала", "coil of chain", "link by link, forged it myself"),
    "bread": ("круглый каравай", "румяный, утром ещё тёплый был", "round loaf", "golden crust, warm this morning"),
    "dagger": ("кинжал в ножнах", "короткий, в ножнах, подарок деда", "sheathed dagger", "short, sheathed, a gift from Grandad"),
}, {
    "forge": ("Подгорная кузня", "The Deep Forge", [
        ("Подмастерье кузнеца", "Мастер велел раздувать мехи, а я загляделся на огонь и раскидал инструменты по залу. Заметит – чистить мне котлы до зимы.",
         "The smith's apprentice", "Master told me to work the bellows, I stared at the fire instead and scattered tools all over the hall. If he notices, I'm scrubbing pots till winter."),
        ("Рудокопша из нижнего штрека", "Привезла тележку руды, а на обратном пути колесо подскочило на ступеньке, и мои пожитки рассыпались между наковальнями.",
         "A miner from the lowest tunnel", "I brought up a cart of ore, the wheel bounced on a step on the way back, and all my belongings spilled among the anvils."),
    ]),
    "forge_2": ("Пиршественный зал", "The Feasting Hall", [
        ("Седобородый сказитель", "Три дня пировали, я рассказывал о славных предках и размахивал руками. К концу пира – ни кружки, ни трубки, ни памяти.",
         "A grey-bearded storyteller", "We feasted three days, I told tales of great-great-grandfathers and waved my arms about. By the end: no mug, no pipe, no memory."),
        ("Повариха подгорной кухни", "Гости после пира разошлись, а под столами – целые россыпи вещей. Мои тоже там, я точно ставила их на край стола.",
         "The under-mountain cook", "After the feast the guests went home and left heaps of things under the tables. Mine are there too – I set them on the edge, I'm sure."),
    ]),
    "forge_3": ("Сокровищница под горой", "The Hoard Beneath the Mountain", [
        ("Счетовод королевской казны", "Пересчитывал монеты, сбился на сто тысяч семнадцатой и с горя уронил свои вещи прямо в груду золота. Попробуйте их там разглядеть.",
         "The royal treasury counter", "I lost count at one hundred thousand and seventeen and, in despair, dropped my things into the gold. Good luck spotting them in there."),
        ("Молодой стражник", "Первая ночь на посту – так боялся задремать, что ходил кругами и всё растерял. Хорошо хоть сам не потерялся.",
         "A young guard", "First night on watch in the hoard, so afraid of nodding off I paced in circles and lost everything. At least I didn't lose myself."),
    ]),
})

_add("garage", ("Ночные гонщики", "Night Racers"), {
    "plug": ("свеча зажигания", "маленькая, а без неё мотор молчит", "spark plug", "tiny, but the engine stays quiet without it"),
    "keys": ("ключ от машины", "на брелоке, будит моего красавца", "car key", "on a keyring, wakes up my beauty"),
    "wrench": ("торцевой ключ", "трещит, когда крутишь гайку", "socket wrench", "clicks every time I turn a nut"),
    "cap": ("бейсболка", "козырьком назад – на удачу", "baseball cap", "peak to the back, for luck"),
    "trophy": ("гоночный кубок", "маленький, золотой, за первое место", "racing trophy", "small, golden, first place"),
    "gauge": ("манометр", "круглый, стрелка дрожит от давления", "pressure gauge", "round, its needle trembles under pressure"),
    "cassette": ("аудиокассета", "с ней машина едет быстрее", "cassette tape", "the car goes faster with it playing"),
    "sunglasses": ("тёмные очки", "в них и ночью солнечно", "sunglasses", "make even night look sunny"),
    "soda": ("банка газировки", "шипит, когда открываешь", "soda can", "hisses when you crack it open"),
    "gloves": ("перчатки водителя", "с дырочками, руль в них не скользит", "driving gloves", "little holes, the wheel never slips"),
    "dice": ("плюшевые кубики", "мягкие, висели над рулём", "fuzzy dice", "soft, used to dangle from my mirror"),
    "piston": ("поршень", "весь день ходит в моторе вверх-вниз", "engine piston", "goes up and down all day in the engine"),
    "oilcan": ("маслёнка", "с длинным носиком, мотор её обожает", "oil can", "long spout, the engine's favourite drink"),
    "flag": ("клетчатый флаг", "чёрно-белый, им машут на финише", "chequered flag", "black and white, waved at the finish"),
    "bracelet": ("кожаный браслет", "на запястье, подарок сестры", "leather bracelet", "round my wrist, a gift from my sister"),
    "burger": ("бургер в бумаге", "завёрнут в бумагу, ещё тёплый", "wrapped burger", "in paper, still warm, my dinner"),
}, {
    "garage": ("Гоночный гараж", "The Night Garage", [
        ("Механик в промасленной куртке", "Перебирал мотор до рассвета, клал детали куда попало и сам запутался. Утром гонка, а моих вещей нет!",
         "A mechanic in an oily jacket", "Rebuilt an engine till sunrise, set parts down anywhere and got myself in a muddle. Race is in the morning and my stuff is gone!"),
        ("Младшая сестра гонщика", "Брат разрешил посидеть в гараже, пока чинит машину. Я разложила всё на диване, задремала – и где теперь всё?",
         "The racer's little sister", "My brother let me hang out while he fixed the car. I spread everything on the sofa, dozed off – and now where is it all?"),
    ]),
    "garage_2": ("Закусочная у трассы", "The Highway Diner", [
        ("Официантка ночной смены", "Гонщики завалились после заезда, шумели до трёх ночи и уехали, бросив в кабинках кучу вещей. Пирог, кстати, тоже не доели.",
         "The night-shift waitress", "The racers rolled in after the run, stayed loud till 3 a.m. and drove off leaving a pile of stuff in the booths. They didn't finish their pie either."),
        ("Дальнобойщик дядя Миша", "Заехал на кусок пирога, сел у музыкального автомата и, похоже, оставил там полкармана. Вернусь через неделю – сберегите.",
         "Big Mike, long-haul trucker", "Stopped for a slice of pie, sat by the jukebox and seem to have left half a pocketful there. I'm back next week – keep it for me?"),
    ]),
    "garage_3": ("Подземная парковка", "The Underground Car Meet", [
        ("Диджей автосходки", "Ставил музыку до утра, а когда все начали разъезжаться, забыл свои мелочи на колонках. Охранник говорит: ищите сами.",
         "The car-meet DJ", "Played music till dawn, and when everyone started rolling out I left all my bits on the speakers. The guard says find them yourself."),
        ("Хозяйка синего купе", "Открыла капот похвастаться мотором, вокруг собралась толпа, и вещи из салона как-то разошлись по всей парковке.",
         "Owner of the blue coupé", "I popped the hood to show off the engine, a crowd gathered, and the stuff from my car somehow drifted across the car park."),
    ]),
})

_add("spylab", ("Секретный отдел", "The Secret Department"), {
    "watch": ("часы с секретом", "странный циферблат, умеет больше, чем тикать", "trick wristwatch", "an odd dial that does more than tick"),
    "pen": ("золотая ручка", "пишет, но не только", "gold pen", "writes, among other things"),
    "lighter": ("серебряная зажигалка", "блестит, щёлкает и умеет хранить тайны", "silver lighter", "clicks, sparkles, keeps its secrets"),
    "cufflink": ("запонка", "одна, а нужна пара к манжетам", "cufflink", "one of a pair, for a very good shirt"),
    "chip": ("фишка казино", "круглая, везучая только иногда", "casino chip", "round, and lucky only sometimes"),
    "film": ("капсула с плёнкой", "крошечная, а в ней целый архив", "microfilm canister", "tiny, with a whole archive inside"),
    "lipstick": ("помада", "красит губы и, говорят, не только", "lipstick", "colours lips, and perhaps a little more"),
    "key": ("ключик от сейфа", "маленький ключ от большого секрета", "small safe key", "small key, big secret"),
    "glass": ("бокал с оливкой", "оливка на дне, остался у рулетки", "cocktail glass", "an olive at the bottom, left by the roulette"),
    "camera": ("шпионская камера", "крошечная, снимает без вспышки", "spy camera", "tiny, snaps without a flash"),
    "passport": ("паспорт", "а внутри чужое имя", "passport", "has someone else's name inside"),
    "dart": ("крошечный дротик", "меньше спички, а летит далеко", "tiny dart", "smaller than a matchstick, flies far"),
    "ring": ("перстень-печатка", "им я запечатываю письма", "signet ring", "I seal my letters with it"),
    "card": ("туз", "старшая карта в колоде", "ace playing card", "the highest card in the deck"),
    "bowtie": ("чёрная бабочка", "к смокингу, сама не летает", "black bow tie", "goes with a dinner jacket, doesn't fly"),
    "shoe": ("ботинок с тайником", "в каблуке у него секрет", "trick-heel shoe", "keeps a secret in its heel"),
}, {
    "spylab": ("Лаборатория хитрых штук", "The Gadget Laboratory", [
        ("Новый лаборант отдела", "В первый же день разложил приборы для проверки, отошёл за чаем – а их перепутали со списанными. Уволят, если не найду.",
         "The department's new lab assistant", "Day one: I laid out gadgets to test, went for tea, and they got mixed up with the scrap. I'll be sacked if I don't find them."),
        ("Агент под прикрытием", "Назвать себя не могу, а попросить могу: перед заданием я оставил в лаборатории снаряжение. Найдите его, будьте добры, без шума.",
         "An agent under cover", "I can't give my name, but I can ask: I left my kit in the lab before a mission. Find it, please, and quietly."),
    ]),
    "spylab_2": ("Казино у гавани", "The Harbour Casino", [
        ("Крупье с улыбкой", "После вечерней игры в зале остаётся больше вещей, чем фишек. Хозяева вот-вот хватятся – помогите разобрать.",
         "A smiling croupier", "After the evening games there are more things left in the room than chips. Their owners will be back any minute – help me sort them?"),
        ("Дама в изумрудном платье", "Танцевала у бара, выиграла в рулетку и так обрадовалась, что рассыпала всю сумочку по залу.",
         "The lady in the emerald dress", "I danced by the bar, won at roulette and was so thrilled I spilled my handbag across the whole room."),
    ]),
    "spylab_3": ("Логово в вулкане", "The Volcano Hideout", [
        ("Техник из логова", "Хозяин логова уехал в отпуск, нас распустили по домам, а я в суматохе забыл вещи у пульта. Там жарковато – лава рядом.",
         "A technician from the hideout", "The boss went on holiday, we were all sent home, and in the rush I left my things by the console. It's warm in there – mind the lava glow."),
        ("Смотритель аквариума", "Кормил рыбок – только золотых, честное слово! – и всё выпало из карманов. Пульт мигает, а я ничего не вижу.",
         "The aquarium keeper", "I was feeding the fish – goldfish only, honest! – and everything fell out of my pockets. The console keeps blinking and I can't see a thing."),
    ]),
})

_add("noir", ("Город дождей", "City of Rain"), {
    "magnifier": ("лупа", "увеличивает всё, кроме гонорара", "magnifying glass", "makes everything bigger except my pay"),
    "badge": ("жетон", "показываю его в дверях, и мне отвечают", "metal badge", "shown at doorways to get answers"),
    "flask": ("фляжка", "плоская, живёт в нагрудном кармане", "hip flask", "flat, lives in my breast pocket"),
    "fedora": ("фетровая шляпа", "поля широкие, дождь не страшен", "fedora", "wide brim, the rain can't touch me"),
    "cards": ("колода карт", "пятьдесят две, а нужной вечно нет", "deck of cards", "fifty-two, and never the one I need"),
    "bullet": ("латунная гильза", "пустая, латунная, улика по делу", "brass casing", "empty, brass, evidence in a case"),
    "photo": ("старая фотография", "пожелтела, а на ней та самая улица", "old photograph", "yellowed, shows that very street"),
    "matches": ("спичечный коробок", "из бара на углу, осталось две спички", "matchbook", "from the bar on the corner, two left"),
    "keys": ("связка ключей", "звенит, и все от разных дверей", "ring of keys", "jingles, each one for a different door"),
    "lighter": ("зажигалка", "щёлк – и темнота отступает", "lighter", "click, and the dark gets smaller"),
    "cup": ("чашка кофе", "остыла, пока я думал", "coffee cup", "went cold while I was thinking"),
    "glove": ("кожаная перчатка", "чёрная, вторая дома скучает", "leather glove", "black, and its twin is waiting at home"),
    "rose": ("красная роза", "колючая, алая, для одной особы", "red rose", "thorny, red, for someone special"),
    "whistle": ("полицейский свисток", "свистнешь – и весь квартал проснётся", "police whistle", "one blow wakes the whole block"),
    "pocketwatch": ("карманные часы", "на цепочке, вечно спешат на пять минут", "pocket watch", "on a chain, always five minutes fast"),
    "gargoyle": ("каменная горгулья", "маленькая, каменная, родом с крыши", "stone gargoyle", "small, stony, born on a rooftop"),
}, {
    "noir": ("Контора сыщика", "The Detective's Office", [
        ("Сыщик в отставке", "Сорок лет искал чужие пропажи, а теперь растерял свои – в собственной конторе. Стыдно, но иду к вам.",
         "A retired private eye", "Forty years finding other people's things, and now I've lost my own – in my own office. Embarrassing, but here I am."),
        ("Секретарша сыщика", "У шефа на столе такой беспорядок, что мои вещи утонули в бумагах. Он называет это системой. А я – работой для вас.",
         "The detective's secretary", "The boss's desk is such a mess my things have sunk under the papers. He calls it a system. I call it a job for you."),
    ]),
    "noir_2": ("Мокрая крыша", "The Rainy Rooftop", [
        ("Прачка с верхнего этажа", "Снимала бельё перед ливнем, торопилась и растеряла всё из передника между трубами. Там скользко – вы уж поосторожнее.",
         "The washerwoman from the top floor", "I was taking in the laundry before the downpour, rushed, and lost everything from my apron among the chimneys. Mind the wet tiles."),
        ("Смотритель прожектора", "Каждую ночь поднимаюсь включать большой прожектор, и каждую ночь ветер что-нибудь у меня уносит. Сегодня, похоже, всё сразу.",
         "The searchlight keeper", "Every night I climb up to switch on the big searchlight, and every night the wind takes something. Tonight, it seems, everything."),
    ]),
    "noir_3": ("Закулисье театра", "The Theatre Backstage", [
        ("Суфлёр", "Весь спектакль просидел в будке, а в антракте прилёг на сундук за кулисами. Проснулся – мои вещи разбрелись по реквизиту.",
         "The prompter", "Sat in my box the whole play, then lay down on a trunk backstage at the interval. Woke up and my things had joined the props."),
        ("Примадонна", "Переодевалась так быстро, что мелочи разлетались по всей гримёрке. Без них на сцену не выйду – это мои талисманы!",
         "The leading lady", "I changed costumes so fast my little things flew all over the dressing room. I won't go on without them – they're my lucky charms!"),
    ]),
})

_add("pirates", ("Пиратская бухта", "Pirate Cove"), {
    "compass": ("латунный компас", "выведет домой через любое море", "brass compass", "steers me home across any sea"),
    "doubloon": ("дублон", "золотой, с чеканкой, мой самый первый", "gold doubloon", "stamped gold, my very first"),
    "spyglass": ("подзорная труба", "раздвигается и приближает горизонт", "spyglass", "slides out and pulls the horizon close"),
    "hook": ("капитанский крюк", "железный, блестящий, гордость капитана", "captain's hook", "shiny iron, the captain's pride"),
    "bottle": ("бутылка рома", "пузатая, с пробкой, пахнет пряностями", "rum bottle", "round-bellied, corked, smells of spice"),
    "skull": ("подсвечник-череп", "с виду костяной, а просто держит свечку", "skull candlestick", "looks bony, but just holds a candle"),
    "pearl": ("крупная жемчужина", "белая, гладкая, со дна лагуны", "big pearl", "smooth and white, from the lagoon floor"),
    "dagger": ("кривой кинжал", "в серебре, а режет только канаты", "curved dagger", "silver-handled, only ever cuts rope"),
    "hat": ("треуголка", "три угла, и все смотрят в море", "tricorn hat", "three corners, all pointing out to sea"),
    "key": ("ключ от сундука", "старый, тяжёлый, от самого главного сундука", "chest key", "old, heavy, opens the most important chest"),
    "map": ("карта сокровищ", "крестик на ней знает, где копать", "treasure map", "its little cross knows where to dig"),
    "feather": ("перо попугая", "зелёное с красным, попугай не жадный", "parrot feather", "green and red, the parrot didn't mind"),
    "ring": ("золотая серьга", "колечко в ухе, на удачу", "gold earring", "a little hoop, worn for luck"),
    "shell": ("большая ракушка", "витая, а в ней шумит прибой", "conch shell", "twisty, with the surf singing inside"),
    "cannonball": ("пушечное ядро", "круглое, тяжёлое, береги ноги", "cannonball", "round, heavy, keep it off your toes"),
    "bell": ("корабельный колокол", "звонит каждые полчаса вахты", "ship's bell", "rings every half hour of the watch"),
}, {
    "pirates": ("Каюта капитана", "The Captain's Cabin", [
        ("Кок с «Весёлой селёдки»", "Капитан позвал меня в каюту попробовать новый суп, а качка была сильная, и всё из моих карманов разъехалось по углам.",
         "Cook of the Merry Herring", "The captain called me in to taste a new soup, the sea was rough, and everything in my pockets slid all over the cabin."),
        ("Юнга Тимка", "Капитан доверил мне прибрать каюту, а я так хитро распихал всё по сундукам, что сам не найду. Выручите, пока не заметили!",
         "Tim the cabin boy", "The captain let me tidy his cabin, and I hid everything in the chests so cleverly that I can't find it myself. Help before he notices!"),
    ]),
    "pirates_2": ("Таверна в порту", "The Harbour Tavern", [
        ("Хозяйка таверны", "Вчера в порт зашли сразу три корабля, и к утру под столами осталось полморя вещей. Мои тоже где-то среди них.",
         "The tavern landlady", "Three ships came into port at once yesterday, and by morning half the sea's worth of stuff was under the tables. Mine's in there too."),
        ("Старый боцман", "Травил байки за кружкой и так размахался, что все мои пожитки разлетелись по таверне. Байка, правда, вышла славная.",
         "An old bosun", "I was telling tall tales over a mug and waved my arms so much my belongings flew all over the tavern. Good tale, though."),
    ]),
    "pirates_3": ("Пещера с кладом", "The Treasure Cave", [
        ("Картограф-неудачник", "Двадцать лет рисовал карты к этой пещере, наконец доплыл – и на радостях рассыпал свои вещи прямо в золото.",
         "A luckless map-maker", "Twenty years drawing maps to this cave, I finally got here – and in my joy I spilled my things right into the gold."),
        ("Дочка смотрителя маяка", "Мы с папой приплыли на лодке посмотреть пещеру, я играла у лагуны и растеряла всё, что взяла. Папа говорит, вы поможете.",
         "The lighthouse keeper's daughter", "Dad and I rowed out to see the cave, I played by the lagoon and lost everything I'd brought. Dad says you can help."),
    ]),
})

_add("toys", ("Когда все уснули", "When the House Sleeps"), {
    "top": ("юла", "кружится, пока голова не закружится", "spinning top", "twirls until it gets dizzy"),
    "soldier": ("оловянный солдатик", "стойкий, стоит на посту у кровати", "tin soldier", "stands on guard by my bed"),
    "ball": ("полосатый мячик", "в полоску и прыгает выше меня", "striped ball", "stripy, bounces higher than me"),
    "yoyo": ("йо-йо", "вниз-вверх на верёвочке", "yo-yo", "down and up on a string"),
    "block": ("деревянный кубик", "с него начинается каждая башня", "wooden block", "the bottom of every tower I build"),
    "rocket": ("игрушечная ракета", "улетела к звёздам, а может, под кровать", "toy rocket", "flew to the stars, or maybe under the bed"),
    "car": ("гоночная машинка", "быстрая, жужжит по ковру", "toy race car", "zooms across the rug, vroom"),
    "duck": ("резиновая уточка", "плавает в ванне и пищит", "rubber duck", "floats in the bath and squeaks"),
    "crayon": ("восковой мелок", "рисует солнце на обоях (прости, мама)", "crayon", "draws suns on the wallpaper (sorry, Mum)"),
    "dino": ("игрушечный динозавр", "рычит только понарошку", "toy dinosaur", "only roars pretend roars"),
    "marble": ("стеклянный шарик", "внутри у него свернулась радуга", "glass marble", "has a rainbow curled up inside"),
    "whistle": ("свистулька", "свистит так, что кот уходит", "toy whistle", "whistles so loud the cat leaves"),
    "train": ("паровозик", "чух-чух по рельсам вокруг ковра", "toy engine", "choo-choos around the rug"),
    "star": ("светящаяся звёздочка", "днём спит, ночью светит с потолка", "glow star", "sleeps by day, glows on the ceiling at night"),
    "sock": ("полосатый носок", "один, второй сбежал", "striped sock", "one of two, the other ran away"),
    "horse": ("игрушечная лошадка", "маленькая, скачет только в руках", "toy horse", "little, gallops only in my hands"),
}, {
    "toys": ("Детская при луне", "The Moonlit Nursery", [
        ("Лёва, шесть лет", "Мама сказала убрать игрушки, а я лёг спать, и к утру они все разбежались. Мама не верит. А вы поверите?",
         "Leo, aged six", "Mum told me to tidy my toys, I went to sleep instead, and by morning they'd all run off. Mum doesn't believe me. Do you?"),
        ("Бабушка-рукодельница", "Сшила внуку лоскутное одеяло, примеряла его на кровать и растеряла в детской свои мелочи. Там столько игрушек – не разберёшь.",
         "A grandma who sews", "I made my grandson a patchwork quilt and lost my bits in his room while fitting it. So many toys in there, I can't tell what's what."),
    ]),
    "toys_2": ("Под кроватью", "Under the Bed", [
        ("Мама близнецов", "Под кроватью у близнецов живёт всё, что пропало в доме за год. Я туда уже не помещаюсь, а у вас и фонарик, и Барсук.",
         "Mum of twins", "Everything lost in our house this year lives under the twins' bed. I don't fit under there any more, but you have a torch and Badger."),
        ("Соня с фонариком", "Полезла под кровать за мячиком, а нашла пыль и кучу чужих вещей. Мячика нет. Пожалуйста, поищите лучше, чем я!",
         "Sophie with a torch", "I crawled under the bed for my ball and found dust and a heap of other things. No ball. Please look harder than me!"),
    ]),
    "toys_3": ("Чердак с игрушками", "The Attic Toy Box", [
        ("Папа, который вырос", "Разбирал чердак и нашёл свои старые игрушки, только половины не хватает. Хочу отдать сыну всё, во что играл сам.",
         "A dad who grew up", "I was sorting the attic and found my old toys, but half are missing. I want to give my son everything I once played with."),
        ("Кукольник из соседнего дома", "Пришёл починить кукольный домик, разложил вещи и заигрался с железной дорогой. Теперь они все попрятались в тоннелях.",
         "The puppet-maker next door", "I came to mend the dollhouse, set my things down and got carried away with the train set. Now they've all hidden in the tunnels."),
    ]),
})

# --- games ---------------------------------------------------------------------------------------------------
_add("clouds", ("Облачное королевство", "The Cloud Kingdom"), {
    "coin": ("золотая монетка", "кругленькая, звенит, если подпрыгнуть", "gold coin", "round, and jingles when you jump"),
    "star": ("золотая звёздочка", "сияет, будто с неба упала", "golden star", "shines like it fell from the sky"),
    "key": ("золотой ключик", "открывает дверь на следующий остров", "golden key", "opens the door to the next island"),
    "feather": ("белое пёрышко", "лёгкое, с ним прыгается выше", "white feather", "so light, I jump higher with it"),
    "flower": ("ромашка", "белые лепестки, жёлтая серединка", "daisy", "white petals, sunny middle"),
    "crown": ("маленькая корона", "крошечная, золотая, королю жмёт", "little crown", "tiny, golden, pinches the king"),
    "bell": ("золотой колокольчик", "динь-дон – и облака расступаются", "golden bell", "ding, and the clouds part"),
    "shell": ("домик улитки", "пустой, хозяйка давно съехала", "snail shell", "a little house whose owner moved out"),
    "balloon": ("красный шарик", "рвётся в небо, держите крепче", "red balloon", "always tugging skyward, hold tight"),
    "berry": ("клубничка", "красная, в крапинку и сладкая", "strawberry", "red, freckled, very sweet"),
    "hat": ("соломенная шляпа", "на случай, если облака разбегутся", "straw hat", "for when the clouds wander off"),
    "hammer": ("игрушечный молоток", "стучит, а никому не больно", "toy hammer", "bonks, but never hurts anyone"),
    "block": ("кирпичный блок", "из таких строят мостики", "brick block", "little bridges are made of these"),
    "egg": ("яйцо в горошек", "скоро оттуда кто-то выглянет", "spotted egg", "polka-dotted, someone will peek out soon"),
    "leaf": ("зелёный листок", "летит по ветру от острова к острову", "green leaf", "drifts on the wind between islands"),
    "gem": ("синий камушек", "сверкает, как кусочек неба", "blue gem", "sparkles like a piece of sky"),
}, {
    "clouds": ("Летучие острова", "The Floating Islands", [
        ("Мельник с ветряной мельницы", "Ветер переменился, крылья закрутились быстрее, и мои вещи разлетелись по соседним островам. Прыгать по ним мне уже не по годам.",
         "The windmill miller", "The wind changed, the sails spun faster, and my things scattered across the next islands. I'm too old for all that hopping."),
        ("Девочка из дома-шара", "Наш домик-шар качнуло ветром, всё высыпалось за борт и разлетелось по облакам. Мама говорит, на землю ничего не упало.",
         "A girl from a balloon house", "Our balloon house wobbled in the wind and everything tipped over the side onto the clouds. Mum says none of it reached the ground."),
    ]),
    "clouds_2": ("Замковый двор на облаке", "The Cloud Castle Courtyard", [
        ("Королевский садовник", "Подстригал кусты к празднику, а вещи развешивал на ветках. Теперь их не отличить от цветов.",
         "The royal gardener", "I was trimming the hedges for the festival and hung my things on the bushes. Now I can't tell them from the flowers."),
        ("Маленькая принцесса", "Играла во дворе в прятки и так хорошо спрятала свои сокровища, что сама забыла куда. Только папе-королю не говорите!",
         "A little princess", "I played hide-and-seek in the courtyard and hid my treasures so well I forgot where. Don't tell my father the king!"),
    ]),
    "clouds_3": ("Снежная вершина", "The Snowy Peak", [
        ("Хозяин горной избушки", "Лепил снеговиков у крыльца, а мелочи прятал в сугроб, чтобы не потерять. Ночью замело, и теперь все сугробы одинаковые.",
         "The mountain cabin keeper", "I was building snowmen by the porch and tucked my bits into a snowdrift for safekeeping. Then it snowed, and every drift looks the same."),
        ("Лыжница-путешественница", "Скатилась с ледяной горки так быстро, что рюкзак раскрылся на ходу. Всё моё рассыпалось по склону.",
         "A travelling skier", "I zipped down the ice slide so fast my backpack popped open on the way. Everything's strewn down the slope."),
    ]),
})

_add("tamer", ("Дорога укротителя", "The Tamer's Road"), {
    "basket": ("плетёная корзинка", "круглая, с защёлкой, как раз для пушистика", "creature basket", "round, with a latch, sized for a fluffball"),
    "berry": ("синяя ягода", "малыши за неё всё на свете отдадут", "blue berry", "the little ones would trade anything for it"),
    "badge": ("значок", "блестящий, заслужила его честно", "metal badge", "shiny, I earned it fair and square"),
    "egg": ("узорчатое яйцо", "тёплое, в узорах, там кто-то подрастает", "patterned egg", "warm, patterned, someone's growing inside"),
    "potion": ("лечебный спрей", "пшик – и царапины как не бывало", "healing spray", "one spritz and the scratch is gone"),
    "bell": ("колокольчик", "звякнет – и малыши засыпают", "little bell", "one tinkle and the little ones nod off"),
    "rope": ("моток верёвки", "длинная, выведет из любой пещеры", "coil of rope", "long enough to lead me out of any cave"),
    "candy": ("конфета в фантике", "шуршит, и за неё всё прощают", "wrapped sweet", "rustles, and earns forgiveness"),
    "stone": ("тёплый камень", "рыжий и всегда тёплый, будто внутри огонёк", "warm ember stone", "orange and always warm, like a tiny fire"),
    "map": ("карта городка", "все тропинки от лавки до пруда", "town map", "every path from the shop to the pond"),
    "cap": ("дорожная кепка", "спасает от солнца в долгой дороге", "travel cap", "keeps the sun off on the long road"),
    "feather": ("голубое пёрышко", "мягкое, кто-то крылатый подарил", "soft blue feather", "a gift from someone with wings"),
    "ribbon": ("ленточка", "повязываю на корзинку, чтобы не спутать", "ribbon", "tied on a basket so I know which is mine"),
    "bowl": ("миска для корма", "малыши стучат по ней, когда голодны", "food bowl", "the little ones bang it when they're hungry"),
    "brush": ("щётка для шёрстки", "расчёсывает пух, и все мурлычут", "grooming brush", "brushes fluff until everyone purrs"),
    "bone": ("игрушечная косточка", "резиновая, Барсук бы оценил", "toy bone", "rubbery – Badger would approve"),
}, {
    "tamer": ("Лавка у дороги", "The Roadside Shop", [
        ("Хозяйка лавки", "Пушистики проснулись раньше меня и устроили на полках переполох. Теперь товар лежит где угодно, только не на месте.",
         "The shopkeeper", "The fluffballs woke up before me and had a party on the shelves. Now everything's anywhere except where it belongs."),
        ("Юный укротитель в пути", "Заскочил за ягодами, пересчитывал своих малышей и вывалил всё из рюкзака на прилавок. Вышел – а рюкзак почти пустой.",
         "A young tamer on the road", "I dropped in for berries, counted my little ones and emptied my backpack onto the counter. Walked out with it nearly empty."),
    ]),
    "tamer_2": ("Тропа в высокой траве", "The Tall-Grass Path", [
        ("Девочка с сачком", "Гонялась за синей стрекозой по высокой траве и не заметила, как всё растеряла. Стрекозу, кстати, тоже упустила.",
         "A girl with a butterfly net", "I chased a blue dragonfly through the tall grass and never noticed I was losing everything. Didn't catch the dragonfly either."),
        ("Пастух пушистиков", "Малыши обожают прятать мои вещи в траве и смотреть, как я ищу. Я уже выбился из сил, а им всё весело.",
         "A fluffball herder", "The little ones love hiding my things in the grass and watching me hunt. I'm worn out; they're having a ball."),
    ]),
    "tamer_3": ("Лечебница для зверушек", "The Creature Clinic", [
        ("Медсестра лечебницы", "Утром была такая очередь, что я раскладывала вещи посетителей по скамейкам и всё перепутала. Помогите вернуть хозяевам!",
         "The clinic nurse", "The morning queue was so long I parked visitors' things on the benches and got them all mixed up. Help me give them back!"),
        ("Дедушка с простуженным пушистиком", "Сидел в приёмной, гладил малыша и не заметил, как он вытащил всё из моих карманов. Он уже здоров, а вещей нет.",
         "A grandpa with a sniffly fluffball", "I sat in the waiting room petting my little one and never noticed him emptying my pockets. He's well now; my things are gone."),
    ]),
})

_add("blocks", ("Кубический край", "Cube Country"), {
    "pickaxe": ("квадратная кирка", "вся из квадратиков, а камень берёт", "blocky pickaxe", "made of squares, still cracks stone"),
    "torch": ("кубический факел", "квадратный огонёк для шахты", "blocky torch", "a square little flame for the mine"),
    "diamond": ("кубический алмаз", "голубой, редкий, копал три дня", "blocky diamond", "pale blue, rare, took three days to dig"),
    "apple": ("квадратное яблоко", "хрустит, хоть и с углами", "square apple", "crunchy, despite the corners"),
    "sword": ("кубический меч", "весь из квадратиков, машу им понарошку", "blocky sword", "all squares, only swung in play"),
    "bucket": ("квадратное ведро", "носит воду и не прольёт ни кубика", "square bucket", "carries water without spilling a cube"),
    "egg": ("квадратное яйцо", "курица, видно, была не в духе", "square egg", "the hen must have had a funny day"),
    "book": ("кубическая книга", "толстая, а внутри рецепты из кубиков", "blocky book", "thick, full of block recipes"),
    "compass": ("кубический компас", "стрелка всегда показывает домой", "blocky compass", "its needle always points home"),
    "bread": ("квадратный хлеб", "испечён из трёх снопов пшеницы", "square bread", "baked from three bundles of wheat"),
    "bone": ("кубическая кость", "угловатая, но собаки всё равно рады", "blocky bone", "angular, but dogs don't mind"),
    "flower": ("кубический цветок", "красный, растёт у порога", "blocky flower", "red, grows by my doorstep"),
    "fish": ("квадратная рыбка", "полдня ловил в квадратном пруду", "square fish", "caught after half a day at the square pond"),
    "key": ("кубический ключ", "открывает сундук с припасами", "blocky key", "opens the supply chest"),
    "cookie": ("квадратное печенье", "с шоколадными кубиками", "square cookie", "with chocolate cubes in it"),
    "arrow": ("кубическая стрела", "квадратная, а летит прямо", "blocky arrow", "flies true, though made of squares"),
}, {
    "blocks": ("Хижина из кубов", "The Cube Cabin", [
        ("Строитель квадратных домов", "Пристраивал вторую комнату и выложил всё из сундука на пол, чтобы не мешало. Теперь не отличу свои вещи от стен.",
         "A square-house builder", "I was adding a second room and laid everything from my chest on the floor out of the way. Now I can't tell it from the walls."),
        ("Соседка с овечьей фермы", "Зашла одолжить ведро, засиделась у печки и оставила у соседа полкармана. Сосед уверяет, что всё на полках.",
         "The neighbour from the sheep farm", "I came to borrow a bucket, stayed too long by the furnace and left half my pocket behind. My neighbour says it's all on the shelves."),
    ]),
    "blocks_2": ("Шахта из кубов", "The Cube Mine", [
        ("Рудокоп-первогодка", "Спускался всё глубже, ставил факелы, а свои вещи ронял по пути и не замечал. Вернулся по факелам – вещей нет.",
         "A first-year miner", "I went deeper and deeper, placing torches, and dropped my things along the way without noticing. Came back by the torches – no things."),
        ("Вагонетчица", "Моя вагонетка разогналась на спуске, подпрыгнула на стыке рельсов, и весь груз разлетелся по шахте.",
         "A minecart driver", "My cart picked up speed on the slope, bounced on a rail joint, and the whole load flew across the mine."),
    ]),
    "blocks_3": ("Рынок кубической деревни", "The Cube Village Market", [
        ("Торговец в зелёном фартуке", "Разложил товар на прилавке, а пока менял хлеб на рыбу, мои мелочи перекочевали на чужие прилавки.",
         "The trader in the green apron", "I set out my wares, and while I swapped bread for fish, my odds and ends moved onto other stalls."),
        ("Деревенский звонарь", "Поднимался на колокольню звонить к обеду, и всё из карманов посыпалось на площадь. В колокол я ударил, а вещи так и лежат внизу.",
         "The village bell-ringer", "I climbed up to ring the lunch bell and everything fell out of my pockets onto the square. Rang the bell; my things are still down there."),
    ]),
})

_add("ruins", ("Забытое королевство", "The Forgotten Kingdom"), {
    "horn": ("охотничий рог", "резной, трубит на всю долину", "hunting horn", "carved, booms across the valley"),
    "rune": ("осколок скрижали", "каменный, весь в древних узорах", "carved stone tablet", "stone, covered in ancient patterns"),
    "heart": ("хрустальное сердечко", "прозрачное и тёплое на ладони", "crystal heart", "clear, and warm in my palm"),
    "mask": ("деревянная маска", "резная, для праздничного танца", "wooden mask", "carved, worn for the festival dance"),
    "arrow": ("стрела", "с пёстрым оперением, летит прямо", "arrow", "bright fletching, flies straight"),
    "mushroom": ("светящийся гриб", "горит в темноте, как ночник", "glowing mushroom", "glows in the dark like a night light"),
    "apple": ("красное яблоко", "румяное, сорвала у водопада", "red apple", "rosy, picked by the waterfall"),
    "shield": ("деревянный щит", "круглый, лёгкий, с узором", "wooden shield", "round, light, painted with a swirl"),
    "bow": ("маленький лук", "тугой, еле натягиваю", "small bow", "springy, hard to draw"),
    "seed": ("семенная коробочка", "большая, а внутри что-то гремит", "seed pod", "big, rattles with seeds"),
    "bottle": ("пустая бутылочка", "стеклянная, ждёт, чем её наполнят", "empty bottle", "glass, waiting for something to keep"),
    "flute": ("глиняная флейта", "поёт, как ветер в развалинах", "clay flute", "sings like the wind in the ruins"),
    "gem": ("зелёный камень", "зелёный, как трава после дождя", "green gem", "green as grass after rain"),
    "feather": ("ястребиное перо", "пёстрое, ястреб обронил на лету", "hawk feather", "speckled, dropped by a hawk in flight"),
    "torch": ("факел", "освещает старые залы", "torch", "lights my way through old halls"),
    "leaf": ("веер из листа", "огромный, им можно сдуть облако", "leaf fan", "a giant leaf that could blow a cloud away"),
}, {
    "ruins": ("Руины в цветах", "The Flowering Ruins", [
        ("Путник с посохом", "Прилёг отдохнуть у водопада, а проснулся – мои вещи уже разбрелись по руинам. Тут всё такое древнее, что своё не узнаешь.",
         "A wanderer with a staff", "I lay down for a nap by the waterfall, and when I woke my things had wandered off through the ruins. Everything here is so old I can't tell mine apart."),
        ("Собирательница трав", "Искала цветы среди колонн, клала находки на камни и забыла, где что. Камни светятся, а память – нет.",
         "A herb gatherer", "I was hunting flowers among the columns, set my finds on the stones and forgot which was where. The stones glow; my memory doesn't."),
    ]),
    "ruins_2": ("Лесное святилище", "The Forest Shrine", [
        ("Хранительница святилища", "Путники оставляют у старого дерева подарки, а заодно и свои вещи. Помогите разобрать, где чьё, – дерево молчит.",
         "The shrine keeper", "Travellers leave gifts at the old tree, and their belongings too while they're at it. Help me sort out what's whose – the tree won't say."),
        ("Мальчик из лесной деревни", "Пошёл с дедушкой зажигать каменные фонари и растерял в тумане всё, что нёс. Дедушка говорит, туман – известный шутник.",
         "A boy from the forest village", "I went with Grandpa to light the stone lanterns and lost everything I carried in the fog. Grandpa says fog loves a joke."),
    ]),
    "ruins_3": ("Храм в пустыне", "The Desert Temple", [
        ("Учёный-путешественник", "Изучал резную дверь, увлёкся и разложил снаряжение по всему залу. Песок всё замёл, а я плохо помню, где что лежало.",
         "A travelling scholar", "I was studying the carved door, got absorbed and spread my kit all over the hall. The sand has covered it, and I've forgotten what's where."),
        ("Погонщица верблюдов", "Пряталась в храме от песчаной бури, а когда всё стихло, половина моих вещей утонула в песке.",
         "A camel driver", "I sheltered in the temple from a sandstorm, and when it passed, half my things had sunk into the sand."),
    ]),
})

_add("motel", ("Берег пальм", "The Palm Coast"), {
    "cassette": ("кассета", "любимые песни, сторона Б", "mixtape", "my favourite songs, side B"),
    "carkeys": ("ключи от машины", "на брелоке-пальме", "car keys", "on a little palm-tree keyring"),
    "sunglasses": ("солнечные очки", "в них закат ещё розовее", "sunglasses", "make the sunset look even pinker"),
    "pager": ("пейджер", "пищит, когда кто-то соскучился", "pager", "beeps when someone misses me"),
    "cap": ("кепка", "козырёк от солнца, сзади застёжка", "baseball cap", "keeps the sun out, snaps at the back"),
    "soda": ("стакан газировки", "с трубочкой, лёд давно растаял", "soda cup", "with a straw, the ice long melted"),
    "camera": ("моментальная камера", "щёлк – и снимок вылезает сам", "instant camera", "click, and out slides the picture"),
    "walkman": ("кассетный плеер", "на поясе, с ним бегаю по набережной", "cassette player", "clipped on for jogs along the boardwalk"),
    "dice": ("игральные кости", "два кубика, удача в горсти", "dice", "two cubes, luck in a handful"),
    "lighter": ("зажигалка", "щёлк – и свечи на торте горят", "lighter", "click, and the birthday candles light"),
    "ticket": ("билет", "на концерт, ещё не надорван", "ticket", "for the concert, not yet torn"),
    "donut": ("пончик", "с розовой глазурью, к кофе", "donut", "pink icing, for my coffee"),
    "watch": ("электронные часы", "пищат каждый час", "digital watch", "beeps on every hour"),
    "phone": ("радиотелефон", "без провода, с антенной", "cordless phone", "no cord, a stubby aerial"),
    "shell": ("ракушка", "с пляжа, на память", "seashell", "from the beach, to remember it by"),
    "remote": ("пульт от телевизора", "переключает каналы и вечно прячется", "TV remote", "flips channels and always hides"),
}, {
    "motel": ("Номер мотеля у моря", "The Seaside Motel Room", [
        ("Горничная мотеля", "Постояльцы съехали на рассвете, а в номере будто ураган прошёл. Хозяев я догоню, а вещи найдите, пожалуйста, вы.",
         "The motel housekeeper", "The guests checked out at dawn, and the room looks like a hurricane passed through. I'll chase the owners; you find the things."),
        ("Турист из холодного города", "Приехал на неделю за солнцем и каждый день что-нибудь терял в номере. Улетаю завтра – найдите всё до самолёта!",
         "A tourist from a cold city", "I came for a week of sun and lost something in that room every single day. Flying home tomorrow – please, before my plane!"),
    ]),
    "motel_2": ("Пляжная набережная", "The Beach Boardwalk", [
        ("Спасатель с вышки", "С вышки я вижу каждого пловца, а вот свои вещи на набережной проглядел. Солнце, песок – и всё куда-то делось.",
         "The lifeguard", "From my tower I can see every swimmer, but somehow I missed my own things on the boardwalk. Sun, sand, gone."),
        ("Девушка на роликах", "Пронеслась по набережной так быстро, что сумка распахнулась и всё высыпалось между досками.",
         "A girl on roller skates", "I raced down the boardwalk so fast my bag flapped open and everything tumbled between the planks."),
    ]),
    "motel_3": ("Клуб в пастельных тонах", "The Pastel Night Club", [
        ("Диджей с пластинками", "Крутил пластинки до рассвета, а в перерывах раскладывал вещи на стойке. К утру всё разбрелось по залу.",
         "A DJ with a crate of records", "I spun records till sunrise and set my things on the bar between sets. By morning they'd drifted all over the club."),
        ("Танцор в блестящем пиджаке", "Танцевал так, что всё вылетело из карманов прямо на танцпол. Мне хлопали, а вещей я с тех пор не видел.",
         "A dancer in a sparkly jacket", "I danced so hard everything flew out of my pockets onto the floor. Got a round of applause, never saw my stuff again."),
    ]),
})

_add("hunter", ("Тропа охотника", "The Hunter's Trail"), {
    "amulet": ("амулет с когтем", "медвежий коготь на шнурке, на удачу", "claw amulet", "a bear claw on a cord, for luck"),
    "elixir": ("пузырёк эликсира", "горький, зато сил прибавляет", "elixir bottle", "bitter, but puts the spring back in my step"),
    "herb": ("пучок трав", "пахнет лугом, сушу у очага", "bundle of herbs", "smells of meadow, dries by the fire"),
    "claw": ("коготь чудища", "огромный, память о давнем заказе", "monster claw", "huge, a souvenir from an old job"),
    "coin": ("серебряная монета", "звонкая, плата за честную работу", "silver coin", "rings true, pay for honest work"),
    "dagger": ("серебряный кинжал", "блестит при луне, висит на поясе", "silver dagger", "gleams in moonlight, hangs at my belt"),
    "book": ("книга о чудищах", "все звери леса, и с картинками", "bestiary", "every beast of the forest, with pictures"),
    "mushroom": ("лесной гриб", "для зелья, а не для супа", "forest mushroom", "for potions, not for soup"),
    "ring": ("простое кольцо", "тонкое, без камня, память о доме", "plain ring", "thin, no stone, a keepsake from home"),
    "candle": ("свеча", "при ней читаю про чудищ", "candle", "I read about beasts by its light"),
    "skull": ("звериный череп", "от лесного зверька, нужен для зелий", "small animal skull", "from a forest critter, needed for potions"),
    "horn": ("витой рог", "висел над камином", "twisted horn", "used to hang above the fireplace"),
    "bomb": ("дымовой шарик", "круглый, хлопнет – и всё в дыму", "smoke bomb", "round, goes poof and fills the room with smoke"),
    "feather": ("вороново перо", "чёрное, отливает синевой", "raven feather", "black, with a blue shimmer"),
    "apple": ("яблоко", "для коня, а не для меня", "apple", "for my horse, not for me"),
    "cards": ("колода карт", "играю по вечерам в трактире", "deck of cards", "for evening games at the inn"),
}, {
    "hunter": ("Хижина в тёмном лесу", "The Hut in the Dark Wood", [
        ("Седой охотник на чудищ", "Вернулся с заказа без сил, бросил всё как попало и лёг спать. Полдня ищу свои вещи, а чудища ждать не станут.",
         "A grey-haired monster hunter", "Came back from a job worn out, dropped everything anywhere and went to sleep. Spent half the morning looking, and the beasts won't wait."),
        ("Деревенская травница", "Принесла охотнику травы, он попросил подождать, и я разложила свою сумку у него на столе. Ушла, а половину оставила.",
         "The village herbalist", "I brought the hunter some herbs, he asked me to wait, so I unpacked my bag on his table. Left – and left half of it behind."),
    ]),
    "hunter_2": ("Трактир в деревне", "The Village Inn", [
        ("Трактирщик", "Охотники по вечерам играют в карты, а уходя, забывают у меня всё подряд. Полка забытых вещей уже трещит – помогите.",
         "The innkeeper", "The hunters play cards every evening and leave half their kit behind when they go. My lost-property shelf is groaning – help!"),
        ("Бродячий бард", "Пел балладу про храброго охотника, а мои вещи тем временем пошли по рукам слушателей. Баллада удалась, карманы пусты.",
         "A wandering bard", "I sang a ballad about a brave hunter, and meanwhile my things went round the room hand to hand. Great ballad, empty pockets."),
    ]),
    "hunter_3": ("Лагерь на болоте", "The Swamp Camp", [
        ("Ученик охотника", "Первая ночёвка на болоте – так торопился поставить палатку, что растерял в тумане половину снаряжения.",
         "The hunter's apprentice", "My first night in the swamp – I was in such a hurry to pitch the tent I lost half my gear in the fog."),
        ("Возница с телегой", "Остановился погреться у костра охотника, а лошадь сунула нос в мою поклажу и раскидала её по всему лагерю.",
         "A carter", "I stopped to warm up by the hunter's fire, and my horse nosed through my luggage and scattered it round the camp."),
    ]),
})

_add("bunker", ("Атомное убежище", "The Atomic Shelter"), {
    "cog": ("латунная шестерёнка", "зубчатая, без неё ничего не крутится", "brass cog", "toothy, nothing turns without it"),
    "can": ("консервная банка", "ужин на чёрный день", "tin can", "dinner for a rainy decade"),
    "radio": ("старое радио", "шуршит, а иногда и поёт", "retro radio", "crackles, and sometimes sings"),
    "syringe": ("медицинский шприц", "укол – и коленка не болит", "medical syringe", "one jab and the knee's better"),
    "wrench": ("гаечный ключ", "подтягивает гайки на дверях бункера", "wrench", "tightens the bolts on the bunker doors"),
    "robot": ("жестяной робот", "заведёшь – и шагает по столу", "tin robot", "wind it up and it marches across the table"),
    "battery": ("большая батарейка", "тяжёлая, на ней держится весь свет", "big battery", "heavy, keeps the lights on"),
    "goggles": ("защитные очки", "от пыли там, наверху", "goggles", "for the dust up top"),
    "tape": ("кассета с данными", "маленькая, а в ней все записи бункера", "data tape", "small, holds all the bunker's records"),
    "cola": ("бутылка газировки", "стеклянная, шипит с атомных времён", "cola bottle", "glass, fizzing since the atomic age"),
    "keycard": ("карточка-ключ", "пискнет – и дверь отъедет", "keycard", "a beep, and the door slides open"),
    "fuse": ("предохранитель", "без него во всём бункере темно", "fuse", "without it the whole bunker goes dark"),
    "teddy": ("плюшевый мишка", "маленький, обнимаю по расписанию", "teddy bear", "small, hugged on schedule"),
    "lighter": ("зажигалка", "щёлк – и в коридоре светлее", "lighter", "click, and the corridor's less dark"),
    "pipe": ("трубный ключ", "тяжёлый, чинит любую трубу", "pipe wrench", "heavy, fixes every pipe"),
    "watch": ("наручный компьютер", "на запястье и знает обо мне всё", "wrist computer", "on my wrist, knows all about me"),
}, {
    "bunker": ("Подземный бункер", "The Underground Bunker", [
        ("Завхоз убежища", "Пересчитывал запасы, раскладывал всё по полкам – и тут погас свет. Когда включили, всё лежало не на своих местах.",
         "The shelter quartermaster", "I was counting supplies and shelving things when the lights went out. When they came back, nothing was where I'd put it."),
        ("Девочка, рождённая под землёй", "Я ни разу не была наверху, зато знаю в бункере каждую полку. А вот где мои вещи – не знаю. Поможете?",
         "A girl born underground", "I've never been up top, but I know every shelf in this bunker. Where my things are, though – no idea. Help?"),
    ]),
    "bunker_2": ("Закусочная в пустоши", "The Wasteland Diner", [
        ("Путешественница по пустоши", "Переждала бурю в старой закусочной, разложила вещи на стойке и ушла, когда стихло. Вспомнила только за холмом.",
         "A wasteland traveller", "I ducked into the old diner to wait out a storm, spread my stuff on the counter and left when it calmed. Remembered only past the hill."),
        ("Механик ржавых машин", "Чинил машину у входа, а инструменты носил на стойку, чтобы их не засыпало песком. Засыпало всё равно – только внутри.",
         "A rusty-car mechanic", "Fixing the car outside, I carried tools onto the counter so the sand wouldn't bury them. The sand got them anyway – indoors."),
    ]),
    "bunker_3": ("Мастерская бункера", "The Bunker Workshop", [
        ("Изобретатель из третьего отсека", "Собирал новый вентилятор, а большой старый вдруг включился сам и раздул все мои мелочи по мастерской.",
         "The inventor from Section Three", "I was building a new fan, and the big old one switched itself on and blew my bits all over the workshop."),
        ("Химик-самоучка", "Ставил опыт, а колба как зашипит – я отскочил и рассыпал всё из карманов. Опыт удался, а вещей нет.",
         "A self-taught chemist", "I was experimenting until something fizzed – jumped back and spilled my pockets everywhere. Experiment worked, things gone."),
    ]),
})

_add("meadhall", ("Северный чертог", "The Northern Hall"), {
    "horn": ("питьевой рог", "резной, идёт за столом по кругу", "drinking horn", "carved, passed round the table"),
    "scroll": ("свиток", "песня, записанная к пиру", "scroll", "a song written down for the feast"),
    "gem": ("сиреневый камень", "лиловый, как северное сияние", "purple gem", "violet, like the northern lights"),
    "axe": ("топорик", "колет дрова для очага", "small axe", "splits firewood for the hearth"),
    "cheese": ("головка сыра", "круглая, душистая, на весь стол", "wheel of cheese", "round, fragrant, feeds the whole table"),
    "lute": ("лютня", "струны поют о героях", "lute", "strings that sing of heroes"),
    "coin": ("золотая монета", "заработана песней у очага", "gold coin", "earned for a song by the fire"),
    "helmet": ("рогатый шлем", "с рожками, для праздников", "horned helmet", "with little horns, for festivals"),
    "ring": ("серебряное кольцо", "витое, свадебный подарок", "silver ring", "twisted, a wedding gift"),
    "mug": ("деревянная кружка", "большая, дубовая, пахнет мёдом", "wooden mug", "big, oak, smells of mead"),
    "potion": ("красное зелье", "согревает в любую метель", "red potion", "warms you through any blizzard"),
    "bone": ("косточка", "для пса у очага, Барсук бы понял", "bone", "for the dog by the hearth – Badger understands"),
    "honeycake": ("медовый пирог", "сладкий, тягучий, к празднику", "honey cake", "sticky, sweet, baked for the feast"),
    "dagger": ("кинжал", "маленький, режу им сыр", "dagger", "small, I cut cheese with it"),
    "claw": ("коготь дракона", "огромный, купец божился, что настоящий", "dragon claw", "huge, a trader swore it's real"),
    "apple": ("яблоко", "из последнего урожая, ещё хрустит", "apple", "from the last harvest, still crisp"),
}, {
    "meadhall": ("Медовый зал", "The Mead Hall", [
        ("Бард из южных земель", "Пел до хрипоты, гости хлопали меня по плечу, и всякий раз из сумки что-нибудь выпадало. К утру она опустела.",
         "A bard from the south", "I sang myself hoarse, the guests kept slapping my back, and every slap knocked something out of my bag. By dawn it was empty."),
        ("Хозяйка медового зала", "После вчерашнего пира гости разъехались по заснеженным дорогам, а их вещи остались у меня. Помогите разобрать.",
         "The mead hall's landlady", "After last night's feast the guests rode off down the snowy roads and left their things with me. Help me sort them?"),
    ]),
    "meadhall_2": ("Тронный зал вождя", "The Chieftain's Longhouse", [
        ("Советник вождя", "Читал вождю длинное донесение, он задремал, а следом и я. Проснулись – а мои вещи разошлись по залу.",
         "The chieftain's adviser", "I was reading the chieftain a long report, he nodded off, and so did I. We woke up and my things had wandered round the hall."),
        ("Ткачиха", "Вешала новый гобелен, стоя на лестнице, и всё из передника посыпалось вниз, к очагу.",
         "The tapestry weaver", "I was hanging a new tapestry from a ladder and everything in my apron rained down by the fire."),
    ]),
    "meadhall_3": ("Кузница в снегу", "The Snowy Smithy", [
        ("Северный кузнец", "Ковал до вечера и бросал всё остывать в снег. За ночь замело – и где теперь искать?",
         "The northern blacksmith", "I forged till evening and tossed things in the snow to cool. Overnight it all got buried – where do I even start?"),
        ("Сын кожевника", "Помогал отцу у дубильной рамы, отвлёкся на снежки и растерял всё, что держал. Отец пока не знает.",
         "The tanner's son", "I was helping Dad at the tanning rack, got distracted by a snowball fight and dropped everything. Dad doesn't know yet."),
    ]),
})

_add("spacedock", ("Орбитальная станция", "The Orbital Station"), {
    "helmet": ("космический шлем", "круглый, с ним дышится в пустоте", "space helmet", "round, lets me breathe out there"),
    "battery": ("энергоячейка", "светится, пока заряжена", "power cell", "glows while it's charged"),
    "tag": ("жетон на цепочке", "с моим номером, всегда на шее", "dog tag", "my number on it, always round my neck"),
    "tablet": ("планшет", "экран пустой, а внутри все отчёты", "data tablet", "blank screen, every report inside"),
    "tool": ("мультитул", "сто инструментов в одном кармане", "multitool", "a hundred tools in one pocket"),
    "pouch": ("пакет с едой", "выдавливаю обед прямо в рот", "food pouch", "squeeze lunch straight from the packet"),
    "plant": ("горшок с ростком", "первая зелень, выращенная на орбите", "seedling pot", "the first sprout grown in orbit"),
    "cube": ("куб данных", "крошечный, а в нём все фото из дома", "data cube", "tiny, with all my photos from home"),
    "glove": ("перчатка скафандра", "толстая, пальцы в ней еле гнутся", "space glove", "thick, my fingers barely bend"),
    "drone": ("крошечный дрон", "жужжит по отсекам и ищет пыль", "tiny drone", "buzzes round the decks hunting dust"),
    "pen": ("космическая ручка", "пишет вверх ногами и в невесомости", "space pen", "writes upside down, even floating"),
    "ration": ("пищевой брикет", "сухой, но сытный", "ration bar", "dry, but keeps me going"),
    "crystal": ("светящийся кристалл", "привезён с далёкой планеты", "glowing crystal", "brought back from a faraway planet"),
    "badge": ("нашивка миссии", "круглая, была пришита к рукаву", "mission patch", "round, used to be sewn on my sleeve"),
    "headset": ("гарнитура", "через неё я говорю с домом", "headset", "how I talk to home"),
    "wrench": ("гаечный ключ", "в невесомости улетает первым", "wrench", "always the first thing to float away"),
}, {
    "spacedock": ("Каюты экипажа", "The Crew Quarters", [
        ("Бортинженер", "На минуту отключили гравитацию, и всё из моего шкафчика разлетелось по каюте. Включили – а вещи легли где попало.",
         "The flight engineer", "They switched the gravity off for a minute, and everything in my locker floated round the cabin. Back on – and it all landed anywhere."),
        ("Новенький стажёр", "Первая неделя на орбите, никак не привыкну: положишь вещь, оглянешься – а её уже нет. Помогите найти!",
         "A brand-new trainee", "First week in orbit and I can't get used to it: put something down, look away, and it's gone. Help!"),
    ]),
    "spacedock_2": ("Оранжерея станции", "The Station Garden", [
        ("Ботаник станции", "Поливала грядки, а вещи раскладывала между горшками. Теперь половину из них оплели побеги.",
         "The station botanist", "I was watering the beds and parked my things between the pots. Now the vines have wrapped half of them."),
        ("Капитан на отдыхе", "Пришёл посидеть у пруда, посмотреть на звёзды и задремал на скамейке. Проснулся налегке.",
         "The captain, off duty", "Came to sit by the pond and watch the stars, and dozed off on a bench. Woke up travelling light."),
    ]),
    "spacedock_3": ("Ангар с челноком", "The Shuttle Hangar", [
        ("Пилот челнока", "Готовила челнок к вылету, разгружала контейнеры и где-то по пути растеряла свои вещи. Старт через час!",
         "The shuttle pilot", "I was prepping the shuttle, unloading containers, and lost my own things somewhere along the way. Launch is in an hour!"),
        ("Грузчик ангара", "Переставлял контейнеры, а тележка с инструментами покатилась сама и всё рассыпала у шлюза.",
         "A hangar loader", "I was shifting containers when the tool cart rolled off by itself and spilled everything by the airlock."),
    ]),
})

_add("mansion", ("Дом с секретами", "The House of Secrets"), {
    "skeletonkey": ("старинный ключ", "резной, отпирает все двери в доме", "skeleton key", "ornate, opens every door in the house"),
    "flower": ("засушенный цветок", "хрупкий, хранился между страниц", "dried flower", "fragile, kept between pages"),
    "diary": ("дневник", "в нём все тайны прабабушки", "diary", "holds great-granny's secrets"),
    "letter": ("письмо с печатью", "запечатано сургучом и ещё не прочитано", "sealed letter", "wax-sealed, still unread"),
    "gem": ("красный камень", "алый, горит при свечах", "red jewel", "scarlet, glows by candlelight"),
    "musickey": ("ключик от шкатулки", "заведёшь – и заиграет вальс", "music box key", "wind it and a waltz begins"),
    "lighter": ("зажигалка", "щёлк – и свеча горит", "lighter", "click, and the candle's lit"),
    "medal": ("медаль", "дедушкина, за храбрость", "medal", "Grandad's, for bravery"),
    "film": ("катушка плёнки", "на ней старое семейное кино", "roll of film", "an old family film is on it"),
    "candle": ("свеча", "без неё в доме темно и скрипуче", "candle", "without it the house is dark and creaky"),
    "lockpick": ("отмычки", "для дверей, от которых потерян ключ", "lockpicks", "for doors whose keys went missing"),
    "vial": ("пузырёк духов", "бабушкины, пахнут сиренью", "perfume vial", "Granny's, smells of lilac"),
    "chess": ("шахматная фигура", "ферзь из старого набора", "chess piece", "a queen from the old set"),
    "glasses": ("очки", "в тонкой оправе, без них ни строчки", "spectacles", "wire-rimmed, can't read a line without them"),
    "ring": ("колечко", "тонкое, фамильное", "ring", "slim, a family heirloom"),
    "doll": ("фарфоровая кукла", "маленькая, в кружевном платье", "porcelain doll", "small, in a lace dress"),
}, {
    "mansion": ("Холл старого особняка", "The Mansion Hall", [
        ("Внучатая племянница", "Мне в наследство достался старый особняк с часами и парадной лестницей. А заодно – куча пропавших семейных вещей. Поможете?",
         "A great-niece", "I've inherited an old mansion with a grandfather clock and a grand staircase – and a heap of missing family things. Will you help?"),
        ("Дворецкий на покое", "Пятьдесят лет служил в этом доме и всё знал наперечёт. Ушёл на покой – и всё разбрелось. Без меня тут ничего не найдут.",
         "A retired butler", "Fifty years in this house and I knew where everything was. I retired, and it all wandered off. Nobody finds anything without me."),
    ]),
    "mansion_2": ("Библиотека особняка", "The Mansion Library", [
        ("Книжница из города", "Мне разрешили почитать в библиотеке особняка. Я сидела у камина до полуночи и, кажется, оставила все свои мелочи в книгах.",
         "A bookworm from town", "I was allowed to read in the mansion library. I read by the fire till midnight and seem to have left my bits inside the books."),
        ("Часовщик", "Пришёл завести напольные часы и заглянул в библиотеку. Там так уютно, что я забыл, зачем пришёл, и всё растерял.",
         "The clock-mender", "I came to wind the grandfather clock and peeked into the library. So cosy in there I forgot why I came and lost everything."),
    ]),
    "mansion_3": ("Кухня особняка", "The Mansion Kitchen", [
        ("Кухарка особняка", "Варила варенье в грозу, гром как ухнет – я подпрыгнула, и всё из передника разлетелось по кухне.",
         "The mansion cook", "I was making jam in a thunderstorm, the thunder boomed, I jumped – and everything in my apron flew round the kitchen."),
        ("Садовник с корзиной", "Принёс на кухню зелень, присел у печки обсохнуть и оставил там всё, что было в карманах.",
         "The gardener with a basket", "I brought herbs in from the garden, sat by the stove to dry off and left everything from my pockets there."),
    ]),
})


if __name__ == "__main__":
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from worlds import WORLDS, scenes, universe_of
    from inpaint import ITEMS

    unis = [u for u in WORLDS if u != "attic"]
    assert sorted(TEXTS) == sorted(unis), set(TEXTS) ^ set(unis)
    all_scenes = [s for s, _, _ in scenes()] + ["station", "attic"]
    texts = []
    for u in unis:
        ids = set(ITEMS) if u == "station" else {i for i, _, _ in WORLDS[u]["items"]}
        want = {s for s in all_scenes if universe_of(s) == u}
        for lang in ("ru", "en"):
            t = TEXTS[u][lang]
            assert t["name"], (u, lang)
            assert set(t["items"]) == ids, (u, lang, set(t["items"]) ^ ids)
            assert set(t["scenes"]) == want, (u, lang, set(t["scenes"]) ^ want)
            places = [sc["place"] for sc in t["scenes"].values()]
            assert len(set(places)) == len(places), (u, lang, places)
            for i, (name, riddle) in t["items"].items():
                assert name and riddle and len(name) <= 22, (u, lang, i, name)
                texts += [name, riddle]
            for s, sc in t["scenes"].items():
                assert len(sc["clients"]) == 2, (u, lang, s)
                texts.append(sc["place"])
                for who, letter in sc["clients"]:
                    assert who and letter, (u, lang, s)
                    if len(letter) > 175:
                        print(f"long letter {u}/{lang}/{s}: {len(letter)}")
                    texts += [who, letter]
            texts.append(t["name"])
    bad = [x for x in texts if "\u2014" in x]
    assert not bad, bad
    n_items = sum(len(TEXTS[u]["ru"]["items"]) for u in TEXTS)
    n_scenes = sum(len(TEXTS[u]["ru"]["scenes"]) for u in TEXTS)
    print(f"ok: {len(TEXTS)} universes, {n_items} items, {n_scenes} scenes (61 drawn + station, attic), ru+en")
