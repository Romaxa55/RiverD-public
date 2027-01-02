"""The early version's words and page. tools/release.json turns them on: without the file the site says "coming soon".
  {"tag": "v0.2.0", "sizes": {"windows": 480, "macos": 500, "linux": 450}}   MB; sizes and tag come out of RELEASE.json"""
import html
import json
import pathlib

FILE = pathlib.Path(__file__).resolve().parent / "release.json"
NOW = json.loads(FILE.read_text(encoding="utf-8")) if FILE.exists() else None
# A system is on the site when release.json has its size.
SYSTEMS = tuple((k, n) for k, n in (("windows", "Windows"), ("macos", "macOS"), ("linux", "Linux"), ("android", "Android")) if NOW and k in NOW["sizes"])
ANDROID = any(k == "android" for k, _ in SYSTEMS)
FILES = {"macos": "dmg", "android": "apk"}  # the others are zip
e = html.escape
WORDS = {
    "en": {
        "title": "Get the early version", "menu": "Early version for computers", "tab": "Download", "how": "How to install", "went": "Downloading. How to install it on", "button": "Get the early version", "mb": "MB", "get": "Download for",
        "lead": "Drive around the whole city: traffic, police, crashes. It is an early version, so something will break, and not only the cars.",
        # 0.2.15 only: out with 0.2.16 (#471).
        "warn": '<b>Version 0.2.15: please do not put your own word on the number plate in the garage.</b> After that the game may not open again; 0.2.16 with the fix is on its way. Already stuck? <a href="https://github.com/Romaxa55/RiverD-public/releases/tag/v0.2.15">How to bring it back</a>. On a phone, leave Motion blur off.',
        "until": "It plays without the internet for 14 days, then asks to connect once. When a newer version is out, the old one asks to be updated; your settings stay.",
        "state": "The early version for Windows, macOS and Linux is out. Android and iPhone come later.",
        "when": "The early version for Windows, macOS and Linux is on riverd.org. There is no date yet for the finished game, Android or iPhone.",
        "ask": "Where can I get RiverD?",
        "systems": {
            "windows": ("64-bit Windows, best with a graphics card that supports Vulkan. Without Vulkan the game opens with simpler graphics. Not yet tried on a Windows computer with a real graphics card, so your report matters.", ["Unpack the whole archive into a folder.", "Start RiverD.exe.", "Windows may say it does not know the publisher, because the early version is not signed. Press More info, then Run anyway."]),
            "macos": ("macOS 14 or newer. Tried on Apple silicon only. Save your work in other apps before you play: once, a Mac froze while the game was closing and had to be restarted. Since 0.2.8 the game leaves the full screen before it closes, but we have not tried this on a Mac yet. Version 0.2.7 still closes the old way: leave the full screen (Cmd+Ctrl+F) before you press Update.", ["Open the downloaded file and drag RiverD onto the Applications folder.", "Open the game from Applications. macOS will refuse the first time, because the early version is not notarized by Apple.",
                      "Go to System Settings, Privacy & Security, scroll down and press Open Anyway."]),
            "linux": ("64-bit, tried on Debian 12.", ["Unpack the archive into a folder.", "Start RiverD.x86_64. If it does not start, allow the file to run as a program in its properties."]),
            "android": ("Android 7 or newer, 64-bit ARM. Tried on a POCO M7 with Android 14. A big file: better over Wi-Fi. On low-cost phones like that one, with its Adreno 613, expect about 18 frames a second, less in a big chase, with the simplest picture. On a Samsung Galaxy S25 testers say it runs smoothly.", ["Open this page on the phone and download the file.", "Open it. Android will ask you to allow your browser to install apps: allow it, and turn that off again afterwards if you like.", "Press Install, then open RiverD. The version from Google Play installs separately."])},
        "testers": "<b>Android testers wanted:</b> the game is in a closed test on Google Play and needs 12 people for 14 days.",
        "apk": "Without Google Play: the APK file",
        "play": ("Android: get it from Google Play", "Press these one after another, in Chrome, with your phone's Google account:",
                 ["Group: press Join", "Test: press Become a tester", "Google Play: install the game"],
                 [("Something does not work?", "The links do not work inside Telegram and other apps: open this page in Chrome. Google Play says the game is not found: use one and the same Google account in all three steps and try again in a few minutes. It says the phone is not compatible: the game needs a 64-bit phone with Android 10 or newer, and some of those do not suit it either."),
                  ("Why three steps?", "The game is in a closed test. Google opens it to everyone once 12 people have stayed in the test for 14 days, so please do not leave it. The group sends no mail, and its members do not see each other.")]),
        "terminal": ("Or do it with one command. Once the game is in Applications, open Terminal, paste this and press Return. It removes the mark macOS puts on downloaded files, from RiverD only. Then open the game as usual.", "Copy", "Copied"),
        "more": [("The first start is slow", "The first time, the game gets its picture ready for your graphics card. It may take a few minutes. The next starts are quicker."),
                 ("Updating on Windows", "Press Update in the menu. If the game restarts and it is the old version again, take the new archive from this page and unpack it into a new folder. Your settings stay either way, they are kept apart from the game."),
                 ("Playing online", "Online play is experimental. Bumps between friends' cars and the radio still misbehave, and we are fixing them. Everybody in the room needs the same version. On macOS, to talk on the radio, turn the microphone on in the settings and restart the game."),
                 ("Something went wrong?", "Write to {mail}: what you did, what happened, your computer and its graphics card. A screenshot helps."),
                 ("Have an Android phone?", "We are gathering people to test the phone version. Write to {mail} with the word Android, and we will tell you when it starts.")],
        "direct": "In an online game the players in your room may connect to you directly, and then they see your internet address. To turn it off: Settings, Network, Straight to the players.",
        "check": ("Updates", "When it starts, the early version downloads a small file that says whether there is a newer one: from GitHub, and if that fails, from riverd.org or our room server. To tell whether you have internet at all, it asks gstatic.com, cloudflare.com and ya.ru. This check sends nothing about you, but each of these sees your IP address, as with any visit.")},
    "ru": {
        "title": "Скачать раннюю версию", "menu": "Ранняя версия для компьютера", "tab": "Скачать", "how": "Как установить", "went": "Скачивается. Как установить на", "button": "Скачать раннюю версию", "mb": "МБ", "get": "Скачать для",
        "lead": "Весь город открыт: трафик, полиция, аварии. Версия ранняя, поэтому что-нибудь сломается, и не только машины.",
        "warn": '<b>Версия 0.2.15: пожалуйста, не пиши своё слово на номере в гараже.</b> После этого игра может больше не открыться, исправление выйдет в 0.2.16. Уже не открывается? <a href="https://github.com/Romaxa55/RiverD-public/releases/tag/v0.2.15">Как вернуть</a>. На телефоне не включай «Размытие в движении».',
        "until": "Без интернета игра работает 14 дней, потом просит один раз подключиться. Когда выйдет новая версия, старая попросит обновиться, настройки сохранятся.",
        "state": "Вышла ранняя версия для Windows, macOS и Linux. Android и iPhone будут позже.",
        "when": "Ранняя версия для Windows, macOS и Linux лежит на riverd.org/ru/. Даты выхода готовой игры и версий для Android и iPhone пока нет.",
        "ask": "Где скачать RiverD?",
        "systems": {
            "windows": ("64-битная Windows, лучше с видеокартой, которая поддерживает Vulkan. Без Vulkan игра откроется с упрощённой графикой. На Windows с настоящей видеокартой ещё не проверяли, поэтому твой отзыв очень важен.", ["Распакуй весь архив в папку.", "Запусти RiverD.exe.", "Windows может сказать, что не знает издателя: ранняя версия не подписана. Нажми «Подробнее», потом «Выполнить в любом случае»."]),
            "macos": ("macOS 14 или новее. Проверяли только на Mac с чипом Apple. Перед игрой сохрани работу в других программах: один раз Mac завис, когда игра закрывалась, и его пришлось перезапустить. С версии 0.2.8 игра сначала снимает полный экран и только потом закрывается, но на самом Mac мы это ещё не проверили. 0.2.7 закрывается по-старому: перед кнопкой «Обновить» выйди из полного экрана (Cmd+Ctrl+F).", ["Открой скачанный файл и перетащи RiverD на папку «Программы».", "Открой игру из «Программ». В первый раз macOS откажет: ранняя версия не заверена в Apple.",
                      "Зайди в Системные настройки → Конфиденциальность и безопасность, прокрути вниз и нажми «Всё равно открыть»."]),
            "linux": ("64-битный, проверено на Debian 12.", ["Распакуй архив в папку.", "Запусти RiverD.x86_64. Если не запускается, разреши в свойствах файла запускать его как программу."]),
            "android": ("Android 7 и новее, 64-битный ARM. Проверяли на POCO M7 с Android 14. Файл большой, лучше качать по Wi-Fi. На недорогих телефонах вроде него, с Adreno 613, жди около 18 кадров в секунду, в большой погоне меньше, на самой простой картинке. На Samsung Galaxy S25 тестировщики говорят, что идёт плавно.", ["Открой эту страницу на телефоне и скачай файл.", "Открой его. Android попросит разрешить браузеру устанавливать приложения: разреши, потом можно выключить обратно.", "Нажми «Установить» и открой RiverD. Версия из Google Play ставится отдельно."])},
        "testers": "<b>Нужны тестировщики с Android:</b> игра в закрытом тесте Google Play, нужны 12 человек на 14 дней.",
        "apk": "Без Google Play: файл APK",
        "play": ("Android: поставить из Google Play", "Нажимай по порядку, в Chrome, с аккаунтом Google этого телефона:",
                 ["Группа: нажми «Вступить»", "Тест: нажми «Стать тестировщиком»", "Google Play: установи игру"],
                 [("Что-то не получается?", "Внутри Telegram, ВКонтакте и других приложений ссылки не срабатывают: открой эту страницу в Chrome. Google Play пишет, что игра не найдена: во всех трёх шагах нужен один и тот же аккаунт Google, попробуй ещё раз через несколько минут. Пишет, что телефон не подходит: нужен 64-битный телефон с Android 10 или новее, и некоторые из таких тоже не подходят."),
                  ("Зачем три шага?", "Игра в закрытом тесте. Google откроет её для всех, когда 12 человек пробудут в тесте 14 дней, поэтому, пожалуйста, не выходи из него. Писем группа не шлёт, участники друг друга не видят.")]),
        "terminal": ("Или одной командой. Когда игра уже в «Программах», открой «Терминал», вставь эту строку и нажми Return. Она снимает отметку, которую macOS ставит на скачанные файлы, и только с RiverD. Потом открывай игру как обычно.", "Скопировать", "Скопировано"),
        "more": [("Первый запуск долгий", "В первый раз игра готовит картинку под твою видеокарту. Это может занять несколько минут. Дальше запускается быстрее."),
                 ("Обновление на Windows", "Нажми «Обновить» в меню. Если игра перезапустилась, а версия прежняя, возьми новый архив с этой страницы и распакуй в новую папку. Настройки в любом случае останутся, они лежат отдельно от игры."),
                 ("Игра по сети", "Игра по сети пока экспериментальная. Удары между машинами друзей и рация ещё шалят, мы их чиним. Версия у всех в комнате должна быть одна. На macOS, чтобы говорить по рации, включи микрофон в настройках и перезапусти игру."),
                 ("Что-то пошло не так?", "Напиши на {mail}: что делал, что случилось, какой компьютер и видеокарта. Скриншот очень поможет."),
                 ("Есть телефон на Android?", "Собираем людей, чтобы испытать версию для телефона. Напиши на {mail} слово Android, и мы скажем, когда начнём.")],
        "direct": "В игре по сети игроки твоей комнаты могут соединяться с тобой напрямую и тогда видят твой адрес в интернете. Выключить: Настройки → Сеть → Напрямую к игрокам.",
        "check": ("Обновления", "При запуске ранняя версия скачивает маленький файл, где написано, есть ли новая: с GitHub, а если не вышло, с riverd.org или нашего сервера комнат. Чтобы понять, есть ли интернет вообще, она обращается к gstatic.com, cloudflare.com и ya.ru. При этой проверке игра ничего о тебе не отправляет, но твой IP-адрес эти сайты видят, как при любом заходе.")}}


PLAY = ("https://accounts.google.com/ServiceLogin?continue=https%3A%2F%2Fgroups.google.com%2Fg%2Friverd-testers", "https://play.google.com/apps/testing/com.games.riverd", "https://play.google.com/store/apps/details?id=com.games.riverd")  # the closed test: the group first, then the test. Through the sign-in: a guest sees the group empty, without a button to join. The last is "not found" to whoever has not done the first two
TERMINAL = "xattr -dr com.apple.quarantine /Applications/RiverD.app"


# With Android on the site: every place that says it is only for computers, or that Android comes later.
WITH_ANDROID = {
    "en": (("Early version for computers", "Early version"), ("Windows, macOS and Linux is", "Windows, macOS, Linux and Android is"), ("Android and iPhone come later", "iPhone comes later"), ("the finished game, Android or iPhone", "the finished game or iPhone")),
    "ru": (("Ранняя версия для компьютера", "Ранняя версия"), ("Windows, macOS и Linux", "Windows, macOS, Linux и Android"), ("Android и iPhone будут позже", "iPhone будет позже"), ("версий для Android и iPhone пока нет", "версии для iPhone пока нет"))}
if ANDROID:
    for lang, pairs in WITH_ANDROID.items():
        for key in ("menu", "state", "when"):
            for old, new in pairs:
                WORDS[lang][key] = WORDS[lang][key].replace(old, new)
        WORDS[lang]["more"].pop()


def amend(t: dict) -> None:
    """The words that say there is nothing to download, put right."""
    w = WORDS[t["lang"]]
    t["menu"] = [(i, w["tab"], w["menu"]) if i == "soon" else (i, n, h) for i, n, h in t["menu"]]
    t["about"] = t["about"].replace("Coming soon.", w["menu"] + ".").replace("Скоро.", w["menu"] + ".")
    title, updated, parts = t["faq"]
    t["faq"] = (title, updated, [parts[0], (w["ask"], w["when"]), *parts[2:]])
    name, rules = t["privacy"]
    t["privacy"] = (name, [*rules[:-2], (w["more"][2][0], w["direct"]), w["check"], *rules[-2:]])


def url(repo: str, system: str) -> str:
    return f'{repo}/releases/download/{NOW["tag"]}/RiverD-{system}.{FILES.get(system, "zip")}'


def buttons(t: dict, repo: str) -> str:
    """One press and the file comes. Then the line under the buttons leads to that system's steps (site.js)."""
    w = WORDS[t["lang"]]
    gets = "".join('<a class="button" href="#install" data-open="install" data-look="android">Android<small>Google Play</small></a>' if k == "android" else f'<a class="button" href="{url(repo, k)}" data-system="{k}" aria-label="{w["get"]} {n}, {NOW["sizes"][k]} {w["mb"]}">{n}<small>{NOW["sizes"][k]} {w["mb"]}</small></a>' for k, n in SYSTEMS)
    return f'<div class="early"><p><b>{w["menu"]}</b></p><div class="gets">{gets}</div><p aria-live="polite"><a href="#install" data-open="install" data-went="{w["went"]}">{w["how"]}</a></p></div>'


def teaser(t: dict, repo: str) -> str:
    w = WORDS[t["lang"]]
    return f'<h2>{w["title"]}</h2><p>{e(w["state"])}</p><p>{e(w["lead"])}</p>{buttons(t, repo)}'


def terminal(w: dict) -> str:
    how, copy, copied = w["terminal"]
    return (f'<p>{e(how)}</p><p class="command"><code>{TERMINAL}</code><button type="button" class="button" hidden onclick="navigator.clipboard.writeText(this.previousSibling.textContent).then(() => {{ this.textContent = \'{copied}\' }})">{copy}</button></p>'
            '<script>if (navigator.clipboard) document.querySelector(".command button").hidden = false</script>')


def play(w: dict) -> str:
    """Google Play, while the game is in its closed test."""
    _, lead, names, more = w["play"]
    return (f'<p>{e(lead)}</p><p class="play">' + " ".join(f'<a class="button" href="{u}" target="_blank" rel="noopener">{i}. {e(n)}</a>' for i, (u, n) in enumerate(zip(PLAY, names), 1))
            + '</p>' + "".join(f'<details><summary>{e(h)}</summary><p>{e(p)}</p></details>' for h, p in more))


def steps(t: dict, repo: str, mail: str) -> str:
    """The window on the first screen: a system to press, its steps, the rest folded away."""
    w = WORDS[t["lang"]]
    kinds = "".join(
        f'<li data-system="{k}"><h3><button type="button">{n}</button></h3><div>{play(w) + f"<details><summary>{w['apk']}</summary>" if k == "android" else ""}<ol>{"".join(f"<li>{e(s)}</li>" for s in w["systems"][k][1])}</ol>'
        f'{terminal(w) if k == "macos" else ""}<p class="note">{e(w["systems"][k][0])}</p>'
        f'<p><a class="button" href="{url(repo, k)}">{w["get"]} {n}, {NOW["sizes"][k]} {w["mb"]}</a></p>{"</details>" if k == "android" else ""}</div></li>' for k, n in SYSTEMS)
    more = "".join(f'<details><summary>{e(h)}</summary><p>{e(p).replace("{mail}", f'<a href="mailto:{mail}">{mail}</a>')}</p></details>' for h, p in w["more"])
    warn = f'<p class="note">{w["warn"]}</p>' if NOW["tag"] == "v0.2.15" else ""
    return f'<h2>{w["how"]}</h2>{warn}<ul class="systems picks">{kinds}</ul><div class="more">{more}</div><p class="note">{e(w["until"])}</p>'
