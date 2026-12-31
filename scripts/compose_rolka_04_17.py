"""Rolka "Postanowienia, które smakują" (promocja 04-17.01.2027) – kadry 9:16 z prawdziwych zdjęć + zimowe ozdoby.

Kadry 1242x2208 (zapas 15% na powolny ruch bez utraty ostrości). Każdy kadr to wycinek 9:16 zdjęcia:
szerokość = wf * szerokość zdjęcia, wskazany wiersz zdjęcia (ay) trafia na wskazaną wysokość kadru (af) – tak, żeby
produkt leżał POD napisami (góra kadru) i nad strefą opisu aplikacji (dół). Gdy wycinek wychodzi poza zdjęcie,
u góry/dołu dociągane jest rozmyte tło.
- tortilla: zdjęcie z neutralnym tłem (compose_04_17.tortilla_tlo – bez świątecznych ozdób z lady),
- matcha: na dwóch zdjęciach za oknem widać cudze szyldy -> tło nad szklanką mocno rozmyte,
- croissant: ujęcia bez choinki i prezentów (te z 18.12, na których ich nie widać).
Wyniki: marketing_st_klemens/promocja_04_17_stycznia_2027/06_ROLKA_INSTAGRAM/kadry/*.jpg + zima.json (ozdoby z winter_theme).
Uruchamianie: python scripts/compose_rolka_04_17.py   (systemowy Python 3.13)
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
import compose_04_17 as m   # noqa: E402  (ustawia c.RAW / c.OUT, tortilla_tlo, matcha_lada, gradingi)
import winter_theme         # noqa: E402

c = m.c
np, cv2, Image = m.np, m.cv2, m.Image
OUT = os.path.join(m.BASE, "06_ROLKA_INSTAGRAM", "kadry")
W, H = 1242, 2208
ZC = "zip_croissant_2026-12-18/WhatsApp Image 2026-12-18 at "


def _save(name, img, sharp):
    img = c.sharpen(cv2.resize(img, (W, H), interpolation=cv2.INTER_AREA if img.shape[1] >= W else cv2.INTER_LANCZOS4), sharp)
    Image.fromarray(img.clip(0, 255).astype(np.uint8)).save(os.path.join(OUT, name + ".jpg"), quality=90)


def pad_tb(img, top, bottom, blur=0.045, feather=0.07):
    """Dokłada u góry/dołu tło (lustrzane odbicie + mocne rozmycie) z miękkim przejściem do ostrego zdjęcia."""
    h, w = img.shape[:2]
    ext = cv2.copyMakeBorder(img, top, bottom, 0, 0, cv2.BORDER_REFLECT_101)
    bl = cv2.GaussianBlur(ext, (0, 0), blur * w)
    a = np.ones(ext.shape[0], np.float32)
    f = int(feather * h)
    a[:top] = 0
    a[top + h:] = 0
    if top:
        a[top:top + f] = np.linspace(0, 1, f)
    if bottom:
        a[top + h - f:top + h] = np.linspace(1, 0, f)
    a = a[:, None, None]
    return ext * a + bl * (1 - a)


def kadr(name, img, wf, cx, ay, af, sharp=0.3):
    """Wycinek 9:16 o szerokości wf * szerokość zdjęcia wokół kolumny cx; wiersz ay zdjęcia ląduje na wysokości af kadru."""
    h, w = img.shape[:2]
    cw = wf * w
    ch = int(round(cw * H / W))
    y0 = int(round(ay * h - af * ch))
    top, bottom = max(0, -y0), max(0, y0 + ch - h)
    if top or bottom:
        img = pad_tb(img, top, bottom)
        y0 += top
    x0 = int(np.clip(cx * w - cw / 2, 0, w - cw))
    _save(name, img[y0:y0 + ch, x0:x0 + int(round(cw))], sharp)


def blur_top(img, y_full, y_end, sigma=17):
    """Mocno rozmywa tło nad szklanką (za oknem widać szyldy innych sklepów): pełne rozmycie do y_full, zanika do y_end."""
    bl = cv2.GaussianBlur(img, (0, 0), sigma)
    yy = np.arange(img.shape[0], dtype=np.float32) / img.shape[0]
    a = np.clip((y_end - yy) / (y_end - y_full), 0, 1)[:, None, None]
    return img * (1 - a) + bl * a


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)

    # 1. tortilla z mozzarellą: zbliżenie na przekrój (hook) -> całe tortille na desce (lista) -> bliżej (cena)
    t = m.tortilla_tlo()
    kadr("s1_hook", t, 0.74, 0.36, 0.23, 0.37, sharp=0.45)
    kadr("s2_lista", t, 1.00, 0.50, 0.23, 0.33)
    kadr("s3_cena", t, 0.87, 0.485, 0.23, 0.34, sharp=0.35)

    # 2. matcha mango: szeroko przy ladzie -> zbliżenie na warstwy -> cała szklanka przy oknie (cena)
    kadr("s4_lada", m.matcha_lada(), 0.90, 0.55, 0.34, 0.40)
    zb = blur_top(c.warm(c.load(m.MATCHA_ZBL), **m.MATCHA), 0.18, 0.24)
    kadr("s5_warstwy", zb, 0.90, 0.60, 0.25, 0.33, sharp=0.35)
    ok = blur_top(c.warm(c.load(m.MATCHA_OKNO), **m.MATCHA), 0.21, 0.27)
    kadr("s5_okno", ok, 1.00, 0.50, 0.28, 0.39)

    # 3. croissant z mascarpone i owocami: szerzej -> blisko (cena)
    cr = lambda f: c.warm(c.load(ZC + f), **m.WARM)  # noqa: E731
    kadr("s7_stol", cr("20.52.27 (2).jpeg"), 0.90, 0.42, 0.40, 0.43)
    kadr("s7_blisko", cr("20.52.27 (4).jpeg"), 0.82, 0.48, 0.37, 0.415, sharp=0.35)

    # zimowe ozdoby z plakatów (winter_theme): czapa śniegu na cenówce, zaspa, płatki w rogach planszy końcowej
    with open(os.path.join(OUT, "zima.json"), "w", encoding="utf-8") as f:
        json.dump({
            "C": winter_theme.C, "BG": winter_theme.BG, "SEAL_GRAD": winter_theme.SEAL_GRAD, "RING": winter_theme.RING,
            "SNOWCAP": winter_theme.SNOWCAP, "SNOWDRIFT": winter_theme.SNOWDRIFT, "FLAKES": winter_theme.FLAKES,
            "CORNER_L": winter_theme._corner(1080, 1.0, False, winter_theme.LEFT),
            "CORNER_R": winter_theme._corner(1080, 1.0, True, winter_theme.RIGHT),
        }, f, ensure_ascii=False)
    print("ok")
