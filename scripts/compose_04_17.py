"""Promo 04-17.01.2027 – kadry produktowe z PRAWDZIWYCH zdjęć (WhatsApp 31.12 tortilla + matcha mango, 18.12 croissant).

- tortilla z mozzarellą: w tle lady stały świąteczne ozdoby (czerwony dzwonek, bombka, kolorowe słomki); styl jest już
  zimowy, nie świąteczny -> tło nad deską odbarwione, przyciemnione i rozmyte; tortille i deska bez zmian,
- matcha mango: zdjęcie przy ladzie (bez cudzych szyldów w tle) -> kadr + lekki grading, dwa paprochy z blatu usunięte,
- croissant z mascarpone i owocami: to samo zdjęcie co w promocji 21-31.12 -> kadr + ciepły grading.
Wyniki: 00_ZDJECIA_PRODUKTOW/{tortilla,matcha,croissant}{_kw,_pion}.jpg
Uruchamianie: python scripts/compose_04_17.py   (systemowy Python 3.13: cv2, rembg)
"""
import os, sys
import numpy as np, cv2
from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
import compose_07_13 as c            # noqa: E402  (load / crop / save / warm / sharpen)

BASE = r"C:\Users\pawel\Downloads\Projekty Antigravity\Projekty\leks-bakery\marketing_st_klemens\promocja_04_17_stycznia_2027"
c.OUT = os.path.join(BASE, "00_ZDJECIA_PRODUKTOW")
c.RAW = os.path.join(BASE, "zdjecia_zrodlowe")
DBG = sys.argv[1] if len(sys.argv) > 1 else None

TORTILLA = "tortilla_1_2026-12-31_10.18.01.jpeg"
MATCHA_LADA = "matcha_mango_1_lada_2026-12-31_10.22.32.jpeg"
MATCHA_OKNO = "matcha_mango_2_okno_2026-12-31_10.22.33.jpeg"
MATCHA_ZBL = "matcha_mango_3_zblizenie_2026-12-31_10.22.34.jpeg"
CROISSANT = "croissant_1_2026-12-18_20.51.54.jpeg"

WARM = dict(wb=False, extra=(1.05, 1.0, 0.93), contrast=1.05, sat=1.08, glow=0.12, vignette=0.18)      # croissant (jak 21-31.12)
TORT = dict(wb=False, extra=(1.03, 1.0, 0.96), contrast=1.05, sat=1.08, glow=0.10, vignette=0.18)
MATCHA = dict(wb=False, extra=(1.02, 1.0, 0.98), contrast=1.04, sat=1.06, glow=0.08, vignette=0.18)


def dbg(name, img):
    if DBG:
        Image.fromarray(img.clip(0, 255).astype(np.uint8)).save(os.path.join(DBG, name), quality=88)


def fg_mask(img, name):
    """Maska produktu z rembg, zapisywana obok oryginałów (zdjecia_zrodlowe/ jest poza repozytorium)."""
    p = os.path.join(c.RAW, name + "_maska_rembg.png")
    if not os.path.exists(p):
        from rembg import remove
        remove(Image.fromarray(img.clip(0, 255).astype(np.uint8))).split()[3].save(p)
    return (np.array(Image.open(p)) > 100).astype(np.uint8)


def tortilla_tlo():
    """Całe zdjęcie tortilli (900x1600) z neutralnym tłem zamiast świątecznych ozdób – używa go też rolka."""
    img = c.load(TORTILLA)
    H, W = img.shape[:2]
    fg = cv2.dilate(fg_mask(img, "tortilla_1"), np.ones((9, 9), np.uint8))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # tło = wszystko poza produktem nad deską; granica 34,5% wysokości, po prawej (szklana lada z odbiciem słomek) do 52%
    edge = (0.345 + 0.175 * np.clip((xx / W - 0.55) / 0.45, 0, 1)) * H
    region = np.clip((edge - yy) / (0.05 * H), 0, 1) * (1 - fg)
    region = cv2.GaussianBlur(region, (0, 0), 5)[..., None]
    gray = img.mean(-1, keepdims=True)
    neutral = (img * 0.10 + gray * 0.90) * np.array((0.80, 0.80, 0.86), np.float32) * 0.78 + 6
    # rozmycie liczone tylko z pikseli tła (bez jasnych tortilli), żeby wokół produktu nie było poświaty
    bgw = (1 - cv2.dilate(fg, np.ones((15, 15), np.uint8))).astype(np.float32)[..., None]
    neutral = cv2.GaussianBlur(neutral * bgw, (0, 0), 14) / np.maximum(cv2.GaussianBlur(bgw, (0, 0), 14)[..., None], 0.02)
    out = img * (1 - region) + neutral * region
    dbg("tortilla_tlo.jpg", out)
    return c.warm(out, **TORT)


def extend_lr(img, px):
    """Dokłada po bokach rozmyte tło (powielona skrajna kolumna), żeby kwadratowy kadr miał margines wokół produktu."""
    ext = cv2.copyMakeBorder(img, 0, 0, px, px, cv2.BORDER_REPLICATE)
    bl = cv2.GaussianBlur(ext, (0, 0), 9)
    a = np.zeros(ext.shape[1], np.float32)
    a[px:-px] = 1
    a = cv2.GaussianBlur(a[None, :], (0, 0), 6)[0][None, :, None]
    return ext * a + bl * (1 - a)


def retusz(img, spots, r=20):
    """Usuwa drobne paprochy z blatu (inpaint małych kółek)."""
    m = np.zeros(img.shape[:2], np.uint8)
    for x, y in spots:
        cv2.circle(m, (x, y), r, 255, -1)
    return cv2.inpaint(img.clip(0, 255).astype(np.uint8), m, 5, cv2.INPAINT_TELEA).astype(np.float32)


def matcha_lada():
    return c.warm(retusz(c.load(MATCHA_LADA), [(404, 1180), (238, 1306)]), **MATCHA)


def _save(name, img, size, sharp=0.3):
    img = cv2.resize(img, size, interpolation=cv2.INTER_LANCZOS4 if img.shape[0] < size[1] else cv2.INTER_AREA)
    Image.fromarray(c.sharpen(img, sharp).clip(0, 255).astype(np.uint8)).save(os.path.join(c.OUT, name + ".jpg"), quality=94)


def tortilla():
    w = tortilla_tlo()
    _save("tortilla_pion", c.crop(w, 0.5, 0.44, "pion"), c.PION)
    # kwadrat z marginesem: tortille niżej w kadrze, cenówka trafia w ciemne tło nad nimi
    _save("tortilla_kw", c.crop(extend_lr(w, 55), 0.5, 0.385, "sq"), (c.SQ, c.SQ))


def matcha():
    c.save("matcha", matcha_lada(), 0.5, 0.53, zoom_sq=1.08, zoom_pion=1.0)


def croissant():
    t = c.warm(c.load(CROISSANT), **WARM)
    _save("croissant_kw", c.crop(t, 0.44, 0.58, "sq", 1.12), (c.SQ, c.SQ))
    _save("croissant_pion", c.crop(t, 0.43, 0.55, "pion", 1.0), c.PION)


if __name__ == "__main__":
    os.makedirs(c.OUT, exist_ok=True)
    tortilla()
    matcha()
    croissant()
    print("ok")
