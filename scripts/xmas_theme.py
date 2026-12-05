"""Świąteczny motyw (jak herbaty_zimowa_jesienna_grudzien_2026 i rolki grudniowe) nakładany na gotowe HTML-e promocji.

Użycie w skrypcie promocji: html = apply(html, width, height) tuż przed page.set_content.
- tło: ciemna zieleń świerku (radial), bokeh ciepłych światełek, płatki śniegu, wiszące bombki w górnych rogach,
- teksty: ciemne brązy -> krem / złoto, pigułki dat -> bordo ze złotą obwódką,
- cenówki: bordo ze złotym obramowaniem, zdjęcia w złotej ramce,
- "Zapraszamy na wyjątkowe smaki!" -> złoty napis odręczny "Świąteczne smaki tygodnia".
Dekoracje mają z-index:-1, więc zawsze leżą POD treścią (tło body przechodzi na canvas).
"""
import random

C = {"pine": "#0F3326", "pine2": "#174A38", "deep": "#08201A", "gold": "#D9B25F", "gold2": "#F1D99A",
     "berry": "#8E1F33", "berry2": "#5E1020", "cream": "#FBF3E4"}

BG = f"background: radial-gradient(ellipse 90% 70% at 30% 0%, #23604A 0%, {C['pine']} 48%, {C['deep']} 100%);"
SEAL_GRAD = f"radial-gradient(circle at 35% 30%, #C23A52 0%, {C['berry']} 45%, {C['berry2']} 100%)"

COLOR_MAP = [
    # teksty
    ("#1F1714", C["cream"]), ("#381A22", C["cream"]), ("#2D1A16", C["cream"]),
    ("#8C624E", C["gold"]), ("#4A2818", C["gold2"]),
    # pigułki / obwódki
    ("#4A1525", C["berry"]), ("#E6A26B", C["gold"]),
    # pomarańczowe cenówki plansz zbiorczych -> bordo
    ("#FF6F00", "#C23A52"), ("#E65100", C["berry"]), ("#BF360C", C["berry2"]),
    ("#FFF8F0", C["gold2"]),
    # różowe napisy / etykiety -> złoto
    ("#C2185B", C["gold2"]), ("#9C005B", C["gold"]),
    # pierścienie wokół zdjęć -> złoto
    ("rgba(230, 200, 170, 0.75)", "rgba(217, 178, 95, 0.95)"), ("rgba(230, 200, 170, 0.85)", "rgba(217, 178, 95, 0.95)"),
    ("rgba(230, 200, 170, 0.65)", "rgba(217, 178, 95, 0.9)"), ("rgba(230, 200, 170, 0.8)", "rgba(217, 178, 95, 0.95)"),
    # jasne wiersze-karty (A6 / stories zbiorcze) -> przydymiona zieleń
    ("rgba(255, 255, 255, 0.85)", "rgba(8, 32, 26, 0.62)"), ("rgba(255, 255, 255, 0.88)", "rgba(8, 32, 26, 0.62)"),
    # cienie brązowe -> czarne (na ciemnym tle)
    ("rgba(70, 35, 20,", "rgba(0, 0, 0,"), ("rgba(74, 21, 37,", "rgba(0, 0, 0,"),
]

EXTRA_CSS = f"""
.promo-banner {{ font-size:62px !important; line-height:1.05 !important; }}
.headline {{ font-size:84px !important; line-height:1.05 !important; }}
.promo-banner, .headline, .xmas-script {{ font-family:'Great Vibes', cursive !important; font-weight:400 !important;
  color:{C['gold2']} !important; text-transform:none !important; letter-spacing:0 !important;
  text-shadow:0 2px 12px rgba(0,0,0,.35); }}
.x-dot {{ position:absolute; border-radius:50%; background:#fff; z-index:-1; }}
.x-flake, .x-bauble {{ position:absolute; z-index:-1; }}
.x-bokeh {{ position:absolute; border-radius:50%; z-index:-1;
  background: radial-gradient(circle, rgba(255,214,140,.9) 0%, rgba(255,190,100,.35) 45%, rgba(255,190,100,0) 70%); filter: blur(6px); }}
"""


def _flake(size, op, x, y, rot):
    arms = "".join(
        f'<g transform="rotate({a} 50 50)"><line x1="50" y1="50" x2="50" y2="6"/>'
        f'<line x1="50" y1="22" x2="40" y2="12"/><line x1="50" y1="22" x2="60" y2="12"/>'
        f'<line x1="50" y1="34" x2="43" y2="27"/><line x1="50" y1="34" x2="57" y2="27"/></g>'
        for a in range(0, 360, 60))
    return (f'<svg class="x-flake" viewBox="0 0 100 100" style="left:{x}px;top:{y}px;width:{size}px;height:{size}px;'
            f'opacity:{op};transform:rotate({rot}deg)"><g stroke="#FFFFFF" stroke-width="4.5" stroke-linecap="round" fill="none">'
            f'{arms}</g><circle cx="50" cy="50" r="5" fill="#FFFFFF"/></svg>')


def _bauble(x, length, r, kind, uid):
    grads = {"berry": ("#E0566B", "#8E1F33", "#4A0A16"), "gold": ("#FFF1C2", "#D9B25F", "#7A5517"),
             "green": ("#5FA584", "#1E5A43", "#0A2A1E")}
    a, b, c = grads[kind]
    cy = length + r + 10
    return f'''<svg class="x-bauble" style="left:{x - r - 4:.0f}px;top:0;width:{2 * r + 8:.0f}px;height:{cy + r + 6:.0f}px" viewBox="{x - r - 4:.1f} 0 {2 * r + 8:.1f} {cy + r + 6:.1f}">
<defs><radialGradient id="xb{uid}" cx="35%" cy="32%" r="75%"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></radialGradient></defs>
<line x1="{x}" y1="0" x2="{x}" y2="{length}" stroke="{C['gold']}" stroke-width="{max(1.5, r * 0.06):.1f}" opacity=".85"/>
<rect x="{x - r * 0.22:.1f}" y="{length}" width="{r * 0.44:.1f}" height="{r * 0.3:.1f}" rx="2" fill="{C['gold']}"/>
<circle cx="{x}" cy="{cy}" r="{r}" fill="url(#xb{uid})"/>
<ellipse cx="{x - r * 0.35:.1f}" cy="{cy - r * 0.4:.1f}" rx="{r * 0.22:.1f}" ry="{r * 0.12:.1f}" fill="#fff" opacity=".55" transform="rotate(-35 {x - r * 0.35:.1f} {cy - r * 0.4:.1f})"/>
<path d="M{x - r * 0.92:.1f} {cy + r * 0.18:.1f} Q{x} {cy + r * 0.42:.1f} {x + r * 0.92:.1f} {cy + r * 0.18:.1f}" stroke="{C['gold2']}" stroke-width="{max(1.5, r * 0.05):.1f}" fill="none" opacity=".7"/>
</svg>'''


def decor(w, h, seed=11, bauble_scale=1.0, cluster=None):
    rnd = random.Random(seed + w * 7 + h)
    u = min(w, h) / 1080.0          # skala względem 1080 px
    out = []
    # śnieg – drobne kropki
    for _ in range(int(150 * (w * h) / (1080 * 1350))):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        s = rnd.choice([2, 3, 3, 4, 5, 6, 8]) * u
        op = rnd.uniform(0.25, 0.8) if s < 6 * u else rnd.uniform(0.15, 0.4)
        blur = f"filter:blur({1.5 * u:.1f}px);" if s >= 6 * u else ""
        out.append(f'<i class="x-dot" style="left:{x:.0f}px;top:{y:.0f}px;width:{s:.1f}px;height:{s:.1f}px;opacity:{op:.2f};{blur}"></i>')
    # płatki śniegu
    for _ in range(int(16 * (w * h) / (1080 * 1350)) + 6):
        x, y = rnd.uniform(0, w - 40 * u), rnd.uniform(0, h - 40 * u)
        out.append(_flake(rnd.uniform(18, 46) * u, round(rnd.uniform(0.14, 0.36), 2), int(x), int(y), rnd.randint(0, 59)))
    # bokeh światełek
    for _ in range(7):
        s = rnd.uniform(60, 150) * u
        out.append(f'<i class="x-bokeh" style="left:{rnd.uniform(0, w - s):.0f}px;top:{rnd.uniform(0, h - s):.0f}px;'
                   f'width:{s:.0f}px;height:{s:.0f}px;opacity:{rnd.uniform(0.25, 0.55):.2f}"></i>')
    # bombki w górnych rogach
    sets = [(0.035, 0.10, 24, "berry"), (0.075, 0.05, 17, "gold"), (0.115, 0.13, 13, "green")]
    uid = 0
    if cluster:                         # grupka bombek w wolnym miejscu (układy poziome: między tekstem a zdjęciem)
        for fx, fl, r, kind in cluster:
            out.append(_bauble(round(fx * w, 1), round(fl * h + 6 * u, 1), round(r * u * 1.15, 1), kind, f"c{uid}"))
            uid += 1
    for fx, fl, r, kind in (sets if bauble_scale > 0 else []):
        for side in (0, 1):
            x = (fx * w) if side == 0 else (w - fx * w)
            k = ["berry", "gold", "green"][(["berry", "gold", "green"].index(kind) + side) % 3]
            out.append(_bauble(round(x, 1), round(fl * min(h, 1350 * u) * bauble_scale + 6 * u, 1),
                               round(r * u * 1.15, 1), k, f"{uid}"))
            uid += 1
    return "".join(out)


def apply(html, w, h):
    # bombki tylko tam, gdzie górne rogi są wolne
    cluster = None
    if "cards-grid" in html:            # kwadrat / portret zbiorczy – tytuły kart blisko górnych rogów
        bs = 0.42
    elif w > h and "PROMOCJE TYGODNIA" not in html and "HITY TYGODNIA" not in html:
        bs = 0                          # TV / FB pojedyncze – logo w lewym górnym rogu
        # TV 16:9 i FB 1200x630: zdjęcie zaczyna się w ~49-50% szerokości
        cluster = [(0.355, 0.07, 22, "berry"), (0.400, 0.02, 16, "gold"), (0.445, 0.10, 13, "green")]
    else:
        bs = 1.0 if w <= h else 0.6
    for a, b in COLOR_MAP:
        html = html.replace(a, b)
    html = html.replace("Zapraszamy na wyjątkowe smaki!", "Świąteczne smaki tygodnia")
    html = html.replace("<style>", '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Great+Vibes'
                                   '&display=swap"><style>', 1)
    html = html.replace("</style>", EXTRA_CSS + "\n</style>", 1)
    i = html.find("<body")
    j = html.find(">", i) + 1
    return html[:j] + "\n" + decor(w, h, bauble_scale=bs, cluster=cluster) + html[j:]
