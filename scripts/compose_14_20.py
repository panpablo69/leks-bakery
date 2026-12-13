"""Promo 14-20.12.2026 – kadry produktowe z PRAWDZIWYCH zdjęć (iPhone 12.12, na razie tylko ciasto tiramisu).

Zdjęcia mają naturalne tło z bokeh (stolik przy oknie / lada), więc bez wycinania: kadr kwadrat + pion
i ciepły grading (okno daje zimne, szare światło – ocieplamy bez auto-WB, żeby krem nie zżółkł).
Wyniki: 00_ZDJECIA_PRODUKTOW/{tiramisu,tiramisu_skos,tiramisu_cale}{_kw,_pion}.jpg
"""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
import compose_07_13 as c  # noqa: E402  (load / crop / save / warm – te same funkcje, inny folder)

BASE = r"C:\Users\pawel\Downloads\Projekty Antigravity\Projekty\leks-bakery\marketing_st_klemens\promocja_14_20_grudnia_2026"
c.OUT = os.path.join(BASE, "00_ZDJECIA_PRODUKTOW")
c.RAW = os.path.join(BASE, "zdjecia_zrodlowe")

WARM = dict(wb=False, extra=(1.05, 1.0, 0.93), contrast=1.05, sat=1.08, glow=0.12, vignette=0.18)

def extend_blat(img, top, bottom, strip=70, blur=0.045, feather=0.10):
    """Jak c.extend_tb, ale dół to rozciągnięty pasek samego blatu (ostatnie `strip` wierszy), a nie lustrzane
    odbicie – przy desce sięgającej prawie do krawędzi kadru odbicie dawało ciemną plamę pod zdjęciem."""
    np, cv2 = c.np, c.cv2
    H, W = img.shape[:2]
    ext = np.vstack([cv2.copyMakeBorder(img, top, 0, 0, 0, cv2.BORDER_REFLECT_101),
                     cv2.resize(img[H - strip:], (W, bottom), interpolation=cv2.INTER_LINEAR)])
    bl = cv2.GaussianBlur(ext, (0, 0), blur * W)
    a = np.zeros(ext.shape[0], np.float32)
    f = int(feather * H)
    a[top:top + H] = 1
    a[top:top + f] = np.linspace(0, 1, f)
    a[top + H - f:top + H] = np.linspace(1, 0, f)
    a = a[:, None, None]
    return ext * a + bl * (1 - a)


def pion_caly(name, img, top, bottom, sharp=0.3, blat=False):
    """Pion 1100x1980 z CAŁĄ szerokością zdjęcia: dokłada rozmyte tło u góry/dołu (c.extend_tb), żeby produkt
    nie był obcinany z boków na wąskich kartach plansz 3w1 i w stories. Nadpisuje {name}_pion.jpg."""
    e = extend_blat(img, top, bottom) if blat else c.extend_tb(img, top, bottom)
    k = c.crop(e, 0.5, 0.5, "pion")
    k = c.sharpen(c.cv2.resize(k, c.PION, interpolation=c.cv2.INTER_AREA), sharp)
    c.Image.fromarray(k.clip(0, 255).astype(c.np.uint8)).save(os.path.join(c.OUT, f"{name}_pion.jpg"), quality=94)


if __name__ == "__main__":
    os.makedirs(c.OUT, exist_ok=True)
    # A – kawałek na wprost (widać warstwy: krem, biszkopty nasączone kawą, kakao)
    c.save("tiramisu", c.warm(c.load("tiramisu_kawalek_IMG_3082_ORYGINAL.jpeg"), **WARM), 0.57, 0.555,
           zoom_sq=1.10, zoom_pion=1.05, sharp=0.25)
    # B – kawałek pod skosem
    c.save("tiramisu_skos", c.warm(c.load("tiramisu_kawalek_IMG_3079_ORYGINAL.jpeg"), **WARM), 0.50, 0.58,
           zoom_sq=1.04, zoom_pion=1.05, sharp=0.25)
    # C – całe ciasto na złotym podkładzie (wycięty kawałek z tyłu)
    c.save("tiramisu_cale", c.warm(c.load("tiramisu_cale_IMG_3074_ORYGINAL.jpeg"), wb=False, extra=(1.03, 1.0, 0.95),
                                   contrast=1.05, sat=1.06, glow=0.10, vignette=0.18), 0.50, 0.56,
           zoom_sq=1.0, zoom_pion=1.0, sharp=0.25)
    # --- 13.12: zdjęcia z klemensfotki.zip (WhatsApp 1200x1600, stolik przy oknie, śnieg za szybą) ---
    K = "klemensfotki_2026-12-13/"
    # Trójkąt z wiśnią A – deska na stoliku, w tle wnętrze kawiarni (ciepłe światło, już nasycone -> tylko lekki kontrast)
    t = c.warm(c.load(K + "44e4fb1a-03b0-421f-849b-e32aa7ada761.jpeg"), wb=False, extra=(0.99, 1.0, 1.02),
               contrast=1.04, sat=0.98, glow=0.08, vignette=0.16)
    c.save("trojkat", t, 0.45, 0.64, sharp=0.3)
    pion_caly("trojkat", t, 250, 310, blat=True)
    # Trójkąt B – to samo ułożenie na tle okna ze śniegiem (chłodne światło -> ocieplenie)
    t = c.warm(c.load(K + "ce42c15b-280a-4eaa-ac92-69d39cfb92e0.jpeg"), **WARM)
    c.save("trojkat_okno", t, 0.42, 0.62, sharp=0.3)
    pion_caly("trojkat_okno", t, 250, 310, blat=True)
    # Bułka z guacamole A – z jajkiem, rzodkiewką i szczypiorkiem (najbardziej kolorowa), okno w tle
    t = c.warm(c.load(K + "7cf8691d-fac0-4e54-8143-62740d3a460f.jpeg"), **WARM)
    c.save("bulka", t, 0.51, 0.63, sharp=0.3)
    pion_caly("bulka", t, 250, 310)
    # Bułka B – sama z jajkiem na guacamole (bez rzodkiewki i szczypiorku)
    t = c.warm(c.load(K + "b8ed9cea-a58d-43d6-af4b-d6dd2a156440.jpeg"), **WARM)
    c.save("bulka_jajko", t, 0.49, 0.64, sharp=0.3)
    pion_caly("bulka_jajko", t, 250, 310)
    print("ok")
