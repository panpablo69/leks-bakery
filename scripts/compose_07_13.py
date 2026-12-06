"""Promo 07-13.12.2026 – kadry produktowe z PRAWDZIWYCH zdjęć (WhatsApp 03.12 gofry, 05.12 tartaletka + smoothie).

Zdjęcia z telefonu mają już naturalne tło z bokeh, więc bez wycinania: kadr kwadrat + pion i wspólny ciepły
grading (jak compose_30_06_naturalne.grade) dla tartaletki i smoothie – gofry są już ciepłe (słońce), tylko kadr.
Wyniki: 00_ZDJECIA_PRODUKTOW/{tartaletka,tartaletka_maliny,smoothie,gofr_camembert,gofr_mozzarella}{_kw,_pion}.jpg
"""
import os, sys
import numpy as np, cv2
from PIL import Image, ImageOps

sys.path.insert(0, os.path.dirname(__file__))
from compose_30_06_naturalne import grade, sharpen  # noqa: E402

BASE = r"C:\Users\pawel\Downloads\Projekty Antigravity\Projekty\leks-bakery\marketing_st_klemens\promocja_07_13_grudnia_2026"
OUT = os.path.join(BASE, "00_ZDJECIA_PRODUKTOW")
RAW = os.path.join(BASE, "zdjecia_zrodlowe")
SQ = 1960
PION = (1100, 1980)


def load(name):
    return np.array(ImageOps.exif_transpose(Image.open(os.path.join(RAW, name))).convert("RGB")).astype(np.float32)


def crop(img, cx, cy, kind, zoom=1.0):
    """cx, cy – środek produktu (0..1). kind 'sq' albo 'pion'. zoom>1 = ciaśniej."""
    H, W = img.shape[:2]
    ar = 1.0 if kind == "sq" else PION[0] / PION[1]
    h = min(H, W / ar) / zoom
    w = h * ar
    x0 = int(np.clip(cx * W - w / 2, 0, W - w))
    y0 = int(np.clip(cy * H - h / 2, 0, H - h))
    return img[y0:y0 + int(h), x0:x0 + int(w)]


def save(name, img, cx, cy, zoom_sq=1.0, zoom_pion=1.0, sharp=0.35):
    for suf, kind, size, z in (("_kw", "sq", (SQ, SQ), zoom_sq), ("_pion", "pion", PION, zoom_pion)):
        c = crop(img, cx, cy, kind, z)
        c = cv2.resize(c, size, interpolation=cv2.INTER_LANCZOS4 if c.shape[0] < size[1] else cv2.INTER_AREA)
        c = sharpen(c, sharp)
        Image.fromarray(c.clip(0, 255).astype(np.uint8)).save(os.path.join(OUT, f"{name}{suf}.jpg"), quality=94)


def extend_tb(img, top, bottom, blur=0.045, feather=0.10):
    """Dokłada tło u góry/dołu (odbicie lustrzane + mocne rozmycie, miękkie przejście), żeby pionowy kadr
    zmieścił całą szerokość produktu bez obcinania boków."""
    H, W = img.shape[:2]
    ext = cv2.copyMakeBorder(img, top, bottom, 0, 0, cv2.BORDER_REFLECT_101)
    bl = cv2.GaussianBlur(ext, (0, 0), blur * W)
    a = np.zeros(ext.shape[0], np.float32)          # 1 = ostre oryginalne zdjęcie
    f = int(feather * H)
    a[top:top + H] = 1
    a[top:top + f] = np.linspace(0, 1, f)
    a[top + H - f:top + H] = np.linspace(1, 0, f)
    a = a[:, None, None]
    return ext * a + bl * (1 - a)


def warm(img, wb=True, **kw):
    params = dict(extra=(1.03, 1.0, 0.94), contrast=1.06, sat=1.08, glow=0.14, vignette=0.20)
    params.update(kw)
    return grade(img, img.reshape(-1, 3) if wb else None, **params)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    # tartaletka A – na drewnianym stole (bez dłoni w kadrze)
    save("tartaletka", warm(load("tartaletka_1_stol_ORYGINAL.jpeg")), 0.49, 0.53, zoom_sq=1.12, zoom_pion=1.15)
    # tartaletka B – ze świeżymi malinami na wierzchu (talerz trzymany w dłoni – kadr ciasny, bez rękawa)
    save("tartaletka_maliny", warm(load("tartaletka_3_maliny_ORYGINAL.jpeg")), 0.44, 0.52, zoom_sq=1.45, zoom_pion=1.26)
    # tartaletka C – z boku na drewnianej desce (05.12, zdjęcie z boku zamiast z góry), kruszonka + maliny w przekroju
    t = warm(load("tartaletka_5_bok_deska_ORYGINAL.jpg"), wb=False, extra=(1.01, 1.0, 0.97), contrast=1.03,
             sat=1.03, glow=0.06, vignette=0.14)
    save("tartaletka_bok", t, 0.50, 0.63, sharp=0.25)            # kwadrat 1500x1500 (pion nadpisany niżej)
    # pion 1100x1980: cała szerokość tartaletki + dociągnięte rozmyte tło (góra: kawiarnia, dół: deska pod cenówką kart 4w1)
    e = extend_tb(t, 260, 410)
    c = crop(e, 0.50, 0.5, "pion")
    c = sharpen(cv2.resize(c, PION, interpolation=cv2.INTER_AREA), 0.25)
    Image.fromarray(c.clip(0, 255).astype(np.uint8)).save(os.path.join(OUT, "tartaletka_bok_pion.jpg"), quality=94)
    # smoothie żółte – szklanka + butelka St Klemens
    save("smoothie", warm(load("smoothie_1_ORYGINAL.jpeg"), wb=False, extra=(1.03, 1.0, 0.96), sat=1.02, glow=0.10), 0.48, 0.62, zoom_pion=1.12)
    # gofry – zdjęcia profesjonalne, bez obróbki, tylko kadr
    g = load("gofr_camembert_prosciutto_ORYGINAL.jpeg")
    save("gofr_camembert", g, 0.50, 0.56, sharp=0.2)
    g = load("gofr_mozzarella_pomodoro_ORYGINAL.jpeg")
    save("gofr_mozzarella", g, 0.50, 0.56, sharp=0.2)
    # duo gofrów do kart plansz zbiorczych (jedna karta "Gofry na wytrawnie", 2 smaki w tej samej cenie)
    LINE = 10
    cream = (255, 248, 240)
    a, b = (Image.open(os.path.join(OUT, f"gofr_{n}_kw.jpg")) for n in ("camembert", "mozzarella"))
    hh = (PION[1] - LINE) // 2
    pion = Image.new("RGB", PION, cream)
    for i, im in enumerate((a, b)):
        side = im.width
        ch = int(side * hh / PION[0])
        t = im.crop((0, (side - ch) // 2, side, (side - ch) // 2 + ch)).resize((PION[0], hh), Image.LANCZOS)
        pion.paste(t, (0, i * (hh + LINE)))
    pion.save(os.path.join(OUT, "gofry_duo_pion.jpg"), quality=94)
    ww = (SQ - LINE) // 2
    kw = Image.new("RGB", (SQ, SQ), cream)
    for i, n in enumerate(("camembert", "mozzarella")):
        im = Image.open(os.path.join(OUT, f"gofr_{n}_pion.jpg"))
        cw = int(im.height * ww / SQ)
        t = im.crop(((im.width - cw) // 2, 0, (im.width - cw) // 2 + cw, im.height)).resize((ww, SQ), Image.LANCZOS)
        kw.paste(t, (i * (ww + LINE), 0))
    kw.save(os.path.join(OUT, "gofry_duo_kw.jpg"), quality=94)
    print("ok")
