#!/usr/bin/env python3
"""The site's pages, Russian and English, from the words below: python3 -I tools/build.py -> docs/."""
import html
import json
import pathlib

DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"
SITE = "https://riverd.org"
MAIL = "support@riverd.org"
INDEXNOW = "d5a223dc84bd130865973fe629de22c1"  # public by design
UPDATED = "2026-12-27"  # the day the words last changed: the about page, the sitemap, the markup
REPO = "https://github.com/Romaxa55/RiverD-public"

RU = {
    "lang": "ru", "path": "/", "other": ("en/", "en", "English"), "up": "",
    "title": "RiverD — игра про свободную езду по Майами-Бич 70-х",
    "about": "Свободная езда по Майами-Бич 70-х, погони и игра по сети. Скоро.",
    "cover": "Оранжевый маслкар уходит от двух полицейских машин по Ocean Drive. Рисунок по кадру из игры.",
    "h1": "Майами-Бич, семидесятые. Ключ в зажигании.",
    "lead": "Езжай куда хочешь: ни миссий, ни таймера, ни финиша. Одному или компанией до восьми человек по сети.",
    "play": "Что происходит в городе",
    "pairs": [
        ("drive", "Ocean Drive с высоты: отели, пальмы, машины и океан", "Ocean Drive, 1970-е",
         "Весь Саут-Бич: отели, пальмы, океан. Езди куда хочешь, никакие миссии не ждут."),
        ("beach", "Пляж: зонтики, полотенца, люди у воды", "Дальше — пляж",
         "На песке загорают под зонтиками, у воды гуляют. По пляжу тоже можно проехать, а в воде машина утонет."),
        ("police", "Патруль едет на вызов с мигалкой", "Полиция помнит, что ты сделал",
         "Чем больше разнёс, тем больше копов приедет. Они таранят, зажимают и ставят блокпосты. Оторвался и пропал из виду — ищут там, где видели в последний раз."),
        ("hydrant", "Из сбитого гидранта бьёт вода", "Город ломается",
         "Машины мнутся там, куда пришёлся удар, теряют двери и капоты, горят и взрываются. Падают столбы и пальмы, из гидранта бьёт вода."),
        ("streets", "Перекрёсток: пальмы, розовые дома, прохожие", "Улицы живут без тебя",
         "Прохожие отскакивают, ругаются и вызывают полицию. Приезжают скорая и пожарные. В кафе сидят, на пляже загорают."),
    ],
    "online": "Позови друзей", "online_lead": "Телефон, Windows, Mac и Linux играют вместе. Нужны интернет и одинаковая версия игры у всех.",
    "steps": [("Создай комнату", "В меню «По сети» открой «Ещё» и нажми «Создать комнату»."), ("Скажи код", "Пять букв. Друзья вводят их у себя."), ("Поехали", "До восьми машин в одном городе.")],
    "modes": "Можно просто кататься. Можно играть в сифу: ударил другого — водит он. А в «Копе и беглеце» один на патрульной машине ловит остальных.",
    "soon": ("Скоро", "RiverD ещё делается, скачать её пока нельзя.",
             "Готовим версии для Windows, macOS, Linux, Android и iPhone. Когда игра выйдет, ссылка появится здесь.", "Следить на GitHub"),
    "keys": "Управление", "head": ["", "Клавиатура", "Геймпад"],
    "rows": [("Газ, тормоз, руль", "WASD или стрелки", "Курки, левый стик"), ("Ручник", "Пробел", "A"), ("Пробуксовка", "Shift", "X"), ("Гудок", "H", "RB"), ("Камера", "C", "Y"), ("Пауза", "Esc", "Start")],
    "phone": "На телефоне кнопки на экране, рулить можно стиком или наклоном.",
    "menu": [("soon", "Скоро", "Игра ещё делается"), ("trailer", "Трейлер", "Погоня. Всё снято в игре"), ("city", "Город", "Полиция, разрушения, прохожие"),
             ("online", "По сети", "До восьми машин в одном городе"), ("controls", "Управление", "Клавиатура, геймпад, телефон")],
    "nav": "Меню", "trailer": "Трейлер", "trailer_note": "Всё снято в игре. Музыка из неё же.", "trailer_alt": "Трейлер RiverD: погоня по Майами-Бич",
    "radio": ("Радио", "Включить радио", "Выключить радио", "Другая песня"), "loading": "Строим город…", "sounds": "Звуки",
    "maker": "Создатель —",
    "foot": [("about.html", "Об игре: вопросы и ответы"), (REPO + "/issues", "Сообщить об ошибке"), ("privacy.html", "Конфиденциальность"), (REPO + "/blob/main/CREDITS.txt", "Авторы и лицензии")],
    "small": "Обложка — рисунок нейросети по кадру из игры, остальные картинки сняты в игре.",
    "privacy": ("Конфиденциальность", [
        ("Что игра не делает", "Не просит аккаунт, не собирает статистику и не читает контакты, фото и место."),
        ("Что хранится на устройстве", "Настройки, имя для игры по сети, готовый город и журнал работы игры. Они удаляются вместе с данными игры."),
        ("Что уходит в сеть", "Только когда ты играешь по сети. Через сервер комнат проходят имя, которое ты ввёл, и ход игры: где машины и что с ними. Серверу виден твой IP-адрес, без него соединение невозможно."),
        ("Рация", "Микрофон работает, только пока ты держишь кнопку рации в игре по сети. Голос слышат игроки твоей комнаты. Он идёт к ним напрямую или через сервер комнат и нигде не записывается."),
        ("Что остаётся на сервере", "Служебный журнал: когда создана комната, кто вошёл и вышел (имя и IP-адрес), отказы. Он нужен, чтобы чинить связь."),
        ("Сайт", "Сайт не ставит cookies и счётчики. В браузере он запоминает только, включены ли радио и звуки. Сайт лежит на GitHub, поэтому GitHub видит твой IP-адрес."),
        ("Вопросы", f"Напиши на {MAIL} или в раздел ошибок на GitHub. Ссылка внизу страницы."),
    ]), "home": "На главную",
    # Plain answers for people and for the assistants people ask: each stands on its own, only what is true today.
    "faq": ("Что такое RiverD", "Обновлено", [
        ("Что такое RiverD?", "RiverD — игра про свободную езду по Майами-Бич семидесятых: открытый город, трафик, прохожие, полицейские погони и машины, которые мнутся и разваливаются от ударов. Миссий, таймера и финиша нет. Играть можно одному или по сети, до восьми машин в одном городе."),
        ("Когда выйдет игра и на чём она пойдёт?", "RiverD ещё делается, даты выхода и цены пока нет, скачать её нельзя. Готовятся версии для Windows, macOS, Linux, Android и iPhone. Ссылки появятся на riverd.org."),
        ("Город настоящий?", "Да, это Саут-Бич, южная часть Майами-Бич, примерно 2 на 4 километра. Улицы взяты из OpenStreetMap, контуры и высоты домов — из открытых данных округа Майами-Дейд, а вид возвращён в семидесятые. В городе 2256 домов, 4013 пальм и 2778 машин у обочин."),
        ("Как ведёт себя полиция?", "Чем больше разрушений, тем больше патрулей. Они таранят, зажимают и ставят блокпосты. Если уйти из виду, тебя ищут там, где видели в последний раз."),
        ("Что можно сломать?", "Машины мнутся там, куда пришёлся удар, теряют двери и капоты, горят и взрываются. Падают фонарные столбы, провода и пальмы, из сбитых гидрантов бьёт вода."),
        ("Есть ли игра по сети?", "Да, до восьми человек. Один создаёт комнату, остальные вводят код из пяти букв. Можно просто кататься, играть в сифу или в «Копа и беглеца», где один патруль ловит остальных. Телефоны и компьютеры играют вместе, есть рация по кнопке."),
        ("Есть ли в игре миссии или сюжет?", "Нет. Это игра про саму езду: выбираешь улицу и едешь."),
        ("Нужен ли аккаунт?", "Нет. Игра не просит регистрации и не собирает статистику."),
        ("Кто делает RiverD?", f"Независимая игра на движке Godot. Создатель — Roman Shamagin. Написать: {MAIL}."),
        ("RiverD связана с riverd.com или riverd.app?", "Нет. riverd.com — приборы для исследования кожи, riverd.app — программа записи клиентов. Игра живёт на riverd.org."),
    ]),
}
EN = {
    "lang": "en", "path": "/en/", "other": ("../", "ru", "Русский"), "up": "../",
    "title": "RiverD: open-world driving game set in 1970s Miami Beach",
    "about": "Open driving in 1970s Miami Beach, police chases and online play. Coming soon.",
    "cover": "An orange muscle car outruns two police cars on Ocean Drive. Painted from a frame of the game.",
    "h1": "Miami Beach, the seventies. The key is in the ignition.",
    "lead": "Drive wherever you like: no missions, no timer, no finish line. Alone, or with up to eight people online.",
    "play": "What goes on in the city",
    "pairs": [
        ("drive", "Ocean Drive from above: hotels, palms, cars and the ocean", "Ocean Drive, 1970s",
         "All of South Beach: hotels, palms, the ocean. Drive wherever you like, no missions waiting."),
        ("beach", "The beach: parasols, towels, people by the water", "Then the beach",
         "People sunbathe under parasols and stroll by the water. You can drive on the sand too; in the sea the car sinks."),
        ("police", "A patrol car on a call, lights on", "The police remember what you did",
         "The more you wreck, the more of them come. They ram, box you in and set up roadblocks. Get out of sight and they search where they last saw you."),
        ("hydrant", "Water shoots out of a broken hydrant", "The city breaks",
         "Cars crumple where they were hit, lose doors and hoods, burn and blow up. Poles and palms come down, hydrants burst."),
        ("streets", "A crossing: palms, pink houses, people walking", "The streets live without you",
         "People jump aside, swear at you and call the police. Ambulances and fire engines turn up. The cafés are busy and so is the beach."),
    ],
    "online": "Bring your friends", "online_lead": "Phones, Windows, Mac and Linux play together. Everyone needs the internet and the same version of the game.",
    "steps": [("Make a room", "In Multiplayer, open More and press Create room."), ("Share the code", "Five letters. Your friends type them in."), ("Drive", "Up to eight cars in one city.")],
    "modes": "Just cruise, or play tag: hit another car and they are it. In Cop and Runner one patrol car hunts everybody else.",
    "soon": ("Coming soon", "RiverD is still being made, so there is nothing to download yet.",
             "Versions for Windows, macOS, Linux, Android and iPhone are in the works. The link will appear here when the game is out.", "Follow on GitHub"),
    "keys": "Controls", "head": ["", "Keyboard", "Gamepad"],
    "rows": [("Throttle, brake, steering", "WASD or arrows", "Triggers, left stick"), ("Handbrake", "Space", "A"), ("Burnout", "Shift", "X"), ("Horn", "H", "RB"), ("Camera", "C", "Y"), ("Pause", "Esc", "Start")],
    "phone": "On a phone the buttons are on the screen; steer with a stick or by tilting.",
    "menu": [("soon", "Coming soon", "The game is still being made"), ("trailer", "Trailer", "A police chase, all of it filmed in the game"), ("city", "City", "Police, wrecks, people"),
             ("online", "Multiplayer", "Up to eight cars in one city"), ("controls", "Controls", "Keyboard, gamepad, phone")],
    "nav": "Menu", "trailer": "Trailer", "trailer_note": "Everything is filmed in the game. The music is from it too.", "trailer_alt": "RiverD trailer: a chase through Miami Beach",
    "radio": ("Radio", "Turn the radio on", "Turn the radio off", "Another song"), "loading": "Building the city…", "sounds": "Sounds",
    "maker": "Created by",
    "foot": [("about.html", "About the game: questions and answers"), (REPO + "/issues", "Report a bug"), ("privacy.html", "Privacy"), (REPO + "/blob/main/CREDITS.txt", "Authors and licences")],
    "small": "The cover is painted by a neural network from a frame of the game; the other pictures are taken in the game.",
    "privacy": ("Privacy", [
        ("What the game does not do", "It asks for no account, collects no statistics and does not read your contacts, photos or location."),
        ("What is kept on your device", "Settings, your online name, the city once built, and the game's log. They go away with the game's data."),
        ("What is sent", "Only when you play online. The room server passes on the name you typed and the course of the game: where the cars are and what happens to them. The server sees your IP address; no connection is possible without it."),
        ("The radio", "The microphone works only while you hold the radio button in an online game. The players in your room hear you. Your voice reaches them directly or through the room server and is not recorded anywhere."),
        ("What stays on the server", "A service log: when a room was made, who joined and left (name and IP address), refusals. It is there to fix connection problems."),
        ("This site", "It sets no cookies and has no counters. Your browser only remembers whether the radio and the sounds are on. The site is hosted on GitHub, so GitHub sees your IP address."),
        ("Questions", f"Write to {MAIL} or in the issues section on GitHub. The link is below."),
    ]), "home": "Home",
    "faq": ("What is RiverD", "Updated", [
        ("What is RiverD?", "RiverD is an open-world driving game set in 1970s Miami Beach, with traffic, pedestrians, police chases and cars that crumple and fall apart where they are hit. There are no missions, no timer and no finish line. You drive alone or online, up to eight cars in one city."),
        ("When does it come out, and on what?", "RiverD is still being made: there is no release date or price yet and nothing to download. Versions for Windows, macOS, Linux, Android and iPhone are in the works. The links will appear on riverd.org."),
        ("Is the city real?", "Yes. It is South Beach, the southern part of Miami Beach, about 2 by 4 kilometres. The streets come from OpenStreetMap and the outlines and heights of the buildings from Miami-Dade County open data, taken back to the look of the seventies. The city has 2,256 buildings, 4,013 palms and 2,778 cars parked along the kerbs."),
        ("How do the police work?", "The more you wreck, the more patrol cars come. They ram, box you in and set up roadblocks. Get out of sight and they search where they last saw you."),
        ("What can you destroy?", "Cars crumple where they were hit, lose doors and hoods, burn and blow up. Street poles, wires and palms come down, and broken hydrants shoot water."),
        ("Is there multiplayer?", "Yes, for up to eight people. One makes a room and the others type in a five-letter code. You can just cruise, play tag, or play Cop and Runner, where one patrol car hunts everybody else. Phones and computers play together, and there is a push-to-talk radio."),
        ("Are there missions or a story?", "No. The game is about the driving itself: pick a street and go."),
        ("Do I need an account?", "No. The game asks for no registration and collects no statistics."),
        ("Who makes RiverD?", f"It is an independent game made with the Godot engine and created by Roman Shamagin. Contact: {MAIL}."),
        ("Is RiverD related to riverd.com or riverd.app?", "No. riverd.com makes instruments for skin analysis and riverd.app is booking software. The game lives at riverd.org."),
    ]),
}
e = html.escape


def shell(t: dict, title: str, body: str, page: str, script: str = "", marked: str = "", about: str = "") -> str:
    u, (href, code, name) = t["up"], t["other"]
    ru, en = SITE + "/" + page, SITE + "/en/" + page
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
<script>document.documentElement.className = "js"</script>
{marked}</head>
<body{' class="page"' if page else ''}>
<a class="lang" href="{href}{page}" hreflang="{code}" lang="{code}">{name}</a>
{body}
<footer>
<nav>{''.join(f'<a href="{h}">{e(n)}</a>' for h, n in t['foot'])}</nav>
<p>{maker(t)}. {e(t['small'])}</p>
</footer>
{script}</body>
</html>
"""


def picture(t: dict, name: str, alt: str, extra: str = 'loading="lazy"', sizes: str = "100vw") -> str:
    p = f"{t['up']}img/{name}"
    return (f'<img src="{p}.webp" srcset="{p}-800.webp 800w, {p}.webp 1600w" sizes="{sizes}" '
            f'width="1600" height="900" alt="{e(alt)}" {extra}>')


def maker(t: dict) -> str:
    return f'{t["maker"]} <a href="https://github.com/Romaxa55" rel="author">Roman Shamagin</a>'


def screen(name: str, body: str) -> str:
    return f'<section class="screen" id="{name}" tabindex="-1"><div class="inside">{body}</div></section>\n'


def index(t: dict) -> str:
    u = t["up"]
    menu = "".join(f'<li><a href="#{i}">{e(n)}<small>{e(h)}</small></a></li>' for i, n, h in t["menu"])
    tabs = "".join(f'<a href="#{i}">{e(n)}</a>' for i, n, _ in t["menu"][1:] + t["menu"][:1])
    places = "".join(f'<li><h3><button type="button">{e(h)}</button></h3><p>{e(p)}</p>{picture(t, n, a, sizes="(max-width: 599px) 100vw, 60vw")}</li>\n'
                     for n, a, h, p in t["pairs"])
    steps = "".join(f"<li><h3>{e(h)}</h3><p>{e(p)}</p></li>" for h, p in t["steps"])
    head = "".join(f'<th scope="col">{h}</th>' if h else "<td></td>" for h in t["head"])
    rows = "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in t["rows"])
    video = "riverd-trailer.mp4"
    radio, on, off, other = t["radio"]
    soon, state, plans, follow = t["soon"]
    body = f"""<header class="bar"><a class="home" href="#menu">RiverD</a><nav>{tabs}</nav><a class="back" href="#menu"><kbd>Esc</kbd> {t['nav']}</a></header>
<main>
<section class="screen" id="menu" tabindex="-1">
<div class="cover">{picture(t, "cover", t["cover"], 'fetchpriority="high"')}<canvas width="1600" height="900" data-mask="{u}img/smoke.png" aria-hidden="true"></canvas></div>
<div class="deck"><h1>{e(t['h1'])}</h1><p>{e(t['lead'])}</p>
<nav><ul>{menu}</ul></nav></div>
<div class="loading" aria-hidden="true"><span>{t['loading']}</span><b>0 %</b><i></i></div>
</section>
{screen("trailer", f"""<h2>{e(t['trailer'])}</h2>
<div class="tv"><video controls playsinline preload="none" width="1920" height="1080" poster="{u}media/trailer.webp" aria-label="{e(t['trailer_alt'])}">
<source src="{u}media/{video}" type="video/mp4"></video>
<div class="panel" aria-hidden="true"><b>RiverD</b><i></i><i></i><s></s><u></u></div></div>
<p>{e(t['trailer_note'])}</p>""")}
{screen("city", f'<h2>{e(t["play"])}</h2><ul class="places">{places}</ul>')}
{screen("online", f"""<h2>{e(t['online'])}</h2><p>{e(t['online_lead'])}</p><ol>{steps}</ol><p class="modes">{e(t['modes'])}</p>""")}
{screen("controls", f"""<h2>{e(t['keys'])}</h2><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table><p>{e(t['phone'])}</p>""")}
{screen("soon", f'<h2>{e(soon)}</h2><p>{e(state)}</p><p>{e(plans)}</p><p><a class="button" href="{REPO}">{e(follow)}</a></p>')}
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
            "gamePlatform": ["Windows", "macOS", "Linux", "Android", "iPhone"], "creativeWorkStatus": "In development",
            "gameLocation": {"@type": "Place", "name": "South Beach, Miami Beach, Florida, 1970s"},
            "author": {"@type": "Person", "name": "Roman Shamagin", "url": "https://github.com/Romaxa55"},
            "sameAs": [REPO], "dateModified": UPDATED}
    return f'<script type="application/ld+json">{json.dumps(game, ensure_ascii=False)}</script>\n'


def faq(t: dict) -> str:
    title, updated, parts = t["faq"]
    words = "".join(f"<h2>{e(h)}</h2><p>{e(p)}</p>" for h, p in parts)
    return shell(t, f"{title} — {t['title'].split(' — ')[-1].split(': ')[-1]}", f'<main class="band text"><p><a href="./">{t["home"]}</a></p>'
                 f'<h1>{title}</h1><p>{updated}: <time datetime="{UPDATED}">{UPDATED}</time></p>{words}</main>', "about.html",
                 marked=markup(t), about=parts[0][1])


def privacy(t: dict) -> str:
    title, parts = t["privacy"]
    words = "".join(f"<h2>{e(h)}</h2><p>{e(p)}</p>" for h, p in parts)
    return shell(t, f"{title} — RiverD", f'<main class="band text"><p><a href="./">{t["home"]}</a></p>'
                 f"<h1>{title}</h1>{words}</main>", "privacy.html")


for words, folder in ((RU, DOCS), (EN, DOCS / "en")):
    folder.mkdir(exist_ok=True)
    (folder / "index.html").write_text(index(words), encoding="utf-8")
    (folder / "privacy.html").write_text(privacy(words), encoding="utf-8")
    (folder / "about.html").write_text(faq(words), encoding="utf-8")
# GitHub Pages: the address the site answers at (the old github.io one leads there by itself).
(DOCS / "CNAME").write_text(SITE.removeprefix("https://") + "\n")
(DOCS / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
(DOCS / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                  + "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{UPDATED}</lastmod></url>"
                                            for p in ("/", "/en/", "/about.html", "/en/about.html")) + "</urlset>\n")
# The same answers as one plain file, for assistants (llmstxt.org).
(DOCS / "llms.txt").write_text(
    f"# RiverD\n\n> {EN['faq'][2][0][1]}\n\nUpdated {UPDATED}. Contact: {MAIL}.\n\n## Pages\n\n"
    f"- [Home]({SITE}/en/): trailer, city, multiplayer, controls\n- [Questions and answers]({SITE}/en/about.html)\n"
    f"- [Privacy]({SITE}/en/privacy.html)\n- [Russian version]({SITE}/)\n- [Credits and licences]({REPO}/blob/main/CREDITS.txt)\n\n"
    "## Questions and answers\n\n" + "\n".join(f"### {h}\n\n{p}\n" for h, p in EN["faq"][2]), encoding="utf-8")
# IndexNow: the key that proves the site is ours to Bing (ChatGPT and Copilot search through it) and Yandex.
(DOCS / f"{INDEXNOW}.txt").write_text(INDEXNOW)
(DOCS / ".nojekyll").touch()
print("built")
