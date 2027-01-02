#!/usr/bin/env python3
"""The site's pages, Russian and English, from the words below: python3 -I tools/build.py -> docs/."""
import html
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import early  # noqa: E402
import press  # noqa: E402

DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"
SITE = "https://riverd.org"
MAIL = "support@riverd.org"
INDEXNOW = "d5a223dc84bd130865973fe629de22c1"  # public by design
UPDATED = "2027-01-02"  # the day the words last changed: the about page, the sitemap, the markup
REPO = "https://github.com/Romaxa55/RiverD-public"
TUBE = "https://www.youtube.com/@RiverDGame"
GROUP = "https://t.me/riverdgame"
COUNT = "phc_A4TeouvoVaedqgnxVRdWw5Q5WnBq7XD9oGrcCSF49dy8"  # PostHog project (EU), public by design: it can only add events

RU = {
    "lang": "ru", "path": "/ru/", "other": ("../", "en", "English"), "up": "../",
    "title": "RiverD — игра про свободную езду по Майами-Бич 70-х",
    "about": "Свободная езда по Майами-Бич 70-х, погони и игра по сети. Скоро.",
    "cover": "Оранжевый маслкар уходит от двух полицейских машин по Ocean Drive. Рисунок по кадру из игры.",
    "h1": "Майами-Бич, семидесятые. Ключ в зажигании.",
    "lead": "Езжай куда хочешь: ни миссий, ни таймера, ни финиша. Одному или компанией до восьми человек по сети.",
    "play": "Городские байки",
    "tales": "Слышали на Ocean Drive. Ручаться не станем, но проверить можно самому.",
    "pairs": [
        ("veranda", "Трое мужчин сидят на солнце у витрины", "Ставка на капот",
         "Старики у витрины знают погоню по звуку. Спорят на доллар, на каком углу патруль потеряет капот. Однажды капот прилетел прямо к ним. Чей был доллар, спорят до сих пор."),
        ("busker", "Уличный музыкант с гитарой на тротуаре", "Одна и та же песня",
         "Гитарист стоит здесь каждый день. Говорят, раз мимо пронеслись пять патрулей и упал столб, а он дошёл до припева и только тогда поднял голову. Потом попросил не шуметь."),
        ("domino", "За столиком в парке играют в домино", "Партия без конца",
         "Эту партию в домино начали ещё до светофора на углу. Стол дважды сносили машины. Игроки отскакивали, ругались, ставили его на место и помнили, чей ход."),
        ("sea", "Оранжевая машина с чёрными полосами уходит под воду", "Он уехал в море",
         "За ним гнались через весь пляж, и он не свернул. Машина ещё немного проплыла и ушла на дно. Полиция ждала на берегу до вечера. Наутро такую же оранжевую видели в городе."),
        ("garage", "Мастерская под навесом: подъёмник и механики", "Здесь не спрашивают",
         "Машина приползла мятая, из-под капота валил дым. Механик обошёл её и сказал: «Парковался?» Подняли, постучали, опустили: как новая. Вопросов в мастерской не задают."),
        ("hydrant", "Из сбитого гидранта бьёт вода, рядом оранжевая машина", "Фонтан на углу",
         "Гидрант на этом углу сбивают так часто, что соседи зовут его фонтаном. В жару кто-нибудь обязательно вздыхает: «Скорей бы опять не вписались»."),
    ],
    "join": {"title": "Тебя зовут в игру", "code": "Код комнаты", "copy": "Скопировать код", "copied": "Скопирован", "open": "Открыть в игре", "open_note": "Кнопка сработает, если RiverD уже запускали на этом устройстве.", "steps": [
        ("Нужна игра", "Windows, macOS, Linux или Android.", "Скачать RiverD"),
        ("Открой «По сети»", "Дальше «Войти по коду» и «Вставить».", ""),
        ("Не пускает?", "Версия игры у всех должна быть одна, а комната открыта: попроси друга не выходить.", "")]},
    "online": "Позови друзей", "online_lead": "До восьми машин в одном городе. Телефон, Windows, Mac и Linux играют вместе.",
    "steps": [("Создай игру", "В меню «По сети»."), ("Позови", "Друзья увидят её в списке или войдут по коду из пяти букв."), ("Поехали", "По домашнему Wi-Fi или через интернет, хоть с телефона в дороге.")],
    "modes": [
        ("drive", "Езда", "Три машины друзей едут колонной по пляжу между зонтиками",
         "Правил нет. Собрались втроём посмотреть на закат, поехали по пляжу колонной и всю дорогу сигналили. Заката никто не помнит, зато зонтики до сих пор ищут."),
        ("tag", "Сифа", "Машина с красной меткой над крышей догоняет другую",
         "Над одной машиной висит красная метка. Догони кого-нибудь и ударь: теперь сифа он, а его ответный удар три секунды не считается. Побеждает тот, кто дольше ходил чистым. Дружба обычно держится до второго удара."),
        ("cop", "Коп и беглец", "Патрульная машина гонится за беглецом к морю",
         "Один садится в патрульную с сиреной, остальные удирают. Развернул беглеца ударом или прижал на три секунды — поймал, и теперь ловит он. Побеждает тот, кто дольше был на свободе. Один коп так увлёкся, что догонял уже вплавь."),
    ], "play_clip": "Включить ролик",
    "soon": ("Скоро", "RiverD ещё делается, скачать её пока нельзя.",
             "Готовим версии для Windows, macOS, Linux, Android и iPhone. Когда игра выйдет, ссылка появится здесь.", "Следить на GitHub"),
    "crash": ("Краш-тест", "Одна машина, одна стена. Скорость выбираешь ты.", "Скорость удара", "км/ч", [
        (0, "Оранжевый маслкар стоит на улице целый", "Ни царапины. Пока."),
        (30, "Та же машина: вмятина в 10 сантиметров и разбитые фары", "Вмятина 10 см, все фары разбиты. Скажем, что так и было."),
        (60, "Капот задрался, передний бампер повис, лобовое стекло треснуло, идёт пар", "Вмятина 31 см. Капот и бампер держатся на честном слове."),
        (90, "Нос машины смят, капот и бампер отлетели, боковых стёкол нет", "Вмятина 79 см. Капот и бампер дальше едут без вас."),
        (120, "Нос машины смят до колёс, капот и бампер отлетели далеко назад, всё в дыму", "Вмятина 90 см, капот улетел за багажник. Страховая не берёт трубку."),
    ]), "crash_note": "Всё снято в игре: удар настоящий, вмятины считает физика. После касания время замедлено в семь раз.",
    "crash_turn": "Покрути машину", "crash_again": "Ещё удар",
    "keys": "Управление", "how": "Как управлять?", "head": ["", "Клавиатура", "Геймпад"],
    "rows": [("Газ, тормоз, руль", "WASD или стрелки", "Курки, левый стик"), ("Ручник", "Пробел", "A"), ("Пробуксовка", "Shift", "X"), ("Гудок", "H", "RB"), ("Камера", "C", "Y"), ("Пауза", "Esc", "Start")],
    "phone": "На телефоне кнопки на экране: две большие стрелки поворачивают. Вместо них можно включить стик или наклон, газ – кнопками или вторым стиком, и настроить чувствительность.",
    "menu": [("soon", "Скоро", "Игра ещё делается"), ("trailer", "Трейлер", "Погоня. Всё снято в игре"), ("city", "Город", "Байки с Ocean Drive"),
             ("online", "По сети", "Езда, сифа, коп и беглец"), ("crash", "Краш-тест", "Скорость удара выбираешь ты")],
    "nav": "Меню", "trailer": "Трейлер", "trailer_note": "Всё снято в игре. Музыка из неё же.", "trailer_alt": "Трейлер RiverD: погоня по Майами-Бич",
    "radio": ("Радио", "Включить радио", "Выключить радио", "Другая песня"), "loading": "Строим город…", "sounds": "Звуки",
    "maker": "Создатель —",
    "foot": [("#about", "Об игре"), ("#controls", "Управление"), ("#press", "Для прессы"), (TUBE, "YouTube"), (GROUP, "Telegram"), (REPO + "/issues", "Нашли ошибку?"), ("#privacy", "Приватность"), (REPO + "/blob/main/CREDITS.txt", "Лицензии")],
    "shut": "Закрыть",
    "all": "Все вопросы",
    "cards": ("Коротко об игре", [
        ("img/streets", "Перекрёсток с пальмами и прохожими", "Город настоящий?",
         "Да, это Саут-Бич в Майами-Бич, два на четыре километра. 2256 домов и 4013 пальм. Пальмы считали до того, как ты сел за руль."),
        ("press/riverd-jump-dune", "Оранжевая машина в воздухе над дюной", "А что там делать?",
         "Ничего не должен. Ни миссий, ни таймера, ни финиша. Обычно всё начинается со слов «просто прокачусь» и заканчивается сиреной."),
        ("press/riverd-chase-roof", "Четыре патруля гонятся за оранжевой машиной, вид с крыши", "Копы злые?",
         "Чем больше разгрома, тем больше патрулей: таранят, зажимают, ставят блокпосты. Спрячься, заглуши мотор и не дыши: могут проехать мимо."),
        ("press/riverd-hydrant-wreck", "Оранжевая машина разбита о сбитый гидрант", "Что можно сломать?",
         "Машину, столб, провода, пальму, гидрант. Капот обычно уходит первым, двери за ним."),
        ("img/beach", "Пляж с зонтиками и море", "Нужен аккаунт?",
         "Нет, регистрации нет. Имя спросим, только если поедешь к друзьям по сети, да и то можно соврать."),
        ("img/park", "Отели, парк с пальмами и море, вид сверху", "Кто это сделал?",
         "Roman Shamagin и маленькая семейная студия Kerbside Games, на движке Godot. Название читай как River Drive, «дорога у воды».")]),
    "small": "Обложка — рисунок нейросети по кадру из игры, остальные картинки сняты в игре.",
    "privacy": ("Конфиденциальность", [
        ("Что игра не делает", "Не просит аккаунт и не читает контакты, фото и место. Версии до 0.2.8 включительно не собирают статистику."),
        ("Статистика, если ты разрешил", "Начиная с 0.2.9 игра один раз спрашивает, можно ли помочь ей данными. До ответа и после «нет» не уходит ничего. После «да» уходят версия игры, система и язык, видеокарта, способ отрисовки и объём памяти, время загрузки, сколько минут и в каком режиме ты ездил, сколько игроков было по сети, частота кадров и настройки картинки, обновилась ли игра и не вылетела ли в прошлый раз. К ним прилагается случайный номер установки. Имени, кода комнаты, переписки и голоса там нет. Данные хранит PostHog на серверах в Европе. IP-адрес и место он не сохраняет. Передумать можно в настройках, вкладка «Сеть»: номер установки сотрётся."),
        ("Что хранится на устройстве", "Настройки, имя для игры по сети, готовый город и журнал работы игры. Они удаляются вместе с данными игры."),
        ("Что уходит при игре по сети", "Через сервер комнат проходят имя, которое ты ввёл, и ход игры: где машины и что с ними. Серверу виден твой IP-адрес, без него соединение невозможно."),
        ("Рация", "Рация есть только в игре по сети. На компьютере и с геймпадом микрофон работает, пока ты держишь кнопку рации. На телефоне его включает и выключает кнопка с микрофоном; в начале каждой игры он выключен, а в меню и когда игра свёрнута, голос не передаётся. Голос слышат игроки твоей комнаты. Он идёт к ним напрямую или через сервер комнат и нигде не записывается."),
        ("Что остаётся на сервере", "Служебный журнал: когда создана комната, кто вошёл и вышел (имя и IP-адрес), отказы. Он нужен, чтобы чинить связь."),
        ("Жалобы на игроков", f"Если ты пожалуешься на игрока, сервер комнат сохранит причину, имя и номер этого игрока, твои имя и номер, код комнаты и время. IP-адреса и записи голоса в жалобе нет. Она нужна, чтобы разобраться с нарушителем. Попросить удалить её можно письмом на {MAIL}."),
        ("Сайт", "Сайт не ставит cookies. Он считает заходы: откуда пришли, примерное место, систему, язык, какие окна открыли и что скачали. Кто именно пришёл, мы не знаем, IP-адрес не сохраняется. Считает PostHog на серверах в Европе. Если в браузере включён запрет отслеживания, сайт не считает ничего. В браузере он запоминает только язык и включены ли радио и звуки. Сайт лежит на GitHub, поэтому GitHub видит твой IP-адрес."),
        ("Как удалить свои данные", f"1. Напиши на {MAIL} с темой «Удаление данных RiverD». 2. Укажи своё имя в сетевой игре, примерные день и время, а если знаешь, то и код комнаты: аккаунтов в игре нет, по-другому записи не найти. 3. Мы удалим жалобы, где есть твоё имя и номер, и записи о тебе в журнале сервера и ответим письмом. Без запроса жалобы хранятся, пока мы их не удалим. Журнал занимает не больше 15 МБ, новые записи вытесняют старые. Голос не записывается. То, что лежит на твоём устройстве, исчезнет вместе с данными игры."),
        ("Вопросы", f"Напиши на {MAIL} или в раздел ошибок на GitHub. Ссылка внизу страницы."),
    ]), "home": "На главную",
    # Plain answers for people and for the assistants people ask: each stands on its own, only what is true today.
    "faq": ("Что такое RiverD", "Обновлено", [
        ("Что такое RiverD?", "RiverD — игра про свободную езду по Майами-Бич семидесятых: открытый город, трафик, прохожие, полицейские погони и машины, которые мнутся и разваливаются от ударов. Миссий и финиша нет. Играть можно одному или по сети. Кроме свободной езды есть режимы: «Выживание», где полиция идёт волнами, «Дерби» на арене и сужающийся «Круг»."),
        ("Когда выйдет игра и на чём она пойдёт?", "RiverD ещё делается, даты выхода и цены пока нет, скачать её нельзя. Готовятся версии для Windows, macOS, Linux, Android и iPhone. Ссылки появятся на riverd.org."),
        ("Город настоящий?", "Да, это Саут-Бич, южная часть Майами-Бич, примерно 2 на 4 километра. Улицы взяты из OpenStreetMap, контуры и высоты домов — из открытых данных округа Майами-Дейд, а вид возвращён в семидесятые. В городе 2256 домов, 4013 пальм и 2778 машин у обочин."),
        ("Как ведёт себя полиция?", "Чем больше разрушений, тем больше патрулей. Они таранят, зажимают и ставят блокпосты. Если уйти из виду, тебя ищут там, где видели в последний раз. Можно спрятаться, заглушив мотор, а в мастерской перекрасить машину."),
        ("Что можно сломать?", "Машины мнутся там, куда пришёлся удар, теряют двери и капоты, горят и взрываются. Падают фонарные столбы, провода и пальмы, из сбитых гидрантов бьёт вода."),
        ("Есть ли игра по сети?", "Да, до восьми человек. «Езда» — без правил. «Сифа» — салки на машинах: ударил другого, и водит он; побеждает тот, кто дольше не водил. «Коп и беглец» — один на патрульной машине ловит остальных; побеждает тот, кто дольше был на свободе. Ещё по сети есть «Выживание», «Дерби» и «Круг», для них всем нужна версия 0.2.15 или новее. Телефоны и компьютеры играют вместе. Играть можно по домашнему Wi-Fi и через интернет: друзья находят игру в списке или вводят код из пяти букв. Ещё есть общий город, открытый всегда: «По сети», потом «Играть». В нём восемь мест."),
        ("Какие системные требования?", "Windows: 64-битная, лучше с видеокартой, которая поддерживает Vulkan. macOS 14 или новее, проверено на Mac с чипом Apple. Linux: 64-битный, проверено на Debian 12. Android 7 или новее, 64-битный ARM: на недорогих телефонах вроде POCO M7 жди около 18 кадров в секунду, в большой погоне меньше, на самой простой картинке. Архив весит около 500 МБ, для Android около 850 МБ."),
        ("Сколько стоит игра?", "За раннюю версию сейчас ничего не просят, рекламы в ней нет. Цены и даты выхода готовой игры пока нет."),
        ("Есть ли в игре миссии или сюжет?", "Нет. Это игра про саму езду: выбираешь улицу и едешь."),
        ("Нужен ли аккаунт?", "Нет, игра не просит регистрации."),
        ("Что значит название?", "Мы читаем RiverD как River Drive, «дорога у воды». Из таких дорог и состоит город."),
        ("Кто делает RiverD?", f"Автор игры — Roman Shamagin (github.com/Romaxa55). Издаёт Kerbside Games, маленькая семейная студия. Движок — Godot. Написать: {MAIL}."),
        ("RiverD связана с riverd.com или riverd.app?", "Нет. riverd.com — приборы для исследования кожи, riverd.app — программа записи клиентов. Игра живёт на riverd.org."),
    ]),
}
EN = {
    "lang": "en", "path": "/", "other": ("ru/", "ru", "Русский"), "up": "",
    "title": "RiverD: open-world driving game set in 1970s Miami Beach",
    "about": "Open driving in 1970s Miami Beach, police chases and online play. Coming soon.",
    "cover": "An orange muscle car outruns two police cars on Ocean Drive. Painted from a frame of the game.",
    "h1": "Miami Beach, the seventies. The key is in the ignition.",
    "lead": "Drive wherever you like: no missions, no timer, no finish line. Alone, or with up to eight people online.",
    "play": "Tall tales of the city",
    "tales": "Overheard on Ocean Drive. We can't vouch for any of it, but you can go and check.",
    "pairs": [
        ("veranda", "Three men sit in the sun by a shop window", "A dollar on the hood",
         "The old men by the window know a chase by its sound. They bet a dollar on which corner the patrol car will lose its hood. Once the hood landed right at their feet. They still argue over whose dollar it was."),
        ("busker", "A street musician with a guitar on the pavement", "The same old song",
         "The guitarist is here every day. They say five patrol cars once tore past and a pole came down, and he played on to the chorus before he looked up. Then he asked them to keep it down."),
        ("domino", "A game of dominoes at a table in the park", "The endless game",
         "This game of dominoes is older than the traffic light on the corner. Cars have flattened the table twice. The players jumped aside, swore, stood it up again and remembered whose turn it was."),
        ("sea", "An orange car with black stripes sinking in the sea", "He drove into the sea",
         "They chased him right across the beach and he never turned. The car floated a little and went down. The police waited on the shore till evening. Next morning an orange one just like it was seen in town."),
        ("garage", "A repair shop under a canopy: the lift and the mechanics", "No questions asked",
         "The car crawled in all dents, smoke pouring from under the hood. The mechanic walked round it and said: \u201cParking, were you?\u201d Up it went, a bit of banging, down again: good as new. They ask nothing else here."),
        ("hydrant", "Water shoots out of a broken hydrant, an orange car beside it", "The corner fountain",
         "The hydrant on this corner gets knocked over so often that the neighbours call it the fountain. On a hot day somebody always sighs: \u201cIsn't it time someone missed the turn again?\u201d"),
    ],
    "join": {"title": "You are invited to play", "code": "Room code", "copy": "Copy the code", "copied": "Copied", "open": "Open in the game", "open_note": "The button works once RiverD has been started on this device.", "steps": [
        ("Get the game", "Windows, macOS, Linux or Android.", "Download RiverD"),
        ("Open “Multiplayer”", "Then “Join by code” and “Paste”.", ""),
        ("Cannot get in?", "Everybody needs the same version, and the room has to be open: ask your friend to stay in it.", "")]},
    "online": "Bring your friends", "online_lead": "Up to eight cars in one city. Phones, Windows, Mac and Linux play together.",
    "steps": [("Make a game", "In the Multiplayer menu."), ("Call your friends", "They see it in the list or join by a five-letter code."), ("Drive", "Over home Wi-Fi or over the internet, even from a phone on the road.")],
    "modes": [
        ("drive", "Drive", "Three friends' cars in a convoy along the beach, between the parasols",
         "No rules. Three of us went to watch the sunset, drove down the beach in a line and honked all the way. Nobody remembers the sunset. They are still looking for the parasols."),
        ("tag", "Tag", "A car with a red marker over its roof catches up with another",
         "A red marker hangs over one car. Catch somebody, bump them, and they are it; their bump back does not count for three seconds. Whoever stays clean the longest wins. Friendship usually lasts until the second bump."),
        ("cop", "Cop and robber", "A patrol car chases a runaway towards the sea",
         "One of you gets the patrol car and the siren, the rest run. Spin a runaway round or pin him for three seconds and he is caught, so now he does the chasing. Whoever stays free the longest wins. One cop got so carried away that he finished the chase swimming."),
    ], "play_clip": "Play the clip",
    "soon": ("Coming soon", "RiverD is still being made, so there is nothing to download yet.",
             "Versions for Windows, macOS, Linux, Android and iPhone are in the works. The link will appear here when the game is out.", "Follow on GitHub"),
    "crash": ("Crash test", "One car, one wall. You pick the speed.", "Impact speed", "km/h", [
        (0, "An orange muscle car standing in the street, whole", "Not a scratch. Yet."),
        (30, "The same car with a 10 cm dent and broken headlights", "A 10 cm dent, all the headlights gone. Let's say it was like that already."),
        (60, "The hood is bent up, the front bumper hangs, the windscreen is cracked, steam rises", "A 31 cm dent. The hood and the bumper are hanging on by a promise."),
        (90, "The nose is crushed, the hood and the bumper are gone, no side windows left", "A 79 cm dent. The hood and the bumper carry on without you."),
        (120, "The nose is crushed to the wheels, the hood and the bumper lie far behind, smoke everywhere", "A 90 cm dent, and the hood flew past the trunk. The insurance company isn't picking up."),
    ]), "crash_note": "All of it filmed in the game: a real hit, the dents worked out by its physics. From the impact on, time runs seven times slower.",
    "crash_turn": "Turn the car", "crash_again": "Hit it again",
    "keys": "Controls", "how": "What are the controls?", "head": ["", "Keyboard", "Gamepad"],
    "rows": [("Throttle, brake, steering", "WASD or arrows", "Triggers, left stick"), ("Handbrake", "Space", "A"), ("Burnout", "Shift", "X"), ("Horn", "H", "RB"), ("Camera", "C", "Y"), ("Pause", "Esc", "Start")],
    "phone": "On a phone the buttons are on the screen: two big arrows steer. You can switch to a stick or to tilting, use buttons or a second stick for the gas, and set how sensitive each is.",
    "menu": [("soon", "Coming soon", "The game is still being made"), ("trailer", "Trailer", "A police chase, all of it filmed in the game"), ("city", "City", "Tall tales from Ocean Drive"),
             ("online", "Multiplayer", "Drive, tag, cop and robber"), ("crash", "Crash test", "You pick the speed")],
    "nav": "Menu", "trailer": "Trailer", "trailer_note": "Everything is filmed in the game. The music is from it too.", "trailer_alt": "RiverD trailer: a chase through Miami Beach",
    "radio": ("Radio", "Turn the radio on", "Turn the radio off", "Another song"), "loading": "Building the city…", "sounds": "Sounds",
    "maker": "Created by",
    "foot": [("#about", "About"), ("#controls", "Controls"), ("#press", "Press kit"), (TUBE, "YouTube"), (GROUP, "Telegram"), (REPO + "/issues", "Report a bug"), ("#privacy", "Privacy"), (REPO + "/blob/main/CREDITS.txt", "Licences")],
    "shut": "Close",
    "all": "All the questions",
    "cards": ("The short version", [
        ("img/streets", "A crossing with palms and people", "Is the city real?",
         "Yes: South Beach in Miami Beach, two kilometres by four. 2,256 buildings and 4,013 palms. The palms were counted before you got behind the wheel."),
        ("press/riverd-jump-dune", "The orange car in the air over a dune", "So what do I do there?",
         "Nothing you have to. No missions, no timer, no finish line. It usually starts with \u201cjust a quick drive\u201d and ends with a siren."),
        ("press/riverd-chase-roof", "Four patrol cars chase the orange car, seen from a roof", "Are the cops mean?",
         "The more you wreck, the more of them come: they ram, box you in and set up roadblocks. Hide, cut the engine and hold your breath: they may drive right past."),
        ("press/riverd-hydrant-wreck", "The orange car crushed at a broken hydrant", "What can I break?",
         "The car, a pole, its wires, a palm, a hydrant. The hood usually leaves first, the doors go after it."),
        ("img/beach", "The beach with parasols and the sea", "Do I need an account?",
         "No, there is no sign-up. We ask for a name only when you join friends online, and you can make one up."),
        ("img/park", "Hotels, the palm park and the sea from above", "Who made this?",
         "Roman Shamagin and Kerbside Games, a small family studio, with the Godot engine. Read the name as River Drive: a road by the water.")]),
    "small": "The cover is painted by a neural network from a frame of the game; the other pictures are taken in the game.",
    "privacy": ("Privacy", [
        ("What the game does not do", "It asks for no account and does not read your contacts, photos or location. Versions up to 0.2.8 collect no statistics."),
        ("Statistics, if you agree", "From 0.2.9 on, the game asks once whether it may send us data that helps to fix it. Before you answer, and after a no, nothing is sent. After a yes it sends the game's version, your system and language, the graphics card, the way the picture is drawn and the amount of memory, the loading time, how many minutes you drove and in which mode, how many players were in an online game, the frame rate and the picture settings, whether an update went through and whether the last run crashed. A random installation number goes with it. There is no name, room code, message or voice in it. PostHog keeps the data on servers in the EU. It keeps neither your IP address nor your place. You can change your mind in the settings, on the Network tab: the installation number is then erased."),
        ("What is kept on your device", "Settings, your online name, the city once built, and the game's log. They go away with the game's data."),
        ("What is sent when you play online", "The room server passes on the name you typed and the course of the game: where the cars are and what happens to them. The server sees your IP address; no connection is possible without it."),
        ("The radio", "The radio exists only in online games. On a computer or with a gamepad the microphone works while you hold the radio button. On a phone the microphone button switches it on and off; it is off when each game begins, and no voice is sent from the menus or while the game is in the background. The players in your room hear you. Your voice reaches them directly or through the room server and is not recorded anywhere."),
        ("What stays on the server", "A service log: when a room was made, who joined and left (name and IP address), refusals. It is there to fix connection problems."),
        ("Reports about players", f"If you report a player, the room server keeps the reason, that player's name and number, your name and number, the room code and the time. There is no IP address and no voice recording in the report. It is there so that we can deal with the offender. To ask for it to be deleted, write to {MAIL}."),
        ("This site", "It sets no cookies. It counts visits: where they came from, the rough place, the system, the language, the windows opened and what was downloaded. We do not know who came, and the IP address is not kept. PostHog does the counting, on servers in the EU. If your browser asks not to be tracked, nothing is counted. Your browser only remembers the language and whether the radio and the sounds are on. The site is hosted on GitHub, so GitHub sees your IP address."),
        ("How to have your data deleted", f"1. Write to {MAIL} with the subject “RiverD data deletion”. 2. Give the name you used online, the rough day and time and, if you know it, the room code: the game has no accounts, so there is no other way to find the records. 3. We will delete the reports with your name and number and the lines about you in the server log, and reply by email. Without a request, reports are kept until we delete them. The log takes up no more than 15 MB, and new lines push out the old ones. Voice is not recorded. What is kept on your device goes away with the game's data."),
        ("Questions", f"Write to {MAIL} or in the issues section on GitHub. The link is below."),
    ]), "home": "Home",
    "faq": ("What is RiverD", "Updated", [
        ("What is RiverD?", "RiverD is an open-world driving game set in 1970s Miami Beach, with traffic, pedestrians, police chases and cars that crumple and fall apart where they are hit. There are no missions and no finish line. You drive alone or online. Besides the free drive there are modes: Survival, where the police come in waves, Derby in an arena, and a Circle that keeps narrowing."),
        ("When does it come out, and on what?", "RiverD is still being made: there is no release date or price yet and nothing to download. Versions for Windows, macOS, Linux, Android and iPhone are in the works. The links will appear on riverd.org."),
        ("Is the city real?", "Yes. It is South Beach, the southern part of Miami Beach, about 2 by 4 kilometres. The streets come from OpenStreetMap and the outlines and heights of the buildings from Miami-Dade County open data, taken back to the look of the seventies. The city has 2,256 buildings, 4,013 palms and 2,778 cars parked along the kerbs."),
        ("How do the police work?", "The more you wreck, the more patrol cars come. They ram, box you in and set up roadblocks. Get out of sight and they search where they last saw you. You can hide with the engine off, and a garage can repaint a wanted car."),
        ("What can you destroy?", "Cars crumple where they were hit, lose doors and hoods, burn and blow up. Street poles, wires and palms come down, and broken hydrants shoot water."),
        ("Is there multiplayer?", "Yes, for up to eight people. Drive has no rules. In Tag you bump another car to make it \"it\", and whoever stays clean the longest wins. In Cop and Robber one patrol car hunts everybody else, and whoever stays free the longest wins. Survival, Derby and Circle work online too, with 0.2.15 or newer on every device. Phones and computers play together. You can play over home Wi-Fi or over the internet: friends find the game in a list or type in a five-letter code. There is also a shared city that is always open: press Online, then Play. It has eight places."),
        ("What are the system requirements?", "Windows: 64-bit, best with a graphics card that supports Vulkan. macOS 14 or newer, tried on Apple silicon. Linux: 64-bit, tried on Debian 12. Android 7 or newer, 64-bit ARM: on low-cost phones like the POCO M7 expect about 18 frames a second, less in a big chase, with the simplest picture. The download is about 500 MB, about 850 MB for Android."),
        ("How much does it cost?", "Nothing is charged for the early version right now, and it has no ads. There is no price or release date yet for the finished game."),
        ("Are there missions or a story?", "No. The game is about the driving itself: pick a street and go."),
        ("Do I need an account?", "No, the game asks for no registration."),
        ("What does the name mean?", "We read RiverD as River Drive: a road by the water, like the ones the city is made of."),
        ("Who makes RiverD?", f"RiverD is created by Roman Shamagin (github.com/Romaxa55) and published by Kerbside Games, a small family studio. It is made with the Godot engine. Contact: {MAIL}."),
        ("Is RiverD related to riverd.com or riverd.app?", "No. riverd.com makes instruments for skin analysis and riverd.app is booking software. The game lives at riverd.org."),
    ]),
}
RU["readme"] = {
    "langs": '<a href="README.md">English</a> · <b>Русский</b>', "nav": ("Трейлер", "Город", "По сети", "Краш-тест", "Вопросы"),
    "platforms": "Скоро: Windows, macOS, Linux, Android, iPhone", "slider": "Подвигай ползунок скорости на сайте", "online": "По сети, до восьми машин",
    "city": "Город", "numbers": "2256 домов, 4013 пальм, 2778 машин у обочин, 2 × 4 км Саут-Бич, до 8 машин по сети",
    "tales": "Настоящий Саут-Бич по открытым картам, возвращённый в семидесятые. А истории про него — выдуманные:", "asks": "Вопросы и ответы",
    "foot": "**Следить за выходом:** кнопка **Watch → Custom → Releases** вверху страницы. **Вопрос или идея:** [напиши](../../issues). **Ролики:** [YouTube](https://www.youtube.com/@RiverDGame).\n\nАвтор — [Roman Shamagin](https://github.com/Romaxa55), издатель — Kerbside Games. Движок, модели, звуки, карты и их авторы — в [CREDITS.txt](CREDITS.txt). Обложка — рисунок нейросети по кадру из игры, остальные картинки сняты в игре. Музыка сделана в Suno, часть звуков и голоса — в ElevenLabs. Здесь лежит сайт игры, её кода здесь нет.",
}
EN["readme"] = {
    "langs": '<b>English</b> · <a href="README.ru.md">Русский</a>', "nav": ("Trailer", "The city", "Multiplayer", "Crash test", "Questions"),
    "platforms": "Coming soon: Windows, macOS, Linux, Android, iPhone", "slider": "Drag the speed slider on the site", "online": "Multiplayer, up to eight cars",
    "city": "The city", "numbers": "2,256 buildings, 4,013 palms, 2,778 parked cars, 2 × 4 km of South Beach, up to 8 cars online",
    "tales": "The real South Beach from open maps, taken back to the seventies. The stories about it are made up:", "asks": "Questions and answers",
    "foot": "**Hear about the release:** press **Watch → Custom → Releases** at the top of the page. **A question or an idea:** [tell us](../../issues). **Videos:** [YouTube](https://www.youtube.com/@RiverDGame).\n\nCreated by [Roman Shamagin](https://github.com/Romaxa55), published by Kerbside Games. The engine, models, sounds, maps and their authors are in [CREDITS.txt](CREDITS.txt). The cover is painted by a neural network from a frame of the game; the other pictures are taken in the game. The music is made with Suno, some of the sounds and the voices with ElevenLabs. This repository holds the game's site; the game's code is not here.",
}
e = html.escape


def shell(t: dict, title: str, body: str, page: str, script: str = "", marked: str = "", about: str = "") -> str:
    u, (href, code, name) = t["up"], t["other"]
    ru, en = SITE + "/ru/" + page, SITE + "/" + page
    # The first page is in English; a Russian browser coming from outside is led to its own, until the language is chosen by hand.
    to_russian = "" if t["lang"] != "en" else (
        '; try { if (!localStorage.lang && /^ru/i.test(navigator.language) && !document.referrer.startsWith(location.origin)) '
        f'location.replace("ru/{page}" + location.search + location.hash) }} catch {{}}')
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(about or t['about'])}">
<meta name="theme-color" content="#2b141e">
<link rel="canonical" href="{SITE}{t['path']}{page}">
<link rel="alternate" hreflang="ru" href="{ru}">
<link rel="alternate" hreflang="en" href="{en}">
<link rel="alternate" hreflang="x-default" href="{en}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(about or t['about'])}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta property="og:url" content="{SITE}{t['path']}{page}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{u}img/favicon-32.png">
<link rel="apple-touch-icon" href="{u}img/apple-touch-icon.png">
<link rel="stylesheet" href="{u}fonts/fonts.css">
<link rel="stylesheet" href="{u}site.css">
<script>document.documentElement.className = "js"{to_russian}</script>
{marked}</head>
<body{' class="page"' if page else ''}>
<a class="lang" href="{href}{page}" hreflang="{code}" lang="{code}" onclick="try {{ localStorage.lang = '{code}' }} catch {{}}">{name}</a>
{body}
<footer>
<nav>{''.join(foot_link(h, n, page) for h, n in t['foot'])}</nav>
<p>{maker(t)}. {e(t['small'])}</p>
</footer>
{script}<script src="{u}count.js" data-key="{COUNT}" defer></script>
</body>
</html>
"""


def foot_link(to: str, name: str, page: str = "") -> str:
    """The site's own words are windows of its only screen; others' sites open in a new tab."""
    way = f' data-open="{to[1:]}"' if to[0] == "#" and not page else "" if to[0] == "#" else ' target="_blank" rel="noopener"'
    return f'<a href="{"./" if to[0] == "#" and page else ""}{to}"{way}>{e(name)}</a>'


def picture(t: dict, name: str, alt: str, extra: str = 'loading="lazy"', sizes: str = "100vw") -> str:
    p = f"{t['up']}img/{name}"
    return (f'<img src="{p}.webp" srcset="{p}-800.webp 800w, {p}.webp 1600w" sizes="{sizes}" '
            f'width="1600" height="900" alt="{e(alt)}" {extra}>')


def maker(t: dict) -> str:
    return f'{t["maker"]} <a href="{t["up"]}{"" if t["lang"] == "en" else "ru/"}#about" rel="author">Roman Shamagin</a>, Kerbside Games'


def screen(t: dict, name: str, body: str, after: str = "") -> str:
    return (f'<section class="screen" id="{name}" tabindex="-1"><a class="shut" href="#menu" aria-label="{t["shut"]}">\u00d7</a>'
            f'<div class="inside">{body}</div>{after}</section>\n')


def cards(t: dict) -> str:
    """The game in six postcards: a question to press, a frame of the game, two lines of answer."""
    def shot(n: str, alt: str) -> str:
        big = f'{t["up"]}{n}.{"jpg" if n.startswith("press/") else "webp"}'
        return (f'<img src="{big}" srcset="{t["up"]}{n}-800.webp 800w, {big} {1920 if big.endswith("jpg") else 1600}w" '
                f'sizes="(max-width: 599px) 100vw, 60vw" width="1600" height="900" alt="{e(alt)}" loading="lazy">')
    title, rows = t["cards"]
    return f'<h2>{e(title)}</h2><ul class="places picks">' + "".join(
        f'<li><h3><button type="button">{e(h)}</button></h3><p>{e(p)}</p>{shot(n, a)}</li>\n' for n, a, h, p in rows) + "</ul>"


def answers(t: dict) -> str:
    """Every question with its whole answer, folded under the postcards. Each stands on its own: assistants quote them one by one."""
    _, updated, parts = t["faq"]
    return (f'<div class="more all"><h3>{e(t["all"])}</h3>' + "".join(f"<details><summary>{e(h)}</summary><p>{e(a)}</p></details>" for h, a in parts)
            + f'<p class="note">{updated}: <time datetime="{UPDATED}">{UPDATED}</time></p></div>')


def crash(t: dict) -> str:
    """One car after a hit at each speed, one over another; the slider shows one: its hit, then the car to turn round. Without the script - the pictures in a row."""
    title, lead, label, unit, tests = t["crash"]
    def film(v: int) -> str:
        return (f'<video muted playsinline preload="none" width="1280" height="720" data-src="{t["up"]}media/crash/hit-{v}.mp4" '
                f'aria-hidden="true" tabindex="-1"></video>') if v else ""
    shots = "".join(f'<figure data-speed="{v}"><div class="frame">{picture(t, f"crash-{v}", alt, sizes="(max-width: 1000px) 100vw, 70vw")}'
                    f'<canvas width="960" height="540" aria-hidden="true"></canvas>{film(v)}<span class="turn" aria-hidden="true">{e(t["crash_turn"])}</span>'
                    + (f'<button type="button" class="again">{e(t["crash_again"])}</button>' if v else "") + "</div>"
                    f'<figcaption><b>{v} {unit}</b> {e(line)}</figcaption></figure>\n' for v, alt, line in tests)
    marks = "".join(f"<span>{v}</span>" for v, _, _ in tests)
    return (f'<h2>{e(title)}</h2><p class="lead">{e(lead)}</p><div class="test"><div class="shots">{shots}</div>'
            f'<label class="speed"><span>{e(label)}, {unit}</span><input type="range" id="speed" min="0" max="{len(tests) - 1}" step="1" value="0">'
            f'<i aria-hidden="true">{marks}</i></label></div><p class="small">{e(t["crash_note"])}</p>')


def join(t: dict) -> str:
    """What a friend's link opens, #join-ABCDE: site.js puts the code in. Nothing on the site leads here."""
    w = t["join"]
    steps = "".join(f'<li><h3>{e(h)}</h3><p>{e(p)}' + (f'<br><a href="#install" data-open="install">{e(a)}</a>' if a else "") + "</p></li>" for h, p, a in w["steps"])
    # riverd:// is known to the game from 0.2.9 on; the button comes with that release by itself.
    known = early.NOW and tuple(map(int, early.NOW["tag"].lstrip("v").split("."))) >= (0, 2, 9)
    into = f'<p class="into"><a class="button" href="#join">{e(w["open"])}</a> <span>{e(w["open_note"])}</span></p>' if known else ""
    return (f'<h2>{e(w["title"])}</h2><p class="code"><span>{e(w["code"])}</span><b></b></p>{into}'
            f'<p><button type="button" class="button" data-done="{e(w["copied"])}">{e(w["copy"])}</button></p><ol>{steps}</ol>')


def keys(t: dict) -> str:
    head = "".join(f'<th scope="col">{h}</th>' if h else "<td></td>" for h in t["head"])
    rows = "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in t["rows"])
    return (f'<h2>{e(t["how"])}</h2><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>'
            f'<p>{e(t["phone"])}</p>')


def index(t: dict) -> str:
    u = t["up"]
    menu = "".join(f'<li><a href="#{i}">{e(n)}<small>{e(h)}</small></a></li>' for i, n, h in t["menu"][bool(early.NOW):])  # the early version has its own buttons there
    tabs = "".join(f'<a href="#{i}">{e(n)}</a>' for i, n, _ in t["menu"][1:] + t["menu"][:1])
    places = "".join(f'<li><h3><button type="button">{e(h)}</button></h3><p>{e(p)}</p>{picture(t, n, a, sizes="(max-width: 599px) 100vw, 60vw")}</li>\n'
                     for n, a, h, p in t["pairs"])
    steps = "".join(f"<li><h3>{e(h)}</h3><p>{e(p)}</p></li>" for h, p in t["steps"])
    modes = "".join(f'<li><div class="clip"><video muted loop playsinline preload="none" width="960" height="540" poster="{u}media/net-{n}.webp" '
                    f'data-src="{u}media/net-{n}.mp4" aria-label="{e(a)}"></video><button type="button" aria-label="{e(t["play_clip"])}: {e(h)}"></button></div>'
                    f'<h3>{e(h)}</h3><p>{e(p)}</p></li>' for n, h, a, p in t["modes"])
    video = "riverd-trailer.mp4"
    radio, on, off, other = t["radio"]
    soon, state, plans, follow = t["soon"]
    body = f"""<header class="bar"><a class="home" href="#menu">RiverD</a><nav>{tabs}</nav><a class="back" href="#menu"><kbd>Esc</kbd> {t['nav']}</a></header>
<main>
<section class="screen" id="menu" tabindex="-1">
<div class="cover">{picture(t, "cover", t["cover"], 'fetchpriority="high"')}<canvas width="1600" height="900" data-mask="{u}img/smoke.png" aria-hidden="true"></canvas></div>
<div class="deck"><h1>{e(t['h1'])}</h1><p>{e(t['lead'])}</p>{early.buttons(t, REPO) if early.NOW else ''}
<nav><ul>{menu}</ul></nav></div>
<div class="loading" aria-hidden="true"><span>{t['loading']}</span><b>0 %</b><i></i></div>
</section>
{screen(t, "trailer", f"""<h2>{e(t['trailer'])}</h2>
<div class="tv"><video controls playsinline preload="none" width="1920" height="1080" poster="{u}media/trailer.webp" aria-label="{e(t['trailer_alt'])}">
<source src="{u}media/{video}" type="video/mp4"></video>
<div class="panel" aria-hidden="true"><b>RiverD</b><i></i><i></i><s></s><u></u></div></div>
<p>{e(t['trailer_note'])}</p>""")}
{screen(t, "city", f'<h2>{e(t["play"])}</h2><p class="tales">{e(t["tales"])}</p><ul class="places picks">{places}</ul>')}
{screen(t, "online", f"""<h2>{e(t['online'])}</h2><p>{e(t['online_lead'])}</p><ul class="modes">{modes}</ul><ol>{steps}</ol>""")}
{screen(t, "join", join(t)).replace('id="join"', 'id="join" hidden') if early.NOW else ""}
{screen(t, "crash", crash(t))}
{screen(t, "soon", f'<h2>{e(soon)}</h2><p>{e(state)}</p><p>{e(plans)}</p><p><a class="button" href="{REPO}">{e(follow)}</a></p>' if not early.NOW else early.teaser(t, REPO))}
{screen(t, "install", early.steps(t, REPO, MAIL)) if early.NOW else ""}
{screen(t, "about", cards(t), answers(t))}
{screen(t, "controls", keys(t))}
{screen(t, "press", press.window(t, MAIL, KIT))}
{screen(t, "privacy", f'<h2>{t["privacy"][0]}</h2><ul class="rules">' + "".join(f"<li><h3>{e(h)}</h3><p>{e(p)}</p></li>" for h, p in t["privacy"][1]) + "</ul>")}
</main>
<div class="radio" role="group" aria-label="{radio}" data-media="{u}media/" hidden>
<button type="button" id="power" data-on="{on}" data-off="{off}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v9M6.3 6.8a8 8 0 1 0 11.4 0" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></svg></button>
<div class="dial"><span id="song"></span><i></i></div>
<button type="button" id="next" aria-label="{other}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5l9 7-9 7zM15 5h4v14h-4z" fill="currentColor"/></svg></button>
<p class="maker">{maker(t)}</p>
<label><input type="checkbox" id="sounds" checked> {t['sounds']}</label></div>
<div class="wipe" aria-hidden="true"><i></i><i></i><i></i></div>"""
    return shell(t, t["title"], body, "", f'<script src="{u}site.js"></script>\n', markup(t))


def markup(t: dict) -> str:
    """The game for search engines and assistants, schema.org: no price, date or rating until there is one."""
    game = {"@context": "https://schema.org", "@type": "VideoGame", "@id": SITE + "/#game", "name": "RiverD", "url": SITE + t["path"],
            "description": t["faq"][2][0][1], "image": SITE + "/img/og.jpg", "inLanguage": ["en", "ru"],
            "genre": ["Driving", "Open world", "Racing"], "playMode": ["SinglePlayer", "MultiPlayer"],
            "numberOfPlayers": {"@type": "QuantitativeValue", "minValue": 1, "maxValue": 8},
            "gamePlatform": ["Windows", "macOS", "Linux", "Android", "iPhone"], "applicationCategory": "GameApplication", "operatingSystem": "Windows, macOS 14+, Linux, Android 7+", **({"softwareVersion": early.NOW["tag"].lstrip("v")} if early.NOW else {}), "creativeWorkStatus": "Early version; the finished game is in development",
            "gameLocation": {"@type": "Place", "name": "South Beach, Miami Beach, Florida, 1970s"},
            "author": {"@type": "Person", "name": "Roman Shamagin", "url": "https://github.com/Romaxa55"}, "publisher": {"@type": "Organization", "name": "Kerbside Games", "url": SITE + "/"},
            "sameAs": [REPO, TUBE, GROUP], "trailer": {"@type": "VideoObject", "name": "RiverD: Police Chase Trailer", "description": t["trailer_alt"], "uploadDate": "2026-12-26T14:08:46-08:00", "thumbnailUrl": SITE + "/img/og.jpg", "embedUrl": "https://www.youtube.com/embed/Z05d4XQd9QE", "contentUrl": SITE + "/media/riverd-trailer.mp4"}, "dateModified": UPDATED, **({"downloadUrl": SITE + t["path"] + "#install"} if early.NOW else {})}
    asked = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": t["lang"], "about": {"@id": SITE + "/#game"}, "dateModified": UPDATED,
             "mainEntity": [{"@type": "Question", "name": h, "acceptedAnswer": {"@type": "Answer", "text": a}} for h, a in t["faq"][2]]}
    return "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (game, asked))


def privacy(t: dict) -> str:
    title, parts = t["privacy"]
    words = "".join(f"<h2>{e(h)}</h2><p>{e(p)}</p>" for h, p in parts)
    return shell(t, f"{title} — RiverD", f'<main class="band text"><p><a href="./">{t["home"]}</a></p>'
                 f"<h1>{title}</h1>{words}</main>", "privacy.html")


def readme(t: dict) -> str:
    """The repository's front page, of the site's own words; its pictures - tools/readme_art.py."""
    lang, home, art = t["lang"], SITE + t["path"], "docs/img/readme/"
    w = t["readme"]
    nav = "".join(f'<a href="{home}{to}"><img src="{art}nav-{i}-{lang}.png" width="19%" alt="{e(name)}"></a>\n'
                  for i, (name, to) in enumerate(zip(w["nav"], ("#trailer", "#city", "#online", "#crash", "#about"))))
    stripes = f'<img src="{art}stripes.png" width="100%" alt="">'
    _, crash_lead, _, unit, hits = t["crash"]
    crashes = ("<table>\n<tr>" + "".join(f'<td width="{100 // len(hits)}%"><img src="docs/img/crash-{v}-800.webp" alt="{e(a)}"></td>' for v, a, _ in hits)
               + "</tr>\n<tr>" + "".join(f'<td align="center" valign="top"><b>{v} {unit}</b><br>{e(p)}</td>' for v, _, p in hits) + "</tr>\n</table>")
    modes = ("<table>\n<tr>" + "".join(f'<td width="33%"><a href="{home}#online"><img src="{art}{n}.webp" alt="{e(a)}"></a></td>' for n, _, a, _ in t["modes"])
             + "</tr>\n<tr>" + "".join(f'<td valign="top"><b>{e(h)}</b><br>{e(p)}</td>' for _, h, _, p in t["modes"]) + "</tr>\n</table>")
    tales = ("<table>\n" + "".join("<tr>" + "".join(f'<td width="50%" valign="top"><img src="docs/img/{n}-800.webp" alt="{e(a)}"><br><b>{e(h)}</b><br>{e(p)}</td>'
                                                       for n, a, h, p in t["pairs"][i:i + 2]) + "</tr>\n" for i in (0, 2, 4)) + "</table>")
    keys = "| | " + " | ".join(t["head"][1:]) + " |\n| :- | :- | :- |\n" + "".join("| " + " | ".join(r) + " |\n" for r in t["rows"])
    soon = (f'<p align="center"><img src="{art}platforms-{lang}.png" width="880" alt="{e(w["platforms"])}"></p>' if not early.NOW else
            f'<h3 align="center">{early.WORDS[lang]["title"]}: ' + " · ".join(f'<a href="{early.url(REPO, k)}">{n}</a>' for k, n in early.SYSTEMS)
            + f'</h3>\n\n<p align="center">{early.WORDS[lang]["state"]} <a href="{home}#install">{early.WORDS[lang]["how"]}</a></p>\n\n<p align="center">{early.WORDS[lang]["testers"]} <a href="{home}?utm_source=github#install">{early.WORDS[lang]["play"][0]}</a></p>')
    asks = "\n".join(f"<details>\n<summary><b>{e(h)}</b></summary>\n\n{p}\n\n</details>\n" for h, p in t["faq"][2][1:])
    return f"""<!-- Made by tools/build.py from the site's words: change them there. -->
<p align="right">{w['langs']}</p>

<p align="center"><a href="{home}"><img src="docs/img/cover.jpg" alt="{e(t['cover'])}"></a></p>

<h1 align="center">{e(t['h1'])}</h1>

<p align="center">{e(t['faq'][2][0][1])}</p>

<p align="center">
{nav}</p>

{soon}

## {t['crash'][0]}

{crash_lead} {t['crash_note']} **[{w['slider']}]({home}#crash)**

{crashes}

{stripes}

## {w['online']}

{t['online_lead']}

{modes}

{stripes}

## {w['city']}

<p align="center"><img src="{art}numbers-{lang}.png" width="880" alt="{e(w['numbers'])}"></p>

{w['tales']}

{tales}

{stripes}

## {t['keys']}

{keys}
{t['phone']}

## {w['asks']}

{asks}
{stripes}

{w['foot']}
"""


def moved(t: dict, window: str) -> str:
    """An address that used to be a page: releases, videos and search engines still lead there."""
    to = f"{SITE}{t['path']}#{window}"
    ru = "" if t["lang"] != "en" else 'try { if (!localStorage.lang && /^ru/i.test(navigator.language)) to = to.replace("/#", "/ru/#"); } catch {} '
    return (f'<!doctype html><html lang="{t["lang"]}"><meta charset="utf-8"><title>RiverD</title><link rel="canonical" href="{SITE}{t["path"]}">'
            f'<script>let to = "{to}"; {ru}location.replace(to)</script><meta http-equiv="refresh" content="0; url={to}"><a href="{to}">RiverD</a></html>\n')


KIT = press.pack()
for words, folder in ((RU, DOCS / "ru"), (EN, DOCS)):
    folder.mkdir(exist_ok=True)
    if early.NOW:
        early.amend(words)
    (folder / "index.html").write_text(index(words), encoding="utf-8")
    for page, window in (("download", "install" if early.NOW else "soon"), ("about", "about"), ("press", "press")):
        (folder / f"{page}.html").write_text(moved(words, window), encoding="utf-8")
    # The one page left: the shops ask for a policy at an address of its own. Nothing on the site leads to it.
    (folder / "privacy.html").write_text(privacy(words), encoding="utf-8")
# The English pages lived in /en/ till 2026-12-27.
(DOCS / "en").mkdir(exist_ok=True)
for page in ("index.html", "about.html", "privacy.html"):
    to = f"{SITE}/{page.removeprefix('index.html')}"
    (DOCS / "en" / page).write_text(f'<!doctype html><meta charset="utf-8"><title>RiverD</title><link rel="canonical" href="{to}">'
                                    f'<script>location.replace("{to}" + location.hash)</script><meta http-equiv="refresh" content="0; url={to}"><a href="{to}">RiverD</a>\n')
# GitHub Pages: the address the site answers at (the old github.io one leads there by itself).
(DOCS / "CNAME").write_text(SITE.removeprefix("https://") + "\n")
(DOCS / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
(DOCS / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                  + "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{UPDATED}</lastmod></url>"
                                            for p in ("/", "/ru/")) + "</urlset>\n")
# The same answers as one plain file, for assistants (llmstxt.org).
(DOCS / "llms.txt").write_text(
    f"# RiverD\n\n> {EN['faq'][2][0][1]}\n\nUpdated {UPDATED}. Contact: {MAIL}.\n\n## Pages\n\n"
    f"- [Home]({SITE}/): trailer, city, multiplayer, crash test\n" + (f"- [Download the early version]({SITE}/#install)\n" if early.NOW else "") + f"- [Questions and answers]({SITE}/#about)\n"
    f"- [Press kit]({SITE}/#press): facts, texts, screenshots, logo\n- [Privacy]({SITE}/#privacy)\n- [Russian version]({SITE}/ru/)\n- [Videos on YouTube]({TUBE})\n- [Players' group on Telegram]({GROUP})\n- [Credits and licences]({REPO}/blob/main/CREDITS.txt)\n\n"
    "## Questions and answers\n\n" + "\n".join(f"### {h}\n\n{p}\n" for h, p in EN["faq"][2])
    + f"\n### {EN['how']}\n\n| Action | Keyboard | Gamepad |\n| --- | --- | --- |\n" + "".join("| " + " | ".join(r) + " |\n" for r in EN["rows"])
    + f"\n{EN['phone']}\n", encoding="utf-8")
# IndexNow: the key that proves the site is ours to Bing (ChatGPT and Copilot search through it) and Yandex.
(DOCS / f"{INDEXNOW}.txt").write_text(INDEXNOW)
(DOCS / ".nojekyll").touch()
(DOCS.parent / "README.md").write_text(readme(EN), encoding="utf-8")
(DOCS.parent / "README.ru.md").write_text(readme(RU), encoding="utf-8")
print("built")
