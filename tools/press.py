"""The page for people who write and film about the game: facts, texts to copy, pictures. The pictures lie in docs/press; build() packs them."""
import html
import pathlib
import zipfile

e = html.escape
DIR = pathlib.Path(__file__).resolve().parent.parent / "docs" / "press"
SHOTS = ("chase-police", "crash-police", "crash-pole", "drive-ocean", "drive-shops", "drive-park")
VIDEOS = (("Z05d4XQd9QE", 0), ("Pi1dRqxBvZU", 1), ("n9uL_PmUrps", 2))
WORDS = {
    "en": {
        "title": "Press kit", "lead": "Everything for an article, a review or a video about RiverD.", "all": "Download all the pictures",
        "facts": ("Facts", [
            ("Game", "RiverD"), ("Genre", "Open-world driving"), ("Setting", "South Beach, Miami Beach, the 1970s"),
            ("Early version", "Out since December 27, 2026 for Windows, macOS, Linux and Android"), ("Later", "iPhone"),
            ("Finished game", "No release date or price yet"), ("Players", "One, or up to eight online"), ("Languages", "English and Russian"),
            ("Engine", "Godot"), ("Created by", "Roman Shamagin"), ("Publisher", "Kerbside Games")]),
        "contact": "Contact",
        "texts": ("Texts to copy", [
            ("One line", "RiverD is an open-world driving game about police chases and car crashes in 1970s Miami Beach."),
            ("One paragraph", "RiverD is an open-world driving game set in 1970s Miami Beach. There are no missions, no timer and no finish line: pick a street and go. The police notice what you do, and the more you wreck, the more patrol cars come. Cars crumple where they are hit, lose doors and hoods, burn and blow up. Play alone or with up to eight people in one city.")]),
        "numbers": ("The city in numbers", "About 2 by 4 kilometres, 2,256 buildings, 4,013 palms and 2,778 cars parked along the kerbs. The streets come from OpenStreetMap, the outlines and heights of the buildings from Miami-Dade County open data, taken back to the look of the seventies."),
        "made": ("How it is made", "The cover is painted by a neural network from a frame of the game; the screenshots are taken in the game. The music is made with Suno, some of the sounds and the voices with ElevenLabs. All the authors and licences are in {credits}."),
        "credits": "the credits", "shots": "Screenshots", "shots_note": "1920 by 1080. Press a picture to open it in full size.",
        "art": ("Logo and cover", [("logo.png", "Logo, transparent PNG"), ("cover.jpg", "Cover"), ("icon.png", "Icon")]),
        "alts": ("A police car beside the orange muscle car", "The orange car and a police car collide at a crossing", "The car on its nose against a broken street pole",
                 "The orange car drives by the park and the hotels", "A street with shops and traffic", "A pink hotel and palms by the park"),
        "videos": ("Videos", ("Trailer", "A rookie cop misses the turn", "Smoke off the line")),
        "use": ("How you may use this", "The pictures and videos on this page may be used in articles, reviews and videos about RiverD. You may also record and stream the game. A link to riverd.org is welcome."),
        "about": "RiverD press kit: facts, descriptions, screenshots, logo and videos of the open-world driving game set in 1970s Miami Beach.", "foot": "Press kit"},
    "ru": {
        "title": "Для прессы", "lead": "Всё для статьи, обзора или ролика о RiverD.", "all": "Скачать все картинки",
        "facts": ("Факты", [
            ("Игра", "RiverD"), ("Жанр", "Свободная езда в открытом городе"), ("Место", "Саут-Бич, Майами-Бич, 1970-е"),
            ("Ранняя версия", "Вышла 27 декабря 2026 года для Windows, macOS, Linux и Android"), ("Позже", "iPhone"),
            ("Готовая игра", "Даты выхода и цены пока нет"), ("Игроки", "Один или до восьми по сети"), ("Языки", "Русский и английский"),
            ("Движок", "Godot"), ("Автор", "Roman Shamagin"), ("Издатель", "Kerbside Games")]),
        "contact": "Связь",
        "texts": ("Готовые описания", [
            ("Одной строкой", "RiverD — игра о погонях с полицией и авариях в открытом Майами-Бич семидесятых."),
            ("Абзацем", "RiverD — игра со свободной ездой по Майами-Бич семидесятых. Ни миссий, ни таймера, ни финиша: выбирай улицу и поезжай. Полиция замечает, что ты делаешь, и чем больше разгрома, тем больше патрульных машин. Машины мнутся там, куда ударили, теряют двери и капоты, горят и взрываются. Играть можно одному или компанией до восьми человек в одном городе.")]),
        "numbers": ("Город в числах", "Примерно 2 на 4 километра, 2256 домов, 4013 пальм и 2778 машин у тротуаров. Улицы взяты из OpenStreetMap, контуры и высота домов — из открытых данных округа Майами-Дейд, а вид возвращён в семидесятые."),
        "made": ("Как сделано", "Обложка — рисунок нейросети по кадру из игры, снимки сделаны в игре. Музыка сделана в Suno, часть звуков и голоса — в ElevenLabs. Все авторы и лицензии — {credits}."),
        "credits": "в списке авторов", "shots": "Снимки", "shots_note": "1920 на 1080. Нажми на картинку, чтобы открыть её целиком.",
        "art": ("Логотип и обложка", [("logo.png", "Логотип, прозрачный PNG"), ("cover.jpg", "Обложка"), ("icon.png", "Значок")]),
        "alts": ("Полицейская машина рядом с оранжевым маслкаром", "Оранжевая и полицейская машины столкнулись на перекрёстке", "Машина уткнулась носом в сломанный столб",
                 "Оранжевая машина едет между парком и отелями", "Улица с магазинами и трафиком", "Розовый отель и пальмы у парка"),
        "videos": ("Ролики", ("Трейлер", "Коп-новичок проскочил поворот", "Дым на старте")),
        "use": ("Как это можно использовать", "Картинки и ролики с этой страницы можно брать для статей, обзоров и видео о RiverD. Игру можно записывать и показывать в эфире. Ссылка на riverd.org приветствуется."),
        "about": "RiverD для прессы: факты, описания, снимки, логотип и ролики игры со свободной ездой по Майами-Бич семидесятых.", "foot": "Для прессы"}}


def pack() -> int:
    """All the pictures in one archive, the same bytes for the same pictures. Megabytes."""
    out = DIR / "riverd-press-kit.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_STORED) as z:
        for p in sorted([*DIR.glob("*.jpg"), *DIR.glob("*.png")]):
            z.writestr(zipfile.ZipInfo(p.name, (2026, 12, 27, 0, 0, 0)), p.read_bytes())
    return round(out.stat().st_size / 1e6)


def body(t: dict, repo: str, mail: str, size: int) -> str:
    w, u = WORDS[t["lang"]], t["up"] + "press/riverd-"
    (facts, rows), (texts, copies), (numbers, city), (made, how), (art, files), (videos, names), (use, rule) = (w[k] for k in ("facts", "texts", "numbers", "made", "art", "videos", "use"))
    table = "".join(f"<tr><th scope=\"row\">{e(k)}</th><td>{e(v)}</td></tr>" for k, v in rows) + f'<tr><th scope="row">{w["contact"]}</th><td><a href="mailto:{mail}">{mail}</a></td></tr>'
    shots = "".join(f'<a href="{u}{n}.jpg"><img src="{u}{n}-800.webp" width="800" height="450" alt="{e(a)}" loading="lazy"></a>' for n, a in zip(SHOTS, w["alts"]))
    credits = f'<a href="{repo}/blob/main/CREDITS.txt">{w["credits"]}</a>'
    return (f'<main class="band text press"><p><a href="./">{t["home"]}</a></p><h1>{w["title"]}</h1><p>{e(w["lead"])}</p>'
            f'<p><a class="button" href="{t["up"]}press/riverd-press-kit.zip">{w["all"]}, {size} {"MB" if t["lang"] == "en" else "МБ"}</a></p>'
            f"<h2>{facts}</h2><table>{table}</table><h2>{texts}</h2>" + "".join(f"<p><b>{e(k)}.</b> {e(v)}</p>" for k, v in copies)
            + f'<h2>{w["shots"]}</h2><p>{e(w["shots_note"])}</p><div class="shelf">{shots}</div>'
            f"<h2>{art}</h2><ul>" + "".join(f'<li><a href="{u}{f}">{e(n)}</a></li>' for f, n in files) + f"</ul><h2>{videos}</h2><ul>"
            + "".join(f'<li><a href="https://youtu.be/{i}">{e(names[n])}</a></li>' for i, n in VIDEOS)
            + f"</ul><h2>{numbers}</h2><p>{e(city)}</p><h2>{made}</h2><p>{e(how).replace('{credits}', credits)}</p><h2>{use}</h2><p>{e(rule)}</p></main>")


def window(t: dict, mail: str, size: int) -> str:
    """The same for the first screen: the pictures, the archive, the words to copy. The whole page is press.html."""
    w, u = WORDS[t["lang"]], t["up"] + "press/riverd-"
    shots = "".join(f'<a href="{u}{n}.jpg" target="_blank" rel="noopener"><img src="{u}{n}-800.webp" width="800" height="450" alt="{e(a)}" loading="lazy"></a>' for n, a in zip(SHOTS, w["alts"]))
    return (f'<h2>{w["title"]}</h2><div class="shelf">{shots}</div><p>{e(w["texts"][1][1][1])}</p>'
            f'<p class="kit"><a class="button" href="{u}press-kit.zip">{w["all"]}, {size} {"MB" if t["lang"] == "en" else "МБ"}</a> <a href="mailto:{mail}">{mail}</a></p>')
