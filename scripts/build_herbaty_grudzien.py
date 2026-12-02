"""Herbata zimowa + herbata jesienna, 18,00 zł – świąteczna plansza TV oraz plakaty A4 i A6.

Zdjęcia: 00_ZDJECIA_PRODUKTOW/{zimowa,jesienna}.jpg (z compose_herbaty_grudzien.py).
Wyniki:
  01_EKRAN_TV_55_POZIOM/  4K 3840x2160 + FHD 1920x1080 (JPG + PNG)
  02_PLAKAT_A4_DRUK/      PDF 300 DPI ze spadami 2 mm (214x301 mm = 2528x3555 px) + podgląd JPG
  03_PLAKAT_A6_DRUK/      PDF 300 DPI ze spadami 2 mm (109x152 mm = 1287x1795 px) + podgląd JPG
"""
import os, sys, random, pathlib, shutil
from PIL import Image
from playwright.sync_api import sync_playwright

BASE = r"C:\Users\pawel\Downloads\Projekty Antigravity\Projekty\leks-bakery\marketing_st_klemens\herbaty_zimowa_jesienna_grudzien_2026"
IMG = pathlib.Path(BASE, "00_ZDJECIA_PRODUKTOW").as_uri()
TV_DIR = os.path.join(BASE, "01_EKRAN_TV_55_POZIOM")
A4_DIR = os.path.join(BASE, "02_PLAKAT_A4_DRUK")
A6_DIR = os.path.join(BASE, "03_PLAKAT_A6_DRUK")
FB_DIR = os.path.join(BASE, "04_FACEBOOK")
IG_DIR = os.path.join(BASE, "05_INSTAGRAM")
TMP = os.path.join(BASE, "_html")
for d in (TV_DIR, A4_DIR, A6_DIR, FB_DIR, IG_DIR, TMP):
    os.makedirs(d, exist_ok=True)

TEAS = [
    {"name": "Herbata zimowa", "img": "zimowa.jpg",
     "notes": "pomarańcza z goździkami · jabłko z cynamonem<br>żurawina · malina"},
    {"name": "Herbata jesienna", "img": "jesienna.jpg",
     "notes": "owoce leśne · truskawka · pąki róży<br>mięta · cytryna z goździkami"},
]
PRICE = "18,00"
ADDRESS = "ST KLEMENS • PARK HANDLOWY BIG • GORZÓW WIELKOPOLSKI"
TAGLINE = "Gorąca herbata, owocowy syrop i suszone dodatki – rozgrzewa jak świąteczny wieczór."

FONTS = ("@import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Playfair+Display:ital,wght@0,600;0,700;0,800;0,900;1,600"
         "&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap');")

C = {"pine": "#0F3326", "pine2": "#174A38", "deep": "#08201A", "gold": "#D9B25F", "gold2": "#F1D99A",
     "berry": "#8E1F33", "berry2": "#5E1020", "cream": "#FBF3E4"}


# ---------- dekoracje (SVG) ----------
def snowflake(size, op, x, y, rot):
    arms = "".join(
        f'<g transform="rotate({a} 50 50)"><line x1="50" y1="50" x2="50" y2="6"/>'
        f'<line x1="50" y1="22" x2="40" y2="12"/><line x1="50" y1="22" x2="60" y2="12"/>'
        f'<line x1="50" y1="34" x2="43" y2="27"/><line x1="50" y1="34" x2="57" y2="27"/></g>'
        for a in range(0, 360, 60))
    return (f'<svg class="flake" viewBox="0 0 100 100" style="left:{x}px;top:{y}px;width:{size}px;height:{size}px;'
            f'opacity:{op};transform:rotate({rot}deg)"><g stroke="#FFFFFF" stroke-width="4.5" stroke-linecap="round" fill="none">'
            f'{arms}</g><circle cx="50" cy="50" r="5" fill="#FFFFFF"/></svg>')


def snow(w, h, seed, n_dots, n_flakes, avoid=(), dot_avoid=()):
    rnd = random.Random(seed)
    out = []
    for _ in range(n_dots):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        s = rnd.choice([2, 3, 3, 4, 5, 6, 8])
        op = rnd.uniform(0.25, 0.85) if s < 6 else rnd.uniform(0.15, 0.4)
        if any(ax0 < x < ax1 and ay0 < y < ay1 for ax0, ay0, ax1, ay1 in dot_avoid):
            continue
        blur = "filter:blur(1.5px);" if s >= 6 else ""
        out.append(f'<i class="dot" style="left:{x:.0f}px;top:{y:.0f}px;width:{s}px;height:{s}px;opacity:{op:.2f};{blur}"></i>')
    placed = 0
    while placed < n_flakes:
        x, y = rnd.uniform(0, w - 40), rnd.uniform(0, h - 40)
        if any(ax0 < x < ax1 and ay0 < y < ay1 for ax0, ay0, ax1, ay1 in avoid):
            continue
        out.append(snowflake(rnd.uniform(18, 46), round(rnd.uniform(0.16, 0.42), 2), int(x), int(y), rnd.randint(0, 59)))
        placed += 1
    return "".join(out)


def bokeh(spots):
    return "".join(f'<i class="bokeh" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:{o}"></i>'
                   for x, y, s, o in spots)


def bauble(x, length, r, kind, uid):
    grads = {
        "berry": ("#E0566B", "#8E1F33", "#4A0A16"),
        "gold": ("#FFF1C2", "#D9B25F", "#7A5517"),
        "green": ("#5FA584", "#1E5A43", "#0A2A1E"),
    }
    a, b, c = grads[kind]
    cy = length + r + 10
    return f'''
<svg class="bauble" style="left:{x - r - 4}px;top:0;width:{2 * r + 8}px;height:{cy + r + 6}px" viewBox="{x - r - 4} 0 {2 * r + 8} {cy + r + 6}">
  <defs><radialGradient id="g{uid}" cx="35%" cy="32%" r="75%"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></radialGradient></defs>
  <line x1="{x}" y1="0" x2="{x}" y2="{length}" stroke="{C['gold']}" stroke-width="2" opacity=".85"/>
  <rect x="{x - r * 0.22}" y="{length}" width="{r * 0.44}" height="12" rx="2" fill="{C['gold']}"/>
  <circle cx="{x}" cy="{cy}" r="{r}" fill="url(#g{uid})"/>
  <ellipse cx="{x - r * 0.35}" cy="{cy - r * 0.4}" rx="{r * 0.22}" ry="{r * 0.12}" fill="#fff" opacity=".55" transform="rotate(-35 {x - r * 0.35} {cy - r * 0.4})"/>
  <path d="M{x - r * 0.92} {cy + r * 0.18} Q{x} {cy + r * 0.42} {x + r * 0.92} {cy + r * 0.18}" stroke="{C['gold2']}" stroke-width="{max(1.5, r * 0.05)}" fill="none" opacity=".7"/>
</svg>'''


def star(x, y, s, op=1):
    return (f'<svg class="star" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:{op}" viewBox="0 0 100 100">'
            f'<path d="M50 2 L61 38 L98 38 L68 60 L79 96 L50 74 L21 96 L32 60 L2 38 L39 38 Z" fill="{C["gold"]}"/></svg>')


def sparkle(x, y, s, op=0.9):
    return (f'<svg class="star" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:{op}" viewBox="0 0 100 100">'
            f'<path d="M50 0 C54 38 62 46 100 50 C62 54 54 62 50 100 C46 62 38 54 0 50 C38 46 46 38 50 0Z" fill="{C["gold2"]}"/></svg>')


BASE_CSS = f"""
{FONTS}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:100%; height:100%; overflow:hidden; }}
body {{ font-family:'Plus Jakarta Sans', sans-serif; color:{C['cream']};
  background: radial-gradient(ellipse 90% 70% at 30% 0%, #23604A 0%, {C['pine']} 48%, {C['deep']} 100%); position:relative; }}
.dot {{ position:absolute; border-radius:50%; background:#fff; z-index:1; }}
.flake, .star, .bauble {{ position:absolute; z-index:2; }}
.bokeh {{ position:absolute; border-radius:50%; z-index:1;
  background: radial-gradient(circle, rgba(255,214,140,.9) 0%, rgba(255,190,100,.35) 45%, rgba(255,190,100,0) 70%); filter: blur(6px); }}
.layer {{ position:absolute; inset:0; z-index:5; }}
.logo {{ font-family:'Playfair Display', serif; font-weight:700; color:{C['cream']}; letter-spacing:.06em; line-height:1; }}
.logo-sub {{ font-weight:700; color:{C['gold']}; letter-spacing:.32em; }}
.script {{ font-family:'Great Vibes', cursive; color:{C['gold2']}; line-height:1; text-shadow:0 2px 12px rgba(0,0,0,.35); }}
.headline {{ font-family:'Playfair Display', serif; font-weight:900; line-height:1.02; color:{C['cream']};
  text-shadow:0 4px 24px rgba(0,0,0,.35); }}
.rule {{ display:flex; align-items:center; gap:14px; color:{C['gold']}; }}
.rule::before, .rule::after {{ content:''; height:1.5px; flex:1; background:linear-gradient(90deg, transparent, {C['gold']}, transparent); }}
.card {{ position:relative; display:flex; flex-direction:column; align-items:center; }}
.photo {{ position:relative; width:100%; border-radius:22px; padding:7px;
  background:linear-gradient(145deg, {C['gold2']}, {C['gold']} 40%, #8A6420 100%);
  box-shadow:0 26px 60px rgba(0,0,0,.55), 0 0 0 1px rgba(255,255,255,.08); }}
.photo img {{ display:block; width:100%; aspect-ratio:4/5; object-fit:cover; border-radius:16px; }}
.seal {{ position:absolute; border-radius:50%; display:flex; flex-direction:column; align-items:center; justify-content:center;
  background: radial-gradient(circle at 35% 30%, #C23A52 0%, {C['berry']} 45%, {C['berry2']} 100%);
  border:4px solid {C['gold2']}; box-shadow:0 14px 34px rgba(0,0,0,.5), inset 0 0 0 6px rgba(217,178,95,.35); z-index:6; }}
.seal .p {{ font-family:'Playfair Display', serif; font-weight:900; color:#fff; line-height:.9; letter-spacing:-.01em; }}
.seal .z {{ font-weight:800; color:{C['gold2']}; letter-spacing:.08em; }}
.name {{ font-family:'Playfair Display', serif; font-weight:800; color:{C['cream']}; line-height:1.05; text-align:center; }}
.notes {{ white-space:nowrap; color:{C['gold2']}; font-weight:600; text-align:center; line-height:1.35; opacity:.95; }}
.pill {{ display:inline-block; border:1.5px solid rgba(217,178,95,.7); border-radius:999px; color:{C['cream']}; font-weight:800;
  letter-spacing:.12em; background:rgba(8,32,26,.55); }}
"""


def seal_html(size):
    return (f'<div class="seal" style="width:{size}px;height:{size}px;right:{-size * 0.16:.0f}px;bottom:{-size * 0.14:.0f}px">'
            f'<div class="p" style="font-size:{size * 0.31:.0f}px">{PRICE}</div>'
            f'<div class="z" style="font-size:{size * 0.15:.0f}px;margin-top:{size * 0.03:.0f}px">zł</div></div>')


def card_html(t, width, seal, name_px, notes_px, gap):
    return f'''<div class="card" style="width:{width}px">
  <div class="photo"><img src="{IMG}/{t['img']}">{seal_html(seal)}</div>
  <div class="name" style="font-size:{name_px}px;margin-top:{gap}px">{t['name']}</div>
  <div class="notes" style="font-size:{notes_px}px;margin-top:{gap * 0.35:.0f}px;max-width:{width - 20}px">{t['notes']}</div>
</div>'''


# ---------- TV 16:9 (logiczne 1920x1080) ----------
def html_tv():
    W, H = 1920, 1080
    deco = snow(W, H, 7, 170, 22, avoid=[(740, 40, 1900, 1040), (80, 230, 760, 1000)],
                dot_avoid=[(760, 790, 1890, 940), (90, 690, 760, 980), (90, 230, 760, 360)])
    deco += bokeh([(1500, -60, 260, .35), (40, 860, 220, .25), (760, 40, 160, .22), (1780, 900, 200, .25)])
    deco += "".join([bauble(110, 70, 34, "berry", 1), bauble(200, 140, 26, "gold", 2), bauble(285, 40, 30, "green", 3),
                     bauble(690, 110, 28, "gold", 4), bauble(770, 30, 22, "berry", 5)])
    deco += star(560, 70, 34, .9) + sparkle(640, 180, 26) + sparkle(50, 560, 26, .7) + sparkle(1880, 1010, 22, .6)
    cards = "".join(card_html(t, 500, 180, 52, 20, 24) for t in TEAS)
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.left {{ position:absolute; left:100px; top:236px; width:640px; }}
.right {{ position:absolute; right:84px; top:0; bottom:0; display:flex; align-items:center; gap:60px; }}
</style></head><body>{deco}
<div class="layer">
  <div class="left">
    <div class="logo" style="font-size:72px">St Klemens</div>
    <div class="logo-sub" style="font-size:19px;margin-top:14px">CUKIERNIA &amp; KAWIARNIA</div>
    <div class="script" style="font-size:80px;margin-top:56px">Świąteczna karta herbat</div>
    <div class="headline" style="font-size:88px;margin-top:10px">Rozgrzewające<br>herbaty</div>
    <div style="font-size:24px;font-weight:600;line-height:1.45;margin-top:30px;max-width:600px;color:#EFE3CC">{TAGLINE}</div>
    <div class="rule" style="font-size:22px;font-weight:800;letter-spacing:.14em;margin-top:40px;max-width:600px">KAŻDA {PRICE} ZŁ</div>
    <div class="pill" style="font-size:15px;padding:12px 24px;margin-top:54px;white-space:nowrap">{ADDRESS}</div>
  </div>
  <div class="right">{cards}</div>
</div></body></html>'''


# ---------- plakat pionowy (logiczna szerokość 1000 px; wysokość wg formatu, spady 2 mm) ----------
def html_poster(h):
    W = 1000
    deco = snow(W, h, 11, 120, 16, avoid=[(30, 60, 970, h - 30)],
                dot_avoid=[(40, 960, 960, 1100), (40, h - 290, 960, h - 30), (240, 60, 760, 200)])
    deco += bokeh([(760, -40, 220, .35), (-60, 300, 180, .25), (820, h - 260, 200, .25)])
    deco += "".join([bauble(70, 60, 30, "berry", 1), bauble(150, 130, 24, "gold", 2), bauble(225, 30, 20, "green", 3),
                     bauble(930, 50, 30, "gold", 4), bauble(850, 120, 24, "berry", 5), bauble(775, 25, 19, "green", 6)])
    deco += sparkle(300, 150, 22) + sparkle(690, 175, 20, .8) + star(482, 22, 36, .95)
    cards = "".join(card_html(t, 420, 152, 46, 16, 22) for t in TEAS)
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.wrap {{ position:absolute; inset:0; display:flex; flex-direction:column; align-items:center; padding:86px 56px 52px; text-align:center; }}
.cards {{ display:flex; gap:48px; justify-content:center; }}
.grow {{ flex:1; }}
</style></head><body>{deco}
<div class="layer"><div class="wrap">
  <div class="logo" style="font-size:60px">St Klemens</div>
  <div class="logo-sub" style="font-size:15px;margin-top:11px">CUKIERNIA &amp; KAWIARNIA</div>
  <div class="script" style="font-size:66px;margin-top:30px">Świąteczna karta herbat</div>
  <div class="headline" style="font-size:80px;margin-top:4px">Rozgrzewające herbaty</div>
  <div class="grow" style="min-height:30px"></div>
  <div class="cards">{cards}</div>
  <div class="grow" style="min-height:24px"></div>
  <div style="font-size:19px;font-weight:600;line-height:1.45;max-width:880px;color:#EFE3CC">{TAGLINE}</div>
  <div class="rule" style="font-size:18px;font-weight:800;letter-spacing:.14em;margin-top:18px;width:620px">KAŻDA {PRICE} ZŁ</div>
  <div class="script" style="font-size:58px;margin-top:22px">Wesołych Świąt!</div>
  <div class="pill" style="font-size:13.5px;padding:10px 22px;margin-top:20px">{ADDRESS}</div>
</div></div></body></html>'''


# ---------- social media: pion / kwadrat / stories (logiczna szerokość 1000 px) ----------
def html_social(h, pad_top, pad_bottom, card_w, seal, hs=1.0, tagline=False, wishes=True, name_px=44, notes_px=16):
    W = 1000
    head_end = pad_top + int(330 * hs)
    deco = snow(W, h, 23 + h, 110, 14, avoid=[(30, head_end - 40, 970, h - 30), (230, pad_top - 30, 770, head_end)],
                dot_avoid=[(30, head_end - 20, 970, h - 30), (230, pad_top - 20, 770, pad_top + 150 * hs)])
    deco += bokeh([(760, -40, 220, .35), (-60, h * .3, 180, .25), (820, h - 260, 200, .25)])
    deco += "".join([bauble(70, 60, 30, "berry", 1), bauble(150, 130, 24, "gold", 2), bauble(225, 30, 20, "green", 3),
                     bauble(930, 50, 30, "gold", 4), bauble(850, 120, 24, "berry", 5), bauble(775, 25, 19, "green", 6)])
    deco += sparkle(300, 150, 22) + sparkle(690, 175, 20, .8) + star(482, 22, 36, .95)
    cards = "".join(card_html(t, card_w, seal, name_px, notes_px, 20) for t in TEAS)
    tag = (f'<div style="font-size:19px;font-weight:600;line-height:1.45;max-width:880px;color:#EFE3CC;margin-bottom:16px">{TAGLINE}</div>'
           if tagline else "")
    wish = f'<div class="script" style="font-size:{58 * hs:.0f}px;margin-top:16px">Wesołych Świąt!</div>' if wishes else ""
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.wrap {{ position:absolute; inset:0; display:flex; flex-direction:column; align-items:center; padding:{pad_top}px 50px {pad_bottom}px; text-align:center; }}
.cards {{ display:flex; gap:{1000 - 100 - 2 * card_w - 40 if card_w > 400 else 60}px; justify-content:center; }}
.grow {{ flex:1; }}
</style></head><body>{deco}
<div class="layer"><div class="wrap">
  <div class="logo" style="font-size:{60 * hs:.0f}px">St Klemens</div>
  <div class="logo-sub" style="font-size:{15 * hs:.1f}px;margin-top:{11 * hs:.0f}px">CUKIERNIA &amp; KAWIARNIA</div>
  <div class="script" style="font-size:{66 * hs:.0f}px;margin-top:{26 * hs:.0f}px">Świąteczna karta herbat</div>
  <div class="headline" style="font-size:{80 * hs:.0f}px;margin-top:4px">Rozgrzewające herbaty</div>
  <div class="grow" style="min-height:20px"></div>
  <div class="cards">{cards}</div>
  <div class="grow" style="min-height:20px"></div>
  {tag}
  <div class="rule" style="font-size:18px;font-weight:800;letter-spacing:.14em;width:620px">KAŻDA {PRICE} ZŁ</div>
  {wish}
  <div class="pill" style="font-size:13.5px;padding:10px 22px;margin-top:16px">{ADDRESS}</div>
</div></div></body></html>'''


# ---------- Facebook poziom 1200x630 (logiczne 1200x630) ----------
def html_fb_wide():
    W, H = 1200, 630
    deco = snow(W, H, 5, 90, 10, avoid=[(450, 20, 1190, 620), (40, 120, 470, 600)],
                dot_avoid=[(450, 20, 1190, 620), (40, 330, 470, 600)])
    deco += bokeh([(900, -50, 180, .3), (20, 520, 150, .22)])
    deco += "".join([bauble(60, 30, 22, "berry", 1), bauble(120, 80, 17, "gold", 2), bauble(175, 15, 15, "green", 3),
                     bauble(400, 55, 18, "gold", 4)])
    deco += star(300, 30, 24, .9) + sparkle(430, 150, 18)
    cards = "".join(card_html(t, 330, 116, 31, 12.5, 12) for t in TEAS)
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.left {{ position:absolute; left:50px; top:150px; width:400px; }}
.right {{ position:absolute; right:50px; top:0; bottom:0; display:flex; align-items:center; gap:40px; }}
.photo {{ padding:5px; border-radius:16px; }} .photo img {{ border-radius:12px; }}
</style></head><body>{deco}
<div class="layer">
  <div class="left">
    <div class="logo" style="font-size:42px">St Klemens</div>
    <div class="logo-sub" style="font-size:11px;margin-top:8px">CUKIERNIA &amp; KAWIARNIA</div>
    <div class="script" style="font-size:46px;margin-top:26px">Świąteczna karta herbat</div>
    <div class="headline" style="font-size:52px;margin-top:4px">Rozgrzewające<br>herbaty</div>
    <div class="rule" style="font-size:14px;font-weight:800;letter-spacing:.14em;margin-top:22px;max-width:380px">KAŻDA {PRICE} ZŁ</div>
    <div class="pill" style="font-size:9.2px;padding:8px 13px;margin-top:22px;white-space:nowrap">{ADDRESS}</div>
  </div>
  <div class="right">{cards}</div>
</div></body></html>'''


def render(page, html, name, w, h, dsf, out_png, out_jpg=None, pdf=None, final=None):
    path = os.path.join(TMP, name + ".html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    page.set_viewport_size({"width": w, "height": h})
    page.goto(pathlib.Path(path).as_uri())
    page.wait_for_load_state("networkidle")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(400)
    page.screenshot(path=out_png, full_page=False)
    im = Image.open(out_png).convert("RGB")
    if final and im.size != final:
        im = im.resize(final, Image.LANCZOS)
        im.save(out_png)
    if out_jpg:
        im.save(out_jpg, quality=95)
    if pdf:
        im.save(pdf, "PDF", resolution=300.0)
    print("saved", os.path.basename(out_png), im.size)


def main():
    only_social = "--social" in sys.argv
    with sync_playwright() as p:
        b = p.chromium.launch()
        for dsf, tag, size in () if only_social else ((2, "4K_3840x2160", (3840, 2160)), (1, "FHD_1920x1080", (1920, 1080))):
            page = b.new_page(device_scale_factor=dsf)
            stem = os.path.join(TV_DIR, f"EKRAN_TV_55_{tag}_HERBATY_ZIMOWA_JESIENNA")
            render(page, html_tv(), "tv", 1920, 1080, dsf, stem + ".png", stem + ".jpg", final=size)
            page.close()
        for fmt, d, px in () if only_social else (("A4", A4_DIR, (2528, 3555)), ("A6", A6_DIR, (1287, 1795))):
            h = round(1000 * px[1] / px[0])
            page = b.new_page(device_scale_factor=px[0] / 1000)
            stem = os.path.join(d, f"PLAKAT_{fmt}_DRUK_300DPI_ZE_SPADAMI_HERBATY_ZIMOWA_JESIENNA")
            render(page, html_poster(h), fmt.lower(), 1000, h, px[0] / 1000, stem + ".png",
                   pdf=os.path.join(d, f"PLAKAT_{fmt}_DRUK_300DPI_HERBATY_ZIMOWA_JESIENNA.pdf"), final=px)
            prev = Image.open(stem + ".png").convert("RGB")
            prev.thumbnail((1400, 1400))
            prev.save(os.path.join(d, f"PLAKAT_{fmt}_PODGLAD_HERBATY_ZIMOWA_JESIENNA.jpg"), quality=92)
            os.remove(stem + ".png") if fmt == "A4" else None
            page.close()
        # social media – render 2x i zmniejszenie do docelowego rozmiaru
        socials = [
            (IG_DIR, "INSTAGRAM_POST_PORTRET_1080x1350", (1080, 1350),
             html_social(1250, 70, 46, 405, 146, hs=0.92, wishes=True)),
            (IG_DIR, "INSTAGRAM_STORIES_1080x1920", (1080, 1920),
             html_social(1778, 230, 270, 420, 150, hs=1.0, tagline=True, wishes=True)),
            (IG_DIR, "INSTAGRAM_POST_KWADRAT_1080x1080", (1080, 1080),
             html_social(1000, 52, 40, 330, 124, hs=0.8, wishes=False, name_px=38, notes_px=13.5)),
        ]
        for d, name, size, html in socials:
            lw, lh = 1000, round(1000 * size[1] / size[0])
            page = b.new_page(device_scale_factor=2 * size[0] / 1000)
            stem = os.path.join(d, name + "_HERBATY_ZIMOWA_JESIENNA")
            render(page, html, name, lw, lh, 0, stem + ".png", stem + ".jpg", final=size)
            page.close()
        page = b.new_page(device_scale_factor=2)
        stem = os.path.join(FB_DIR, "FACEBOOK_POST_POZIOM_1200x630_HERBATY_ZIMOWA_JESIENNA")
        render(page, html_fb_wide(), "fb", 1200, 630, 2, stem + ".png", stem + ".jpg", final=(1200, 630))
        page.close()
        # kwadrat FB = ten sam plik co IG
        for ext in (".png", ".jpg"):
            shutil.copyfile(os.path.join(IG_DIR, "INSTAGRAM_POST_KWADRAT_1080x1080_HERBATY_ZIMOWA_JESIENNA" + ext),
                            os.path.join(FB_DIR, "FACEBOOK_POST_KWADRAT_1080x1080_HERBATY_ZIMOWA_JESIENNA" + ext))
        b.close()
    shutil.rmtree(TMP, ignore_errors=True)


if __name__ == "__main__":
    main()
