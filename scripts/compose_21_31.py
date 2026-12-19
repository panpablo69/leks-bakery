"""Promo 21-31.12.2026 – kadry produktowe z PRAWDZIWYCH zdjęć (WhatsApp 18-19.12).

- croissant z mascarpone i owocami: deska na stoliku, naturalne bokeh -> tylko kadr + ciepły grading,
- latte pumpkin spice: zdjęcie z kawiarni (szklanka na stoliku, okna w tle) -> tylko kadr + lekki grading,
- sałatka grecka: zdjęcie z OTWARTYMI miseczkami (prośba Pawła 19.12); tło poprawione – ściana i krzesła nad
  krawędzią stolika zastąpione rozmytym blatem, cieplejsze drewno.
Wyniki: 00_ZDJECIA_PRODUKTOW/{croissant,latte,salatka}{_kw,_pion}.jpg
"""
import os, sys
import numpy as np, cv2
from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
import compose_07_13 as c            # noqa: E402  (load / crop / save / warm / sharpen)
import compose_14_20 as k            # noqa: E402  (extend_blat)
from compose_30_06_naturalne import inpaint_fill, lens_blur  # noqa: E402

BASE = r"C:\Users\pawel\Downloads\Projekty Antigravity\Projekty\leks-bakery\marketing_st_klemens\promocja_21_31_grudnia_2026"
c.OUT = os.path.join(BASE, "00_ZDJECIA_PRODUKTOW")
c.RAW = os.path.join(BASE, "zdjecia_zrodlowe")
DBG = sys.argv[1] if len(sys.argv) > 1 else None

WARM = dict(wb=False, extra=(1.05, 1.0, 0.93), contrast=1.05, sat=1.08, glow=0.12, vignette=0.18)


def poly_mask(shape, pts, s=1.0):
    m = np.zeros(shape[:2], np.uint8)
    cv2.fillPoly(m, [np.array([(int(x * s), int(y * s)) for x, y in pts], np.int32)], 1)
    return m


def save_pion(name, img, cx, cy, zoom=1.0, sharp=0.3):
    kk = c.crop(img, cx, cy, "pion", zoom)
    kk = cv2.resize(kk, c.PION, interpolation=cv2.INTER_LANCZOS4 if kk.shape[0] < c.PION[1] else cv2.INTER_AREA)
    kk = c.sharpen(kk, sharp)
    Image.fromarray(kk.clip(0, 255).astype(np.uint8)).save(os.path.join(c.OUT, f"{name}_pion.jpg"), quality=94)


def save_kw(name, img, cx, cy, zoom=1.0, sharp=0.3):
    kk = c.crop(img, cx, cy, "sq", zoom)
    kk = cv2.resize(kk, (c.SQ, c.SQ), interpolation=cv2.INTER_LANCZOS4 if kk.shape[0] < c.SQ else cv2.INTER_AREA)
    kk = c.sharpen(kk, sharp)
    Image.fromarray(kk.clip(0, 255).astype(np.uint8)).save(os.path.join(c.OUT, f"{name}_kw.jpg"), quality=94)


def dbg(name, img):
    if DBG:
        Image.fromarray(img.clip(0, 255).astype(np.uint8)).save(os.path.join(DBG, name), quality=88)


# ---------------------------------------------------------------- LATTE PUMPKIN SPICE
def latte():
    """Zdjęcie z kawiarni bez retuszu tła. Próba usunięcia bukietu w słoiku (inpaint okien + klonowanie słojów blatu)
    zostawiała widoczną plamę, a zasada marki to prawdziwe tło kawiarni – zostaje więc oryginał: kadr + lekki grading."""
    g = c.warm(c.load("latte_pumpkin_kawiarnia_2026-12-19_10.55.01.jpeg"), wb=False, extra=(1.03, 1.0, 0.96),
               contrast=1.04, sat=1.04, glow=0.10, vignette=0.20)
    save_kw("latte", g, 0.5, 0.597, zoom=1.0)             # cała szerokość: szklanka z lewej, bukiet z prawej (pod bombką)
    save_pion("latte", g, 0.34, 0.60, zoom=1.36)          # wąski kadr na samą szklankę


# ---------------------------------------------------------------- SAŁATKA GRECKA
def salatka_tlo():
    """Zdjęcie z otwartymi miseczkami po poprawie tła (1920x2560, po gradingu) – używa go też rolka."""
    full = c.load("salatka_otwarte_A_2026-12-19_16.16.35.jpeg")               # 3840x5120
    img = cv2.resize(full, (1920, 2560), interpolation=cv2.INTER_AREA)
    s = 1.6                                                                   # punkty w skali 1200x1600
    # wszystko nad tylną krawędzią stolika: ściana, zielone krzesło (lewy róg), pomarańczowe krzesło (prawa)
    edge = [(0, 52), (230, 50), (330, 62), (430, 86), (520, 112), (620, 146), (720, 186), (820, 232), (900, 272),
            (980, 316), (1100, 396), (1200, 478)]
    notbl = poly_mask(img.shape, [(0, 0)] + edge + [(1200, 0)], s)
    out = inpaint_fill(img, notbl, scale=0.125, grow=0.006)
    # rozmycie rośnie ku górze kadru (głębia ostrości), pełne w dosztukowanym obszarze
    d = cv2.distanceTransform((1 - cv2.dilate(notbl, np.ones((25, 25), np.uint8))).astype(np.uint8), cv2.DIST_L2, 5)
    bm = np.clip(1 - d / (150 * s), 0, 1) ** 1.3
    out = lens_blur(out, bm, 22)
    dbg("salatka_fill.jpg", out)
    return c.warm(out, wb=False, extra=(1.06, 1.0, 0.90), contrast=1.06, sat=1.12, glow=0.10, vignette=0.22)


def salatka():
    g, s = salatka_tlo(), 1.6
    save_kw("salatka", g, 0.455, 0.555, zoom=1.06)
    e = k.extend_blat(g, 0, int(150 * s), strip=60)
    save_pion("salatka", e, 0.43, 0.5, zoom=1.0)


# ---------------------------------------------------------------- CROISSANT
def croissant():
    t = c.warm(c.load("croissant_1_2026-12-18_20.51.54.jpeg"), **WARM)
    save_kw("croissant", t, 0.44, 0.58, zoom=1.12)
    save_pion("croissant", t, 0.43, 0.55, zoom=1.0)


if __name__ == "__main__":
    os.makedirs(c.OUT, exist_ok=True)
    croissant()
    latte()
    salatka()
    print("ok")
