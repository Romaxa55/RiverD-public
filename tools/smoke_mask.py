"""Where the smoke is on the cover -> docs/img/smoke.png. site.js moves the cover's own pixels inside it; the cover stays as it is.
Run: python3 tools/smoke_mask.py [--check=/tmp/smoke_check.jpg]   (Pillow)"""
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

IMG = Path(__file__).resolve().parent.parent / "docs" / "img"
# On the 1600 x 900 cover: from under the front tyre along the road, round the police car, over the roof, down the body.
SMOKE = [(720, 780), (745, 773), (770, 763), (795, 753), (838, 746), (852, 732), (860, 714), (900, 706), (922, 698), (928, 682),
         (952, 672), (960, 650), (956, 622), (938, 600), (918, 590), (906, 572), (893, 562), (893, 545), (908, 532), (922, 514),
         (905, 494), (850, 474), (800, 464), (740, 474), (690, 484), (630, 492), (604, 500), (606, 511), (640, 508), (700, 507),
         (758, 512), (790, 520), (814, 543), (834, 558), (858, 561), (872, 574), (877, 596), (873, 616), (862, 632), (852, 648),
         (828, 664), (800, 672), (776, 690), (752, 698), (742, 706), (741, 724), (738, 746), (731, 764)]
FINE = 4
area = Image.new("L", (1600 * FINE // 2, 900 * FINE // 2))
ImageDraw.Draw(area).polygon([(x * FINE / 2, y * FINE / 2) for x, y in SMOKE], fill=255)
area = area.resize((800, 450), Image.LANCZOS)
# Soft inwards only: outside the outline nothing moves.
soft = ImageChops.multiply(area.filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(3.5)), area)
soft.save(IMG / "smoke.png", optimize=True)
for arg in sys.argv[1:]:
    if arg.startswith("--check="):
        cover = Image.open(IMG / "cover.webp").convert("RGB")
        cover.paste((0, 255, 255), mask=soft.resize(cover.size).point(lambda v: v // 2))
        cover.crop((480, 420, 1120, 820)).resize((1280, 800)).save(arg.split("=", 1)[1])
