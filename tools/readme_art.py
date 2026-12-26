"""The README's panels (docs/img/readme/*.png) in the site's look, drawn by Chrome: python3 tools/readme_art.py [clips]; clips - the
animated .webp of docs/media/net-*.mp4 too. Needs PIL, ffmpeg and Chrome."""
import glob
import pathlib
import subprocess
import sys
import tempfile

from PIL import Image

root = pathlib.Path(__file__).resolve().parent.parent / "docs"
fonts = sorted((root / "fonts").glob("*"))
lobs = [f for f in fonts if "obster" in f.name]; ones = [f for f in fonts if "nest" in f.name]
face = "".join(f"@font-face{{font-family:Lobster;src:url(file://{f});{'unicode-range:U+400-4FF;' if 'yr' in f.name.lower() else ''}}}" for f in lobs)
face += "".join(f"@font-face{{font-family:Onest;font-weight:100 900;src:url(file://{f});{'unicode-range:U+400-4FF;' if 'yr' in f.name.lower() else ''}}}" for f in ones)
base = "<!doctype html><meta charset=utf-8><style>" + face + """
*{box-sizing:border-box;margin:0}html{zoom:2}body{background:transparent;overflow:hidden;font-family:Onest;color:#fff0cd}
.st{height:9px;background:linear-gradient(#ffc454 0 33%,#f06e3a 33% 66%,#269696 66%)}
.b{width:100%;height:64px;background:#2b141e;border-radius:12px;overflow:hidden;display:flex;flex-direction:column}
.b div:first-child{flex:1;display:flex;align-items:center;justify-content:center;font:400 25px Lobster;color:#ffc454}
.b .st{height:7px}
.n{height:150px;background:#2b141e;border-radius:16px;overflow:hidden;display:flex;flex-direction:column}
.n .r{flex:1;display:flex;align-items:center;justify-content:space-around;padding:0 24px}
.n b{display:block;font:400 44px/1 Lobster;color:#ffc454;text-shadow:1.5px 1.5px #2b141e,3px 3px #f06e3a,4.5px 4.5px #a33a4a,6px 6px #269696}
.n span{display:block;font-size:15px;margin-top:12px;opacity:.92}.n .r>div{text-align:center}
.p{height:84px;background:#46242f;border-radius:14px;display:flex;align-items:center;justify-content:center;gap:16px;font:600 17px Onest}
.p em{font:400 25px Lobster;color:#ffc454;margin-right:8px}.p i{font-style:normal;border:2px solid #fff0cd;border-radius:8px;padding:6px 13px}
</style>"""
jobs = {"stripes": (880, 9, "<div class=st></div>")}
T = {"en": (["Trailer", "The city", "Multiplayer", "Crash test", "Questions"], [("2,256", "buildings"), ("4,013", "palms"), ("2,778", "parked cars"), ("2 × 4 km", "of South Beach"), ("8", "cars online")], "Coming soon"),
     "ru": (["Трейлер", "Город", "По сети", "Краш-тест", "Вопросы"], [("2256", "домов"), ("4013", "пальм"), ("2778", "машин у обочин"), ("2 × 4 км", "Саут-Бич"), ("8", "машин по сети")], "Скоро")}
for lang, (nav, nums, soon) in T.items():
    for i, name in enumerate(nav):
        jobs[f"nav-{i}-{lang}"] = (168, 64, f"<div class=b><div>{name}</div><div class=st></div></div>")
    jobs[f"numbers-{lang}"] = (880, 150, "<div class=n><div class=r>" + "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in nums) + "</div><div class=st></div></div>")
    jobs[f"platforms-{lang}"] = (880, 84, f"<div class=p><em>{soon}</em>" + "".join(f"<i>{x}</i>" for x in ("Windows", "macOS", "Linux", "Android", "iPhone")) + "</div>")
work = tempfile.mkdtemp()
chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
out = root / "img/readme"
procs = []
for name, (w, h, body) in jobs.items():
    page = pathlib.Path(f"{work}/{name}.html"); page.write_text(base + f"<div style='width:{w}px;height:{h}px'>{body}</div>")
    procs.append(subprocess.Popen([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", f"--user-data-dir={work}/c{len(procs) % 4}-{name}", f"--window-size={max(w*2,500)},{max(h*2,200)}", "--default-background-color=00000000", "--virtual-time-budget=2500", f"--screenshot={work}/{name}.png", page.as_uri()], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
    if len(procs) % 4 == 0:
        for p in procs[-4:]: p.wait()
for p in procs: p.wait()
for name, (w, h, _) in jobs.items():
    Image.open(f"{work}/{name}.png").crop((0, 0, w * 2, h * 2)).save(out / f"{name}.png", optimize=True)
print(len(jobs), sum(f.stat().st_size for f in out.glob("*.png")) // 1024, "KB")
if "clips" in sys.argv:
    for n in ("drive", "tag", "cop"):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-i", root / f"media/net-{n}.mp4", "-vf", "fps=12,scale=440:-2", f"{work}/{n}_%03d.png"], check=True)
        shots = [Image.open(f).convert("RGB") for f in sorted(glob.glob(f"{work}/{n}_*.png"))]
        shots[0].save(out / f"{n}.webp", save_all=True, append_images=shots[1:], duration=83, loop=0, quality=52, method=4)
