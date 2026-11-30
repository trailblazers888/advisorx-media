import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import art
from PIL import Image, ImageDraw
from art import INK, NAVY, GOLD, WHITE, RED

def stroke_text(txt, size, fill, stroke=(20, 20, 30), sw=14, width=1000):
    f = art.font(size, "Black"); lines = art.wrap(txt, f, width)
    step = int(size * 1.12); w = int(max(f.getlength(l) for l in lines)) + sw * 4
    im = Image.new("RGBA", (w, step * len(lines) + sw * 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x = (w - f.getlength(l)) / 2; y = sw * 2 + i * step
        d.text((x + 8, y + 10), l, font=f, fill=(0, 0, 0, 150), stroke_width=sw, stroke_fill=(0, 0, 0, 150))
        d.text((x, y), l, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)
    return im

bg = art.stars_bg(1080, 1920, (20, 44, 66), (14, 27, 44), n=40); d = ImageDraw.Draw(bg, "RGBA")
for r, a in ((700, 40), (520, 55), (360, 70)): d.ellipse([540 - r, 1050 - r, 540 + r, 1050 + r], fill=(70, 130, 180, a))
a1 = stroke_text("EPF slowed", 168, GOLD, width=1040); bg.alpha_composite(a1, ((1080 - a1.width) // 2, 150))
a2 = stroke_text("Stop topping up?", 112, WHITE, width=960); bg.alpha_composite(a2, ((1080 - a2.width) // 2, 440))
ch = art.character("alex", "surprised", scale=1.48); bg.alpha_composite(ch, (540 - ch.width // 2, 790))
for n, x, y, s in (("moneybag", 60, 960, 220), ("question", 850, 900, 150), ("question", 100, 1280, 120), ("uparrow", 850, 1180, 170)):
    ic = art.icon(n, s)
    if n == "uparrow": ic = ic.rotate(180)
    bg.alpha_composite(ic, (x, y))
b = art.pill("The catch most people miss", 56, RED, WHITE, padx=46, pady=22, outline=INK).rotate(-3, resample=Image.BICUBIC, expand=True)
bg.alpha_composite(b, ((1080 - b.width) // 2, 1565))
lg = art.logo_badge(True); bg.alpha_composite(lg, ((1080 - lg.width) // 2, 1775))
os.makedirs("out9", exist_ok=True); bg.convert("RGB").save("out9/ep09cover_en.jpg", quality=92)
