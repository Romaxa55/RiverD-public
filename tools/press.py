"""The page for people who write and film about the game: facts, texts to copy, pictures. The pictures lie in docs/press; build() packs them."""
import html
import pathlib
import zipfile

e = html.escape
DIR = pathlib.Path(__file__).resolve().parent.parent / "docs" / "press"
SHOTS = ("crash-speeds", "jump-dune", "chase-roof", "into-the-sea", "car-fire", "past-the-cafe")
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
        "credits": "the credits", "shots": "Screenshots", "shots_note": "Up to 1920 by 1080. Press a picture to open it in full size.",
        "art": ("Logo and cover", [("logo.png", "Logo, transparent PNG"), ("cover.jpg", "Cover"), ("icon.png", "Icon")]),
        "film": "Crash at 120 km/h in slow motion, video, 4 MB",
        "alts": ("The same orange car after hitting a concrete block at 30, 60, 90 and 120 km/h", "The orange muscle car in the air over a dune", "Four patrol cars chase the orange car and a taxi, seen from a roof", "The orange car drives into the sea by the beach", "A wrecked car burns by a cafe, a fireman beside it", "The orange car passes a street cafe"),
        "videos": ("Videos", ("Trailer", "A rookie cop misses the turn", "Smoke off the line")),
        "use": ("How you may use this", "The pictures and videos on this page may be used in articles, reviews and videos about RiverD. You may also record RiverD, stream it and earn from your videos: no need to ask. The songs on the car radio are ours and are covered by this too. If a site ever flags your video over them, write to us. A link to riverd.org is welcome."),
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
        "credits": "в списке авторов", "shots": "Снимки", "shots_note": "До 1920 на 1080. Нажми на картинку, чтобы открыть её целиком.",
        "art": ("Логотип и обложка", [("logo.png", "Логотип, прозрачный PNG"), ("cover.jpg", "Обложка"), ("icon.png", "Значок")]),
        "film": "Удар на 120 км/ч в замедлении, видео, 4 МБ",
        "alts": ("Одна и та же оранжевая машина после удара о бетонный блок на 30, 60, 90 и 120 км/ч", "Оранжевый маслкар в воздухе над дюной", "Четыре патруля гонятся за оранжевой машиной, рядом такси, вид с крыши", "Оранжевая машина въезжает в море у пляжа", "У кафе горит разбитая машина, рядом пожарный", "Оранжевая машина едет мимо уличного кафе"),
        "videos": ("Ролики", ("Трейлер", "Коп-новичок проскочил поворот", "Дым на старте")),
        "use": ("Как это можно использовать", "Картинки и ролики с этой страницы можно брать в статьи, обзоры и видео о RiverD. Игру можно снимать, стримить и зарабатывать на своих видео, спрашивать не нужно. Песни в радио наши, на них это тоже распространяется. Если площадка придерётся к видео из-за музыки, напиши нам. Ссылке на riverd.org будем рады."),
        "about": "RiverD для прессы: факты, описания, снимки, логотип и ролики игры со свободной ездой по Майами-Бич семидесятых.", "foot": "Для прессы"}}


def pack() -> int:
    """All the pictures in one archive, the same bytes for the same pictures. Megabytes."""
    out = DIR / "riverd-press-kit.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_STORED) as z:
        for p in sorted([*DIR.glob("*.jpg"), *DIR.glob("*.png")]):
            z.writestr(zipfile.ZipInfo(p.name, (2026, 12, 27, 0, 0, 0)), p.read_bytes())
    return round(out.stat().st_size / 1e6)


def window(t: dict, mail: str, size: int) -> str:
    """The same for the first screen: the pictures, the archive, the words to copy."""
    w, u = WORDS[t["lang"]], t["up"] + "press/riverd-"
    shots = "".join(f'<a href="{u}{n}.jpg" target="_blank" rel="noopener"><img src="{u}{n}-800.webp" width="800" height="450" alt="{e(a)}" loading="lazy"></a>' for n, a in zip(SHOTS, w["alts"]))
    return (f'<h2>{w["title"]}</h2><div class="shelf">{shots}</div><p>{e(w["texts"][1][1][1])}</p>'
            f'<p class="kit"><a class="button" href="{u}press-kit.zip">{w["all"]}, {size} {"MB" if t["lang"] == "en" else "МБ"}</a> <a href="{u}crash-120.mp4" target="_blank" rel="noopener">{w["film"]}</a> <a href="mailto:{mail}">{mail}</a></p>'
            f'<h3>{e(w["use"][0])}</h3><p>{e(w["use"][1])}</p>')
