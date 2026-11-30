"""Promo 30.11-06.12 – PRAWDZIWE zdjęcia produktów (od użytkownika 27-28.11) osadzone w spójnych scenach.

Metoda jak 23-29.11: prawdziwy produkt wycięty rembg (isnet-general-use) -> wklejony w ciepłą scenę
kawiarnianą z Canvy (drewniany stół, słońce z lewej), z dopasowaniem barwy, światła i cieni.
  BITE    : WhatsApp 27.11 14.06.48(1) – piramidka mini pączków -> pusty talerz z bite_tlo_talerz_AI_canva.png
  GRANOLA : IMG_2909 – puchar z jogurtem, owocami i granolą -> granola_tlo_stolik_AI_canva.png (niski kąt)
  CHMURKA : IMG_2913 – gorąca czekolada z bitą śmietaną, piankami i sosem -> chmurka_tlo_stolik_AI_canva.png
Wyniki: 00_ZDJECIA_PRODUKTOW/{bite,granola,chmurka}{,_pion}.jpg (te same nazwy co wersje AI -> build działa bez zmian).
Wersje AI zachowane w zdjecia_zrodlowe/backup_wersje_AI_26-11/.
"""
import os, sys
import numpy as np, cv2
from PIL import Image, ImageFilter, ImageEnhance

BASE = r"C:\Users\pawel\Downloads\Projekty Antigravity\Projekty\leks-bakery\marketing_st_klemens\promocja_30_listopada_06_grudnia_2026"
OUT = os.path.join(BASE, "00_ZDJECIA_PRODUKTOW")
RAW = os.path.join(BASE, "zdjecia_zrodlowe")
PREVIEW = sys.argv[1] if len(sys.argv) > 1 else None   # opcjonalny katalog na podglądy
SQ = (1960, 1960)
PION = (1100, 1980)


# ------------------------------------------------------------------ narzędzia
def sharpen(im, pct=40):
    return im.filter(ImageFilter.UnsharpMask(radius=2, percent=pct, threshold=3))


def pion_crop(im, cx_frac):
    w, h = im.size
    cw = int(h * PION[0] / PION[1])
    x0 = int(min(max(cx_frac * w - cw / 2, 0), w - cw))
    return im.crop((x0, 0, x0 + cw, h)).resize(PION, Image.LANCZOS)


def save_pair(im, name, cx, pct=30):
    sq = sharpen(im.resize(SQ, Image.LANCZOS), pct)
    pn = sharpen(pion_crop(im, cx), pct)
    sq.save(os.path.join(OUT, f"{name}.jpg"), quality=94)
    pn.save(os.path.join(OUT, f"{name}_pion.jpg"), quality=94)
    if PREVIEW:
        p = im.copy(); p.thumbnail((1000, 1000)); p.save(os.path.join(PREVIEW, f"{name}.jpg"), quality=88)


def load_cut(path, keep=1, open_px=0, rim_frac=None):
    """RGBA z rembg -> tylko największe spójne obiekty, lekko zwężona i wygładzona krawędź, kadr do bbox.
    open_px  : otwarcie morfologiczne – usuwa cienkie skrawki (np. brzeg talerza z oryginału)
    rim_frac : wszystko powyżej pierwszego wiersza o szerokości > rim_frac*max (krawędź naczynia) jest usuwane
               (napisy z tła widoczne nad/za szklanym brzegiem)."""
    im = Image.open(path).convert("RGBA")
    a = np.array(im.split()[3])
    m = (a > 40).astype(np.uint8)
    if rim_frac:
        wid = m.sum(1)
        top = int(np.argmax(wid > rim_frac * wid.max())) - 8
        m[:max(top, 0)] = 0
    if open_px:
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (open_px, open_px))
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, k)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    order = np.argsort(-st[1:, cv2.CC_STAT_AREA])[:keep] + 1
    keepm = np.isin(lab, order).astype(np.uint8)
    keepm = cv2.morphologyEx(keepm, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    keepm = cv2.erode(keepm, np.ones((3, 3), np.uint8))
    keepm = cv2.GaussianBlur(keepm.astype(np.float32), (0, 0), 1.2)
    a2 = (a.astype(np.float32) * keepm).clip(0, 255).astype(np.uint8)
    im.putalpha(Image.fromarray(a2))
    return im.crop(im.split()[3].point(lambda v: 255 if v > 25 else 0).getbbox())


WARM_WHITE = np.array((252, 244, 230), np.float32)   # biel w słonecznej scenie


def grade(cut, gains=(1.0, 1.0, 1.0), contrast=1.06, bright=1.03, sat=1.05, side_light=0.10, wb=True):
    """Balans bieli: najjaśniejsze 3% produktu (śmietana, jogurt, cukier puder) -> ciepła biel sceny
    (zdjęcia ze sklepu mają turkusową dominantę świetlówek), potem słońce z lewej."""
    a = cut.split()[3]
    arr = np.array(cut.convert("RGB")).astype(np.float32)
    if wb:
        px = arr[np.array(a) > 200]
        L = px.mean(1)
        hi = px[L > np.percentile(L, 97)].mean(0)
        g = WARM_WHITE / np.maximum(hi, 1)
        g = g / g.max() * min(g.max(), 1.12)          # nie przepalaj
        arr *= g
    arr *= np.array(gains, np.float32)
    w = arr.shape[1]
    ramp = np.linspace(1 + side_light, 1 - side_light * 0.8, w, dtype=np.float32)[None, :, None]
    arr *= ramp
    rgb = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    rgb = ImageEnhance.Contrast(rgb).enhance(contrast)
    rgb = ImageEnhance.Brightness(rgb).enhance(bright)
    rgb = ImageEnhance.Color(rgb).enhance(sat)
    rgb.putalpha(a)
    return rgb


def glassify(cut, region, lo=70, hi=200, floor=0.35):
    """W obszarze szkła (x0,y0,x1,y1 w ułamkach) szare tło widziane przez szkło robi się półprzezroczyste,
    a refleksy (jasne) zostają -> przez nóżkę/uchwyt prześwituje nowy blat."""
    arr = np.array(cut).astype(np.float32)
    h, w = arr.shape[:2]
    x0, y0, x1, y1 = [int(v) for v in (region[0] * w, region[1] * h, region[2] * w, region[3] * h)]
    sub = arr[y0:y1, x0:x1]
    L = sub[..., :3].mean(-1)
    t = np.clip((L - lo) / (hi - lo), 0, 1)
    fac = floor + (1 - floor) * t
    # miękkie przejście na górnej krawędzi regionu
    ramp = np.clip(np.arange(y1 - y0) / max(1, (y1 - y0) * 0.15), 0, 1)[:, None]
    fac = 1 - (1 - fac) * ramp
    sub[..., 3] *= fac
    arr[y0:y1, x0:x1] = sub
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8))


def shadow_layer(size, alpha, x, y, blur, dx, dy, op, color=(60, 38, 20), squash=1.0):
    W, H = size
    m = Image.new("L", size, 0)
    a = alpha
    if squash != 1.0:
        a = a.resize((a.width, max(1, int(a.height * squash))))
        y = y + alpha.height - a.height
    m.paste(a, (x + dx, y + dy))
    m = m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * op))
    sh = Image.new("RGBA", size, color + (255,))
    sh.putalpha(m)
    return sh


def contact_ellipse(size, cx, cy, rx, ry, blur, op, color=(45, 28, 14)):
    m = Image.new("L", size, 0)
    arr = np.zeros((size[1], size[0]), np.uint8)
    cv2.ellipse(arr, (int(cx), int(cy)), (int(rx), int(ry)), 0, 0, 360, 255, -1)
    m = Image.fromarray(arr).filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * op))
    sh = Image.new("RGBA", size, color + (255,))
    sh.putalpha(m)
    return sh


def place_standing(bg, cut, cx, base_y, height, base_w_frac=0.55, cast=(70, 26, 0.38)):
    """Stawia przedmiot (szkło/puchar) na blacie: podstawa na base_y, cień kontaktowy + cień rzucany w prawo."""
    s = height / cut.height
    obj = cut.resize((int(cut.width * s), int(cut.height * s)), Image.LANCZOS)
    x, y = int(cx - obj.width / 2), int(base_y - obj.height)
    canvas = bg.convert("RGBA")
    a = obj.split()[3]
    # cień rzucany: spłaszczona sylwetka przesunięta w prawo (słońce z lewej, nisko)
    canvas.alpha_composite(shadow_layer(canvas.size, a, x, y, cast[0], int(obj.width * 0.30), 0, cast[2], squash=0.16))
    canvas.alpha_composite(shadow_layer(canvas.size, a, x, y, cast[1], int(obj.width * 0.12), 4, cast[2] * 0.8, squash=0.08))
    bw = obj.width * base_w_frac
    canvas.alpha_composite(contact_ellipse(canvas.size, cx + bw * 0.06, base_y - 4, bw / 2, bw * 0.10, 10, 0.70))
    canvas.alpha_composite(obj, (x, y))
    return canvas.convert("RGB")


def plate_ellipse(rgb, v_min=200, s_max=40):
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    m = ((hsv[..., 2] > v_min) & (hsv[..., 1] < s_max)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((15, 15), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    return cv2.fitEllipse(max(cs, key=cv2.contourArea))


# ------------------------------------------------------------------ BITE
def bite():
    bg = Image.open(os.path.join(RAW, "bite_tlo_talerz_AI_canva.png")).convert("RGB")
    (pcx, pcy), (pmin, pmaj), _ = plate_ellipse(np.array(bg))
    cut = load_cut(os.path.join(RAW, "bite_prawdziwe_wyciete_rembg.png"), open_px=41)
    # klin różowego talerza z oryginału widoczny między pączkami po lewej (współrzędne w wycięciu 944x767)
    arr = np.array(cut).astype(np.float32)
    poly = np.array([(0, 395), (0, 380), (190, 212), (176, 250), (166, 300), (160, 330), (100, 350), (40, 415), (12, 440)], np.int32)
    pm = np.zeros(arr.shape[:2], np.uint8); cv2.fillPoly(pm, [poly], 1)
    dist = np.linalg.norm(arr[..., :3] - np.array([207, 147, 121.]), axis=-1)
    rm = ((pm > 0) & ((dist < 45) | (arr[..., :3].mean(-1) < 120))).astype(np.uint8)
    rm = cv2.morphologyEx(rm, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    arr[..., 3] *= 1 - cv2.GaussianBlur(rm.astype(np.float32), (0, 0), 1.5)
    cut = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    s = pmaj * 0.70 / cut.width
    obj = cut.resize((int(cut.width * s), int(cut.height * s)), Image.LANCZOS)
    # pączki nie mają białych partii -> bez auto-WB (zjadłby róż), tylko lekkie ocieplenie
    obj = grade(obj, gains=(1.03, 1.0, 0.95), contrast=1.05, bright=1.06, sat=1.02, side_light=0.12, wb=False)
    x = int(pcx - obj.width / 2)
    base_y = pcy + pmin * 0.30            # dolne pączki stoją w przedniej części talerza
    y = int(base_y - obj.height)
    canvas = bg.convert("RGBA")
    a = obj.split()[3]
    canvas.alpha_composite(shadow_layer(canvas.size, a, x, y, 40, int(obj.width * 0.18), 10, 0.40, squash=0.35))
    canvas.alpha_composite(contact_ellipse(canvas.size, pcx + obj.width * 0.04, base_y - obj.height * 0.06,
                                           obj.width * 0.47, obj.height * 0.10, 18, 0.55))
    canvas.alpha_composite(obj, (x, y))
    side = int(min(pmaj * 1.42, bg.width))
    x0 = int(min(max(pcx - side * 0.55, 0), bg.width - side))
    y0 = int(min(max(pcy - side * 0.60, 0), bg.height - side))
    out = canvas.convert("RGB").crop((x0, y0, x0 + side, y0 + side))
    return out, (pcx - x0) / side


# ------------------------------------------------------------------ GRANOLA
def granola():
    bg = Image.open(os.path.join(RAW, "granola_tlo_stolik_AI_canva.png")).convert("RGB")
    W, H = bg.size
    cut = load_cut(os.path.join(RAW, "granola_wycieta_rembg.png"), rim_frac=0.45)
    cut = glassify(cut, (0.0, 0.70, 1.0, 1.0), lo=80, hi=215, floor=0.30)   # nóżka pucharu
    cut = grade(cut, gains=(1.02, 1.0, 0.96), contrast=1.07, bright=1.03, sat=1.10, side_light=0.10)
    cx = W * 0.50
    out = place_standing(bg, cut, cx, H * 0.86, H * 0.60, base_w_frac=0.42)
    return out, cx / W


# ------------------------------------------------------------------ CHMURKA
def chmurka():
    bg = Image.open(os.path.join(RAW, "chmurka_tlo_stolik_AI_canva.png")).convert("RGB")
    W, H = bg.size
    cut = load_cut(os.path.join(RAW, "chmurka_wycieta_rembg.png"))
    # uchwyt bez glassify – zachodzi na spodek, półprzezroczystość dawała widoczny prostokątny szew
    cut = grade(cut, gains=(1.02, 1.0, 0.96), contrast=1.08, bright=1.02, sat=1.06, side_light=0.10)
    cx = W * 0.50
    out = place_standing(bg, cut, cx, H * 0.90, H * 0.74, base_w_frac=0.95)
    return out, cx / W


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    im, cx = bite();    save_pair(im, "bite", cx, 25)
    im, cx = granola(); save_pair(im, "granola", cx, 25)
    im, cx = chmurka(); save_pair(im, "chmurka", cx, 25)
    print("ok")
