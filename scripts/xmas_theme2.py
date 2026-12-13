"""Świąteczny motyw v2 (promocja 14-20.12.2026) – ten sam klimat co xmas_theme.py, ale inna plansza:
- gałązki świerku w górnych rogach (z owocami ostrokrzewu, złotą gwiazdką i bombką na nitkach) zamiast rzędu bombek,
- zdjęcie w łuku ("okno") z podwójną złotą ramką zamiast prostokąta,
- cenówka jako bombka wisząca na złotej nitce,
- data na wstążce z wciętymi końcami, złote iskierki + śnieg w tle,
- odręczny złoty dopisek "Świąteczne smaki tygodnia" nad nazwą produktu.
Dwie kolorystyki: set_variant("zielen") – zieleń świerku + bordowa bombka; set_variant("bordo") – bordowe tło + złota bombka.

Użycie w skrypcie promocji: xmas_theme2.set_variant(...); html = xmas_theme2.apply(html, width, height).
Dekoracje mają z-index:-1, więc zawsze leżą POD treścią (tło body przechodzi na canvas).
"""
import math
import random

C = {"pine": "#0F3326", "pine2": "#174A38", "deep": "#08201A", "gold": "#D9B25F", "gold2": "#F1D99A",
     "berry": "#8E1F33", "berry2": "#5E1020", "cream": "#FBF3E4"}

VARIANTS = {
    "zielen": {
        "bg": "background: radial-gradient(ellipse 85% 60% at 50% 44%, #22604A 0%, #0F3326 52%, #071B15 100%);",
        "seal": "radial-gradient(circle at 35% 30%, #C23A52 0%, #8E1F33 45%, #5E1020 100%)",
        "seal_text": None,                      # białe / kremowe (jak w szablonie)
        "pill": "#8E1F33", "card": "rgba(8, 32, 26, 0.62)",
        "tag": ("#C23A52", "#8E1F33", "#5E1020"),
        "hang": "gold",
    },
    "bordo": {
        "bg": "background: radial-gradient(ellipse 85% 60% at 50% 44%, #8A1F33 0%, #561021 52%, #2A060F 100%);",
        "seal": "radial-gradient(circle at 35% 30%, #FFF4CF 0%, #E6C26C 42%, #A9792B 100%)",
        "seal_text": "#4A0A16",
        "pill": "#174A38", "card": "rgba(42, 6, 15, 0.62)",
        "tag": ("#2B7255", "#174A38", "#0C2A1F"),
        "hang": "green",
    },
}
V = VARIANTS["zielen"]
BG = V["bg"]
SEAL_GRAD = V["seal"]


def set_variant(name):
    global V, BG, SEAL_GRAD
    V = VARIANTS[name]
    BG, SEAL_GRAD = V["bg"], V["seal"]
    C["berry"] = V["pill"]                      # wstążki / pigułki dat (skrypt bierze C["berry"] jako ribbon_color)


def _color_map():
    return [
        # teksty
        ("#1F1714", C["cream"]), ("#381A22", C["cream"]), ("#2D1A16", C["cream"]),
        ("#8C624E", C["gold"]), ("#4A2818", C["gold2"]),
        # pigułki / obwódki
        ("#4A1525", V["pill"]), ("#E6A26B", C["gold"]),
        # pomarańczowe cenówki plansz zbiorczych
        ("#FF6F00", V["tag"][0]), ("#E65100", V["tag"][1]), ("#BF360C", V["tag"][2]),
        ("#FFF8F0", C["gold2"]),
        # różowe napisy / etykiety -> złoto
        ("#C2185B", C["gold2"]), ("#9C005B", C["gold"]),
        # pierścienie wokół zdjęć -> złoto
        ("rgba(230, 200, 170, 0.75)", "rgba(217, 178, 95, 0.95)"), ("rgba(230, 200, 170, 0.85)", "rgba(217, 178, 95, 0.95)"),
        ("rgba(230, 200, 170, 0.65)", "rgba(217, 178, 95, 0.9)"), ("rgba(230, 200, 170, 0.8)", "rgba(217, 178, 95, 0.95)"),
        # jasne wiersze-karty (A6 / stories zbiorcze) -> przydymione tło
        ("rgba(255, 255, 255, 0.85)", V["card"]), ("rgba(255, 255, 255, 0.88)", V["card"]),
        # cienie brązowe -> czarne (na ciemnym tle)
        ("rgba(70, 35, 20,", "rgba(0, 0, 0,"), ("rgba(74, 21, 37,", "rgba(0, 0, 0,"),
    ]


def _extra_css():
    seal_text = ""
    if V["seal_text"]:
        seal_text = (f".price-seal *, .card-seal *, .item-seal *, .story-seal * {{ color:{V['seal_text']} !important; "
                     f"text-shadow:none !important; }}")
    return f"""
.promo-banner {{ font-size:62px !important; line-height:1.05 !important; }}
.headline {{ font-size:84px !important; line-height:1.05 !important; }}
.promo-banner, .headline, .xmas-script {{ font-family:'Great Vibes', cursive !important; font-weight:400 !important;
  color:{C['gold2']} !important; text-transform:none !important; letter-spacing:0 !important;
  text-shadow:0 2px 12px rgba(0,0,0,.35); }}
.xmas-script {{ font-size:50px; line-height:1; margin-top:10px; position:relative; z-index:10; white-space:nowrap;
  display:flex; align-items:center; gap:18px; }}
.xmas-script::before, .xmas-script::after {{ content:''; width:74px; height:2px; border-radius:2px;
  background:linear-gradient(90deg, rgba(217,178,95,0), {C['gold']}); }}
.xmas-script::after {{ transform:scaleX(-1); }}
.xmas-script + .hero-title-wrap {{ margin-top:2px !important; }}

/* zdjęcie w łuku z podwójną złotą ramką */
.food-card {{ border-radius:50% 50% 26px 26px / 30% 30% 26px 26px !important;
  box-shadow:0 26px 60px rgba(0,0,0,.42), 0 0 0 3px {C['gold']}, 0 0 0 9px rgba(217,178,95,.0), 0 0 0 10.5px rgba(217,178,95,.55) !important; }}
.food-wrap {{ margin-top:22px !important; margin-bottom:22px !important; }}
.s-img-wrap {{ border-radius:165px 165px 20px 20px !important;
  box-shadow:0 14px 34px rgba(0,0,0,.4), 0 0 0 2.5px {C['gold']}, 0 0 0 7px rgba(217,178,95,0), 0 0 0 8.2px rgba(217,178,95,.5) !important; }}

/* cenówka = bombka na złotej nitce */
.price-seal {{ top:10px !important; right:14px !important; border:4px solid {C['gold2']} !important;
  background:radial-gradient(circle at 29% 23%, rgba(255,255,255,.42) 0%, rgba(255,255,255,0) 24%), {V['seal']} !important;
  box-shadow:0 20px 44px rgba(0,0,0,.5), inset 0 -14px 30px rgba(0,0,0,.22) !important; }}
.price-seal::before {{ content:''; position:absolute; left:50%; top:-10.5%; width:17%; height:10%; transform:translateX(-50%);
  background:linear-gradient(90deg, #8A6420 0%, #FFF0BF 32%, #E9C46F 58%, #8A6420 100%); border-radius:7px 7px 3px 3px;
  box-shadow:0 3px 6px rgba(0,0,0,.35); }}
.price-seal::after {{ content:''; position:absolute; left:50%; bottom:110%; width:3px; height:2000px; transform:translateX(-50%);
  background:linear-gradient(90deg, #B98F3C, #F1D99A, #B98F3C); }}
{seal_text}

/* data na wstążce z wciętymi końcami */
.footer-bar .date-pill, .bot-box .date-pill {{ border-radius:0 !important; border-width:2px 0 !important; padding-left:62px !important;
  padding-right:62px !important; box-shadow:none !important;
  clip-path:polygon(0 0, 100% 0, calc(100% - 20px) 50%, 100% 100%, 0 100%, 20px 50%); }}

.x-dot {{ position:absolute; border-radius:50%; background:#fff; z-index:-1; }}
.x-spark, .x-fir {{ position:absolute; z-index:-1; }}
.x-bokeh {{ position:absolute; border-radius:50%; z-index:-1;
  background: radial-gradient(circle, rgba(255,214,140,.9) 0%, rgba(255,190,100,.35) 45%, rgba(255,190,100,0) 70%); filter: blur(6px); }}
"""


SPARK = "M0,-10 Q1.4,-1.4 10,0 Q1.4,1.4 0,10 Q-1.4,1.4 -10,0 Q-1.4,-1.4 0,-10Z"


def _spark(x, y, size, op, rot=0):
    return (f'<svg class="x-spark" viewBox="-10 -10 20 20" style="left:{x:.0f}px;top:{y:.0f}px;width:{size:.0f}px;'
            f'height:{size:.0f}px;opacity:{op};transform:rotate({rot}deg)"><path d="{SPARK}" fill="{C["gold2"]}"/></svg>')


def _branch(length, rnd):
    """Gałązka świerku wzdłuż osi X (jak w rolkach grudniowych) + oszronione końcówki igieł."""
    nd = []
    s = 6
    while s < length:
        L = 48 * (1 - 0.86 * (s / length) ** 1.6) + rnd.random() * 7     # igły skracają się do czubka
        for side in (-1, 1):
            a = math.radians(side * (50 + rnd.random() * 14))
            x2, y2 = s + math.cos(a) * L * 0.55 + 10, math.sin(a) * L
            nd.append(f'<line x1="{s}" y1="0" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{"#1F6248" if rnd.random() < 0.5 else "#2E7A5B"}"/>')
            if rnd.random() < 0.4:
                nd.append(f'<line x1="{s + 2}" y1="0" x2="{x2 + 4:.1f}" y2="{y2 * 0.9:.1f}" stroke="#4A9A76" stroke-width="2.5"/>')
            if rnd.random() < 0.22:
                nd.append(f'<line x1="{s + (x2 - s) * 0.62:.1f}" y1="{y2 * 0.62:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#E8F4EC" stroke-width="2.2" opacity=".55"/>')
        s += 8
    return (f'<g stroke-linecap="round" stroke-width="4.5"><line x1="0" y1="0" x2="{length}" y2="0" stroke="#4A3220" stroke-width="5"/>'
            f'{"".join(nd)}</g>')


def _ball(x, y, r, kind, uid):
    grads = {"berry": ("#E0566B", "#8E1F33", "#4A0A16"), "gold": ("#FFF1C2", "#D9B25F", "#7A5517"),
             "green": ("#5FA584", "#1E5A43", "#0A2A1E")}
    a, b, c = grads[kind]
    return (f'<defs><radialGradient id="xg{uid}" cx="35%" cy="32%" r="75%"><stop offset="0" stop-color="{a}"/>'
            f'<stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></radialGradient></defs>'
            f'<rect x="{x - r * 0.22:.1f}" y="{y - r * 1.28:.1f}" width="{r * 0.44:.1f}" height="{r * 0.34:.1f}" rx="2" fill="{C["gold"]}"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#xg{uid})"/>'
            f'<ellipse cx="{x - r * 0.35:.1f}" cy="{y - r * 0.4:.1f}" rx="{r * 0.22:.1f}" ry="{r * 0.12:.1f}" fill="#fff" opacity=".55" '
            f'transform="rotate(-35 {x - r * 0.35:.1f} {y - r * 0.4:.1f})"/>')


def _fir_corner(w, u, mirror, seed, hang=True):
    """Pęk gałązek świerku wychodzący z górnego rogu; lewy róg ma złotą gwiazdkę i bombkę na nitkach."""
    rnd = random.Random(seed)
    bs = [(-34, -16, 9, 340), (-30, -26, 30, 300), (-22, -8, 54, 215), (-16, -30, -3, 236), (-40, 10, 74, 150)]
    g = "".join(f'<g transform="translate({x} {y}) rotate({a})">{_branch(l, rnd)}</g>' for x, y, a, l in bs)
    berries = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#xberry{seed})"/><circle cx="{x - r * .3:.1f}" cy="{y - r * .3:.1f}" r="{r * .26:.1f}" fill="rgba(255,255,255,.6)"/>'
        for x, y, r in ((150, 50, 11), (171, 60, 10), (156, 75, 9.5), (62, 150, 9), (78, 139, 8)))
    hangs = ""
    if hang:
        hangs = (f'<line x1="120" y1="48" x2="120" y2="150" stroke="{C["gold"]}" stroke-width="2.2"/>'
                 f'<g transform="translate(120 172) scale(2.5)"><path d="{SPARK}" fill="{C["gold2"]}" stroke="{C["gold"]}" stroke-width=".5"/></g>'
                 f'<line x1="204" y1="70" x2="204" y2="92" stroke="{C["gold"]}" stroke-width="2.2"/>'
                 + _ball(204, 113, 17, V["hang"], f"h{seed}"))
    tf = f'transform="translate({w / u:.1f} 0) scale(-1 1)"' if mirror else ""
    return (f'<svg class="x-fir" style="left:0;top:0;width:{w}px;height:{330 * u:.0f}px" viewBox="0 0 {w / u:.1f} 330">'
            f'<defs><radialGradient id="xberry{seed}" cx=".35" cy=".3"><stop offset="0" stop-color="#FF6B6B"/>'
            f'<stop offset=".6" stop-color="#C21F2F"/><stop offset="1" stop-color="#6E0E18"/></radialGradient></defs>'
            f'<g {tf}>{g}{berries}{hangs}</g></svg>')


def decor(w, h, seed=23, fir=1.0, hang=True, clear_left=False):
    rnd = random.Random(seed + w * 7 + h)
    u = min(w, h) / 1080.0          # skala względem 1080 px
    out = []
    # śnieg – drobne kropki
    for _ in range(int(110 * (w * h) / (1080 * 1350))):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        s = rnd.choice([2, 3, 3, 4, 5, 6, 8]) * u
        op = rnd.uniform(0.25, 0.75) if s < 6 * u else rnd.uniform(0.15, 0.4)
        blur = f"filter:blur({1.5 * u:.1f}px);" if s >= 6 * u else ""
        out.append(f'<i class="x-dot" style="left:{x:.0f}px;top:{y:.0f}px;width:{s:.1f}px;height:{s:.1f}px;opacity:{op:.2f};{blur}"></i>')
    # złote iskierki
    for _ in range(int(26 * (w * h) / (1080 * 1350)) + 6):
        x, y = rnd.uniform(0, w - 40 * u), rnd.uniform(0.12 * h, h - 40 * u)
        if w <= h and ((y < 0.2 * h and 0.16 * w < x < 0.84 * w) or y > 0.855 * h):
            continue                    # nie pod nagłówkiem / nazwą produktu ani pod stopką
        if clear_left and 0.02 * w < x < 0.5 * w:
            continue                    # poziome plansze produktu: lewa kolumna to tekst (logo, nazwa, cena, stopka)
        out.append(_spark(x, y, rnd.uniform(14, 40) * u, round(rnd.uniform(0.25, 0.7), 2), rnd.choice([0, 0, 45])))
    # bokeh światełek
    for _ in range(6):
        s = rnd.uniform(60, 150) * u
        out.append(f'<i class="x-bokeh" style="left:{rnd.uniform(0, w - s):.0f}px;top:{rnd.uniform(0, h - s):.0f}px;'
                   f'width:{s:.0f}px;height:{s:.0f}px;opacity:{rnd.uniform(0.22, 0.5):.2f}"></i>')
    # gałązki świerku w górnych rogach
    if fir > 0:
        out.append(_fir_corner(w, u * fir, False, 3, hang=hang))
        out.append(_fir_corner(w, u * fir, True, 8, hang=False))
    return "".join(out)


def apply(html, w, h):
    fir, hang, clear_left, extra = 1.0, True, False, ""
    if "cards-grid" in html:            # plansze zbiorcze – tytuły kart blisko górnych rogów
        fir = 0.62
    elif w > h:                         # poziome plansze produktu (TV, FB link): logo stoi w lewym górnym rogu
        fir, hang, clear_left = 0.6, False, True
        if h <= 700:                    # FB 1200x630 – logo zaczynało się pod gałązką
            extra = f".left-col {{ padding-top:{int(0.105 * h)}px !important; }}"
    elif h >= 1.7 * w:                  # stories – dłuższa nazwa produktu wchodziła pod nitkę bombki-cenówki
        extra = ".hero-title { font-size:64px !important; }"
    for a, b in _color_map():
        html = html.replace(a, b)
    html = html.replace("Zapraszamy na wyjątkowe smaki!", "Świąteczne smaki tygodnia")
    if w <= h and '<div class="hero-title-wrap">' in html and 'class="headline"' not in html:
        html = html.replace('<div class="hero-title-wrap">',
                            '<div class="xmas-script">Świąteczne smaki tygodnia</div>\n  <div class="hero-title-wrap">', 1)
    html = html.replace("<style>", '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Great+Vibes'
                                   '&display=swap"><style>', 1)
    html = html.replace("</style>", _extra_css() + "\n" + extra + "\n</style>", 1)
    i = html.find("<body")
    j = html.find(">", i) + 1
    return html[:j] + "\n" + decor(w, h, fir=fir, hang=hang, clear_left=clear_left) + html[j:]
