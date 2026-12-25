#!/usr/bin/env python3
"""The site's pages, Russian and English, from the words below: python3 -I tools/build.py -> docs/."""
import html
import pathlib

DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"
SITE = "https://riverd.pages.dev"
REPO = "https://github.com/Romaxa55/RiverD-public"
PAGES = "https://romaxa55.github.io/RiverD-public"
FILES = ["android", "windows", "macos", "linux"]
NAMES = {"android": "Android", "windows": "Windows", "macos": "macOS", "linux": "Linux"}
ASSETS = {o: f"RiverD-{o}.{'apk' if o == 'android' else 'zip'}" for o in FILES}

RU = {
    "lang": "ru", "path": "/", "other": ("en/", "en", "English"), "up": "",
    "title": "RiverD — свободная езда по Майами-Бич 70-х",
    "about": "Свободная езда по Майами-Бич 70-х, погони и игра по сети. Android, Windows, macOS и Linux.",
    "cover": "Оранжевый маслкар уходит от двух полицейских машин по Ocean Drive. Рисунок по кадру из игры.",
    "h1": "Майами-Бич, семидесятые. Ключ в зажигании.",
    "lead": "Езжай куда хочешь: ни миссий, ни таймера, ни финиша. Одному или компанией до восьми человек по сети.",
    "main": "Скачать", "get": "Скачать для", "version": "Версия",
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
    "files": "Скачать RiverD", "unit": "МБ",
    "how": {
        "android": "Android 10 и новее. Открой файл на телефоне и разреши установку из этого источника.",
        "windows": "Windows 10 и 11. Распакуй и запусти RiverD.exe. Если появится SmartScreen: «Подробнее», потом «Выполнить в любом случае».",
        "macos": "Распакуй и запусти RiverD. Если macOS не даёт открыть: «Системные настройки», «Конфиденциальность и безопасность», «Всё равно открыть».",
        "linux": "64 бита. Распакуй и запусти RiverD.x86_64.",
    },
    "file": "Скачать", "first": "Первый запуск дольше следующих: игра строит город и готовит графику. Это ранняя версия, она может тормозить и падать. Сборки для iPhone пока нет.",
    "keys": "Управление", "head": ["", "Клавиатура", "Геймпад"],
    "rows": [("Газ, тормоз, руль", "WASD или стрелки", "Курки, левый стик"), ("Ручник", "Пробел", "A"), ("Пробуксовка", "Shift", "X"), ("Гудок", "H", "RB"), ("Камера", "C", "Y"), ("Пауза", "Esc", "Start")],
    "phone": "На телефоне кнопки на экране, рулить можно стиком или наклоном.",
    "menu": [("download", "Скачать", "Android, Windows, macOS, Linux"), ("trailer", "Трейлер", "Погоня. Всё снято в игре"), ("city", "Город", "Полиция, разрушения, прохожие"),
             ("online", "По сети", "До восьми машин в одном городе"), ("controls", "Управление", "Клавиатура, геймпад, телефон")],
    "nav": "Меню", "trailer": "Трейлер", "trailer_note": "Всё снято в игре. Музыка из неё же.", "trailer_alt": "Трейлер RiverD: погоня по Майами-Бич",
    "radio": ("Радио", "Включить радио", "Выключить радио", "Другая песня"), "loading": "Строим город…", "sounds": "Звуки",
    "maker": "Создатель —",
    "foot": [(REPO + "/issues", "Сообщить об ошибке"), (REPO + "/releases", "Все версии"), ("privacy.html", "Конфиденциальность"), (REPO + "/blob/main/CREDITS.txt", "Авторы и лицензии")],
    "small": "Обложка — рисунок нейросети по кадру из игры, остальные картинки сняты в игре.",
    "privacy": ("Конфиденциальность", [
        ("Что игра не делает", "Не просит аккаунт, не собирает статистику и не читает контакты, фото и место."),
        ("Что хранится на устройстве", "Настройки, имя для игры по сети, готовый город и журнал работы игры. Они удаляются вместе с данными игры."),
        ("Что уходит в сеть", "Только когда ты играешь по сети. Через сервер комнат проходят имя, которое ты ввёл, и ход игры: где машины и что с ними. Серверу виден твой IP-адрес, без него соединение невозможно."),
        ("Что остаётся на сервере", "Служебный журнал: когда создана комната, кто вошёл и вышел (имя и IP-адрес), отказы. Он нужен, чтобы чинить связь."),
        ("Сайт", "Сайт не ставит cookies и счётчики. В браузере он запоминает только, включены ли радио и звуки. Номер версии и размеры файлов он спрашивает у GitHub, файлы тоже лежат там, поэтому GitHub видит твой IP-адрес."),
        ("Вопросы", "Напиши в раздел ошибок на GitHub. Ссылка внизу страницы."),
    ]), "home": "На главную",
}
EN = {
    "lang": "en", "path": "/en/", "other": ("../", "ru", "Русский"), "up": "../",
    "title": "RiverD: open driving in 1970s Miami Beach",
    "about": "Open driving in 1970s Miami Beach, police chases and online play. Android, Windows, macOS and Linux.",
    "cover": "An orange muscle car outruns two police cars on Ocean Drive. Painted from a frame of the game.",
    "h1": "Miami Beach, the seventies. The key is in the ignition.",
    "lead": "Drive wherever you like: no missions, no timer, no finish line. Alone, or with up to eight people online.",
    "main": "Download", "get": "Download for", "version": "Version",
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
    "files": "Download RiverD", "unit": "MB",
    "how": {
        "android": "Android 10 or newer. Open the file on the phone and allow installing from this source.",
        "windows": "Windows 10 and 11. Unzip and run RiverD.exe. If SmartScreen appears, choose More info, then Run anyway.",
        "macos": "Unzip and run RiverD. If macOS refuses, go to System Settings, Privacy & Security, Open Anyway.",
        "linux": "64-bit. Unzip and run RiverD.x86_64.",
    },
    "file": "Download", "first": "The first start takes longer than the next ones: the game builds the city and prepares the graphics. This is an early version and may stutter or crash. The game is in English and Russian. There is no iPhone build yet.",
    "keys": "Controls", "head": ["", "Keyboard", "Gamepad"],
    "rows": [("Throttle, brake, steering", "WASD or arrows", "Triggers, left stick"), ("Handbrake", "Space", "A"), ("Burnout", "Shift", "X"), ("Horn", "H", "RB"), ("Camera", "C", "Y"), ("Pause", "Esc", "Start")],
    "phone": "On a phone the buttons are on the screen; steer with a stick or by tilting.",
    "menu": [("download", "Download", "Android, Windows, macOS, Linux"), ("trailer", "Trailer", "A police chase, all of it filmed in the game"), ("city", "City", "Police, wrecks, people"),
             ("online", "Multiplayer", "Up to eight cars in one city"), ("controls", "Controls", "Keyboard, gamepad, phone")],
    "nav": "Menu", "trailer": "Trailer", "trailer_note": "Everything is filmed in the game. The music is from it too.", "trailer_alt": "RiverD trailer: a chase through Miami Beach",
    "radio": ("Radio", "Turn the radio on", "Turn the radio off", "Another song"), "loading": "Building the city…", "sounds": "Sounds",
    "maker": "Created by",
    "foot": [(REPO + "/issues", "Report a bug"), (REPO + "/releases", "All versions"), ("privacy.html", "Privacy"), (REPO + "/blob/main/CREDITS.txt", "Authors and licences")],
    "small": "The cover is painted by a neural network from a frame of the game; the other pictures are taken in the game.",
    "privacy": ("Privacy", [
        ("What the game does not do", "It asks for no account, collects no statistics and does not read your contacts, photos or location."),
        ("What is kept on your device", "Settings, your online name, the city once built, and the game's log. They go away with the game's data."),
        ("What is sent", "Only when you play online. The room server passes on the name you typed and the course of the game: where the cars are and what happens to them. The server sees your IP address; no connection is possible without it."),
        ("What stays on the server", "A service log: when a room was made, who joined and left (name and IP address), refusals. It is there to fix connection problems."),
        ("This site", "It sets no cookies and has no counters. Your browser only remembers whether the radio and the sounds are on. It asks GitHub for the version and the file sizes, and the files are there too, so GitHub sees your IP address."),
        ("Questions", "Write in the issues section on GitHub. The link is below."),
    ]), "home": "Home",
}
e = html.escape


def shell(t: dict, title: str, body: str, page: str, script: str = "") -> str:
    u, (href, code, name) = t["up"], t["other"]
    ru, en = SITE + "/" + page, SITE + "/en/" + page
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(t['about'])}">
<meta name="theme-color" content="#2b141e">
<link rel="canonical" href="{SITE}{t['path']}{page}">
<link rel="alternate" hreflang="ru" href="{ru}">
<link rel="alternate" hreflang="en" href="{en}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(t['about'])}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta property="og:url" content="{SITE}{t['path']}{page}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{u}img/favicon-32.png">
<link rel="apple-touch-icon" href="{u}img/apple-touch-icon.png">
<link rel="stylesheet" href="{u}fonts/fonts.css">
<link rel="stylesheet" href="{u}site.css">
<script>document.documentElement.className = "js"</script>
</head>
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
    files = "".join(
        f'<li data-os="{o}"><h3>{NAMES[o]}</h3><p>{e(t["how"][o])}</p><a class="button" '
        f'href="{REPO}/releases/latest/download/{ASSETS[o]}">{t["file"]}<span data-file="{ASSETS[o]}" '
        f'data-unit="{t["unit"]}"></span></a></li>\n' for o in FILES)
    head = "".join(f'<th scope="col">{h}</th>' if h else "<td></td>" for h in t["head"])
    rows = "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in t["rows"])
    video = "riverd-trailer.mp4"
    radio, on, off, other = t["radio"]
    # Safari wants ranges (206), which GitHub's pages answer and Cloudflare's do not: that address first.
    body = f"""<header class="bar"><a class="home" href="#menu">RiverD</a><nav>{tabs}</nav><a class="back" href="#menu"><kbd>Esc</kbd> {t['nav']}</a></header>
<main>
<section class="screen" id="menu" tabindex="-1">
<div class="cover">{picture(t, "cover", t["cover"], 'fetchpriority="high"')}<canvas width="1600" height="900" data-mask="{u}img/smoke.png" aria-hidden="true"></canvas></div>
<div class="deck"><h1>{e(t['h1'])}</h1><p>{e(t['lead'])}</p>
<nav><ul>{menu}</ul></nav>
<p class="version"><span hidden>{t['version']} <a id="version" href="{REPO}/releases/latest"></a></span></p></div>
<div class="loading" aria-hidden="true"><span>{t['loading']}</span><b>0 %</b><i></i></div>
</section>
{screen("trailer", f"""<h2>{e(t['trailer'])}</h2>
<video controls playsinline preload="none" width="1920" height="1080" poster="{u}media/trailer.webp" aria-label="{e(t['trailer_alt'])}">
<source src="{PAGES}/media/{video}" type="video/mp4"><source src="{u}media/{video}" type="video/mp4"></video><p>{e(t['trailer_note'])}</p>""")}
{screen("city", f'<h2>{e(t["play"])}</h2><ul class="places">{places}</ul>')}
{screen("online", f"""<h2>{e(t['online'])}</h2><p>{e(t['online_lead'])}</p><ol>{steps}</ol><p class="modes">{e(t['modes'])}</p>""")}
{screen("controls", f"""<h2>{e(t['keys'])}</h2><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table><p>{e(t['phone'])}</p>""")}
{screen("download", f'<h2>{e(t["files"])}</h2><ul class="files">{files}</ul><p>{e(t["first"])}</p>')}
</main>
<div class="radio" role="group" aria-label="{radio}" data-media="{u}media/" hidden>
<button type="button" id="power" data-on="{on}" data-off="{off}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v9M6.3 6.8a8 8 0 1 0 11.4 0" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></svg></button>
<div class="dial"><span id="song"></span><i></i></div>
<button type="button" id="next" aria-label="{other}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5l9 7-9 7zM15 5h4v14h-4z" fill="currentColor"/></svg></button>
<p class="maker">{maker(t)}</p>
<label><input type="checkbox" id="sounds" checked> {t['sounds']}</label></div>
<div class="wipe" aria-hidden="true"><i></i><i></i><i></i></div>"""
    return shell(t, t["title"], body, "", f'<script src="{u}site.js"></script>\n')


def privacy(t: dict) -> str:
    title, parts = t["privacy"]
    words = "".join(f"<h2>{e(h)}</h2><p>{e(p)}</p>" for h, p in parts)
    return shell(t, f"{title} — RiverD", f'<main class="band text"><p><a href="./">{t["home"]}</a></p>'
                 f"<h1>{title}</h1>{words}</main>", "privacy.html")


for words, folder in ((RU, DOCS), (EN, DOCS / "en")):
    folder.mkdir(exist_ok=True)
    (folder / "index.html").write_text(index(words), encoding="utf-8")
    (folder / "privacy.html").write_text(privacy(words), encoding="utf-8")
(DOCS / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
(DOCS / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                  + "".join(f"<url><loc>{SITE}{p}</loc></url>" for p in ("/", "/en/")) + "</urlset>\n")
(DOCS / ".nojekyll").touch()
print("built")
