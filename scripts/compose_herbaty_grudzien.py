"""Herbata zimowa + herbata jesienna (grudzień 2026) – obróbka prawdziwych zdjęć.

Metoda jak w compose_30_06_naturalne.py (oryginalne tło, tryb portretowy, wspólny ciepły grading):
  * jesienna (2 kubki, kolorowe krzesła w tle): maska rembg obu kubków, tło wymazane z produktu (inpaint)
    i rozmyte coraz mocniej z odległością od podstawy kubków; zawieszki torebek (logo marek) zretuszowane.
  * zimowa (pojedyncza szklanka w słońcu): tylko delikatne rozmycie górnego tła + grading.
Wyniki: 00_ZDJECIA_PRODUKTOW/{zimowa,jesienna}.jpg (pion 4:5) i *_kwadrat.jpg
"""
import os, sys
import numpy as np, cv2
from PIL import Image, ImageOps

sys.path.insert(0, os.path.dirname(__file__))
from compose_30_06_naturalne import inpaint_fill, lens_blur, grade  # noqa: E402

BASE = r"C:\Users\pawel\Downloads\Projekty Antigravity\Projekty\leks-bakery\marketing_st_klemens\herbaty_zimowa_jesienna_grudzien_2026"
RAW = os.path.join(BASE, "zdjecia_zrodlowe")
OUT = os.path.join(BASE, "00_ZDJECIA_PRODUKTOW")
os.makedirs(OUT, exist_ok=True)


def load(name):
    return np.array(ImageOps.exif_transpose(Image.open(os.path.join(RAW, name))).convert("RGB")).astype(np.float32)


def mask_from(name, shape, keep):
    a = np.array(Image.open(os.path.join(RAW, name)).split()[3])
    a = cv2.resize(a, (shape[1], shape[0]))
    m = (a > 100).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    order = np.argsort(-st[1:, cv2.CC_STAT_AREA])[:keep] + 1
    m = np.isin(lab, order).astype(np.uint8)
    return cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))


def retouch_tags(img):
    """Usuwa zawieszki torebek (zielona i pomarańczowa) – inpaint w ograniczonych obszarach."""
    u8 = img.clip(0, 255).astype(np.uint8)
    hsv = cv2.cvtColor(u8, cv2.COLOR_RGB2HSV)
    H, S, V = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    m = np.zeros(H.shape, np.uint8)
    # zielona zawieszka (lewy kubek)
    zone = np.zeros_like(m); zone[880:1130, 930:1060] = 1
    m |= (zone & (H > 35) & (H < 95) & (S > 70) & (V > 80)).astype(np.uint8)
    # pomarańczowa zawieszka (prawy kubek, za uchem) – leży w tle: wyjmowana z maski produktu i rozmywana z tłem
    zone = np.zeros_like(m); zone[850:985, 1450:1580] = 1
    orange = (zone & ((H < 18) | (H > 170)) & (S > 120) & (V > 150)).astype(np.uint8)
    orange = cv2.dilate(orange, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (27, 27)))
    # nitka zielonej zawieszki
    zone = np.zeros_like(m); zone[760:950, 965:990] = 1
    m |= (zone & (V > 200) & (S < 60)).astype(np.uint8)
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
    out = cv2.inpaint(u8, m, 7, cv2.INPAINT_TELEA)
    # wygładzenie łaty, żeby nie było "plam" po inpaincie
    soft = cv2.GaussianBlur(out, (0, 0), 3)
    mf = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 4)[..., None]
    out = out * (1 - mf * 0.6) + soft * (mf * 0.6)
    return out.astype(np.float32), m, orange


def clean_bg(img, m, ring=9):
    """Tło bez produktu: wypełnienie inpaint tylko w masce + wąski pierścień (brak jasnej aureoli w ostrych strefach)."""
    fill = inpaint_fill(img, m, scale=0.25, grow=0.03)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * ring + 1, 2 * ring + 1))
    w = cv2.GaussianBlur(cv2.dilate(m, k).astype(np.float32), (0, 0), 3)[..., None]
    return img * (1 - w) + fill * w


def crop_ratio(arr, cx, cy, ratio, h_frac=1.0):
    """Wycina kadr o proporcji w/h=ratio, wycentrowany (cx, cy) – ułamki szer./wys."""
    H, W = arr.shape[:2]
    h = int(H * h_frac)
    w = int(h * ratio)
    if w > W:
        w = W; h = int(w / ratio)
    x0 = int(np.clip(cx * W - w / 2, 0, W - w))
    y0 = int(np.clip(cy * H - h / 2, 0, H - h))
    return arr[y0:y0 + h, x0:x0 + w]


def save(arr, name, size):
    im = Image.fromarray(arr.clip(0, 255).astype(np.uint8)).resize(size, Image.LANCZOS)
    im.save(os.path.join(OUT, name), quality=94)
    print("saved", name, im.size)


def jesienna():
    img = load("herbata_jesienna_oryginal.jpeg")
    H, W = img.shape[:2]
    img, tagm, orange = retouch_tags(img)
    m = mask_from("herbata_jesienna_rembg.png", (H, W), keep=2)
    m = (m & (1 - orange)).astype(np.uint8)
    # zawieszka: łata z blatu przesunięta w prawo (słoje drewna biegną poziomo -> te same wiersze pasują)
    shift = 150
    patch = np.roll(img, -shift, axis=1)
    of = cv2.GaussianBlur(orange.astype(np.float32), (0, 0), 6)[..., None]
    img = img * (1 - of) + patch * of
    bg = clean_bg(img, m)
    yy = np.mgrid[0:H, 0:W][0].astype(np.float32)
    focus = 1180.0  # podstawy kubków
    above = np.clip((focus - yy) / (focus - 520), 0, 1) ** 0.8          # tył stołu i krzesła -> mocno
    below = np.clip((yy - focus) / 700, 0, 1) * 0.35                    # przód blatu -> lekko
    vert = np.maximum(above, below)
    # rozmycie rośnie płynnie od krawędzi produktu -> brak skoku ostrości (aureoli) przy konturze
    dist = cv2.distanceTransform((1 - m).astype(np.uint8), cv2.DIST_L2, 5)
    bmap = vert * np.clip(dist / 110, 0, 1) ** 0.9
    blurred = lens_blur(bg, bmap, max_sigma=34)
    mf = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.6)[..., None]
    comp = img * mf + blurred * (1 - mf)
    comp = grade(comp, wb_src=img.reshape(-1, 3), extra=(1.03, 1.0, 0.95), contrast=1.06, sat=1.08, glow=0.14, vignette=0.22)
    # kadr 4:5 na kubki (środek ~ x 1110, y 760)
    pion = crop_ratio(comp, 1110 / W, 0.5, 4 / 5, h_frac=1.0)
    save(pion, "jesienna.jpg", (1224, 1530))
    sq = crop_ratio(comp, 1110 / W, 0.48, 1.0, h_frac=0.92)
    save(sq, "jesienna_kwadrat.jpg", (1400, 1400))
    Image.fromarray((tagm * 255).astype(np.uint8)).resize((W // 2, H // 2)).save(os.path.join(RAW, "jesienna_maska_zawieszek.png"))


def zimowa():
    img = load("herbata_zimowa_oryginal.jpeg")
    comp = img
    comp = grade(comp, wb_src=None, extra=(1.01, 1.0, 0.98), contrast=1.04, sat=1.06, glow=0.08, vignette=0.20)
    pion = crop_ratio(comp, 0.5, 0.52, 4 / 5, h_frac=0.905)
    save(pion, "zimowa.jpg", (1224, 1530))
    sq = crop_ratio(comp, 0.5, 0.50, 1.0, h_frac=0.72)
    save(sq, "zimowa_kwadrat.jpg", (1400, 1400))


if __name__ == "__main__":
    jesienna()
    zimowa()
