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
    print("ok")
