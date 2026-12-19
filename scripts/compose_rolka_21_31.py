"""Rolka "Jak kończysz ten rok?" (promocja 21-31.12.2026) – kadry 9:16 z prawdziwych zdjęć + ozdoby planszy końcowej.

Dwa rodzaje kadrów (1242x2208, zapas 15% na powolny najazd bez utraty ostrości), jak w compose_rolka_14_20.py:
- ext():   całe zdjęcie 3:4 na szerokość kadru, u góry i u dołu dociągnięte rozmyte tło,
- cover(): zbliżenie – wycinek 9:16 wokół wskazanego punktu.
Wyniki: marketing_st_klemens/promocja_21_31_grudnia_2026/06_ROLKA_INSTAGRAM/kadry/*.jpg + orn_L.svg / orn_R.svg.
"""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
import compose_21_31 as m   # noqa: E402  (ustawia ścieżki c.RAW / c.OUT, WARM, salatka_tlo)
import xmas_theme3          # noqa: E402

c, k = m.c, m.k
np, cv2, Image = c.np, c.cv2, c.Image
OUT = os.path.join(m.BASE, "06_ROLKA_INSTAGRAM", "kadry")
W, H = 1242, 2208
ZC = "zip_croissant_2026-12-18/WhatsApp Image 2026-12-18 at "
ZS = "zip_salatka_2026-12-19/WhatsApp Image 2026-12-19 at "


def _save(name, img, sharp):
    img = c.sharpen(cv2.resize(img, (W, H), interpolation=cv2.INTER_AREA if img.shape[1] >= W else cv2.INTER_LANCZOS4), sharp)
    Image.fromarray(img.clip(0, 255).astype(np.uint8)).save(os.path.join(OUT, name + ".jpg"), quality=90)


def ext(name, img, top=0.139, sharp=0.25):
    h, w = img.shape[:2]
    extra = int(round(w * H / W)) - h
    t = int(round(top * h))
    _save(name, k.extend_blat(img, t, extra - t), sharp)


def cover(name, img, cx, cy, zoom=1.0, sharp=0.3):
    h, w = img.shape[:2]
    ch = h / zoom
    cw = ch * W / H
    x0 = int(np.clip(cx * w - cw / 2, 0, w - cw))
    y0 = int(np.clip(cy * h - ch / 2, 0, h - ch))
    _save(name, img[y0:y0 + int(ch), x0:x0 + int(cw)], sharp)


def half(img):
    return cv2.resize(img, (img.shape[1] // 2, img.shape[0] // 2), interpolation=cv2.INTER_AREA)


LATTE = dict(wb=False, extra=(1.03, 1.0, 0.96), contrast=1.04, sat=1.04, glow=0.10, vignette=0.14)
SAL = dict(wb=False, extra=(1.06, 1.0, 0.90), contrast=1.06, sat=1.12, glow=0.10, vignette=0.14)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    cr = lambda f: c.warm(c.load(ZC + f), **m.WARM)  # noqa: E731
    # 1. hook: croissanty na desce, w tle choinka i prezenty (najszersze ujęcie)
    ext("s1_hook", cr("20.52.26 (1).jpeg"))
    # 2. croissant: trzy ujęcia coraz bliżej (po 0,35 s) + najbliższe, na którym wchodzi cena
    ext("s2_a", cr("20.52.26.jpeg"))
    ext("s2_b", cr("20.52.27 (2).jpeg"))
    ext("s2_c", cr("20.52.27 (3).jpeg"))
    cover("s2_d", cr("20.52.27 (4).jpeg"), 0.47, 0.5, zoom=1.0)       # najbliższe ujęcie na cały kadr
    # 3. latte pumpkin spice: zbliżenie na bitą śmietanę z kruszonką + cała szklanka przy oknie
    la = c.warm(c.load("latte_pumpkin_kawiarnia_2026-12-19_10.55.01.jpeg"), **LATTE)
    cover("s3_a", la, 0.39, 0.43, zoom=1.55, sharp=0.45)
    ext("s3_b", la)
    # 4. sałatka grecka: miseczki pod pokrywkami (świąteczna gałązka) -> otwarte -> zbliżenie (zdjęcie z poprawionym tłem)
    ext("s4_a", c.warm(half(c.load("salatka_zamkniete_galazka_2026-12-19_14.12.38.jpeg")), **SAL))
    ext("s4_b", c.warm(half(c.load(ZS + "14.59.30.jpeg")), **SAL))
    g = m.salatka_tlo()
    cover("s4_c", k.extend_blat(g, int(0.12 * g.shape[0]), 4), 0.42, 0.5, zoom=1.0)

    # ozdoby planszy końcowej – te same co na plakatach (xmas_theme3: bombki i gwiazdki na złotych nitkach)
    xmas_theme3.set_variant("zielen")
    for fn, mirror, items, seed in (("orn_L.svg", False, xmas_theme3.LEFT, 3), ("orn_R.svg", True, xmas_theme3.RIGHT, 8)):
        svg = xmas_theme3._corner(1080, 1.0, mirror, items, seed)
        svg = svg.replace('class="x-orn"', 'xmlns="http://www.w3.org/2000/svg"', 1)
        with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f:
            f.write(svg)
    print("ok")
