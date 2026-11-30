"""Promo 30.11-06.12 – PRAWDZIWE zdjęcia w NATURALNYM tle (wersja 2, 28.11).

Wersja z wklejaniem w sceny Canvy wyglądała sztucznie (uwaga użytkownika). Tu zostaje oryginalne zdjęcie
(prawdziwe tło i światło), a obróbka jest "fotograficzna":
  1. maska produktu (rembg) -> produkt zostaje ostry,
  2. tło rozmyte jak w trybie portretowym (rozmycie rośnie z odległością od płaszczyzny ostrości = podstawy
     produktu), przed rozmyciem produkt jest "wymazany" z tła (inpaint) -> brak aureoli,
  3. elementy do usunięcia (np. rękaw dziecka) – inpaint + mocne rozmycie,
  4. brakujący margines kadru – odbicie lustrzane + pełne rozmycie (wygląda jak bokeh),
  5. wspólny grading dla wszystkich 3: balans bieli na ciepłą biel, kontrast, nasycenie, ciepła poświata
     z lewej-góry, winieta.
Wyniki: 00_ZDJECIA_PRODUKTOW/{bite,granola,chmurka}{,_pion}.jpg
"""
import os, sys
import numpy as np, cv2
from PIL import Image, ImageOps

BASE = r"C:\Users\pawel\Downloads\Projekty Antigravity\Projekty\leks-bakery\marketing_st_klemens\promocja_30_listopada_06_grudnia_2026"
OUT = os.path.join(BASE, "00_ZDJECIA_PRODUKTOW")
RAW = os.path.join(BASE, "zdjecia_zrodlowe")
PREVIEW = sys.argv[1] if len(sys.argv) > 1 else None
SQ = 1960
PION = (1100, 1980)
WARM_WHITE = np.array((252, 245, 233), np.float32)


def load_rgb(name):
    return np.array(ImageOps.exif_transpose(Image.open(os.path.join(RAW, name))).convert("RGB")).astype(np.float32)


def subject_mask(cut_name, shape, keep=1, rim_frac=None, open_px=0):
    a = np.array(Image.open(os.path.join(RAW, cut_name)).split()[3])
    a = cv2.resize(a, (shape[1], shape[0]), interpolation=cv2.INTER_LINEAR)
    m = (a > 100).astype(np.uint8)
    if rim_frac:
        wid = m.sum(1)
        top = int(np.argmax(wid > rim_frac * wid.max())) - int(0.004 * shape[0])
        m[:max(top, 0)] = 0
    if open_px:
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (open_px, open_px)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    order = np.argsort(-st[1:, cv2.CC_STAT_AREA])[:keep] + 1
    m = np.isin(lab, order).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    return m


def inpaint_fill(img, mask, scale=0.25, grow=0.02):
    """Wypełnia obszar maski tłem (inpaint na zmniejszonym obrazie), żeby rozmycie nie ciągnęło koloru produktu."""
    H, W = mask.shape
    g = max(3, int(grow * H)) | 1
    m = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (g, g)))
    sw, sh = int(W * scale), int(H * scale)
    small = cv2.resize(img.clip(0, 255).astype(np.uint8), (sw, sh), interpolation=cv2.INTER_AREA)
    ms = cv2.resize(m, (sw, sh), interpolation=cv2.INTER_NEAREST)
    fill = cv2.inpaint(small, ms, 9, cv2.INPAINT_TELEA)
    fill = cv2.GaussianBlur(fill, (0, 0), 6)
    fill = cv2.resize(fill, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    mf = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3)[..., None]
    return img * (1 - mf) + fill * mf


def lens_blur(img, bmap, max_sigma):
    """Mieszanie kilku poziomów rozmycia wg mapy bmap (0 = ostro, 1 = max)."""
    levels = [0, 0.18, 0.4, 0.7, 1.0]
    blurred = [img if s == 0 else cv2.GaussianBlur(img, (0, 0), max_sigma * s) for s in levels]
    out = np.zeros_like(img)
    b = np.clip(bmap, 0, 1)
    for i in range(len(levels) - 1):
        lo, hi = levels[i], levels[i + 1]
        w = np.clip((b - lo) / (hi - lo), 0, 1)
        inside = ((b >= lo) & (b <= hi)).astype(np.float32) if i < len(levels) - 2 else (b >= lo).astype(np.float32)
        mix = blurred[i] * (1 - w[..., None]) + blurred[i + 1] * w[..., None]
        out += mix * inside[..., None]
    # piksele na granicach poziomów policzone 2x -> normalizacja
    cnt = np.zeros_like(b)
    for i in range(len(levels) - 1):
        lo, hi = levels[i], levels[i + 1]
        cnt += ((b >= lo) & (b <= hi)).astype(np.float32) if i < len(levels) - 2 else (b >= lo).astype(np.float32)
    return out / np.maximum(cnt, 1)[..., None]


def grade(img, wb_src=None, extra=(1.03, 1.0, 0.95), contrast=1.07, sat=1.10, glow=0.16, vignette=0.24):
    arr = img.copy()
    if wb_src is not None:
        L = wb_src.mean(1)
        hi = wb_src[L > np.percentile(L, 97)].mean(0)
        g = WARM_WHITE / np.maximum(hi, 1)
        g = g / g.max() * min(g.max(), 1.12)
        arr *= g
    arr *= np.array(extra, np.float32)
    # kontrast wokół średniej szarości + lekko jaśniej
    arr = (arr - 118) * contrast + 124
    # nasycenie
    gray = arr.mean(-1, keepdims=True)
    arr = gray + (arr - gray) * sat
    H, W = arr.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # ciepła poświata z lewej-góry (jak słońce z okna), tryb screen
    d = np.sqrt(((xx - 0.05 * W) / W) ** 2 + ((yy - 0.0) / H) ** 2)
    gl = np.clip(1 - d / 0.95, 0, 1) ** 2 * glow
    col = np.array((255, 196, 130), np.float32)
    arr = 255 - (255 - arr) * (1 - gl[..., None] * col / 255)
    # winieta
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / np.sqrt(2)
    arr *= (1 - vignette * r ** 2.2)[..., None]
    return arr.clip(0, 255)


def process(img, mask, near_y, horizon_y, max_sigma, remove=None, frac_sq=0.74, frac_pion=0.60, cy_bias=0.53,
            wb=True, max_w_sq=0.86, max_w_pion=0.90, mid_blur=0.30):
    """img/mask w pikselach oryginału.
    near_y    : poniżej – blat na głębokości produktu, ostry (tylna krawędź spodka/talerza),
    horizon_y : tylna krawędź blatu; między near_y a horizon_y rozmycie łagodnie rośnie do mid_blur,
                powyżej (tło sali/lady) szybko dochodzi do pełnego."""
    H, W = mask.shape
    ys, xs = np.where(mask > 0)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    ph, pw = y1 - y0, x1 - x0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    # kadry docelowe
    side = max(ph / frac_sq, pw / max_w_sq)
    ph_h = max(ph / frac_pion, pw / max_w_pion / (PION[0] / PION[1]))
    pw_w = ph_h * PION[0] / PION[1]
    boxes = [(cx - side / 2, cy - side * cy_bias, side, side), (cx - pw_w / 2, cy - ph_h * cy_bias, pw_w, ph_h)]
    # dopełnianie poza kadr najwyżej 3% (więcej było widać) – w razie potrzeby kadr robi się ciaśniejszy
    mx, my = 0.0, 0.0      # bez dopełniania – lustrzane odbicie przy krawędzi było widać (jodełka na słojach)
    fixed = []
    for bx, by_, bw, bh in boxes:
        k = min(1.0, (W + 2 * mx) / bw, (H + 2 * my) / bh)
        bw, bh = bw * k, bh * k
        bx = min(max(cx - bw / 2, -mx), W + mx - bw)
        by_ = min(max(cy - bh * cy_bias, -my), H + my - bh)
        fixed.append((bx, by_, bw, bh))
    boxes = fixed
    padL = int(max(0, max(-b[0] for b in boxes))) + 2
    padT = int(max(0, max(-b[1] for b in boxes))) + 2
    padR = int(max(0, max(b[0] + b[2] - W for b in boxes))) + 2
    padB = int(max(0, max(b[1] + b[3] - H for b in boxes))) + 2

    wb_src = img[mask > 0] if wb else None
    fill_mask = mask.copy()
    if remove is not None:
        fill_mask = np.maximum(fill_mask, remove)
    # usuwane elementy: wypełnienie wierszami kolorem tła tuż na lewo (zachowuje poziome pasy: lada / blat)
    if remove is not None:
        img = img.copy()
        band = int(0.02 * W)
        for y in np.where(remove.any(1))[0]:
            xs_r = np.where(remove[y] > 0)[0]
            xl = xs_r.min()
            ok = np.where((mask[y, :xl] == 0))[0]
            src = img[y, ok[-band:]] if len(ok) else img[y, max(0, xl - band):xl]
            img[y, xs_r] = np.median(src, axis=0)
        sm = cv2.GaussianBlur(img, (0, 0), 0.01 * H)
        rf = cv2.GaussianBlur(cv2.dilate(remove, np.ones((31, 31), np.uint8)).astype(np.float32), (0, 0), 0.006 * H)[..., None]
        img = img * (1 - rf) + sm * rf
    bg = inpaint_fill(img, mask)

    # dopełnienie marginesów odbiciem
    def pad(a, mode=cv2.BORDER_REFLECT):
        return cv2.copyMakeBorder(a, padT, padB, padL, padR, mode)
    bgP, imgP = pad(bg), pad(img)
    mP = pad(mask, cv2.BORDER_CONSTANT)
    HP, WP = mP.shape
    yy = np.arange(HP, dtype=np.float32)[:, None] - padT
    t = np.clip((near_y - yy) / max(1, near_y - horizon_y), 0, 1)
    t = t * t * (3 - 2 * t)                                           # smoothstep
    above = np.clip((horizon_y - yy) / (0.10 * H), 0, 1)
    bmap = mid_blur * t + (1 - mid_blur) * above
    bmap = np.where(yy > near_y, 0.10 * np.clip((yy - near_y) / max(1, H - near_y), 0, 1) ** 2, bmap)
    bmap = np.repeat(bmap, WP, axis=1)
    inside = np.zeros((HP, WP), np.float32)
    inside[padT:padT + H, padL:padL + W] = 1
    inside = cv2.GaussianBlur(inside, (0, 0), 0.008 * H)
    if remove is not None:
        bmap = np.maximum(bmap, 0.7 * pad(cv2.GaussianBlur(remove.astype(np.float32), (0, 0), 0.015 * H), cv2.BORDER_CONSTANT))
    blurred_bg = lens_blur(bgP, bmap, max_sigma)
    # ostre tło tam gdzie bmap=0 bierzemy z oryginału (nie z inpaintu)
    near = np.clip(1 - bmap / 0.12, 0, 1)[..., None]
    bgmix = imgP * near + blurred_bg * (1 - near)
    # produkt
    mf = cv2.GaussianBlur(mP.astype(np.float32), (0, 0), 1.6)[..., None]
    comp = imgP * mf + bgmix * (1 - mf)
    comp = grade(comp, wb_src)

    outs = []
    for (bx, by_, bw, bh) in boxes:
        X, Y = int(round(bx + padL)), int(round(by_ + padT))
        outs.append(comp[Y:Y + int(round(bh)), X:X + int(round(bw))])
    return outs


def sharpen(arr, amount=0.35, sigma=1.4):
    bl = cv2.GaussianBlur(arr, (0, 0), sigma)
    return np.clip(arr + (arr - bl) * amount, 0, 255)


def save(name, sq, pn, sharp=0.35):
    sqi = cv2.resize(sq, (SQ, SQ), interpolation=cv2.INTER_LANCZOS4 if sq.shape[0] < SQ else cv2.INTER_AREA)
    pni = cv2.resize(pn, PION, interpolation=cv2.INTER_LANCZOS4 if pn.shape[0] < PION[1] else cv2.INTER_AREA)
    sqi, pni = sharpen(sqi, sharp), sharpen(pni, sharp)
    Image.fromarray(sqi.astype(np.uint8)).save(os.path.join(OUT, f"{name}.jpg"), quality=94)
    Image.fromarray(pni.astype(np.uint8)).save(os.path.join(OUT, f"{name}_pion.jpg"), quality=94)
    if PREVIEW:
        for suf, a in (("", sqi), ("_pion", pni)):
            p = Image.fromarray(a.astype(np.uint8)); p.thumbnail((900, 900)); p.save(os.path.join(PREVIEW, f"{name}{suf}.jpg"), quality=88)


# ------------------------------------------------------------------ GRANOLA (IMG_2909)
def granola():
    img = load_rgb("granola_2_IMG_2909_ORYGINAL.jpeg")
    H, W = img.shape[:2]
    m = subject_mask("granola_wycieta_rembg.png", (H, W), rim_frac=0.45)
    sq, pn = process(img, m, near_y=0.80 * H, horizon_y=0.62 * H, max_sigma=0.016 * H, frac_sq=0.70)
    save("granola", sq, pn)


# ------------------------------------------------------------------ CHMURKA (IMG_2913)
def chmurka():
    img = load_rgb("chmurka_2_IMG_2913_ORYGINAL.jpeg")
    H, W = img.shape[:2]
    m = subject_mask("chmurka_wycieta_rembg.png", (H, W))
    # rękaw/ramię dziecka przy prawej krawędzi (ciemna bluza) – do usunięcia
    poly = np.array([(0.92, 0.26), (1.0, 0.24), (1.0, 0.555), (0.86, 0.545), (0.805, 0.505), (0.83, 0.44), (0.87, 0.36)])
    rem = np.zeros((H, W), np.uint8)
    cv2.fillPoly(rem, [(poly * [W, H]).astype(np.int32)], 1)
    rem = cv2.dilate(rem, np.ones((41, 41), np.uint8)) * (1 - m)
    # część rękawa zasłaniająca STÓŁ (poniżej tylnej krawędzi blatu) -> klon faktury drewna spod spodu, ostro
    yy, xx = np.mgrid[0:H, 0:W]
    edge = (0.488 + (xx / W - 0.80) / 0.20 * 0.037) * H
    table_part = (rem > 0) & (yy > edge)
    dy = int(0.10 * H)
    src_y = np.clip(yy + dy, 0, H - 1)
    img = img.copy()
    img[table_part] = img[src_y[table_part], xx[table_part]]
    # miękkie przejście na krawędzi klonu
    tp = cv2.GaussianBlur(table_part.astype(np.float32), (0, 0), 4)[..., None]
    orig = load_rgb("chmurka_2_IMG_2913_ORYGINAL.jpeg")
    shifted = orig[np.clip(np.arange(H) + dy, 0, H - 1)]
    img = np.where((rem > 0)[..., None] & ~table_part[..., None], img, orig * (1 - tp) + shifted * tp)
    rem = ((rem > 0) & ~table_part).astype(np.uint8)        # reszta (tło za stołem) – wypełnienie + rozmycie
    # kadr ciasny (produkt ~88% wys.) – szerzej się nie da bez dopełniania odbiciem, które było widać
    sq, pn = process(img, m, near_y=0.70 * H, horizon_y=0.49 * H, max_sigma=0.016 * H, remove=rem,
                     frac_sq=0.90, frac_pion=0.72, cy_bias=0.60)   # margines nad pianką, spodek lekko przycięty
    save("chmurka", sq, pn)


# ------------------------------------------------------------------ BITE (WhatsApp 14.06.48 (1))
def bite():
    # ujęcie nr 3 (WhatsApp 14.06.49 (1)) – piramidka ma więcej miejsca wokół niż w nr 1
    img = load_rgb("bite_3_ORYGINAL.jpeg")
    H, W = img.shape[:2]
    m = subject_mask("bite_3_maska_rembg.png", (H, W), open_px=41)
    # różowy talerz jest na płaszczyźnie ostrości -> ostry; rozmycie dopiero za talerzem
    sq, pn = process(img, m, near_y=0.52 * H, horizon_y=0.27 * H, max_sigma=0.014 * H,
                     wb=False, frac_sq=0.52, frac_pion=0.42, max_w_sq=0.70, cy_bias=0.50)
    save("bite", sq, pn, sharp=0.55)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    granola(); chmurka(); bite()
    print("ok")
