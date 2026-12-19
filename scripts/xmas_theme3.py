"""Świąteczny motyw v3 (promocja 21-31.12.2026) – ten sam klimat co xmas_theme2.py (zieleń świerku, złoto,
zdjęcie w łuku, cena na bombce), ale lekko odświeżony:
- zamiast pęków gałązek w rogach: krótkie gałązki przy samej górnej krawędzi, a z nich na złotych nitkach wisi
  cała rodzina ozdób (bombki bordowe, złote i perłowe ze wzorem, złote gwiazdki) – bombka z ceną jest największą z nich,
- KAŻDA okrągła cenówka jest bombką (złota zawieszka + oczko), także na planszach zbiorczych i ekranach poziomych,
  bombki mają cienki złoty pierścień przy brzegu,
- data na ZŁOTEJ wstążce (ciemnozielony napis) zamiast bordowej,
- dopisek odręczny: "Świąteczne smaki do końca roku" (promocja trwa 11 dni, nie tydzień).
Kolorystyki jak w v2: set_variant("zielen") / set_variant("bordo").

Użycie: xmas_theme3.set_variant(...); html = xmas_theme3.apply(html, width, height).
"""
import random
import re

import xmas_theme2 as t2

C = t2.C
SCRIPT = "Świąteczne smaki do końca roku"
BG = t2.BG
SEAL_GRAD = t2.SEAL_GRAD


def set_variant(name):
    global BG, SEAL_GRAD
    t2.set_variant(name)
    BG, SEAL_GRAD = t2.BG, t2.SEAL_GRAD


RING = ("radial-gradient(circle closest-side, rgba(241,217,154,0) 93.4%, rgba(241,217,154,.62) 94.4%, "
        "rgba(241,217,154,.62) 95.8%, rgba(241,217,154,0) 96.8%)")
CAP = "linear-gradient(90deg, #8A6420 0%, #FFF0BF 32%, #E9C46F 58%, #8A6420 100%)"


def _extra_css(landscape):
    V = t2.V
    hi = "radial-gradient(circle at 29% 23%, rgba(255,255,255,.42) 0%, rgba(255,255,255,0) 24%)"
    css = t2._extra_css() + f"""
/* --- v3: każda okrągła cenówka = bombka ze złotym pierścieniem --- */
.price-seal, .card-seal, .item-seal, .story-seal {{
  background: {hi}, {RING}, {V['seal']} !important; border-color:{C['gold2']} !important;
  box-shadow:0 20px 44px rgba(0,0,0,.5), inset 0 -14px 30px rgba(0,0,0,.22) !important; }}
.card-seal, .item-seal, .story-seal {{ overflow:visible !important; }}
.item-seal, .story-seal {{ position:relative !important; }}
.card-seal::before, .item-seal::before, .story-seal::before {{ content:''; position:absolute; left:50%; top:-10.5%; width:17%;
  height:10%; transform:translateX(-50%); background:{CAP}; border-radius:6px 6px 3px 3px; box-shadow:0 3px 6px rgba(0,0,0,.35); }}
.item-seal::after, .story-seal::after {{ content:''; position:absolute; left:50%; bottom:108.5%; width:9%; aspect-ratio:1;
  transform:translateX(-50%); border:2.5px solid {C['gold']}; border-radius:50%; }}
/* bombki na kartach plansz zbiorczych wiszą na nitce od górnej krawędzi zdjęcia */
.card-seal {{ top:13% !important; }}
.card-seal::after {{ content:''; position:absolute; left:50%; bottom:110%; width:3px; height:1200px; transform:translateX(-50%);
  background:linear-gradient(90deg, #B98F3C, #F1D99A, #B98F3C); }}

/* --- v3: data na złotej wstążce --- */
.date-pill, .top-pill {{ background:linear-gradient(180deg, #F8E7B0 0%, #DDB862 52%, #B98F3C 100%) !important;
  color:#0B2A20 !important; border-color:#FFF3CC !important; text-shadow:none !important;
  box-shadow:0 6px 18px rgba(0,0,0,.28) !important; }}
.footer-bar .date-pill, .bot-box .date-pill {{ box-shadow:none !important; }}
.x-orn {{ position:absolute; left:0; top:0; z-index:-1; }}
"""
    if landscape:        # cenówka stoi w lewej kolumnie pod nazwą: zawieszka + oczko zamiast długiej nitki
        css += f"""
.price-seal {{ position:relative !important; top:0 !important; right:0 !important; }}
.price-seal::after {{ left:50% !important; bottom:108.5% !important; width:9% !important; height:auto !important; aspect-ratio:1;
  background:none !important; border:3px solid {C['gold']}; border-radius:50%; }}
.seal-wrap, .price-box {{ padding-top:1.6% !important; }}
"""
    return css


def _star5(cx, cy, r, uid):
    import math
    pts = []
    for i in range(10):
        a = math.radians(-90 + i * 36)
        rr = r if i % 2 == 0 else r * 0.46
        pts.append(f"{cx + math.cos(a) * rr:.1f},{cy + math.sin(a) * rr:.1f}")
    return (f'<defs><linearGradient id="xs{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF6D2"/>'
            f'<stop offset=".5" stop-color="#E9C46F"/><stop offset="1" stop-color="#A9792B"/></linearGradient></defs>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 1.7:.1f}" fill="rgba(255,214,140,.16)"/>'
            f'<polygon points="{" ".join(pts)}" fill="url(#xs{uid})" stroke="#8A6420" stroke-width=".8" stroke-linejoin="round"/>')


def _bauble(x, y, r, kind, pattern, uid):
    grads = {"berry": ("#E0566B", "#8E1F33", "#4A0A16"), "gold": ("#FFF1C2", "#D9B25F", "#7A5517"),
             "green": ("#5FA584", "#1E5A43", "#0A2A1E"), "pearl": ("#FFFFFF", "#F1E6D0", "#B9A27C")}
    a, b, c = grads[kind]
    line = "#8A6420" if kind in ("pearl", "gold") else C["gold2"]
    deco = ""
    if pattern == "band":
        deco = (f'<path d="M{x - r},{y - r * .22:.1f} Q{x},{y + r * .06:.1f} {x + r},{y - r * .22:.1f}" fill="none" stroke="{line}" stroke-width="{r * .07:.1f}"/>'
                f'<path d="M{x - r},{y + r * .2:.1f} Q{x},{y + r * .5:.1f} {x + r},{y + r * .2:.1f}" fill="none" stroke="{line}" stroke-width="{r * .07:.1f}"/>'
                + "".join(f'<circle cx="{x + r * k:.1f}" cy="{y + r * (.15 - .12 * k * k):.1f}" r="{r * .075:.1f}" fill="{line}"/>'
                          for k in (-.66, -.33, 0, .33, .66)))
    elif pattern == "star":
        deco = f'<g transform="translate({x} {y + r * .08:.1f}) scale({r * .062:.3f})"><path d="{t2.SPARK}" fill="{line}"/></g>'
    elif pattern == "dots":
        deco = "".join(f'<circle cx="{x + r * dx:.1f}" cy="{y + r * dy:.1f}" r="{r * .07:.1f}" fill="{line}" opacity=".9"/>'
                       for dx, dy in ((-.45, .1), (0, .38), (.45, .1), (-.2, -.3), (.25, -.28), (0, .02)))
    return (f'<defs><radialGradient id="xb{uid}" cx="35%" cy="32%" r="75%"><stop offset="0" stop-color="{a}"/>'
            f'<stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></radialGradient>'
            f'<clipPath id="xc{uid}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath></defs>'
            f'<rect x="{x - r * .2:.1f}" y="{y - r * 1.27:.1f}" width="{r * .4:.1f}" height="{r * .34:.1f}" rx="2" fill="#E9C46F" stroke="#8A6420" stroke-width=".6"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#xb{uid})"/><g clip-path="url(#xc{uid})">{deco}</g>'
            f'<ellipse cx="{x - r * .36:.1f}" cy="{y - r * .42:.1f}" rx="{r * .22:.1f}" ry="{r * .12:.1f}" fill="#fff" opacity=".6" '
            f'transform="rotate(-35 {x - r * .36:.1f} {y - r * .42:.1f})"/>')


# (x, długość nitki, rodzaj, promień, wzór) – w jednostkach planszy 1080 px, liczone od lewego górnego rogu
LEFT = [(46, 96, "star", 21, None), (112, 58, "berry", 27, "star"), (178, 30, "pearl", 19, "band"), (236, 62, "gold", 14, None),
        (292, 22, "star", 12, None)]
RIGHT = [(44, 84, "gold", 22, "dots"), (104, 40, "star", 15, None)]
# plansze, na których tytuł stoi blisko górnych rogów albo jest mało miejsca – krótsze nitki
LEFT_SHORT = [(38, 40, "star", 16, None), (94, 20, "berry", 21, "star"), (150, 34, "pearl", 14, "band"), (196, 14, "gold", 11, None)]
RIGHT_SHORT = [(40, 30, "gold", 17, "dots"), (94, 12, "star", 12, None)]


def _corner(w, s, mirror, items, seed, fir=1.0):
    """Róg planszy: 2 krótkie gałązki świerku tuż przy górnej krawędzi + ozdoby na złotych nitkach."""
    rnd = random.Random(seed)
    vw = w / s
    hmax = max(ln + 2.6 * r for _, ln, _, r, _ in items) + 30
    span = max(x for x, *_ in items) + 90
    g = (f'<g transform="scale({fir})"><g transform="translate(-24 -12) rotate(4)">{t2._branch(span / fir, rnd)}</g>'
         f'<g transform="translate(-30 -26) rotate(13)">{t2._branch(span * .55 / fir, rnd)}</g></g>')
    orn = ""
    for i, (x, ln, kind, r, pat) in enumerate(items):
        uid = f"{seed}_{i}"
        orn += f'<line x1="{x}" y1="0" x2="{x}" y2="{ln}" stroke="{C["gold"]}" stroke-width="1.8"/>'
        if kind == "star":
            orn += _star5(x, ln + r * .9, r, uid)
        else:
            orn += _bauble(x, ln + r * 1.27, r, kind if not (kind == "berry" and t2.V["hang"] == "green") else "green", pat, uid)
    tf = f'transform="translate({vw:.1f} 0) scale(-1 1)"' if mirror else ""
    return (f'<svg class="x-orn" style="width:{w}px;height:{hmax * s:.0f}px" viewBox="0 0 {vw:.1f} {hmax:.0f}">'
            f'<g {tf}>{orn}{g}</g></svg>')


def decor(w, h, seed=31, scale=1.0, short=False, clear_left=False, right=True):
    base = t2.decor(w, h, seed=seed, fir=0, hang=False, clear_left=clear_left)        # śnieg, iskierki, bokeh

    def keep(m):                        # płatek śniegu między literami stopki wyglądał jak literówka ("21" -> "2'1")
        x, y = float(m.group(1)), float(m.group(2))
        if w <= h:
            return "" if y > 0.855 * h else m.group(0)
        return "" if (clear_left and x < 0.5 * w and y > 0.62 * h) or (not clear_left and y > 0.8 * h) else m.group(0)

    base = re.sub(r'<i class="x-dot" style="left:([\d.]+)px;top:([\d.]+)px;[^>]*></i>', keep, base)
    if w > h and not clear_left:        # pozioma plansza zbiorcza: iskierki nie pod tytułami kart ani pod stopką
        base = re.sub(r'<svg class="x-spark" viewBox="-10 -10 20 20" style="left:([\d.]+)px;top:([\d.]+)px;.*?</svg>',
                      lambda m: "" if (0.08 * h < float(m.group(2)) < 0.26 * h or float(m.group(2)) > 0.8 * h) else m.group(0), base)
    out = [base]
    s = min(w, h) / 1080.0 * scale
    fir = 0.6 if short else 1.0
    out.append(_corner(w, s, False, LEFT_SHORT if short else LEFT, 3, fir))
    if right:
        out.append(_corner(w, s, True, RIGHT_SHORT if short else RIGHT, 8, fir))
    return "".join(out)


def apply(html, w, h):
    scale, short, clear_left, extra = 1.0, False, False, ""
    landscape = w > h and "cards-grid" not in html
    if "cards-grid" in html:            # plansze zbiorcze – tytuły kart blisko górnych rogów
        scale, short = 1.0, True
    elif w > h:                         # poziome plansze produktu (TV, FB link): logo stoi w lewym górnym rogu
        scale, short, clear_left = 0.9, True, True
        if h <= 700:
            extra = f".left-col {{ padding-top:{int(0.105 * h)}px !important; }}"
    elif h >= 1.7 * w:                  # stories – dłuższa nazwa produktu wchodziła pod nitkę bombki-cenówki
        extra = ".hero-title { font-size:64px !important; }"
    for a, b in t2._color_map():
        html = html.replace(a, b)
    html = html.replace("Zapraszamy na wyjątkowe smaki!", SCRIPT)
    if w <= h and '<div class="hero-title-wrap">' in html and 'class="headline"' not in html:
        html = html.replace('<div class="hero-title-wrap">',
                            f'<div class="xmas-script">{SCRIPT}</div>\n  <div class="hero-title-wrap">', 1)
    html = html.replace("<style>", '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Great+Vibes'
                                   '&display=swap"><style>', 1)
    html = html.replace("</style>", _extra_css(landscape) + "\n" + extra + "\n</style>", 1)
    i = html.find("<body")
    j = html.find(">", i) + 1
    return html[:j] + "\n" + decor(w, h, scale=scale, short=short, clear_left=clear_left) + html[j:]
