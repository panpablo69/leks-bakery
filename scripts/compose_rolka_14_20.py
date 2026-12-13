"""Rolka "Za oknem zima" (promocja 14-20.12.2026) – kadry 9:16 z prawdziwych zdjęć + dekor planszy końcowej.

Dwa rodzaje kadrów (1242x2208, zapas 15% na powolny najazd bez utraty ostrości):
- ext():   całe zdjęcie 3:4 na szerokość kadru, u góry i u dołu dociągnięte rozmyte tło (te pasy leżą pod
           interfejsem aplikacji, więc nic w nich nie ginie),
- cover(): zbliżenie – wycinek 9:16 wokół wskazanego punktu.
Wyniki: marketing_st_klemens/promocja_14_20_grudnia_2026/06_ROLKA_INSTAGRAM/kadry/*.jpg + fir_L.svg / fir_R.svg.
"""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
import compose_14_20 as k   # noqa: E402  (ustawia ścieżki c.RAW / c.OUT, WARM, extend_blat)
import xmas_theme2          # noqa: E402

c, np, cv2, Image = k.c, k.c.np, k.c.cv2, k.c.Image
OUT = os.path.join(k.BASE, "06_ROLKA_INSTAGRAM", "kadry")
W, H = 1242, 2208
Z = "klemensfotki_2026-12-13/"


def _save(name, img, sharp):
    img = c.sharpen(cv2.resize(img, (W, H), interpolation=cv2.INTER_AREA if img.shape[1] >= W else cv2.INTER_LANCZOS4), sharp)
    Image.fromarray(img.clip(0, 255).astype(np.uint8)).save(os.path.join(OUT, name + ".jpg"), quality=90)


def ext(name, img, top=0.139, sharp=0.25):
    """Zdjęcie 3:4 -> 9:16: brakujące 1/3 wysokości dokładamy jako rozmyte tło (top = część u góry, reszta u dołu)."""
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


WARM_IN = dict(wb=False, extra=(0.99, 1.0, 1.02), contrast=1.04, sat=0.98, glow=0.08, vignette=0.14)   # wnętrze – już ciepłe
COLD = dict(wb=False, extra=(0.97, 1.0, 1.05), contrast=1.05, sat=0.96, glow=0.04, vignette=0.10)     # hook – zimne światło okna

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    L = lambda f: c.load(Z + f)  # noqa: E731
    # 1. hook: trójkąty przy oknie, za szybą śnieg (zostaje chłodne, żeby cięcie na ciepłe wnętrze było kontrastem)
    ext("s1_okno", c.warm(L("0a78b33f-57e7-4737-8cd4-e0befc92d896.jpeg"), **COLD))
    # 2. to samo ułożenie z bliska w ciepłym świetle wnętrza
    cover("s2_cieplo", c.warm(L("44e4fb1a-03b0-421f-849b-e32aa7ada761.jpeg"), **WARM_IN), 0.45, 0.50, zoom=1.0)
    # 3. trójkąt z wiśnią: trzy szybkie ujęcia pod różnymi kątami (kolejność w rolce: a, c, b) + ujęcie, na którym wchodzi cena
    ext("s3_a", c.warm(L("49e61aa1-9560-408a-a053-c8ae71cd060d.jpeg"), **k.WARM))
    ext("s3_b", c.warm(L("759e430e-5e31-4090-92b5-4fdd33fb019f.jpeg"), **WARM_IN))
    ext("s3_c", c.warm(L("ce42c15b-280a-4eaa-ac92-69d39cfb92e0.jpeg"), **k.WARM))
    ext("s3_d", c.warm(L("8d5d08ab-12ef-46fa-b712-930411e0955f.jpeg"), **WARM_IN))
    # 4. bułka z guacamole: przy oknie + zbliżenie przekroju (jajko, rzodkiewka, szczypiorek, guacamole)
    ext("s4_a", c.warm(L("7cf8691d-fac0-4e54-8143-62740d3a460f.jpeg"), **k.WARM))
    cover("s4_b", c.warm(L("9042850b-4be4-40ca-8b6c-9771ed99bdbe.jpeg"), **WARM_IN), 0.49, 0.50, zoom=1.30)
    # 5. tiramisu: całe ciasto + kawałek (kadr przesunięty w prawo – po lewej w tle siedzi klientka)
    ext("s5_a", c.warm(c.load("tiramisu_cale_IMG_3074_ORYGINAL.jpeg"), wb=False, extra=(1.03, 1.0, 0.95),
                       contrast=1.05, sat=1.06, glow=0.10, vignette=0.14))
    cover("s5_b", c.warm(c.load("tiramisu_kawalek_IMG_3083_ORYGINAL.jpeg"), **k.WARM), 0.62, 0.50, zoom=1.0)

    # dekor planszy końcowej – te same gałązki świerku co na plakatach tygodnia (xmas_theme2)
    xmas_theme2.set_variant("zielen")
    for fn, mirror, seed, hang in (("fir_L.svg", False, 3, True), ("fir_R.svg", True, 8, False)):
        svg = xmas_theme2._fir_corner(1080, 1.0, mirror, seed, hang=hang)
        svg = svg.replace('class="x-fir"', 'xmlns="http://www.w3.org/2000/svg"', 1)
        with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f:
            f.write(svg)
    print("ok")
