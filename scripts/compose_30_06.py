"""Promo 30.11-06.12 – zdjęcia produktów (styl jak 23-29.11: ciepły drewniany stolik, słońce z lewej).

BITE A: prawdziwy packshot Mini pączków Bite (strona Leks, wycięty rembg) położony na pustym talerzu
        z wygenerowanej w Canvie sceny. Uwaga: packshot ma mieszane nadzienia (czekolada/karmel/wanilia/owoc).
BITE B: mini pączki z nadzieniem owocowym wygenerowane w Canvie (jeśli jest plik bite_AI_canva.png).
GRANOLA: deser śniadaniowy z granolą – Canva AI (eksport 4:5 → kadr kwadratowy).
CHMURKA: czekoladowa chmurka (mus czekoladowy + bita śmietana) – Canva AI.
"""
import os
import numpy as np, cv2
from PIL import Image, ImageFilter, ImageEnhance

BASE = r"C:\Users\pawel\Downloads\Projekty Antigravity\Projekty\leks-bakery\marketing_st_klemens\promocja_30_listopada_06_grudnia_2026"
OUT = os.path.join(BASE, "00_ZDJECIA_PRODUKTOW")
RAW = os.path.join(BASE, "zdjecia_zrodlowe")
os.makedirs(OUT, exist_ok=True)

SQ = (1960, 1960)
PION = (1100, 1980)


def sharpen(im, pct=40):
    return im.filter(ImageFilter.UnsharpMask(radius=2, percent=pct, threshold=3))


def square(im, y_frac=0.5):
    w, h = im.size
    if w == h:
        return im
    if h > w:
        y0 = int((h - w) * y_frac)
        return im.crop((0, y0, w, y0 + w))
    x0 = (w - h) // 2
    return im.crop((x0, 0, x0 + h, h))


def pion_crop(im, cx_frac):
    w, h = im.size
    cw = int(h * PION[0] / PION[1])
    x0 = int(min(max(cx_frac * w - cw / 2, 0), w - cw))
    return im.crop((x0, 0, x0 + cw, h)).resize(PION, Image.LANCZOS)


def save_pair(im, name, cx, pct=30):
    sharpen(im.resize(SQ, Image.LANCZOS), pct).save(os.path.join(OUT, f"{name}.jpg"), quality=94)
    sharpen(pion_crop(im, cx), pct).save(os.path.join(OUT, f"{name}_pion.jpg"), quality=94)


def plate_ellipse(rgb, v_min=200, s_max=40):
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    m = ((hsv[..., 2] > v_min) & (hsv[..., 1] < s_max)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((15, 15), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    return cv2.fitEllipse(max(cs, key=cv2.contourArea))


def warm(cut):
    rgb, a = cut.convert("RGB"), cut.split()[3]
    arr = np.array(rgb).astype(np.float32)
    arr[..., 0] *= 1.04; arr[..., 2] *= 0.94
    rgb = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    rgb = ImageEnhance.Contrast(rgb).enhance(1.05)
    rgb.putalpha(a)
    return rgb


# ---------------------------------------------------------------- BITE A (prawdziwy packshot)
def bite_real():
    bg = Image.open(os.path.join(RAW, "bite_tlo_talerz_AI_canva.png")).convert("RGB")
    (pcx, pcy), (pmin, pmaj), _ = plate_ellipse(np.array(bg))
    cut = Image.open(os.path.join(RAW, "bite_wyciete_rembg.png")).convert("RGBA")
    cut = cut.crop(cut.split()[3].point(lambda v: 255 if v > 30 else 0).getbbox())
    s = pmaj * 0.90 / cut.width
    obj = warm(cut.resize((int(cut.width * s), int(cut.height * s)), Image.LANCZOS))
    obj = sharpen(obj, 60)
    x = int(pcx - obj.width / 2)
    y = int(pcy - obj.height * 0.62)          # pączki "stoją" na talerzu, dół nieco poniżej środka
    canvas = bg.convert("RGBA")
    a = obj.split()[3]
    for blur, dx, dy, op in ((30, 28, 30, 0.45), (8, 6, 8, 0.45)):
        m = Image.new("L", canvas.size, 0)
        m.paste(a, (x + dx, y + dy))
        m = m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * op))
        sh = Image.new("RGBA", canvas.size, (70, 45, 25, 255))
        sh.putalpha(m)
        canvas.alpha_composite(sh)
    canvas.alpha_composite(obj, (x, y))
    # przybliżenie na talerz (kawa i maliny częściowo w kadrze)
    side = int(min(pmaj * 1.42, bg.width))
    x0 = int(min(max(pcx - side * 0.55, 0), bg.width - side))
    y0 = int(min(max(pcy - side * 0.58, 0), bg.height - side))
    out = canvas.convert("RGB").crop((x0, y0, x0 + side, y0 + side))
    return out, (pcx - x0) / side


bite_a, cx = bite_real()
save_pair(bite_a, "bite", cx, 25)

# ---------------------------------------------------------------- BITE B (AI, nadzienie owocowe)
p = os.path.join(RAW, "bite_AI_canva.png")
if os.path.exists(p):
    save_pair(ImageEnhance.Color(square(Image.open(p).convert("RGB"), 0.5)).enhance(1.03), "bite_ai", 0.5)

# ---------------------------------------------------------------- GRANOLA / CHMURKA (AI)
granola = square(Image.open(os.path.join(RAW, "granola_AI_canva.png")).convert("RGB"), 0.45)
save_pair(granola, "granola", 0.50)
chmurka = square(Image.open(os.path.join(RAW, "chmurka_AI_canva.png")).convert("RGB"))
save_pair(chmurka, "chmurka", 0.43)
print("ok")
