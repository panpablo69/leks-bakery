"""Grudniowa grafika zbiorcza 3w1 na post w środę 2.12.2026 (promocja 30.11-06.12).

Motyw: kalendarz adwentowy (spójny z rolką "Otwórz grudzień") - 3 okienka z produktami,
granat + złoto + świąteczna czerwień, girlanda światełek i śnieg.
Wyjście: promocja_30_listopada_06_grudnia_2026/07_POST_GRUDNIOWY_SRODA/
Uruchomienie: python scripts/build_grudzien_sroda_30_06.py
"""
import os
import base64
import random
from PIL import Image
from playwright.sync_api import sync_playwright

BASE_DIR = r"C:\Users\pawel\Downloads\Projekty Antigravity\Projekty\leks-bakery\marketing_st_klemens\promocja_30_listopada_06_grudnia_2026"
PHOTO_DIR = os.path.join(BASE_DIR, "00_ZDJECIA_PRODUKTOW")
OUT_DIR = os.path.join(BASE_DIR, "07_POST_GRUDNIOWY_SRODA")
os.makedirs(OUT_DIR, exist_ok=True)


def b64(path):
    with open(path, "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()


PRODUCTS = [
    {"n": "1", "name": "Mini pączek Bite<br>z nadzieniem owocowym", "old": "2,15", "new": "1,70",
     "img": b64(os.path.join(PHOTO_DIR, "bite_pion.jpg")), "pos": "50% 78%"},
    {"n": "2", "name": "Deser śniadaniowy<br>z granolą", "old": "15,00", "new": "12,00",
     "img": b64(os.path.join(PHOTO_DIR, "granola_pion.jpg")), "pos": "50% 62%"},
    {"n": "3", "name": "Czekoladowa<br>chmurka", "old": "16,00", "new": "13,00",
     "img": b64(os.path.join(PHOTO_DIR, "chmurka_pion.jpg")), "pos": "50% 55%"},
]

# format: (nazwa, W, H, skala nagłówka/stopki, skala okienek, wysokość okienka w px)
FORMATS = [
    ("INSTAGRAM_FACEBOOK_PORTRET_1080x1350", 1080, 1350, 1.0, 1.0, 615),
    ("FACEBOOK_INSTAGRAM_KWADRAT_1080x1080", 1080, 1080, 0.84, 0.9, 445),
    ("INSTAGRAM_STORIES_1080x1920", 1080, 1920, 1.18, 1.0, 930),
]


def snow(w, h, seed):
    rnd = random.Random(seed)
    out = []
    for _ in range(int(w * h / 9000)):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        r = rnd.choice([1.5, 2, 2, 2.5, 3, 4])
        o = rnd.uniform(0.15, 0.55)
        flt = 'filter="url(#b)"' if r >= 3 else ""
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#FFFFFF" opacity="{o:.2f}" {flt}/>')
    for _ in range(int(w * h / 90000)):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        s = rnd.uniform(14, 30)
        o = rnd.uniform(0.10, 0.28)
        out.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{s:.0f}" fill="#FFFFFF" opacity="{o:.2f}" '
                   f'text-anchor="middle">❄</text>')
    return (f'<svg class="snow" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<defs><filter id="b"><feGaussianBlur stdDeviation="1.2"/></filter></defs>{"".join(out)}</svg>')


def garland(w):
    """Girlanda światełek: przewód jako łuki + żarówki z poświatą."""
    sag, n_arcs = 38, 4
    seg = w / n_arcs
    path = f"M -20 6 " + " ".join(
        f"Q {seg * i + seg / 2:.0f} {6 + 2 * sag} {seg * (i + 1):.0f} 6" for i in range(n_arcs))
    path = path.replace("M -20 6 Q", "M 0 6 Q", 1)
    colors = ["#FFD36B", "#FF6B5A", "#FFF1C2", "#7FD3A8", "#FFB347"]
    bulbs = []
    k = 0
    for i in range(n_arcs):
        for t in (0.18, 0.38, 0.62, 0.82):
            x0, x1, cx = seg * i, seg * (i + 1), seg * i + seg / 2
            x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t ** 2 * x1
            y = (1 - t) ** 2 * 6 + 2 * (1 - t) * t * (6 + 2 * sag) + t ** 2 * 6
            c = colors[k % len(colors)]
            k += 1
            bulbs.append(f'<circle cx="{x:.0f}" cy="{y + 9:.0f}" r="20" fill="{c}" opacity="0.28" filter="url(#g)"/>'
                         f'<rect x="{x - 4:.0f}" y="{y - 2:.0f}" width="8" height="6" rx="1.5" fill="#3B3B3B"/>'
                         f'<ellipse cx="{x:.0f}" cy="{y + 10:.0f}" rx="6.5" ry="9" fill="{c}"/>'
                         f'<ellipse cx="{x - 2:.0f}" cy="{y + 7:.0f}" rx="2" ry="3" fill="#FFFFFF" opacity="0.7"/>')
    return (f'<svg class="garland" width="{w}" height="{2 * sag + 40}" viewBox="0 0 {w} {2 * sag + 40}">'
            f'<defs><filter id="g" x="-100%" y="-100%" width="300%" height="300%">'
            f'<feGaussianBlur stdDeviation="7"/></filter></defs>'
            f'<path d="{path}" stroke="#2A2A2A" stroke-width="2.2" fill="none"/>{"".join(bulbs)}</svg>')


def html(W, H, s, ws, win_h):
    px = lambda v: f"{v * s:.1f}px"
    wx = lambda v: f"{v * ws:.1f}px"
    windows = "".join(f"""
    <div class="win">
      <div class="frame">
        <div class="photo" style="background-image:url('{p['img']}');background-position:{p['pos']}"></div>
        <div class="shade"></div>
      </div>
      <div class="num">{p['n']}</div>
      <div class="pname">{p['name']}</div>
      <div class="seal">
        <div class="old">{p['old']} zł*</div>
        <div class="new">{p['new'].split(',')[0]},<span class="gr">{p['new'].split(',')[1]}</span><span class="zl">zł</span></div>
      </div>
    </div>""" for p in PRODUCTS)

    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<style>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800;900&family=Playfair+Display:ital,wght@0,700;0,800;0,900;1,600;1,700;1,800&display=swap');
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:{W}px; height:{H}px; overflow:hidden; font-family:'Montserrat',sans-serif;
  background: radial-gradient(ellipse at 50% 38%, #24406E 0%, #152A4C 45%, #0B1830 100%); position:relative; }}
.snow {{ position:absolute; inset:0; z-index:1; }}
.garland {{ position:absolute; top:-8px; left:0; z-index:3; }}
.glow {{ position:absolute; left:50%; top:{px(470)}; width:{px(900)}; height:{px(600)}; transform:translateX(-50%);
  background: radial-gradient(ellipse, rgba(255,196,110,0.20) 0%, rgba(255,196,110,0) 70%); z-index:1; }}
.wrap {{ position:relative; z-index:2; height:100%; display:flex; flex-direction:column; align-items:center;
  padding:{px(92)} {px(40)} {px(30) if H < 1900 else '150px'}; }}
.brand {{ font-family:'Playfair Display',serif; font-weight:800; font-size:{px(34)}; color:#F6E7C8; letter-spacing:{px(2.5)}; }}
.brand-sub {{ font-size:{px(13)}; font-weight:700; letter-spacing:{px(5)}; color:#D9B66A; margin-top:{px(2)}; }}
h1 {{ font-family:'Playfair Display',serif; font-style:italic; font-weight:800; font-size:{px(86)}; line-height:1;
  margin-top:{px(16)}; background:linear-gradient(180deg,#FFF3D2 0%,#F2CF7C 55%,#C9963A 100%);
  -webkit-background-clip:text; color:transparent; filter:drop-shadow(0 {px(3)} {px(6)} rgba(0,0,0,0.35)); }}
.lead {{ margin-top:{px(12)}; font-size:{px(22)}; font-weight:600; color:#F6E7C8; letter-spacing:{px(0.5)}; text-align:center; }}
.lead b {{ color:#FFD780; font-weight:800; }}
.wins {{ display:flex; gap:{wx(26)}; margin-top:{wx(52)}; flex:1; align-items:flex-start; }}
.win {{ width:{wx(312)}; display:flex; flex-direction:column; align-items:center; position:relative; }}
.frame {{ width:100%; height:{win_h}px; border-radius:{wx(156)} {wx(156)} {wx(18)} {wx(18)}; position:relative; overflow:hidden;
  border:{wx(5)} solid #E2BC6B; box-shadow:0 0 0 {wx(2)} #8A6420, 0 {wx(18)} {wx(40)} rgba(0,0,0,0.55), inset 0 0 {wx(30)} rgba(0,0,0,0.25); }}
.photo {{ position:absolute; inset:0; background-size:cover; }}
.shade {{ position:absolute; inset:0; background:linear-gradient(180deg, rgba(10,20,40,0) 70%, rgba(10,20,40,0.35) 100%); }}
.num {{ position:absolute; top:{wx(-30)}; left:50%; transform:translateX(-50%); width:{wx(62)}; height:{wx(62)}; border-radius:50%;
  background:radial-gradient(circle at 35% 30%, #FFF0C4 0%, #E8C26E 45%, #B88A33 100%); border:{wx(3)} solid #FFF6DD;
  box-shadow:0 {wx(5)} {wx(14)} rgba(0,0,0,0.5); font-family:'Playfair Display',serif; font-weight:900; font-size:{wx(36)};
  color:#6B1222; display:flex; align-items:center; justify-content:center; z-index:2; }}
.pname {{ margin-top:{wx(16)}; font-family:'Playfair Display',serif; font-weight:700; font-size:{wx(25)}; line-height:1.15;
  color:#FFF3DA; text-align:center; min-height:{wx(58)}; }}
.seal {{ margin-top:{wx(12)}; background:linear-gradient(140deg,#D72638 0%,#A8132A 55%,#6E0A1A 100%);
  border:{wx(3)} solid #E8C26E; border-radius:{wx(18)}; padding:{wx(7)} {wx(22)} {wx(9)}; text-align:center;
  box-shadow:0 {wx(10)} {wx(24)} rgba(0,0,0,0.5); min-width:{wx(210)}; }}
.old {{ font-size:{wx(20)}; font-weight:700; color:#FFD9C9; text-decoration:line-through; text-decoration-thickness:{wx(2.5)}; }}
.new {{ font-family:'Playfair Display',serif; font-weight:900; font-size:{wx(60)}; line-height:0.95; color:#FFFFFF; }}
.new .gr {{ font-size:{wx(60)}; }}
.new .zl {{ font-family:'Montserrat',sans-serif; font-size:{wx(24)}; font-weight:800; margin-left:{wx(5)}; color:#FFE7A8; }}
.ribbon {{ margin-top:{px(18)}; background:linear-gradient(90deg,#B8862E,#F2D28A 50%,#B8862E); color:#4A0E19;
  font-weight:900; font-size:{px(21)}; letter-spacing:{px(2)}; padding:{px(10)} {px(34)}; border-radius:{px(40)};
  box-shadow:0 {px(6)} {px(18)} rgba(0,0,0,0.45); white-space:nowrap; }}
.addr {{ margin-top:{px(14)}; font-size:{px(19)}; font-weight:800; letter-spacing:{px(2)}; color:#F6E7C8; }}
.legal {{ margin-top:{px(6)}; font-size:{px(14.5)}; font-weight:500; color:#B9C3D6; text-align:center; line-height:1.4; }}
</style></head><body>
{snow(W, H, 2026)}
<div class="glow"></div>
{garland(W)}
<div class="wrap">
  <div class="brand">St Klemens</div>
  <div class="brand-sub">CUKIERNIA &amp; KAWIARNIA</div>
  <h1>Słodki grudzień</h1>
  <div class="lead">3 okienka w niższych cenach · <b>tylko do Mikołajek!</b></div>
  <div class="wins">{windows}</div>
  <div class="ribbon">PROMOCJA 30.11 – 6.12 · DO MIKOŁAJEK</div>
  <div class="addr">PARK HANDLOWY BIG · GORZÓW WLKP.</div>
  <div class="legal">Promocja obowiązuje od 30 listopada do 6 grudnia 2026 r. lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni przed obniżką</div>
</div>
</body></html>"""


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        for name, W, H, s, ws, win_h in FORMATS:
            page.set_viewport_size({"width": W, "height": H})
            page.set_content(html(W, H, s, ws, win_h), wait_until="networkidle")
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(400)
            png = os.path.join(OUT_DIR, f"POST_GRUDNIOWY_{name}.png")
            page.screenshot(path=png, type="png")
            Image.open(png).convert("RGB").save(png[:-4] + ".jpg", quality=93, optimize=True)
            os.remove(png)
            print("OK", name)
        browser.close()


if __name__ == "__main__":
    main()
