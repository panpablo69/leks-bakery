"""Motyw ZIMOWY (styczeń 2027) – następca motywów świątecznych xmas_theme*.py, już bez świąt:
- tło: granat zimowego wieczoru (zamiast zieleni świerku), sypiący śnieg i zimne bokeh,
- w górnych rogach duże płatki śniegu (zamiast gałązek, bombek i gwiazdek),
- zdjęcie w łuku ("okno") z podwójną lodowo-białą ramką (zamiast złotej),
- cenówka: ciepły miedziany krążek z czapą śniegu na górze (zamiast bombki na nitce) – jedyny ciepły akcent planszy,
- data na lodowo-białej wstążce z wciętymi końcami (granatowy napis),
- odręczny dopisek "Zimowe smaki tygodnia" (Great Vibes) w kolorze lodu.

Użycie w skrypcie promocji: html = winter_theme.apply(html, width, height).
Dekoracje mają z-index:-1, więc zawsze leżą POD treścią (tło body przechodzi na canvas).
"""
import math
import random
import re

C = {"navy": "#12304D", "navy2": "#1E4A70", "deep": "#07182A", "ice": "#CFE3F3", "ice2": "#F4FAFF",
     "steel": "#A9C8E0", "pill": "#E8F2FA", "copper": "#D9601A", "cream": "#FFF8F0"}

SCRIPT = "Zimowe smaki tygodnia"
BG = "background: radial-gradient(ellipse 88% 62% at 50% 42%, #2A5F8C 0%, #143A5E 46%, #07182A 100%);"
SEAL_GRAD = "radial-gradient(circle at 35% 30%, #FFAE5C 0%, #E8701C 46%, #A9400A 100%)"
CARD = "rgba(7, 24, 42, 0.62)"


def _color_map():
    return [
        # teksty
        ("#1F1714", C["ice2"]), ("#381A22", C["ice2"]), ("#2D1A16", C["ice2"]),
        ("#8C624E", C["steel"]), ("#4A2818", C["ice2"]),
        # pigułki / obwódki
        ("#4A1525", C["navy2"]), ("#E6A26B", C["ice"]),
        # różowe napisy / etykiety -> lód
        ("#C2185B", C["ice2"]), ("#9C005B", C["steel"]),
        # pierścienie wokół zdjęć -> lód
        ("rgba(230, 200, 170, 0.75)", "rgba(207, 227, 243, 0.95)"), ("rgba(230, 200, 170, 0.85)", "rgba(207, 227, 243, 0.95)"),
        ("rgba(230, 200, 170, 0.65)", "rgba(207, 227, 243, 0.9)"), ("rgba(230, 200, 170, 0.8)", "rgba(207, 227, 243, 0.95)"),
        # jasne wiersze-karty (A6 / stories zbiorcze) -> przydymione tło
        ("rgba(255, 255, 255, 0.85)", CARD), ("rgba(255, 255, 255, 0.88)", CARD),
        # cienie brązowe -> granatowo-czarne (na ciemnym tle)
        ("rgba(70, 35, 20,", "rgba(2, 10, 20,"), ("rgba(74, 21, 37,", "rgba(2, 10, 20,"),
    ]


def _svg_url(svg):
    return "url(\"data:image/svg+xml," + svg.replace("#", "%23").replace('"', "'").replace("<", "%3C").replace(">", "%3E") + "\")"


# czapa śniegu leżąca na okrągłej cenówce: koło r=100 o środku (100,100), viewBox z zapasem nad kołem
SNOWCAP = _svg_url(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-10 -16 220 220">'
    '<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/>'
    '<stop offset=".7" stop-color="#F4FAFF"/><stop offset="1" stop-color="#C7DDEF"/></linearGradient></defs>'
    '<path d="M17,45 C20,22 46,-3 74,-8 C90,-14 112,-13 128,-7 C156,-2 180,22 183,45 '
    'C181,55 170,56 164,47 C158,39 149,40 145,49 C141,58 129,59 124,49 C119,40 109,40 105,49 '
    'C100,59 87,60 82,50 C77,41 67,41 63,49 C58,58 46,58 42,49 C37,40 28,43 26,50 C23,56 16,54 17,45 Z" '
    'fill="url(#g)" stroke="rgba(120,160,195,.55)" stroke-width="1.2"/>'
    '<path d="M44,16 C60,2 84,-4 104,-4" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".9"/>'
    '</svg>')

# zaspa śniegu na "parapecie" – dolna krawędź zdjęcia w łuku
SNOWDRIFT = _svg_url(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 80" preserveAspectRatio="none">'
    '<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/>'
    '<stop offset="1" stop-color="#D3E5F4"/></linearGradient></defs>'
    '<path d="M0,80 V40 C50,24 110,16 180,27 C250,38 300,50 375,38 C450,24 520,8 610,21 C690,33 745,47 825,37 '
    'C890,28 950,22 1000,35 V80 Z" fill="rgba(20,50,80,.28)" transform="translate(0 -5)"/>'
    '<path d="M0,80 V40 C50,24 110,16 180,27 C250,38 300,50 375,38 C450,24 520,8 610,21 C690,33 745,47 825,37 '
    'C890,28 950,22 1000,35 V80 Z" fill="url(#g)"/></svg>')

RING = ("radial-gradient(circle closest-side, rgba(255,255,255,0) 92.6%, rgba(255,255,255,.5) 93.6%, "
        "rgba(255,255,255,.5) 95%, rgba(255,255,255,0) 96%)")


def _extra_css(landscape):
    hi = "radial-gradient(circle at 30% 26%, rgba(255,255,255,.34) 0%, rgba(255,255,255,0) 26%)"
    css = f"""
.promo-banner {{ font-size:62px !important; line-height:1.05 !important; }}
.headline {{ font-size:84px !important; line-height:1.05 !important; }}
.promo-banner, .headline, .zima-script {{ font-family:'Great Vibes', cursive !important; font-weight:400 !important;
  color:{C['ice2']} !important; text-transform:none !important; letter-spacing:0 !important;
  text-shadow:0 2px 14px rgba(3,14,28,.5); }}
.zima-script {{ font-size:50px; line-height:1; margin-top:10px; position:relative; z-index:10; white-space:nowrap;
  display:flex; align-items:center; gap:18px; }}
.zima-script::before, .zima-script::after {{ content:''; width:74px; height:2px; border-radius:2px;
  background:linear-gradient(90deg, rgba(207,227,243,0), {C['ice']}); }}
.zima-script::after {{ transform:scaleX(-1); }}
.zima-script + .hero-title-wrap {{ margin-top:2px !important; }}
.hero-title, .s-title, .logo-title {{ text-shadow:0 2px 16px rgba(3,14,28,.45); }}

/* zdjęcie w łuku z podwójną lodową ramką */
.food-card {{ border-radius:50% 50% 26px 26px / 30% 30% 26px 26px !important;
  box-shadow:0 26px 60px rgba(2,10,20,.5), 0 0 0 3px {C['ice2']}, 0 0 0 9px rgba(207,227,243,0), 0 0 0 10.5px rgba(207,227,243,.5) !important; }}
.food-card::after {{ content:''; position:absolute; left:0; right:0; bottom:-1px; height:6.4%;
  background:{SNOWDRIFT} center / 100% 100% no-repeat; pointer-events:none; }}
.food-wrap {{ margin-top:22px !important; margin-bottom:22px !important; }}
.s-img-wrap {{ border-radius:165px 165px 20px 20px !important;
  box-shadow:0 14px 34px rgba(2,10,20,.45), 0 0 0 2.5px {C['ice2']}, 0 0 0 7px rgba(207,227,243,0), 0 0 0 8.2px rgba(207,227,243,.45) !important; }}

/* cenówka = ciepły miedziany krążek z czapą śniegu */
.price-seal, .card-seal, .item-seal, .story-seal {{
  background:{hi}, {RING}, {SEAL_GRAD} !important; border:4px solid #FFFFFF !important;
  box-shadow:0 20px 44px rgba(2,10,20,.55), inset 0 -14px 30px rgba(90,30,0,.22) !important; overflow:visible !important; }}
.item-seal, .story-seal {{ position:relative !important; }}
.price-seal::before, .card-seal::before, .item-seal::before, .story-seal::before {{ content:''; position:absolute;
  left:-7.3%; top:-10%; width:114.6%; height:114.6%; background:{SNOWCAP} center / 100% 100% no-repeat;
  filter:drop-shadow(0 4px 5px rgba(60,20,0,.28)); pointer-events:none; }}
.s-seal {{ border-color:#FFFFFF !important; box-shadow:0 8px 20px rgba(2,10,20,.5) !important; }}

/* data na lodowej wstążce z wciętymi końcami */
.date-pill, .top-pill {{ background:linear-gradient(180deg, #FFFFFF 0%, #E3EFF9 55%, #BDD5E9 100%) !important;
  color:#0B2742 !important; border-color:#FFFFFF !important; text-shadow:none !important;
  box-shadow:0 6px 18px rgba(2,10,20,.3) !important; }}
.footer-bar .date-pill, .bot-box .date-pill {{ border-radius:0 !important; border-width:2px 0 !important; padding-left:62px !important;
  padding-right:62px !important; box-shadow:none !important;
  clip-path:polygon(0 0, 100% 0, calc(100% - 20px) 50%, 100% 100%, 0 100%, 20px 50%); }}

.z-dot {{ position:absolute; border-radius:50%; background:#fff; z-index:-1; }}
.z-flake, .z-corner {{ position:absolute; z-index:-1; }}
.z-bokeh {{ position:absolute; border-radius:50%; z-index:-1;
  background: radial-gradient(circle, rgba(215,235,255,.85) 0%, rgba(160,205,245,.3) 45%, rgba(160,205,245,0) 70%); filter: blur(7px); }}
"""
    if landscape:        # cenówka stoi w lewej kolumnie pod nazwą (nie na zdjęciu) – czapa śniegu ma się trzymać krążka
        css += ".price-seal { position:relative !important; }\n"
    return css


def _flake_path(kind=0):
    """Płatek śniegu o promieniu 50 wokół (0,0): 6 ramion z gałązkami. Zwraca atrybut d ścieżki."""
    arm = {
        0: "M0,0 V-50 M0,-17 l-8,-8 M0,-17 l8,-8 M0,-30 l-12,-12 M0,-30 l12,-12 M0,-41 l-7,-7 M0,-41 l7,-7",
        1: "M0,-12 V-50 M0,-24 l-13,-9 M0,-24 l13,-9 M0,-38 l-9,-8 M0,-38 l9,-8 M-10.4,-6 L0,-12 L10.4,-6",
        2: "M0,0 V-46 M0,-26 l-10,-10 M0,-26 l10,-10 M-4,-46 l4,-6 l4,6 l-4,6 Z",
    }[kind]
    d = []
    for k in range(6):
        a = math.radians(60 * k)
        ca, sa = math.cos(a), math.sin(a)

        def rot(m):
            x, y = float(m.group(1)), float(m.group(2))
            return f"{x * ca - y * sa:.2f},{x * sa + y * ca:.2f}"

        seg = re.sub(r"V(-?[\d.]+)", r"L0,\1", arm)                # V -> L (żeby dało się obracać)
        seg = re.sub(r"(-?[\d.]+),(-?[\d.]+)", rot, seg)
        d.append(seg)
    return " ".join(d)


FLAKES = [_flake_path(k) for k in range(3)]


def _flake(x, y, size, op, kind=0, rot=0, sw=3.0, blur=0):
    f = f"filter:blur({blur:.1f}px);" if blur else ""
    return (f'<svg class="z-flake" viewBox="-56 -56 112 112" style="left:{x:.0f}px;top:{y:.0f}px;width:{size:.0f}px;'
            f'height:{size:.0f}px;opacity:{op};transform:rotate({rot}deg);{f}"><path d="{FLAKES[kind]}" fill="none" '
            f'stroke="{C["ice2"]}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/></svg>')


# duże płatki w rogach: (x środka, y środka, średnica, krycie, rodzaj, obrót) w jednostkach planszy 1080 px
LEFT = [(64, 70, 250, .34, 0, 8), (214, 44, 84, .5, 1, 20), (40, 236, 66, .42, 2, 0), (150, 190, 40, .5, 0, 15)]
RIGHT = [(52, 54, 150, .34, 1, 12), (150, 40, 54, .5, 2, 0), (30, 170, 44, .45, 0, 25)]
LEFT_SHORT = [(40, 34, 150, .3, 0, 8), (150, 26, 52, .45, 1, 20), (36, 138, 40, .4, 2, 0)]
RIGHT_SHORT = [(36, 30, 110, .3, 1, 12), (120, 24, 40, .45, 2, 0)]


def _corner(w, s, mirror, items):
    out = ""
    for cx, cy, d, op, kind, rot in items:
        x = (w / s - cx) if mirror else cx
        out += _flake((x - d / 2) * s, (cy - d / 2) * s, d * s, op, kind, rot, sw=2.2 if d > 120 else 3.2)
    return out


def decor(w, h, seed=41, scale=1.0, short=False, clear_left=False, left=True, right=True):
    rnd = random.Random(seed + w * 7 + h)
    u = min(w, h) / 1080.0          # skala względem 1080 px
    k = (w * h) / (1080 * 1350)
    portrait = w <= h

    def busy(x, y):                 # miejsca z drobnym tekstem – tam nic nie sypiemy
        if portrait:
            return y > 0.855 * h
        return (clear_left and x < 0.5 * w and y > 0.62 * h) or (not clear_left and y > 0.8 * h)

    out = []
    # śnieg – drobne kropki, większe lekko rozmyte (bliżej obiektywu)
    for _ in range(int(150 * k)):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        if busy(x, y):
            continue
        s = rnd.choice([2, 3, 3, 4, 5, 6, 8, 10]) * u
        op = rnd.uniform(0.3, 0.8) if s < 6 * u else rnd.uniform(0.16, 0.42)
        blur = f"filter:blur({(1.5 if s < 9 * u else 2.6) * u:.1f}px);" if s >= 6 * u else ""
        out.append(f'<i class="z-dot" style="left:{x:.0f}px;top:{y:.0f}px;width:{s:.1f}px;height:{s:.1f}px;opacity:{op:.2f};{blur}"></i>')
    # małe płatki śniegu
    for _ in range(int(18 * k) + 5):
        x, y = rnd.uniform(0, w - 40 * u), rnd.uniform(0.12 * h, h - 40 * u)
        if busy(x, y) or (portrait and y < 0.2 * h and 0.16 * w < x < 0.84 * w):
            continue                    # nie pod nagłówkiem / nazwą produktu ani pod stopką
        if clear_left and 0.02 * w < x < 0.5 * w:
            continue                    # poziome plansze produktu: lewa kolumna to tekst (logo, nazwa, cena, stopka)
        if not portrait and not clear_left and 0.08 * h < y < 0.26 * h:
            continue                    # pozioma plansza zbiorcza: nie pod tytułami kart
        out.append(_flake(x, y, rnd.uniform(18, 44) * u, round(rnd.uniform(0.25, 0.6), 2), rnd.choice([0, 1, 2]),
                          rnd.choice([0, 15, 30]), sw=4.2))
    # zimne bokeh
    for _ in range(6):
        s = rnd.uniform(60, 150) * u
        out.append(f'<i class="z-bokeh" style="left:{rnd.uniform(0, w - s):.0f}px;top:{rnd.uniform(0, h - s):.0f}px;'
                   f'width:{s:.0f}px;height:{s:.0f}px;opacity:{rnd.uniform(0.16, 0.36):.2f}"></i>')
    # duże płatki w górnych rogach
    s = u * scale
    if left:
        out.append(_corner(w, s, False, LEFT_SHORT if short else LEFT))
    if right:
        out.append(_corner(w, s, True, RIGHT_SHORT if short else RIGHT))
    return "".join(out)


def apply(html, w, h):
    scale, short, clear_left, left, extra = 1.0, False, False, True, ""
    landscape = w > h and "cards-grid" not in html
    if "cards-grid" in html:            # plansze zbiorcze – tytuły kart blisko górnych rogów
        short = True
    elif w > h:                         # poziome plansze produktu (TV, FB link): logo stoi w lewym górnym rogu
        scale, short, clear_left, left = 0.9, True, True, False
    elif h >= 1.7 * w:                  # stories – dłuższa nazwa produktu
        extra = ".hero-title { font-size:64px !important; }"
    for a, b in _color_map():
        html = html.replace(a, b)
    html = html.replace("Zapraszamy na wyjątkowe smaki!", SCRIPT)
    if w <= h and '<div class="hero-title-wrap">' in html and 'class="headline"' not in html:
        html = html.replace('<div class="hero-title-wrap">',
                            f'<div class="zima-script">{SCRIPT}</div>\n  <div class="hero-title-wrap">', 1)
    html = html.replace("<style>", '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Great+Vibes'
                                   '&display=swap"><style>', 1)
    html = html.replace("</style>", _extra_css(landscape) + "\n" + extra + "\n</style>", 1)
    i = html.find("<body")
    j = html.find(">", i) + 1
    return html[:j] + "\n" + decor(w, h, scale=scale, short=short, clear_left=clear_left, left=left) + html[j:]
