import os
import base64
from PIL import Image
from playwright.sync_api import sync_playwright

BASE_DIR = r"C:\Users\pawel\Downloads\Projekty Antigravity\Projekty\leks-bakery\marketing_st_klemens\promocja_07_13_grudnia_2026"

TV_DIR = os.path.join(BASE_DIR, "01_EKRAN_TV_55_POZIOM")
A6_DIR = os.path.join(BASE_DIR, "02_ULOTKA_A6_DRUK")
FB_DIR = os.path.join(BASE_DIR, "03_FACEBOOK")
IG_DIR = os.path.join(BASE_DIR, "04_INSTAGRAM")
TEXT_DIR = os.path.join(BASE_DIR, "05_TEKSTY_SOCIAL_MEDIA")

for d in [TV_DIR, A6_DIR, FB_DIR, IG_DIR, TEXT_DIR]:
    os.makedirs(d, exist_ok=True)

def img_to_b64(path):
    ext = path.split('.')[-1].lower()
    mime = 'jpeg' if ext in ['jpg', 'jpeg'] else 'png'
    with open(path, 'rb') as f:
        return f"data:image/{mime};base64," + base64.b64encode(f.read()).decode('utf-8')

PHOTO_DIR = os.path.join(BASE_DIR, "00_ZDJECIA_PRODUKTOW")
import sys as _sys
# TARTALETKA: domyślnie ujęcie na drewnianym stole (A); --tartaletka-maliny = ujęcie ze świeżymi malinami na wierzchu (B);
# --tartaletka-bok = ujęcie z boku na drewnianej desce (C, wybrane 06.12 – kruszonka i maliny w przekroju)
_TART = ("tartaletka_bok" if "--tartaletka-bok" in _sys.argv
         else "tartaletka_maliny" if "--tartaletka-maliny" in _sys.argv else "tartaletka")
_TART_WZOR = {"tartaletka_maliny": "wariantB_MALINY", "tartaletka_bok": "wariantC_BOK"}


def _ph(name):
    return img_to_b64(os.path.join(PHOTO_DIR, f"{name}_kw.jpg")), img_to_b64(os.path.join(PHOTO_DIR, f"{name}_pion.jpg"))


b64_tart, b64_tart_tall = _ph(_TART)
b64_smoothie, b64_smoothie_tall = _ph("smoothie")
b64_gofr_c, b64_gofr_c_tall = _ph("gofr_camembert")
b64_gofr_m, b64_gofr_m_tall = _ph("gofr_mozzarella")
b64_gofry_duo, b64_gofry_duo_tall = _ph("gofry_duo")

# Ceny ze spisu promocji 07.12-13.12: 3654 Tartaletka z malinami i kruszonką, 3374 Smoothie żółte,
# 3712 Gofr Camembert&Prosciutto, 3713 Gofr Mozzarella&Pomodoro
PRODUCTS = [
    {
        "id": "01_TARTALETKA",
        "title": "Tartaletka z malinami i kruszonką",
        "title_html": "Tartaletka z&nbsp;malinami<br>i&nbsp;kruszonką",
        "short_title": "Tartaletka z malinami",
        "old_price": "9,50",
        "new_price": "7,50",
        "b64": b64_tart,
        "b64_tall": b64_tart_tall,
        "seal_grad": "linear-gradient(135deg, #E8406E 0%, #C2185B 55%, #880E4F 100%)",
        "ribbon_color": "#5A1030",
        "badge_tag": "Na Słodko"
    },
    {
        "id": "02_SMOOTHIE",
        "title": "Smoothie żółte",
        "short_title": "Smoothie żółte",
        "old_price": "12,90",
        "new_price": "10,00",
        "b64": b64_smoothie,
        "b64_tall": b64_smoothie_tall,
        "seal_left": True,   # w stories cenówka po lewej (po prawej zasłania nakrętkę butelki)
        "seal_grad": "linear-gradient(135deg, #F7B32B 0%, #EE8A0B 55%, #B95A04 100%)",
        "ribbon_color": "#5A3208",
        "badge_tag": "Owocowo"
    },
    {
        "id": "03_GOFR_CAMEMBERT",
        "title": "Gofr Camembert & Prosciutto",
        "title_html": "Gofr Camembert<br>&amp;&nbsp;Prosciutto",
        "short_title": "Gofr Camembert & Prosciutto",
        "old_price": "25,00",
        "new_price": "19,00",
        "b64": b64_gofr_c,
        "b64_tall": b64_gofr_c_tall,
        "seal_grad": "linear-gradient(135deg, #C98A2B 0%, #A0611A 55%, #6E3A0C 100%)",
        "ribbon_color": "#3E2410",
        "badge_tag": "Wytrawne"
    },
    {
        "id": "04_GOFR_MOZZARELLA",
        "title": "Gofr Mozzarella & Pomodoro",
        "title_html": "Gofr Mozzarella<br>&amp;&nbsp;Pomodoro",
        "short_title": "Gofr Mozzarella & Pomodoro",
        "old_price": "25,00",
        "new_price": "19,00",
        "b64": b64_gofr_m,
        "b64_tall": b64_gofr_m_tall,
        "seal_grad": "linear-gradient(135deg, #E8452C 0%, #C62828 55%, #8E1B12 100%)",
        "ribbon_color": "#2F4A1E",
        "badge_tag": "Wytrawne"
    }
]

# Plansze zbiorcze: 3 karty, oba gofry (ta sama cena) w jednej karcie z dwoma zdjęciami
SUMMARY_PRODUCTS = [
    PRODUCTS[0],
    PRODUCTS[1],
    {
        "id": "GOFRY",
        "title": "Gofry wytrawne",
        "title_html": "<span style=\"display:block\">Gofry wytrawne<span style=\"display:block;margin-top:3px;font-size:0.6em;font-weight:700;font-family:'Plus Jakarta Sans',sans-serif;color:#8C624E\">camembert lub mozzarella</span></span>",
        "old_price": "25,00",
        "new_price": "19,00",
        "b64": b64_gofry_duo,
        "b64_tall": b64_gofry_duo_tall,
        "seal_grad": PRODUCTS[2]["seal_grad"],
        "ribbon_color": PRODUCTS[2]["ribbon_color"],
        "badge_tag": "Wytrawne"
    },
]

FONT_IMPORTS = """
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Montserrat:ital,wght@0,400;0,500;0,600;0,700;0,800;0,900;1,400;1,700&family=Playfair+Display:ital,wght@0,600;0,700;0,800;0,900;1,400;1,600;1,700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap');
.footer-sub, .f-sub, .bot-sub { text-align: center; line-height: 1.35; }
.footer-col .footer-sub { text-align: left; }
.old-star { display: inline-block; text-decoration: none; margin-left: 1px; }
.footer-bar .date-pill, .footer-col .date-pill, .footer .date-pill, .bot-box .date-pill, .footer-wrap .top-pill { margin-top: 0 !important; margin-bottom: 0.55em; }
"""

BG_STYLE = """
background: radial-gradient(circle at 50% 25%, #FFFDF9 0%, #F8EFE4 55%, #EADBCA 100%);
"""

PATTERN_OVERLAY = """
<div style="position:absolute;top:0;left:0;width:100%;height:100%;pointer-events:none;opacity:0.035;background-image:radial-gradient(#6B3A1C 1.5px, transparent 1.5px);background-size:28px 28px;z-index:1;"></div>
"""

# ŚWIĄTECZNY MOTYW (domyślnie, jak herbaty / rolki grudniowe); --klasyczny = dawne kremowe tło
XMAS = "--klasyczny" not in _sys.argv
if XMAS:
    import xmas_theme
    BG_STYLE = xmas_theme.BG
    PATTERN_OVERLAY = ""
    for _p in PRODUCTS + SUMMARY_PRODUCTS:
        _p["seal_grad"] = xmas_theme.SEAL_GRAD
        _p["ribbon_color"] = xmas_theme.C["berry"]

# ==============================================================================
# 1. INSTAGRAM PORTRAIT (1080 x 1350)
# ==============================================================================
def html_ig_portrait(prod):
    is_long = len(prod['new_price']) >= 5
    p_size = "66px" if is_long else "78px"
    c_size = "26px" if is_long else "29px"
    star_size = "30px" if is_long else "34px"
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  {FONT_IMPORTS}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{
    width: 1080px; height: 1350px;
    {BG_STYLE}
    font-family: 'Plus Jakarta Sans', sans-serif;
    position: relative; overflow: hidden;
    color: #2D1A16;
    display: flex; flex-direction: column; align-items: center;
    padding: 22px 30px 18px;
  }}
  .header {{
    display: flex; flex-direction: column; align-items: center;
    position: relative; z-index: 10;
  }}
  .logo-title {{
    font-family: 'Playfair Display', serif;
    font-size: 52px; font-weight: 700; line-height: 1.15;
    color: #1F1714; letter-spacing: 3.5px;
  }}
  .logo-sub {{
    font-size: 18px; font-weight: 700;
    color: #8C624E; letter-spacing: 5px;
    margin-top: 2px; text-transform: uppercase;
  }}
  .date-pill {{
    margin-top: 12px;
    background: {prod['ribbon_color']}; color: #FFF;
    font-size: 21px; font-weight: 800;
    padding: 9px 38px; border-radius: 26px;
    letter-spacing: 2px; text-transform: uppercase;
    border: 2px solid #E6A26B;
    box-shadow: 0 6px 18px rgba(74, 21, 37, 0.25);
    position: relative; z-index: 10;
  }}
  .hero-title-wrap {{
    margin-top: 12px;
    text-align: center;
    position: relative; z-index: 10;
    max-width: 1000px;
  }}
  .hero-title {{
    font-family: 'Playfair Display', serif;
    font-size: 58px; font-weight: 800;
    color: #381A22; line-height: 1.1;
  }}
  .food-wrap {{
    position: relative;
    flex: 1; min-height: 0;
    width: 100%;
    margin: 12px 0 14px;
    z-index: 5;
  }}
  .food-card {{
    position: absolute; inset: 0;
    border-radius: 24px;
    overflow: hidden;
    box-shadow: 0 24px 55px rgba(70, 35, 20, 0.24), 0 0 0 2px rgba(230, 200, 170, 0.75);
    background: #FFF;
  }}
  .food-img {{
    width: 100%; height: 100%;
    object-fit: cover;
    display: block;
  }}
  .price-seal {{
    position: absolute;
    top: 26px; right: 26px;
    width: 290px; height: 290px;
    border-radius: 50%;
    background: {prod['seal_grad']};
    border: 4.5px solid #FFF8F0;
    box-shadow: 0 18px 42px rgba(0, 0, 0, 0.38);
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    color: #FFF; z-index: 15;
    text-align: center;
    padding: 12px;
  }}
  .seal-old-price {{
    font-size: 32px; font-weight: 700;
    color: #FFF3E0; text-decoration: line-through;
    opacity: 1; margin-bottom: 2px;
  }}
  .seal-price-row {{
    display: flex; align-items: baseline; justify-content: center; gap: 3px;
  }}
  .seal-price {{
    font-family: 'Playfair Display', serif;
    font-size: {p_size}; font-weight: 900;
    line-height: 0.95; color: #FFFFFF;
    text-shadow: 0 3px 10px rgba(0,0,0,0.28);
  }}
  .seal-cur {{
    font-family: 'Montserrat', sans-serif;
    font-size: {c_size}; font-weight: 800;
    color: #FFF8E1;
  }}
  .seal-star {{
    font-size: {star_size}; font-weight: 900;
    color: #FFF8E1; margin-left: 2px;
    vertical-align: super; line-height: 1;
  }}
  .footer-bar {{
    display: flex; flex-direction: column; align-items: center;
    z-index: 10;
  }}
  .footer-text {{
    font-size: 26px; font-weight: 800;
    letter-spacing: 2px; color: #4A2818;
    text-transform: uppercase;
  }}
  .footer-sub {{
    font-size: 20px; font-weight: 600;
    color: #8C624E; margin-top: 5px;
    letter-spacing: 0.5px;
  }}
</style>
</head>
<body>
  {PATTERN_OVERLAY}
  <div class="header">
    <div class="logo-title">St Klemens</div>
    <div class="logo-sub">Cukiernia &amp; Kawiarnia</div>
  </div>
  <div class="hero-title-wrap">
    <div class="hero-title">{prod.get('title_html', prod['title'])}</div>
  </div>
  <div class="food-wrap">
    <div class="food-card">
      <img src="{prod['b64']}" class="food-img">
    </div>
    <div class="price-seal">
      <div class="seal-old-price">{prod['old_price']} zł<span class="old-star">*</span></div>
      <div class="seal-price-row">
        <span class="seal-price">{prod['new_price']}</span>
        <span class="seal-cur">zł{prod.get('unit', '')}</span>
      </div>
    </div>
  </div>
  <div class="footer-bar">
    <div class="date-pill">7 &ndash; 13 GRUDNIA 2026 &bull; CAŁY TYDZIEŃ</div>
    <div class="footer-text">ST KLEMENS &bull; PARK HANDLOWY BIG &bull; GORZÓW WIELKOPOLSKI</div>
    <div class="footer-sub">Promocja obowiązuje od 7 do 13 grudnia 2026, lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni</div>
  </div>
</body>
</html>"""

# ==============================================================================
# 2. INSTAGRAM / FACEBOOK SQUARE (1080 x 1080)
# ==============================================================================
def html_square(prod):
    is_long = len(prod['new_price']) >= 5
    p_size = "60px" if is_long else "72px"
    c_size = "23px" if is_long else "26px"
    star_size = "26px" if is_long else "30px"
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  {FONT_IMPORTS}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{
    width: 1080px; height: 1080px;
    {BG_STYLE}
    font-family: 'Plus Jakarta Sans', sans-serif;
    position: relative; overflow: hidden;
    color: #2D1A16;
    display: flex; flex-direction: column; align-items: center;
    padding: 16px 26px 14px;
  }}
  .header {{
    display: flex; flex-direction: column; align-items: center;
    position: relative; z-index: 10;
  }}
  .logo-title {{
    font-family: 'Playfair Display', serif;
    font-size: 46px; font-weight: 700; line-height: 1.15;
    color: #1F1714; letter-spacing: 3px;
  }}
  .logo-sub {{
    font-size: 16px; font-weight: 700;
    color: #8C624E; letter-spacing: 5px;
    margin-top: 1px; text-transform: uppercase;
  }}
  .date-pill {{
    margin-top: 9px;
    background: {prod['ribbon_color']}; color: #FFF;
    font-size: 19px; font-weight: 800;
    padding: 7px 32px; border-radius: 22px;
    letter-spacing: 2px; text-transform: uppercase;
    border: 2px solid #E6A26B;
    box-shadow: 0 5px 15px rgba(74, 21, 37, 0.25);
    position: relative; z-index: 10;
  }}
  .hero-title-wrap {{
    margin-top: 8px;
    text-align: center;
    position: relative; z-index: 10;
    max-width: 1008px;
  }}
  .hero-title {{
    font-family: 'Playfair Display', serif;
    font-size: 52px; font-weight: 800;
    color: #381A22; line-height: 1.1;
  }}
  .food-wrap {{
    position: relative;
    flex: 1; min-height: 0;
    width: 100%;
    margin: 10px 0 12px;
    z-index: 5;
  }}
  .food-card {{
    position: absolute; inset: 0;
    border-radius: 22px;
    overflow: hidden;
    box-shadow: 0 20px 48px rgba(70, 35, 20, 0.22), 0 0 0 2px rgba(230, 200, 170, 0.75);
    background: #FFF;
  }}
  .food-img {{
    width: 100%; height: 100%;
    object-fit: cover;
    display: block;
  }}
  .price-seal {{
    position: absolute;
    top: 22px; right: 22px;
    width: 262px; height: 262px;
    border-radius: 50%;
    background: {prod['seal_grad']};
    border: 4px solid #FFF8F0;
    box-shadow: 0 16px 36px rgba(0, 0, 0, 0.36);
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    color: #FFF; z-index: 15;
    text-align: center;
    padding: 10px;
  }}
  .seal-old-price {{
    font-size: 30px; font-weight: 700;
    color: #FFF3E0; text-decoration: line-through;
    opacity: 1; margin-bottom: 2px;
  }}
  .seal-price-row {{
    display: flex; align-items: baseline; justify-content: center; gap: 3px;
  }}
  .seal-price {{
    font-family: 'Playfair Display', serif;
    font-size: {p_size}; font-weight: 900;
    line-height: 0.95; color: #FFFFFF;
    text-shadow: 0 3px 10px rgba(0,0,0,0.28);
  }}
  .seal-cur {{
    font-family: 'Montserrat', sans-serif;
    font-size: {c_size}; font-weight: 800;
    color: #FFF8E1;
  }}
  .seal-star {{
    font-size: {star_size}; font-weight: 900;
    color: #FFF8E1; margin-left: 2px;
    vertical-align: super; line-height: 1;
  }}
  .footer-bar {{
    display: flex; flex-direction: column; align-items: center;
    z-index: 10;
  }}
  .footer-text {{
    font-size: 24px; font-weight: 800;
    letter-spacing: 2px; color: #4A2818;
    text-transform: uppercase;
  }}
  .footer-sub {{
    font-size: 18px; font-weight: 600;
    color: #8C624E; margin-top: 4px;
    letter-spacing: 0.5px;
  }}
</style>
</head>
<body>
  {PATTERN_OVERLAY}
  <div class="header">
    <div class="logo-title">St Klemens</div>
    <div class="logo-sub">Cukiernia &amp; Kawiarnia</div>
  </div>
  <div class="hero-title-wrap">
    <div class="hero-title">{prod.get('title_html', prod['title'])}</div>
  </div>
  <div class="food-wrap">
    <div class="food-card">
      <img src="{prod['b64']}" class="food-img">
    </div>
    <div class="price-seal">
      <div class="seal-old-price">{prod['old_price']} zł<span class="old-star">*</span></div>
      <div class="seal-price-row">
        <span class="seal-price">{prod['new_price']}</span>
        <span class="seal-cur">zł{prod.get('unit', '')}</span>
      </div>
    </div>
  </div>
  <div class="footer-bar">
    <div class="date-pill">7 &ndash; 13 GRUDNIA 2026 &bull; CAŁY TYDZIEŃ</div>
    <div class="footer-text">ST KLEMENS &bull; PARK HANDLOWY BIG &bull; GORZÓW WIELKOPOLSKI</div>
    <div class="footer-sub">Promocja obowiązuje od 7 do 13 grudnia 2026, lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni</div>
  </div>
</body>
</html>"""

# ==============================================================================
# 3. INSTAGRAM STORIES (1080 x 1920)
# ==============================================================================
def html_ig_stories(prod):
    p_size = "92px" if len(prod['new_price']) <= 4 else "82px"
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  {FONT_IMPORTS}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{
    width: 1080px; height: 1920px;
    {BG_STYLE}
    font-family: 'Plus Jakarta Sans', sans-serif;
    position: relative; overflow: hidden;
    color: #2D1A16;
    display: flex; flex-direction: column; align-items: center;
    padding: 84px 30px 76px;
  }}
  .header {{
    display: flex; flex-direction: column; align-items: center;
    position: relative; z-index: 10;
  }}
  .logo-title {{
    font-family: 'Playfair Display', serif;
    font-size: 70px; font-weight: 700; line-height: 1.15;
    color: #1F1714; letter-spacing: 4px;
  }}
  .logo-sub {{
    font-size: 23px; font-weight: 700;
    color: #8C624E; letter-spacing: 6px;
    margin-top: 4px; text-transform: uppercase;
  }}
  .date-pill {{
    margin-top: 20px;
    background: {prod['ribbon_color']}; color: #FFF;
    font-size: 25px; font-weight: 800;
    padding: 12px 46px; border-radius: 32px;
    letter-spacing: 2.5px; text-transform: uppercase;
    border: 2.5px solid #E6A26B;
    box-shadow: 0 8px 24px rgba(74, 21, 37, 0.28);
    position: relative; z-index: 10;
  }}
  .hero-title-wrap {{
    margin-top: 24px;
    text-align: center;
    position: relative; z-index: 10;
    max-width: 1000px;
  }}
  .hero-title {{
    font-family: 'Playfair Display', serif;
    font-size: 76px; font-weight: 800;
    color: #381A22; line-height: 1.1;
  }}
  .food-wrap {{
    position: relative;
    flex: 1; min-height: 0;
    width: 100%;
    margin: 26px 0 26px;
    z-index: 5;
  }}
  .food-card {{
    position: absolute; inset: 0;
    border-radius: 30px;
    overflow: hidden;
    box-shadow: 0 28px 65px rgba(70, 35, 20, 0.26), 0 0 0 3px rgba(230, 200, 170, 0.8);
    background: #FFF;
  }}
  .food-img {{
    width: 100%; height: 100%;
    object-fit: cover;
    display: block;
  }}
  .price-seal {{
    position: absolute;
    top: 30px; {"left" if prod.get("seal_left") else "right"}: 30px;
    width: 330px; height: 330px;
    border-radius: 50%;
    background: {prod['seal_grad']};
    border: 5px solid #FFF8F0;
    box-shadow: 0 22px 50px rgba(0, 0, 0, 0.4);
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    color: #FFF; z-index: 15;
    text-align: center;
    padding: 14px;
  }}
  .seal-old-price {{
    font-size: 36px; font-weight: 700;
    color: #FFF3E0; text-decoration: line-through;
    opacity: 1; margin-bottom: 2px;
  }}
  .seal-price-row {{
    display: flex; align-items: baseline; justify-content: center; gap: 4px;
  }}
  .seal-price {{
    font-family: 'Playfair Display', serif;
    font-size: {p_size}; font-weight: 900;
    line-height: 0.95; color: #FFFFFF;
    text-shadow: 0 3px 12px rgba(0,0,0,0.3);
  }}
  .seal-cur {{
    font-family: 'Montserrat', sans-serif;
    font-size: 34px; font-weight: 800;
    color: #FFF8E1;
  }}
  .seal-star {{
    font-size: 40px; font-weight: 900;
    color: #FFF8E1; margin-left: 2px;
    vertical-align: super; line-height: 1;
  }}
  .footer-bar {{
    display: flex; flex-direction: column; align-items: center;
    z-index: 10;
  }}
  .footer-text {{
    font-size: 26px; font-weight: 800;
    letter-spacing: 2px; color: #4A2818;
    text-transform: uppercase;
  }}
  .footer-sub {{
    font-size: 22px; font-weight: 600;
    color: #8C624E; margin-top: 8px;
    letter-spacing: 0.5px;
  }}
</style>
</head>
<body>
  {PATTERN_OVERLAY}
  <div class="header">
    <div class="logo-title">St Klemens</div>
    <div class="logo-sub">Cukiernia &amp; Kawiarnia</div>
  </div>
  <div class="hero-title-wrap">
    <div class="hero-title">{prod.get('title_html', prod['title'])}</div>
  </div>
  <div class="food-wrap">
    <div class="food-card">
      <img src="{prod['b64']}" class="food-img">
    </div>
    <div class="price-seal">
      <div class="seal-old-price">{prod['old_price']} zł<span class="old-star">*</span></div>
      <div class="seal-price-row">
        <span class="seal-price">{prod['new_price']}</span>
        <span class="seal-cur">zł{prod.get('unit', '')}</span>
      </div>
    </div>
  </div>
  <div class="footer-bar">
    <div class="date-pill">7 &ndash; 13 GRUDNIA 2026 &bull; CAŁY TYDZIEŃ</div>
    <div class="footer-text">ST KLEMENS &bull; PARK HANDLOWY BIG &bull; GORZÓW WIELKOPOLSKI</div>
    <div class="footer-sub">Promocja obowiązuje od 7 do 13 grudnia 2026, lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni</div>
  </div>
</body>
</html>"""

# ==============================================================================
# 4. FACEBOOK HORIZONTAL (1200 x 630)
# ==============================================================================
def html_fb_horizontal(prod):
    is_long = len(prod['new_price']) >= 5
    p_size = "56px" if is_long else "68px"
    c_size = "20px" if is_long else "24px"
    star_size = "24px" if is_long else "28px"
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  {FONT_IMPORTS}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{
    width: 1200px; height: 630px;
    {BG_STYLE}
    font-family: 'Plus Jakarta Sans', sans-serif;
    position: relative; overflow: hidden;
    color: #2D1A16;
    display: flex; flex-direction: row; align-items: center;
  }}
  .left-col {{
    width: 580px; height: 100%;
    padding: 22px 10px 20px 46px;
    display: flex; flex-direction: column; justify-content: space-between;
    z-index: 10;
  }}
  .logo-title {{
    font-family: 'Playfair Display', serif;
    font-size: 42px; font-weight: 700; line-height: 1.15;
    color: #1F1714; letter-spacing: 3px;
  }}
  .logo-sub {{
    font-size: 16px; font-weight: 700;
    color: #8C624E; letter-spacing: 5px;
    margin-top: 1px; text-transform: uppercase;
  }}
  .date-pill {{
    margin-top: 10px;
    background: {prod['ribbon_color']}; color: #FFF;
    font-size: 17px; font-weight: 800;
    padding: 7px 24px; border-radius: 20px;
    letter-spacing: 2px; text-transform: uppercase;
    border: 2px solid #E6A26B;
    box-shadow: 0 4px 14px rgba(74, 21, 37, 0.22);
    width: fit-content;
  }}
  .hero-title {{
    font-family: 'Playfair Display', serif;
    font-size: 48px; font-weight: 800;
    color: #381A22; line-height: 1.1;
    margin: 6px 0;
  }}
  .price-box {{
    display: flex; align-items: center; gap: 20px;
  }}
  .price-seal {{
    width: 200px; height: 200px;
    border-radius: 50%;
    background: {prod['seal_grad']};
    border: 4px solid #FFF8F0;
    box-shadow: 0 14px 34px rgba(0, 0, 0, 0.35);
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    color: #FFF; text-align: center;
  }}
  .seal-old-price {{
    font-size: 26px; font-weight: 700;
    color: #FFF3E0; text-decoration: line-through;
    opacity: 1; margin-bottom: 2px;
  }}
  .seal-price-row {{
    display: flex; align-items: baseline; justify-content: center; gap: 3px;
  }}
  .seal-price {{
    font-family: 'Playfair Display', serif;
    font-size: {p_size}; font-weight: 900;
    line-height: 0.95; color: #FFFFFF;
    text-shadow: 0 3px 10px rgba(0,0,0,0.28);
  }}
  .seal-cur {{
    font-family: 'Montserrat', sans-serif;
    font-size: {c_size}; font-weight: 800;
    color: #FFF8E1;
  }}
  .seal-star {{
    font-size: {star_size}; font-weight: 900;
    color: #FFF8E1; margin-left: 2px;
    vertical-align: super; line-height: 1;
  }}
  .footer-col {{
    display: flex; flex-direction: column;
  }}
  .footer-text {{
    font-size: 16px; font-weight: 800;
    letter-spacing: 1.5px; color: #4A2818;
    text-transform: uppercase;
  }}
  .footer-sub {{
    font-size: 14px; font-weight: 600;
    color: #8C624E; margin-top: 3px;
  }}
  .right-col {{
    width: 620px; height: 100%;
    display: flex; align-items: center; justify-content: center;
    padding-right: 18px;
    position: relative; z-index: 5;
  }}
  .food-card {{
    width: 600px; height: 600px;
    border-radius: 24px;
    overflow: hidden;
    box-shadow: 0 20px 48px rgba(70, 35, 20, 0.24), 0 0 0 2px rgba(230, 200, 170, 0.75);
    background: #FFF;
  }}
  .food-img {{
    width: 100%; height: 100%;
    object-fit: cover;
    display: block;
  }}
</style>
</head>
<body>
  {PATTERN_OVERLAY}
  <div class="left-col">
    <div>
      <div class="logo-title">St Klemens</div>
      <div class="logo-sub">Cukiernia &amp; Kawiarnia</div>
    </div>
    <div class="hero-title">{prod.get('title_html', prod['title'])}</div>
    <div class="price-box">
      <div class="price-seal">
        <div class="seal-old-price">{prod['old_price']} zł<span class="old-star">*</span></div>
        <div class="seal-price-row">
          <span class="seal-price">{prod['new_price']}</span>
          <span class="seal-cur">zł{prod.get('unit', '')}</span>
        </div>
      </div>
    </div>
    <div class="footer-col">
      <div class="date-pill">7 &ndash; 13 GRUDNIA 2026</div>
      <div class="footer-text">ST KLEMENS &bull; PARK HANDLOWY BIG &bull; GORZÓW WLKP.</div>
      <div class="footer-sub">Promocja obowiązuje od 7 do 13 grudnia 2026, lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni</div>
    </div>
  </div>
  <div class="right-col">
    <div class="food-card">
      <img src="{prod['b64']}" class="food-img">
    </div>
  </div>
</body>
</html>"""

# ==============================================================================
# 5. TV 55" SCREEN (1920 x 1080 & 3840 x 2160)
# ==============================================================================
def html_tv_screen(prod, w=1920, h=1080):
    scale = w / 1920
    is_long = len(prod['new_price']) >= 5
    p_size = f"{int(105*scale)}px" if is_long else f"{int(126*scale)}px"
    c_size = f"{int(34*scale)}px" if is_long else f"{int(40*scale)}px"
    star_size = f"{int(40*scale)}px" if is_long else f"{int(46*scale)}px"
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  {FONT_IMPORTS}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{
    width: {w}px; height: {h}px;
    {BG_STYLE}
    font-family: 'Plus Jakarta Sans', sans-serif;
    position: relative; overflow: hidden;
    color: #2D1A16;
    display: flex; flex-direction: row; align-items: center;
  }}
  .left-col {{
    flex: 1; height: 100%;
    padding-left: {int(90*scale)}px;
    display: flex; flex-direction: column; justify-content: center;
    z-index: 10;
  }}
  .logo-title {{
    font-family: 'Playfair Display', serif;
    font-size: {int(74*scale)}px; font-weight: 700; line-height: 1.15;
    color: #1F1714; letter-spacing: {int(4*scale)}px;
  }}
  .logo-sub {{
    font-size: {int(26*scale)}px; font-weight: 700;
    color: #8C624E; letter-spacing: {int(7*scale)}px;
    margin-top: {int(4*scale)}px; text-transform: uppercase;
  }}
  .date-pill {{
    margin-top: {int(22*scale)}px;
    background: {prod['ribbon_color']}; color: #FFF;
    font-size: {int(27*scale)}px; font-weight: 800;
    padding: {int(11*scale)}px {int(38*scale)}px; border-radius: {int(32*scale)}px;
    letter-spacing: {int(2.5*scale)}px; text-transform: uppercase;
    border: {int(2.5*scale)}px solid #E6A26B;
    box-shadow: 0 {int(8*scale)}px {int(22*scale)}px rgba(74, 21, 37, 0.25);
    width: fit-content;
  }}
  .hero-title {{
    font-family: 'Playfair Display', serif;
    font-size: {int(82*scale)}px; font-weight: 800;
    color: #381A22; line-height: 1.08;
    margin-top: {int(26*scale)}px;
    max-width: {int(840*scale)}px;
  }}
  .seal-wrap {{
    margin-top: {int(30*scale)}px;
    display: flex; align-items: center; gap: {int(30*scale)}px;
  }}
  .price-seal {{
    width: {int(350*scale)}px; height: {int(350*scale)}px;
    border-radius: 50%;
    background: {prod['seal_grad']};
    border: {int(6*scale)}px solid #FFF8F0;
    box-shadow: 0 {int(20*scale)}px {int(48*scale)}px rgba(0, 0, 0, 0.36);
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    color: #FFF; text-align: center;
  }}
  .seal-old-price {{
    font-size: {int(40*scale)}px; font-weight: 700;
    color: #FFF3E0; text-decoration: line-through;
    opacity: 1; margin-bottom: {int(2*scale)}px;
  }}
  .seal-price-row {{
    display: flex; align-items: baseline; justify-content: center; gap: {int(4*scale)}px;
  }}
  .seal-price {{
    font-family: 'Playfair Display', serif;
    font-size: {p_size}; font-weight: 900;
    line-height: 0.95; color: #FFFFFF;
    text-shadow: 0 {int(4*scale)}px {int(14*scale)}px rgba(0,0,0,0.3);
  }}
  .seal-cur {{
    font-family: 'Montserrat', sans-serif;
    font-size: {c_size}; font-weight: 800;
    color: #FFF8E1;
  }}
  .seal-star {{
    font-size: {star_size}; font-weight: 900;
    color: #FFF8E1; margin-left: {int(2*scale)}px;
    vertical-align: super; line-height: 1;
  }}
  .footer-col {{
    margin-top: {int(34*scale)}px;
  }}
  .footer-text {{
    font-size: {int(23*scale)}px; font-weight: 800;
    letter-spacing: {int(2*scale)}px; color: #4A2818;
    text-transform: uppercase;
  }}
  .footer-sub {{
    font-size: {int(22*scale)}px; font-weight: 600;
    color: #8C624E; margin-top: {int(6*scale)}px;
  }}
  .right-col {{
    height: 100%; flex-shrink: 0;
    display: flex; align-items: center; justify-content: center;
    padding-right: {int(35*scale)}px;
    position: relative; z-index: 5;
  }}
  .food-card {{
    width: {int(920*scale)}px; height: {int(1010*scale)}px;
    border-radius: {int(36*scale)}px;
    overflow: hidden;
    box-shadow: 0 {int(28*scale)}px {int(65*scale)}px rgba(70, 35, 20, 0.28), 0 0 0 {int(3*scale)}px rgba(230, 200, 170, 0.85);
    background: #FFF;
  }}
  .food-img {{
    width: 100%; height: 100%;
    object-fit: cover;
    display: block;
  }}
</style>
</head>
<body>
  {PATTERN_OVERLAY}
  <div class="left-col">
    <div class="logo-title">St Klemens</div>
    <div class="logo-sub">Cukiernia &amp; Kawiarnia</div>
    <div class="hero-title">{prod.get('title_html', prod['title'])}</div>
    <div class="seal-wrap">
      <div class="price-seal">
        <div class="seal-old-price">{prod['old_price']} zł<span class="old-star">*</span></div>
        <div class="seal-price-row">
          <span class="seal-price">{prod['new_price']}</span>
          <span class="seal-cur">zł{prod.get('unit', '')}</span>
        </div>
      </div>
    </div>
    <div class="footer-col">
      <div class="date-pill">7 &ndash; 13 GRUDNIA 2026 &bull; CAŁY TYDZIEŃ</div>
      <div class="footer-text">ST KLEMENS &bull; PARK HANDLOWY BIG &bull; GORZÓW WIELKOPOLSKI</div>
      <div class="footer-sub">Promocja obowiązuje od 7 do 13 grudnia 2026, lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni</div>
    </div>
  </div>
  <div class="right-col">
    <div class="food-card">
      <img src="{prod['b64']}" class="food-img">
    </div>
  </div>
</body>
</html>"""

# ==============================================================================
# 6. TV 55" PLANSZA ZBIORCZA 4w1 (1920 x 1080 & 3840 x 2160)
# ==============================================================================
def html_tv_screen_summary(w=1920, h=1080):
    scale = w / 1920
    cards_html = ""
    for p in SUMMARY_PRODUCTS:
        is_long = len(p['new_price']) >= 5
        c_font = f"{int(46*scale)}px" if is_long else f"{int(54*scale)}px"
        cards_html += f"""
        <div class="summary-card">
          <div class="card-title">{p.get('title_html', p['title'])}</div>
          <div class="card-img-wrap">
            <img src="{p['b64']}" class="card-img">
            <div class="card-seal">
              <div class="c-old">{p['old_price']} zł<span class="old-star">*</span></div>
              <div class="c-new-row">
                <span class="c-new" style="font-size:{c_font};">{p['new_price']}</span><span class="c-cur">zł{p.get('unit', '')}</span>
              </div>
            </div>
          </div>
        </div>
        """
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  {FONT_IMPORTS}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{
    width: {w}px; height: {h}px;
    {BG_STYLE}
    font-family: 'Plus Jakarta Sans', sans-serif;
    position: relative; overflow: hidden;
    color: #2D1A16;
    display: flex; flex-direction: column; align-items: center; justify-content: space-between;
    padding: {int(24*scale)}px {int(46*scale)}px {int(20*scale)}px;
  }}
  .header-wrap {{
    display: flex; flex-direction: column; align-items: center;
    position: relative; z-index: 10;
  }}
  .logo-title {{
    font-family: 'Playfair Display', serif;
    font-size: {int(60*scale)}px; font-weight: 700; line-height: 1.15;
    color: #1F1714; letter-spacing: {int(4*scale)}px;
  }}
  .logo-sub {{
    font-size: {int(22*scale)}px; font-weight: 700;
    color: #8C624E; letter-spacing: {int(6*scale)}px;
    margin-top: {int(2*scale)}px; text-transform: uppercase;
  }}
  .top-pill {{
    margin-top: {int(10*scale)}px;
    background: #4A1525; color: #FFF;
    font-size: {int(24*scale)}px; font-weight: 800;
    padding: {int(8*scale)}px {int(38*scale)}px; border-radius: {int(28*scale)}px;
    letter-spacing: {int(2*scale)}px; text-transform: uppercase;
    border: {int(2*scale)}px solid #E6A26B;
    box-shadow: 0 {int(6*scale)}px {int(18*scale)}px rgba(74, 21, 37, 0.25);
  }}
  .cards-row {{
    display: flex; justify-content: center; gap: {int(24*scale)}px;
    width: 100%; position: relative; z-index: 10;
  }}
  .summary-card {{
    width: {int(600*scale)}px;
    display: flex; flex-direction: column; align-items: center;
  }}
  .card-img-wrap {{
    width: {int(600*scale)}px; height: {int(610*scale)}px;
    border-radius: {int(26*scale)}px;
    overflow: hidden;
    position: relative;
    box-shadow: 0 {int(18*scale)}px {int(46*scale)}px rgba(70, 35, 20, 0.24), 0 0 0 {int(2.5*scale)}px rgba(230, 200, 170, 0.85);
    background: #FFF;
  }}
  .card-img {{
    width: 100%; height: 100%; object-fit: cover; display: block;
  }}
  .card-seal {{
    position: absolute;
    top: {int(18*scale)}px; right: {int(18*scale)}px;
    width: {int(225*scale)}px; height: {int(225*scale)}px;
    border-radius: 50%;
    background: linear-gradient(135deg, #FF6F00 0%, #E65100 55%, #BF360C 100%);
    border: {int(3.5*scale)}px solid #FFF8F0;
    box-shadow: 0 {int(12*scale)}px {int(30*scale)}px rgba(0, 0, 0, 0.38);
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    color: #FFF; text-align: center;
  }}
  .c-old {{
    font-size: {int(23*scale)}px; font-weight: 700;
    color: #FFF3E0; text-decoration: line-through;
  }}
  .c-new-row {{
    display: flex; align-items: baseline; justify-content: center; gap: {int(2*scale)}px;
  }}
  .c-new {{
    font-family: 'Playfair Display', serif;
    font-weight: 900;
    line-height: 0.95; color: #FFF;
  }}
  .c-cur {{
    font-family: 'Montserrat', sans-serif;
    font-size: {int(19*scale)}px; font-weight: 800;
    color: #FFF8E1;
  }}
  .c-star {{
    font-size: {int(21*scale)}px; font-weight: 900;
    color: #FFF8E1; vertical-align: super; line-height: 1;
  }}
  .card-title {{
    font-family: 'Playfair Display', serif;
    font-size: {int(38*scale)}px; font-weight: 800;
    color: #381A22; text-align: center;
    margin-bottom: {int(12*scale)}px;
    line-height: 1.1;
    height: {int(86*scale)}px;
    display: flex; align-items: flex-end; justify-content: center;
  }}
  .footer-wrap {{
    display: flex; flex-direction: column; align-items: center;
    position: relative; z-index: 10;
  }}
  .footer-main {{
    font-size: {int(26*scale)}px; font-weight: 800;
    letter-spacing: {int(2.5*scale)}px; color: #4A2818;
    text-transform: uppercase;
  }}
  .footer-sub {{
    font-size: {int(21*scale)}px; font-weight: 600;
    color: #8C624E; margin-top: {int(4*scale)}px;
  }}
</style>
</head>
<body>
  {PATTERN_OVERLAY}
  <div class="header-wrap">
    <div class="logo-title">St Klemens</div>
    <div class="logo-sub">Cukiernia &amp; Kawiarnia</div>
  </div>
  <div class="cards-row">
    {cards_html}
  </div>
  <div class="footer-wrap">
    <div class="top-pill">HITY TYGODNIA &bull; 7 &ndash; 13 GRUDNIA 2026</div>
    <div class="footer-main">ST KLEMENS &bull; PARK HANDLOWY BIG &bull; GORZÓW WIELKOPOLSKI</div>
    <div class="footer-sub">Promocja obowiązuje od 7 do 13 grudnia 2026, lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni</div>
  </div>
</body>
</html>"""

# ==============================================================================
# 7. ULOTKA A6 DRUK 300 DPI ZE SPADAMI 2mm (1287 x 1795 px)
# ==============================================================================
def html_flyer_a6_single(prod):
    p_size = "115px" if len(prod['new_price']) <= 4 else "102px"
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  {FONT_IMPORTS}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{
    width: 1287px; height: 1795px;
    {BG_STYLE}
    font-family: 'Plus Jakarta Sans', sans-serif;
    position: relative; overflow: hidden;
    color: #2D1A16;
    display: flex; flex-direction: column; align-items: center;
  }}
  .safe-box {{
    width: 1240px; height: 1748px;
    margin: 23px auto;
    position: relative;
    display: flex; flex-direction: column; align-items: center;
    padding: 36px 34px 30px;
  }}
  .header {{
    display: flex; flex-direction: column; align-items: center;
    position: relative; z-index: 10;
  }}
  .logo-title {{
    font-family: 'Playfair Display', serif;
    font-size: 70px; font-weight: 700; line-height: 1.15;
    color: #1F1714; letter-spacing: 4px;
  }}
  .logo-sub {{
    font-size: 23px; font-weight: 700;
    color: #8C624E; letter-spacing: 6px;
    margin-top: 3px; text-transform: uppercase;
  }}
  .date-pill {{
    margin-top: 18px;
    background: {prod['ribbon_color']}; color: #FFF;
    font-size: 26px; font-weight: 800;
    padding: 12px 48px; border-radius: 32px;
    letter-spacing: 2.5px; text-transform: uppercase;
    border: 2.5px solid #E6A26B;
    box-shadow: 0 8px 24px rgba(74, 21, 37, 0.28);
    position: relative; z-index: 10;
  }}
  .hero-title-wrap {{
    margin-top: 20px;
    text-align: center;
    position: relative; z-index: 10;
    max-width: 1148px;
  }}
  .hero-title {{
    font-family: 'Playfair Display', serif;
    font-size: 72px; font-weight: 800;
    color: #381A22; line-height: 1.1;
  }}
  .food-wrap {{
    position: relative;
    flex: 1; min-height: 0;
    width: 100%;
    margin: 20px 0 22px;
    z-index: 5;
  }}
  .food-card {{
    position: absolute; inset: 0;
    border-radius: 32px;
    overflow: hidden;
    box-shadow: 0 28px 65px rgba(70, 35, 20, 0.26), 0 0 0 3px rgba(230, 200, 170, 0.85);
    background: #FFF;
  }}
  .food-img {{
    width: 100%; height: 100%;
    object-fit: cover;
    display: block;
  }}
  .price-seal {{
    position: absolute;
    top: 30px; right: 30px;
    width: 370px; height: 370px;
    border-radius: 50%;
    background: {prod['seal_grad']};
    border: 6px solid #FFF8F0;
    box-shadow: 0 22px 50px rgba(0, 0, 0, 0.4);
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    color: #FFF; z-index: 15;
    text-align: center;
    padding: 16px;
  }}
  .seal-old-price {{
    font-size: 40px; font-weight: 700;
    color: #FFF3E0; text-decoration: line-through;
    opacity: 1; margin-bottom: 2px;
  }}
  .seal-price-row {{
    display: flex; align-items: baseline; justify-content: center; gap: 4px;
  }}
  .seal-price {{
    font-family: 'Playfair Display', serif;
    font-size: {p_size}; font-weight: 900;
    line-height: 0.95; color: #FFFFFF;
    text-shadow: 0 4px 12px rgba(0,0,0,0.3);
  }}
  .seal-cur {{
    font-family: 'Montserrat', sans-serif;
    font-size: 40px; font-weight: 800;
    color: #FFF8E1;
  }}
  .seal-star {{
    font-size: 44px; font-weight: 900;
    color: #FFF8E1; margin-left: 2px;
    vertical-align: super; line-height: 1;
  }}
  .footer-bar {{
    display: flex; flex-direction: column; align-items: center;
    z-index: 10;
  }}
  .footer-text {{
    font-size: 30px; font-weight: 800;
    letter-spacing: 2px; color: #4A2818;
    text-transform: uppercase;
  }}
  .footer-sub {{
    font-size: 24px; font-weight: 600;
    color: #8C624E; margin-top: 8px;
    letter-spacing: 0.5px;
  }}
</style>
</head>
<body>
  {PATTERN_OVERLAY}
  <div class="safe-box">
    <div class="header">
      <div class="logo-title">St Klemens</div>
      <div class="logo-sub">Cukiernia &amp; Kawiarnia</div>
    </div>
    <div class="hero-title-wrap">
      <div class="hero-title">{prod.get('title_html', prod['title'])}</div>
    </div>
    <div class="food-wrap">
      <div class="food-card">
        <img src="{prod['b64']}" class="food-img">
      </div>
      <div class="price-seal">
        <div class="seal-old-price">{prod['old_price']} zł<span class="old-star">*</span></div>
        <div class="seal-price-row">
          <span class="seal-price">{prod['new_price']}</span>
          <span class="seal-cur">zł{prod.get('unit', '')}</span>
        </div>
      </div>
    </div>
    <div class="footer-bar">
      <div class="date-pill">7 &ndash; 13 GRUDNIA 2026 &bull; CAŁY TYDZIEŃ</div>
      <div class="footer-text">ST KLEMENS &bull; PARK HANDLOWY BIG &bull; GORZÓW WIELKOPOLSKI</div>
      <div class="footer-sub">Promocja obowiązuje od 7 do 13 grudnia 2026, lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni</div>
    </div>
  </div>
</body>
</html>"""

# ==============================================================================
# 8. ULOTKA A6 DRUK 300 DPI ZBIORCZA 4w1 (1287 x 1795 px)
# ==============================================================================
def html_flyer_a6_summary():
    items_html = ""
    for p in SUMMARY_PRODUCTS:
        is_long = len(p['new_price']) >= 5
        i_font = "54px" if is_long else "66px"
        items_html += f"""
        <div class="row-item">
          <div class="item-name">{p.get('title_html', p['title'])}</div>
          <div class="item-body">
            <div class="item-img-card">
              <img src="{p['b64']}" class="item-img">
            </div>
            <div class="item-details">
              <div class="item-tag">{p['badge_tag']}</div>
            </div>
            <div class="item-seal">
              <div class="i-old">{p['old_price']} zł<span class="old-star">*</span></div>
              <div class="i-price-row">
                <span class="i-new" style="font-size:{i_font};">{p['new_price']}</span><span class="i-cur">zł{p.get('unit', '')}</span>
              </div>
            </div>
          </div>
        </div>
        """
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  {FONT_IMPORTS}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{
    width: 1287px; height: 1795px;
    {BG_STYLE}
    font-family: 'Plus Jakarta Sans', sans-serif;
    position: relative; overflow: hidden;
    color: #2D1A16;
    display: flex; flex-direction: column; align-items: center;
  }}
  .safe-box {{
    width: 1240px; height: 1748px;
    margin: 23px auto;
    position: relative;
    display: flex; flex-direction: column; align-items: center;
    padding: 28px 24px 26px;
  }}
  .header {{
    display: flex; flex-direction: column; align-items: center;
    position: relative; z-index: 10;
  }}
  .logo-title {{
    font-family: 'Playfair Display', serif;
    font-size: 70px; font-weight: 700; line-height: 1.15;
    color: #1F1714; letter-spacing: 4px;
  }}
  .logo-sub {{
    font-size: 23px; font-weight: 700;
    color: #8C624E; letter-spacing: 6px;
    margin-top: 3px; text-transform: uppercase;
  }}
  .date-pill {{
    margin-top: 16px;
    background: #4A1525; color: #FFF;
    font-size: 26px; font-weight: 800;
    padding: 10px 48px; border-radius: 32px;
    letter-spacing: 2.5px; text-transform: uppercase;
    border: 2.5px solid #E6A26B;
    box-shadow: 0 8px 22px rgba(74, 21, 37, 0.28);
  }}
  .promo-banner {{
    margin-top: 8px;
    font-family: 'Playfair Display', serif;
    font-size: 44px; font-weight: 800; line-height: 1.15;
    color: #C2185B; letter-spacing: 1px;
  }}
  .items-container {{
    width: 100%;
    flex: 1; min-height: 0;
    display: flex; flex-direction: column; gap: 18px;
    margin: 18px 0 20px;
  }}
  .row-item {{
    flex: 1; min-height: 0;
    display: flex; flex-direction: column;
    background: rgba(255, 255, 255, 0.85);
    border-radius: 24px;
    padding: 12px 22px 16px;
    box-shadow: 0 12px 30px rgba(70, 35, 20, 0.12), 0 0 0 2px rgba(230, 200, 170, 0.65);
    position: relative;
  }}
  .item-body {{
    flex: 1; min-height: 0;
    display: flex; align-items: center;
  }}
  .item-img-card {{
    height: 100%; aspect-ratio: 1.4 / 1;
    border-radius: 20px;
    overflow: hidden;
    flex-shrink: 0;
    box-shadow: 0 8px 22px rgba(0,0,0,0.18);
  }}
  .item-img {{
    width: 100%; height: 100%; object-fit: cover; display: block;
  }}
  .item-details {{
    flex: 1; padding: 0 18px;
    display: flex; flex-direction: column; justify-content: center;
    text-align: center;
  }}
  .item-tag {{
    font-size: 24px; font-weight: 800;
    color: #9C005B; letter-spacing: 2px;
    text-transform: uppercase; line-height: 1.35;
  }}
  .item-name {{
    font-family: 'Playfair Display', serif;
    font-size: 46px; font-weight: 800;
    color: #2D1A16; line-height: 1.1;
    margin-bottom: 10px; white-space: nowrap;
  }}
  .item-seal {{
    width: 270px; height: 270px;
    border-radius: 50%;
    background: linear-gradient(135deg, #FF6F00 0%, #E65100 55%, #BF360C 100%);
    border: 4.5px solid #FFF8F0;
    box-shadow: 0 14px 32px rgba(0, 0, 0, 0.32);
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    color: #FFF; text-align: center; flex-shrink: 0;
  }}
  .i-old {{
    font-size: 28px; font-weight: 700;
    color: #FFF3E0; text-decoration: line-through;
  }}
  .i-price-row {{
    display: flex; align-items: baseline; justify-content: center; gap: 3px;
  }}
  .i-new {{
    font-family: 'Playfair Display', serif;
    font-weight: 900;
    line-height: 0.95; color: #FFF;
  }}
  .i-cur {{
    font-family: 'Montserrat', sans-serif;
    font-size: 23px; font-weight: 800;
    color: #FFF8E1;
  }}
  .i-star {{
    font-size: 26px; font-weight: 900;
    color: #FFF8E1; vertical-align: super; line-height: 1;
  }}
  .footer {{
    display: flex; flex-direction: column; align-items: center;
    position: relative; z-index: 10;
  }}
  .f-main {{
    font-size: 30px; font-weight: 800;
    letter-spacing: 2px; color: #4A2818;
    text-transform: uppercase; text-align: center;
  }}
  .f-sub {{
    font-size: 24px; font-weight: 600;
    color: #8C624E; margin-top: 6px;
    letter-spacing: 0.5px;
  }}
</style>
</head>
<body>
  {PATTERN_OVERLAY}
  <div class="safe-box">
    <div class="header">
      <div class="logo-title">St Klemens</div>
      <div class="logo-sub">Cukiernia &amp; Kawiarnia</div>
      <div class="promo-banner">Zapraszamy na wyjątkowe smaki!</div>
    </div>
    <div class="items-container">
      {items_html}
    </div>
    <div class="footer">
      <div class="date-pill">7 &ndash; 13 GRUDNIA 2026 &bull; CAŁY TYDZIEŃ</div>
      <div class="f-main">ST KLEMENS &bull; PARK HANDLOWY BIG &bull; GORZÓW WIELKOPOLSKI</div>
      <div class="f-sub">Promocja obowiązuje od 7 do 13 grudnia 2026, lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni</div>
    </div>
  </div>
</body>
</html>"""

# ==============================================================================
# 9. SOCIAL MEDIA SUMMARY POSTS (SQUARE 1080x1080 & PORTRAIT 1080x1350)
# ==============================================================================
def html_social_summary_square():
    items_html = ""
    for p in SUMMARY_PRODUCTS:
        items_html += f"""
        <div class="s-card">
          <div class="s-title">{p.get('title_html', p['title'])}</div>
          <div class="s-img-wrap">
            <img src="{p.get('b64_tall', p['b64'])}" class="s-img">
            <div class="s-seal">
              <span class="s-old">{p['old_price']} zł<span class="old-star">*</span></span>
              <span class="s-new-row"><span class="s-new">{p['new_price']}</span><span class="s-cur">zł{p.get('unit', '')}</span></span>
            </div>
          </div>
        </div>
        """
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  {FONT_IMPORTS}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{
    width: 1080px; height: 1080px;
    {BG_STYLE}
    font-family: 'Plus Jakarta Sans', sans-serif;
    position: relative; overflow: hidden;
    color: #2D1A16;
    display: flex; flex-direction: column; align-items: center;
    padding: 20px 30px 16px;
  }}
  .top-box {{
    display: flex; flex-direction: column; align-items: center;
  }}
  .logo-title {{
    font-family: 'Playfair Display', serif;
    font-size: 46px; font-weight: 700; line-height: 1.15;
    color: #1F1714; letter-spacing: 3px;
  }}
  .logo-sub {{
    font-size: 16px; font-weight: 700;
    color: #8C624E; letter-spacing: 5px;
    margin-top: 1px; text-transform: uppercase;
  }}
  .date-pill {{
    margin-top: 9px;
    background: #4A1525; color: #FFF;
    font-size: 19px; font-weight: 800;
    padding: 7px 30px; border-radius: 22px;
    letter-spacing: 2px; text-transform: uppercase;
    border: 2px solid #E6A26B;
  }}
  .cards-grid {{
    display: flex; justify-content: center; gap: 15px;
    width: 100%;
    flex: 1; min-height: 0;
    margin: 14px 0 12px;
  }}
  .s-card {{
    width: 330px; height: 100%;
    display: flex; flex-direction: column; align-items: center;
  }}
  .s-img-wrap {{
    width: 100%; flex: 1; min-height: 0;
    border-radius: 20px; overflow: hidden; position: relative;
    box-shadow: 0 14px 34px rgba(70, 35, 20, 0.22), 0 0 0 2px rgba(230, 200, 170, 0.75);
    background: #FFF;
  }}
  .s-img {{
    width: 100%; height: 100%; object-fit: cover; display: block;
  }}
  .s-seal {{
    position: absolute; bottom: 14px; left: 50%; transform: translateX(-50%);
    background: linear-gradient(135deg, #FF6F00 0%, #E65100 55%, #BF360C 100%);
    border: 3px solid #FFF8F0; border-radius: 16px;
    padding: 6px 22px 8px; color: #FFF;
    box-shadow: 0 8px 20px rgba(0,0,0,0.35);
    display: flex; flex-direction: column; align-items: center;
    white-space: nowrap;
  }}
  .s-old {{
    font-size: 20px; font-weight: 700; color: #FFF3E0; text-decoration: line-through;
  }}
  .s-new-row {{
    display: flex; align-items: baseline; gap: 3px; font-size: 24px; font-weight: 900;
  }}
  .s-new {{
    font-family: 'Playfair Display', serif; font-size: 46px; line-height: 1;
  }}
  .s-cur {{
    font-family: 'Montserrat', sans-serif; font-size: 21px;
  }}
  .s-title {{
    font-family: 'Playfair Display', serif;
    font-size: 27px; font-weight: 800; color: #381A22;
    text-align: center; margin-bottom: 10px; line-height: 1.08;
    height: 60px; display: flex; align-items: center; justify-content: center;
  }}
  .bot-box {{
    display: flex; flex-direction: column; align-items: center;
  }}
  .bot-main {{
    font-size: 24px; font-weight: 800; letter-spacing: 2px; color: #4A2818; text-transform: uppercase;
  }}
  .bot-sub {{
    font-size: 18px; font-weight: 600; color: #8C624E; margin-top: 3px;
  }}
</style>
</head>
<body>
  {PATTERN_OVERLAY}
  <div class="top-box">
    <div class="logo-title">St Klemens</div>
    <div class="logo-sub">Cukiernia &amp; Kawiarnia</div>
  </div>
  <div class="cards-grid">
    {items_html}
  </div>
  <div class="bot-box">
    <div class="date-pill">PROMOCJE TYGODNIA &bull; 7 &ndash; 13 GRUDNIA 2026</div>
    <div class="bot-main">ST KLEMENS &bull; PARK HANDLOWY BIG &bull; GORZÓW WIELKOPOLSKI</div>
    <div class="bot-sub">Promocja obowiązuje od 7 do 13 grudnia 2026, lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni</div>
  </div>
</body>
</html>"""

def html_social_summary_portrait():
    items_html = ""
    for p in SUMMARY_PRODUCTS:
        _ts = ' style="font-size:23px"' if len(p['title']) > 30 else ''
        items_html += f"""
        <div class="s-card">
          <div class="s-title"{_ts}>{p.get('title_html', p['title'])}</div>
          <div class="s-img-wrap">
            <img src="{p.get('b64_tall', p['b64'])}" class="s-img">
            <div class="s-seal">
              <span class="s-old">{p['old_price']} zł<span class="old-star">*</span></span>
              <span class="s-new-row"><span class="s-new">{p['new_price']}</span><span class="s-cur">zł{p.get('unit', '')}</span></span>
            </div>
          </div>
        </div>
        """
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  {FONT_IMPORTS}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{
    width: 1080px; height: 1350px;
    {BG_STYLE}
    font-family: 'Plus Jakarta Sans', sans-serif;
    position: relative; overflow: hidden;
    color: #2D1A16;
    display: flex; flex-direction: column; align-items: center;
    padding: 26px 30px 20px;
  }}
  .top-box {{
    display: flex; flex-direction: column; align-items: center;
  }}
  .logo-title {{
    font-family: 'Playfair Display', serif;
    font-size: 54px; font-weight: 700; line-height: 1.15;
    color: #1F1714; letter-spacing: 3.5px;
  }}
  .logo-sub {{
    font-size: 19px; font-weight: 700;
    color: #8C624E; letter-spacing: 5px;
    margin-top: 2px; text-transform: uppercase;
  }}
  .date-pill {{
    margin-top: 12px;
    background: #4A1525; color: #FFF;
    font-size: 21px; font-weight: 800;
    padding: 8px 34px; border-radius: 24px;
    letter-spacing: 2px; text-transform: uppercase;
    border: 2px solid #E6A26B;
  }}
  .cards-grid {{
    display: flex; justify-content: center; gap: 15px;
    width: 100%;
    flex: 1; min-height: 0;
    margin: 18px 0 16px;
  }}
  .s-card {{
    width: 330px; height: 100%;
    display: flex; flex-direction: column; align-items: center;
  }}
  .s-img-wrap {{
    width: 100%; flex: 1; min-height: 0;
    border-radius: 22px; overflow: hidden; position: relative;
    box-shadow: 0 16px 40px rgba(70, 35, 20, 0.24), 0 0 0 2px rgba(230, 200, 170, 0.75);
    background: #FFF;
  }}
  .s-img {{
    width: 100%; height: 100%; object-fit: cover; display: block;
  }}
  .s-seal {{
    position: absolute; bottom: 18px; left: 50%; transform: translateX(-50%);
    background: linear-gradient(135deg, #FF6F00 0%, #E65100 55%, #BF360C 100%);
    border: 3.5px solid #FFF8F0; border-radius: 18px;
    padding: 8px 24px 10px; color: #FFF;
    box-shadow: 0 10px 24px rgba(0,0,0,0.38);
    display: flex; flex-direction: column; align-items: center;
    white-space: nowrap;
  }}
  .s-old {{
    font-size: 22px; font-weight: 700; color: #FFF3E0; text-decoration: line-through;
  }}
  .s-new-row {{
    display: flex; align-items: baseline; gap: 3px; font-size: 26px; font-weight: 900;
  }}
  .s-new {{
    font-family: 'Playfair Display', serif; font-size: 52px; line-height: 1;
  }}
  .s-cur {{
    font-family: 'Montserrat', sans-serif; font-size: 23px;
  }}
  .s-title {{
    font-family: 'Playfair Display', serif;
    font-size: 30px; font-weight: 800; color: #381A22;
    text-align: center; margin-bottom: 12px; line-height: 1.08;
    height: 66px; display: flex; align-items: center; justify-content: center;
  }}
  .bot-box {{
    display: flex; flex-direction: column; align-items: center;
  }}
  .bot-main {{
    font-size: 26px; font-weight: 800; letter-spacing: 2px; color: #4A2818; text-transform: uppercase;
  }}
  .bot-sub {{
    font-size: 20px; font-weight: 600; color: #8C624E; margin-top: 4px;
  }}
</style>
</head>
<body>
  {PATTERN_OVERLAY}
  <div class="top-box">
    <div class="logo-title">St Klemens</div>
    <div class="logo-sub">Cukiernia &amp; Kawiarnia</div>
  </div>
  <div class="cards-grid">
    {items_html}
  </div>
  <div class="bot-box">
    <div class="date-pill">PROMOCJE TYGODNIA &bull; 7 &ndash; 13 GRUDNIA 2026</div>
    <div class="bot-main">ST KLEMENS &bull; PARK HANDLOWY BIG &bull; GORZÓW WIELKOPOLSKI</div>
    <div class="bot-sub">Promocja obowiązuje od 7 do 13 grudnia 2026, lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni</div>
  </div>
</body>
</html>"""

def html_social_summary_stories():
    items_html = ""
    for p in SUMMARY_PRODUCTS:
        is_long = len(p['new_price']) >= 5
        st_font = "52px" if is_long else "62px"
        items_html += f"""
        <div class="row-story-item">
          <div class="story-name">{p.get('title_html', p['title'])}</div>
          <div class="story-body">
            <div class="story-img-box">
              <img src="{p['b64']}" class="s-img">
            </div>
            <div class="story-info">
              <div class="story-tag">{p['badge_tag']}</div>
            </div>
            <div class="story-seal">
              <div class="st-old">{p['old_price']} zł<span class="old-star">*</span></div>
              <div class="st-new-row"><span class="st-new" style="font-size:{st_font};">{p['new_price']}</span><span class="st-cur">zł{p.get('unit', '')}</span></div>
            </div>
          </div>
        </div>
        """
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  {FONT_IMPORTS}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{
    width: 1080px; height: 1920px;
    {BG_STYLE}
    font-family: 'Plus Jakarta Sans', sans-serif;
    position: relative; overflow: hidden;
    color: #2D1A16;
    display: flex; flex-direction: column; align-items: center;
    padding: 84px 32px 76px;
  }}
  .top-box {{
    display: flex; flex-direction: column; align-items: center;
  }}
  .logo-title {{
    font-family: 'Playfair Display', serif;
    font-size: 70px; font-weight: 700; line-height: 1.15;
    color: #1F1714; letter-spacing: 4px;
  }}
  .logo-sub {{
    font-size: 23px; font-weight: 700;
    color: #8C624E; letter-spacing: 6px;
    margin-top: 4px; text-transform: uppercase;
  }}
  .date-pill {{
    margin-top: 20px;
    background: #4A1525; color: #FFF;
    font-size: 25px; font-weight: 800;
    padding: 12px 46px; border-radius: 32px;
    letter-spacing: 2.5px; text-transform: uppercase;
    border: 2.5px solid #E6A26B;
  }}
  .headline {{
    margin-top: 18px;
    font-family: 'Playfair Display', serif;
    font-size: 56px; font-weight: 800; line-height: 1.15;
    color: #C2185B; letter-spacing: 1px;
    text-align: center;
  }}
  .items-list {{
    width: 100%;
    flex: 1; min-height: 0;
    display: flex; flex-direction: column; gap: 22px;
    margin: 24px 0 26px;
  }}
  .row-story-item {{
    flex: 1; min-height: 0;
    display: flex; flex-direction: column;
    background: rgba(255, 255, 255, 0.88);
    border-radius: 28px;
    padding: 14px 20px 18px;
    box-shadow: 0 16px 36px rgba(70, 35, 20, 0.14), 0 0 0 2px rgba(230, 200, 170, 0.65);
  }}
  .story-body {{
    flex: 1; min-height: 0;
    display: flex; align-items: center;
  }}
  .story-img-box {{
    height: 100%; aspect-ratio: 1.3 / 1;
    border-radius: 22px; overflow: hidden; flex-shrink: 0;
    box-shadow: 0 10px 24px rgba(0,0,0,0.2);
  }}
  .s-img {{
    width: 100%; height: 100%; object-fit: cover; display: block;
  }}
  .story-info {{
    flex: 1; padding: 0 14px; text-align: center;
  }}
  .story-tag {{
    font-size: 21px; font-weight: 800; color: #9C005B;
    letter-spacing: 1px; text-transform: uppercase; line-height: 1.35;
  }}
  .story-name {{
    font-family: 'Playfair Display', serif;
    font-size: 46px; font-weight: 800; color: #2D1A16; line-height: 1.08;
    margin-bottom: 12px; white-space: nowrap;
  }}
  .story-seal {{
    width: 222px; height: 222px; border-radius: 50%;
    background: linear-gradient(135deg, #FF6F00 0%, #E65100 55%, #BF360C 100%);
    border: 4.5px solid #FFF8F0;
    box-shadow: 0 14px 30px rgba(0, 0, 0, 0.32);
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    color: #FFF; text-align: center; flex-shrink: 0;
  }}
  .st-old {{
    font-size: 27px; font-weight: 700; color: #FFF3E0; text-decoration: line-through;
  }}
  .st-new-row {{
    display: flex; align-items: baseline; justify-content: center; gap: 3px; font-size: 22px; font-weight: 900;
  }}
  .st-new {{
    font-family: 'Playfair Display', serif; line-height: 0.95;
  }}
  .st-cur {{
    font-family: 'Montserrat', sans-serif; font-size: 22px;
  }}
  .bot-box {{
    display: flex; flex-direction: column; align-items: center;
  }}
  .bot-main {{
    font-size: 26px; font-weight: 800; letter-spacing: 2px; color: #4A2818; text-transform: uppercase;
  }}
  .bot-sub {{
    font-size: 22px; font-weight: 600; color: #8C624E; margin-top: 8px;
  }}
</style>
</head>
<body>
  {PATTERN_OVERLAY}
  <div class="top-box">
    <div class="logo-title">St Klemens</div>
    <div class="logo-sub">Cukiernia &amp; Kawiarnia</div>
    <div class="headline">Zapraszamy na wyjątkowe smaki!</div>
  </div>
  <div class="items-list">
    {items_html}
  </div>
  <div class="bot-box">
    <div class="date-pill">PROMOCJE TYGODNIA &bull; 7 &ndash; 13 GRUDNIA 2026</div>
    <div class="bot-main">ST KLEMENS &bull; PARK HANDLOWY BIG &bull; GORZÓW WIELKOPOLSKI</div>
    <div class="bot-sub">Promocja obowiązuje od 7 do 13 grudnia 2026, lub do wyczerpania zapasów.<br>*najniższa cena z ostatnich 30 dni</div>
  </div>
</body>
</html>"""

# ==============================================================================
# RENDER HELPER
# ==============================================================================
# Skaluje zawartość okrągłych cenówek tak, aby każdy wiersz (stara cena, nowa cena + zł*)
# maksymalnie wypełniał koło, ale żaden róg tekstu nie wychodził poza jego wnętrze.
FIT_PRICE_SEALS_JS = """
async () => {
  await document.fonts.ready;
  const SAFE = 0.90;
  const warnings = [];
  document.querySelectorAll('.price-seal, .card-seal, .item-seal, .story-seal').forEach(seal => {
    const inner = document.createElement('div');
    inner.style.cssText = 'display:flex;flex-direction:column;align-items:center;justify-content:center;white-space:nowrap;transform-origin:50% 50%;flex-shrink:0;';
    while (seal.firstChild) inner.appendChild(seal.firstChild);
    seal.appendChild(inner);
    seal.style.padding = '0';
    seal.style.overflow = 'visible';

    const s = seal.getBoundingClientRect();
    const border = parseFloat(getComputedStyle(seal).borderLeftWidth) || 0;
    const R = s.width / 2 - border;
    const i = inner.getBoundingClientRect();
    const cx = i.left + i.width / 2, cy = i.top + i.height / 2;
    let maxCorner = 0;
    Array.from(inner.children).forEach(row => {
      const r = row.getBoundingClientRect();
      for (const x of [r.left, r.right]) for (const y of [r.top, r.bottom])
        maxCorner = Math.max(maxCorner, Math.hypot(x - cx, y - cy));
    });
    const k = Math.min(1.6, (R * SAFE) / maxCorner);
    inner.style.transform = `scale(${k})`;

    // Kontrola: każdy wiersz musi leżeć wewnątrz koła
    const sc = seal.getBoundingClientRect();
    const scx = sc.left + sc.width / 2, scy = sc.top + sc.height / 2;
    Array.from(inner.children).forEach(row => {
      const r = row.getBoundingClientRect();
      for (const x of [r.left, r.right]) for (const y of [r.top, r.bottom])
        if (Math.hypot(x - scx, y - scy) > R + 0.5) warnings.push(row.textContent.trim());
    });
  });
  return warnings;
}
"""

FONT_PRELOAD_JS = """
async () => {
  const specs = ['800 26px "Plus Jakarta Sans"', '600 20px "Plus Jakarta Sans"', '700 20px "Plus Jakarta Sans"',
                 '900 20px "Plus Jakarta Sans"', '800 58px "Playfair Display"', '900 58px "Playfair Display"',
                 '700 52px "Playfair Display"', '800 30px "Montserrat"'];
  for (let i = 0; i < 3; i++) {
    await Promise.all(specs.map(f => document.fonts.load(f).catch(() => null)));
    if (specs.every(f => document.fonts.check(f))) break;
    await new Promise(r => setTimeout(r, 700));
  }
  await document.fonts.ready;
  const missing = specs.filter(f => !document.fonts.check(f));
  if (missing.length) throw new Error('Brak fontow: ' + missing.join(', '));
}
"""

def render_item(page, html_content, output_png_path, width, height, output_jpg_path=None, pdf_path=None):
    page.set_viewport_size({"width": width, "height": height})
    if XMAS:
        html_content = xmas_theme.apply(html_content, width, height)
    page.set_content(html_content, wait_until="networkidle")
    page.evaluate(FONT_PRELOAD_JS)
    if XMAS:
        page.evaluate("""async () => { await document.fonts.load('40px "Great Vibes"', 'Świąteczne'); await document.fonts.ready; }""")
    warnings = page.evaluate(FIT_PRICE_SEALS_JS)
    if warnings:
        print(f"  UWAGA: cena wychodzi poza cenówkę w {os.path.basename(output_png_path)}: {warnings}")
    page.wait_for_timeout(350)
    page.screenshot(path=output_png_path, type="png")
    print(f"Rendered PNG: {os.path.basename(output_png_path)}")
    
    if output_jpg_path:
        im = Image.open(output_png_path).convert("RGB")
        im.save(output_jpg_path, "JPEG", quality=96)
        print(f"Saved JPG: {os.path.basename(output_jpg_path)}")
        
    if pdf_path:
        im_pdf = Image.open(output_png_path).convert("RGB")
        im_pdf.save(pdf_path, "PDF", resolution=300.0)
        print(f"Saved 300 DPI PDF: {os.path.basename(pdf_path)}")

# ==============================================================================
# WRITE SOCIAL MEDIA TEXTS
# ==============================================================================
# ==============================================================================
# TEKSTY / PODGLĄD / README – generowane z listy produktów
# ==============================================================================
SOCIAL_DESC = {
    "01_TARTALETKA": ("🍓", "Maliny zapieczone pod złotą, chrupiącą kruszonką na maślanym, kruchym spodzie – mały deser do kawy"),
    "02_SMOOTHIE": ("🥭", "Żółte smoothie owocowe – porcja słońca w grudniowy dzień, na miejscu albo w butelce na wynos"),
    "03_GOFR_CAMEMBERT": ("🧀", "Wytrawny gofr z camembertem, szynką prosciutto i rukolą"),
    "04_GOFR_MOZZARELLA": ("🍅", "Wytrawny gofr z mozzarellą, pomidorem i rukolą"),
}


def price_line(p):
    u = p.get('unit', '')
    return f"{p['new_price']} zł{u} (zamiast {p['old_price']} zł{u}*)"


def write_social_texts():
    items = "\n\n".join(f"{SOCIAL_DESC[p['id']][0]} {p['title'].upper()}\n{SOCIAL_DESC[p['id']][1]}\n👉 {price_line(p)}" for p in PRODUCTS)
    fb_text = f"""🍓🥭 PROMOCJE TYGODNIA W ST KLEMENS 🧀🍅

Masz już dość słodkiego? W tym tygodniu mamy coś dla obu drużyn – tartaletkę z malinami do kawy, żółte smoothie na orzeźwienie i dwa gofry wytrawne na lunch w trakcie świątecznych zakupów ☕
Od poniedziałku do niedzieli (7–13.12) taniej:

{items}

📍 Gdzie nas znajdziecie?
Cukiernia & Kawiarnia St Klemens
Park Handlowy BIG • Gorzów Wielkopolski

⏰ Promocja obowiązuje od 7 do 13 grudnia 2026 r. lub do wyczerpania zapasów.
*najniższa cena z ostatnich 30 dni przed obniżką

Drużyna słodka czy wytrawna? Dajcie znać w komentarzu 👇🍓🧀

#StKlemens #GorzowWielkopolski #ParkHandlowyBIG #Cukiernia #Kawiarnia #Promocja #Gorzow #Tartaletka #Maliny #Smoothie #GofryWytrawne #Lunch #Grudzien
"""
    ig_lines = "\n".join(f"{SOCIAL_DESC[p['id']][0]} {p['title']} – {price_line(p)}" for p in PRODUCTS)
    ig_text = f"""Słodko czy wytrawnie? W tym tygodniu nie musisz wybierać 🍓🧀
Cały tydzień (7–13.12) w niższych cenach:

{ig_lines}

Tartaletka do kawy, smoothie na witaminowy zastrzyk, a na lunch między świątecznymi zakupami – gofr wytrawny ✨

Co zamawiasz? 🍓, 🥭, 🧀 czy 🍅 👇

📍 St Klemens • Cukiernia & Kawiarnia
Park Handlowy BIG • Gorzów Wielkopolski
Promocja obowiązuje od 7 do 13 grudnia 2026 r. lub do wyczerpania zapasów.
*najniższa cena z ostatnich 30 dni przed obniżką
.
.
.
#stklemens #gorzowwielkopolski #gorzow #gorzowwlkp #parkhandlowybig #kawiarniagorzow #cukiernia #promocjatygodnia #gorzowfood #tartaletka #maliny #smoothie #gofry #gofrywytrawne #lunch #grudzien
"""
    with open(os.path.join(TEXT_DIR, "POST_FACEBOOK.txt"), "w", encoding="utf-8") as f:
        f.write(fb_text)
    with open(os.path.join(TEXT_DIR, "POST_INSTAGRAM.txt"), "w", encoding="utf-8") as f:
        f.write(ig_text)
    print("Social media copy files created successfully.")


def product_files(pid):
    """(sekcja, etykieta, ścieżka względna, rozmiar) dla produktu."""
    return [
        ("TV", "TV FHD", f"01_EKRAN_TV_55_POZIOM/EKRAN_TV_55_FHD_1920x1080_{pid}.jpg", "1920×1080"),
        ("TV", "TV 4K", f"01_EKRAN_TV_55_POZIOM/EKRAN_TV_55_4K_3840x2160_{pid}.jpg", "3840×2160"),
        ("A6", "Ulotka A6 PDF 300 DPI", f"02_ULOTKA_A6_DRUK/ULOTKA_A6_DRUK_300DPI_{pid}.pdf", "105×148 mm + spady 2 mm"),
        ("A6", "Ulotka A6 PNG druk", f"02_ULOTKA_A6_DRUK/ULOTKA_A6_DRUK_300DPI_ZE_SPADAMI_{pid}.png", "1287×1795"),
        ("A6", "Ulotka A6 podgląd", f"02_ULOTKA_A6_DRUK/ULOTKA_A6_PODGLAD_HD_{pid}.jpg", "1287×1795"),
        ("FB", "FB kwadrat", f"03_FACEBOOK/FACEBOOK_POST_KWADRAT_1080x1080_{pid}.jpg", "1080×1080"),
        ("FB", "FB poziom (link)", f"03_FACEBOOK/FACEBOOK_POST_POZIOM_1200x630_{pid}.jpg", "1200×630"),
        ("IG", "IG portret", f"04_INSTAGRAM/INSTAGRAM_POST_PORTRET_1080x1350_{pid}.jpg", "1080×1350"),
        ("IG", "IG kwadrat", f"04_INSTAGRAM/INSTAGRAM_POST_KWADRAT_1080x1080_{pid}.jpg", "1080×1080"),
        ("IG", "IG stories", f"04_INSTAGRAM/INSTAGRAM_STORIES_1080x1920_{pid}.jpg", "1080×1920"),
    ]


SUMMARY_FILES = [
    ("TV", "Plansza 4w1 TV FHD", "01_EKRAN_TV_55_POZIOM/EKRAN_TV_55_FHD_1920x1080_PLANSZA_ZBIORCZA_4W1.jpg", "1920×1080"),
    ("TV", "Plansza 4w1 TV 4K", "01_EKRAN_TV_55_POZIOM/EKRAN_TV_55_4K_3840x2160_PLANSZA_ZBIORCZA_4W1.jpg", "3840×2160"),
    ("A6", "Ulotka 4w1 PDF 300 DPI", "02_ULOTKA_A6_DRUK/ULOTKA_A6_DRUK_300DPI_ZBIORCZA_4W1.pdf", "105×148 mm + spady 2 mm"),
    ("A6", "Ulotka 4w1 podgląd", "02_ULOTKA_A6_DRUK/ULOTKA_A6_PODGLAD_HD_ZBIORCZA_4W1.jpg", "1287×1795"),
    ("FB", "FB kwadrat 4w1", "03_FACEBOOK/FACEBOOK_POST_KWADRAT_1080x1080_ZBIORCZY_4W1.jpg", "1080×1080"),
    ("IG", "IG kwadrat 4w1", "04_INSTAGRAM/INSTAGRAM_POST_KWADRAT_1080x1080_ZBIORCZY_4W1.jpg", "1080×1080"),
    ("IG", "IG portret 4w1", "04_INSTAGRAM/INSTAGRAM_POST_PORTRET_1080x1350_ZBIORCZY_4W1.jpg", "1080×1350"),
    ("IG", "IG stories 4w1", "04_INSTAGRAM/INSTAGRAM_STORIES_1080x1920_ZBIORCZY_4W1.jpg", "1080×1920"),
]


def _cards(files):
    out = ""
    for _, label, path, size in files:
        thumb = f'<img src="{path}">' if path.endswith(".jpg") else f'<div class="pdf">{path.rsplit(".", 1)[1].upper()}</div>'
        out += f'<a class="card" href="{path}" target="_blank">{thumb}<b>{label}</b><span>{size}</span></a>'
    return out


def build_preview_html(products, with_summary):
    rows = [f'<section><h2>{p["title"]} <em>{price_line(p)}</em></h2><div class="grid">{_cards(product_files(p["id"]))}</div></section>'
            for p in products]
    if with_summary:
        rows.insert(0, f'<section><h2>Plansze zbiorcze 4w1</h2><div class="grid">{_cards(SUMMARY_FILES)}</div></section>')
    else:
        rows.append('<section><h2>Rogaliki Marcello + plansze 4w1</h2><p class="note">Czekają na zdjęcie rogalików – zostaną wyrenderowane po jego dodaniu.</p></section>')
    html = f"""<!DOCTYPE html>
<html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Promocje 07.12–13.12.2026 · St Klemens</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Plus+Jakarta+Sans:wght@400;600;800&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#140E0C;color:#F5EFEB;font-family:'Plus Jakarta Sans',sans-serif;padding:40px 16px 80px}}
.wrap{{max-width:1400px;margin:0 auto}}
header{{text-align:center;margin-bottom:44px;border-bottom:1px solid rgba(214,178,141,.25);padding-bottom:28px}}
header h1{{font-family:'Playfair Display',serif;font-size:40px;letter-spacing:3px}}
header p{{color:#D6B28D;letter-spacing:4px;text-transform:uppercase;font-weight:800;font-size:13px;margin-top:6px}}
section{{margin-bottom:48px}}
h2{{font-family:'Playfair Display',serif;font-size:26px;color:#F5D3B3;border-left:4px solid #FF6F00;padding-left:12px;margin-bottom:18px}}
h2 em{{font-family:'Plus Jakarta Sans',sans-serif;font-style:normal;font-size:15px;color:#C2ABA0;margin-left:10px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:18px}}
.card{{background:#1F1714;border:1px solid rgba(214,178,141,.22);border-radius:14px;overflow:hidden;color:#FFF;text-decoration:none;display:flex;flex-direction:column}}
.card:hover{{border-color:#FF6F00}}
.card img{{width:100%;height:200px;object-fit:contain;background:#0E0705}}
.card .pdf{{height:200px;display:flex;align-items:center;justify-content:center;background:#3a1010;font-weight:800;font-size:28px}}
.card b{{padding:12px 14px 2px;font-size:14px}} .card span{{padding:0 14px 12px;font-size:12px;color:#C2ABA0}}
.note{{color:#C2ABA0}} .txt a{{color:#FF9D4D;margin-right:18px}}
</style></head><body><div class="wrap">
<header><h1>St Klemens</h1><p>Promocje tygodnia · 7 – 13 grudnia 2026</p></header>
{''.join(rows)}
<section class="txt"><h2>Teksty do social media</h2>
<a href="05_TEKSTY_SOCIAL_MEDIA/POST_FACEBOOK.txt" target="_blank">POST_FACEBOOK.txt</a>
<a href="05_TEKSTY_SOCIAL_MEDIA/POST_INSTAGRAM.txt" target="_blank">POST_INSTAGRAM.txt</a></section>
</div></body></html>"""
    with open(os.path.join(BASE_DIR, "PODGLAD_PAKIETU_PROMO.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("Generated PODGLAD_PAKIETU_PROMO.html")


def build_readme_markdown(products, with_summary):
    prods = "\n".join(f"{i}. **{p['title']}**: {p['old_price']} zł{p.get('unit', '')}* → **{p['new_price']} zł{p.get('unit', '')}**"
                      for i, p in enumerate(PRODUCTS, 1))
    sections = {"TV": "📺 `01_EKRAN_TV_55_POZIOM/` (FHD + 4K, PNG i JPG)", "A6": "🖨️ `02_ULOTKA_A6_DRUK/` (300 DPI, spady 2 mm)",
                "FB": "📱 `03_FACEBOOK/` (PNG i JPG)", "IG": "📸 `04_INSTAGRAM/` (feed + stories, PNG i JPG)"}
    body = ""
    for key, head in sections.items():
        files = [path for p in products for k, _, path, _ in product_files(p['id']) if k == key]
        if with_summary:
            files = [path for k, _, path, _ in SUMMARY_FILES if k == key] + files
        body += f"\n#### {head}\n" + "\n".join(f"- `{os.path.basename(f)}`" for f in files) + "\n"
    md = f"""# Kampania Promocyjna St Klemens (07.12 – 13.12.2026)
## Cukiernia & Kawiarnia · Park Handlowy BIG · Gorzów Wielkopolski

### Promowane produkty (spis promocji)
{prods}

*Przypis prawny:* `Promocja obowiązuje od 7 do 13 grudnia 2026, lub do wyczerpania zapasów.` / `*najniższa cena z ostatnich 30 dni`

### Zdjęcia
- Wszystkie produkty: PRAWDZIWE zdjęcia z kawiarni – gofry (WhatsApp 03.12, bez obróbki), tartaletka i smoothie
  (WhatsApp 05.12, kadr + ciepły grading) → `scripts/compose_07_13.py` (oryginały i spis w `zdjecia_zrodlowe/`, poza repozytorium).
- Tartaletka: wybrany wariant C (06.12) – zdjęcie z boku na drewnianej desce, widać kruszonkę i maliny w przekroju
  (wcześniejsze ujęcia z góry: A „na stole” i B „maliny na wierzchu” tylko we wzorach).
- Plansze zbiorcze 4w1: 3 karty – oba gofry (ta sama cena 19 zł) w jednej karcie „Gofry wytrawne” (`gofry_duo_*.jpg`).
- Komplet: `python scripts/build_all_promo_07_13.py --tartaletka-bok`, wzory: `--wzory`
- Motyw świąteczny (jak herbaty i rolki grudniowe): `scripts/xmas_theme.py` – zieleń świerku, złoto, bordowe cenówki, bombki, śnieg; dawne kremowe tło: `--klasyczny`

### Pliki
#### 🎨 `01_WZORY_PROJEKTOW/` – wzory zaakceptowane 05.12 (tartaletka wariant B, 06.12 zamiana na wariant C – z boku)
- `WZOR_PORTRET_1080x1350_*`, `WZOR_KWADRAT_1080x1080_ZBIORCZY_4W1`, `PODGLAD_WZOROW.jpg`
{body}
#### 📝 `05_TEKSTY_SOCIAL_MEDIA/`
- `POST_FACEBOOK.txt`, `POST_INSTAGRAM.txt`

#### 🎬 `06_ROLKA_INSTAGRAM/`
- `ROLKA_GOFRY_WYTRAWNE_1080x1920.mp4` (19 s) + `ROLKA_GOFRY_OKLADKA_1080x1920.jpg`
- `OPISY_ROLKA.txt` – koncept, momenty pod muzykę, teksty IG/FB/Stories
- Odtworzenie: `node marketing_st_klemens/promocja_07_13_grudnia_2026/06_ROLKA_INSTAGRAM/render_rolka_gofry.js` (z folderu leks-bakery, `FFMPEG=` ścieżka do ffmpeg)
- `ROLKA_TYPY_1080x1920.mp4` (21,5 s) + `ROLKA_TYPY_OKLADKA_1080x1920.jpg` – rolka na środę 9.12: „Jak kupujesz prezenty? 4 typy” = 4 produkty z cenami
- `OPISY_ROLKA_TYPY.txt` – koncept, oś czasu, muzyka, opisy IG/FB, Stories i pora publikacji (9.12)
- Odtworzenie: `node marketing_st_klemens/promocja_07_13_grudnia_2026/06_ROLKA_INSTAGRAM/render_rolka_typy.js` (z folderu leks-bakery, `FFMPEG=` ścieżka do ffmpeg)

---
Podgląd w przeglądarce: [PODGLAD_PAKIETU_PROMO.html](PODGLAD_PAKIETU_PROMO.html)
"""
    with open(os.path.join(BASE_DIR, "README.md"), "w", encoding="utf-8") as f:
        f.write(md)
    print("Generated README.md")

# ==============================================================================
# MAIN RENDER RUNNER
# ==============================================================================
WZORY_DIR = os.path.join(BASE_DIR, "01_WZORY_PROJEKTOW")


def render_wzory():
    """Etap 1 (07.12-13.12): tylko wzory do akceptacji (portret IG 1080x1350 x4 + kwadrat zbiorczy 4w1)."""
    os.makedirs(WZORY_DIR, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(device_scale_factor=1)
        if _TART in _TART_WZOR:   # wariant B (maliny na wierzchu) / C (z boku): tylko portret tartaletki
            prod = PRODUCTS[0]
            stem = f"WZOR_PORTRET_1080x1350_01_TARTALETKA_{_TART_WZOR[_TART]}"
            render_item(page, html_ig_portrait(prod), os.path.join(WZORY_DIR, stem + ".png"), 1080, 1350,
                        output_jpg_path=os.path.join(WZORY_DIR, stem + ".jpg"))
            browser.close()
            return
        for prod in PRODUCTS:
            render_item(page, html_ig_portrait(prod),
                        os.path.join(WZORY_DIR, f"WZOR_PORTRET_1080x1350_{prod['id']}.png"), 1080, 1350,
                        output_jpg_path=os.path.join(WZORY_DIR, f"WZOR_PORTRET_1080x1350_{prod['id']}.jpg"))
        render_item(page, html_social_summary_square(),
                    os.path.join(WZORY_DIR, "WZOR_KWADRAT_1080x1080_ZBIORCZY_4W1.png"), 1080, 1080,
                    output_jpg_path=os.path.join(WZORY_DIR, "WZOR_KWADRAT_1080x1080_ZBIORCZY_4W1.jpg"))
        browser.close()


def main():
    import sys
    if "--wzory" in sys.argv:
        render_wzory()
        return
    # Domyślnie bez rogala (brak zdjęcia) i bez plansz 4w1; z flagą --z-rogalem renderuje komplet.
    with_rogal = True  # komplet 3 produktów + plansze 4w1
    products = PRODUCTS if with_rogal else [p for p in PRODUCTS if p['id'] != '03_ROGAL']
    for d in (TV_DIR, A6_DIR, FB_DIR, IG_DIR, TEXT_DIR):
        os.makedirs(d, exist_ok=True)
    write_social_texts()
    build_preview_html(products, with_rogal)
    build_readme_markdown(products, with_rogal)

    
    print("\nLaunching Playwright Chromium for batch rendering...")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(device_scale_factor=1)

        # -------------------------------------------------------------
        # 1. INDIVIDUAL PRODUCTS (TV, A6, FB, IG)
        # -------------------------------------------------------------
        for prod in products:
            pid = prod['id']
            print(f"\n=== RENDERING PRODUCT: {prod['title']} ({pid}) ===")

            # Instagram Portrait (1080 x 1350)
            render_item(page, html_ig_portrait(prod),
                        os.path.join(IG_DIR, f"INSTAGRAM_POST_PORTRET_1080x1350_{pid}.png"), 1080, 1350,
                        output_jpg_path=os.path.join(IG_DIR, f"INSTAGRAM_POST_PORTRET_1080x1350_{pid}.jpg"))

            # Square (1080 x 1080) for IG & FB
            render_item(page, html_square(prod),
                        os.path.join(IG_DIR, f"INSTAGRAM_POST_KWADRAT_1080x1080_{pid}.png"), 1080, 1080,
                        output_jpg_path=os.path.join(IG_DIR, f"INSTAGRAM_POST_KWADRAT_1080x1080_{pid}.jpg"))
            render_item(page, html_square(prod),
                        os.path.join(FB_DIR, f"FACEBOOK_POST_KWADRAT_1080x1080_{pid}.png"), 1080, 1080,
                        output_jpg_path=os.path.join(FB_DIR, f"FACEBOOK_POST_KWADRAT_1080x1080_{pid}.jpg"))

            # Instagram Stories (1080 x 1920)
            render_item(page, html_ig_stories(prod),
                        os.path.join(IG_DIR, f"INSTAGRAM_STORIES_1080x1920_{pid}.png"), 1080, 1920,
                        output_jpg_path=os.path.join(IG_DIR, f"INSTAGRAM_STORIES_1080x1920_{pid}.jpg"))

            # Facebook Horizontal (1200 x 630)
            render_item(page, html_fb_horizontal(prod),
                        os.path.join(FB_DIR, f"FACEBOOK_POST_POZIOM_1200x630_{pid}.png"), 1200, 630,
                        output_jpg_path=os.path.join(FB_DIR, f"FACEBOOK_POST_POZIOM_1200x630_{pid}.jpg"))

            # TV 55" FHD (1920 x 1080) & 4K (3840 x 2160)
            render_item(page, html_tv_screen(prod, 1920, 1080),
                        os.path.join(TV_DIR, f"EKRAN_TV_55_FHD_1920x1080_{pid}.png"), 1920, 1080,
                        output_jpg_path=os.path.join(TV_DIR, f"EKRAN_TV_55_FHD_1920x1080_{pid}.jpg"))
            render_item(page, html_tv_screen(prod, 3840, 2160),
                        os.path.join(TV_DIR, f"EKRAN_TV_55_4K_3840x2160_{pid}.png"), 3840, 2160,
                        output_jpg_path=os.path.join(TV_DIR, f"EKRAN_TV_55_4K_3840x2160_{pid}.jpg"))

            # Ulotka A6 Druk (1287 x 1795)
            render_item(page, html_flyer_a6_single(prod),
                        os.path.join(A6_DIR, f"ULOTKA_A6_DRUK_300DPI_ZE_SPADAMI_{pid}.png"), 1287, 1795,
                        output_jpg_path=os.path.join(A6_DIR, f"ULOTKA_A6_PODGLAD_HD_{pid}.jpg"),
                        pdf_path=os.path.join(A6_DIR, f"ULOTKA_A6_DRUK_300DPI_{pid}.pdf"))

        if not with_rogal:
            browser.close()
            print("\nRendered: " + ", ".join(p['title'] for p in products) + " (rogal + 4w1 pominiete).")
            return

        # -------------------------------------------------------------
        # 2. COMBINED 3-IN-1 SUMMARY MATERIALS (TV, A6, FB, IG)
        # -------------------------------------------------------------
        print("\n=== RENDERING 3-IN-1 SUMMARY BOARDS ===")
        
        # TV 55" 3-in-1 Board (FHD & 4K)
        render_item(page, html_tv_screen_summary(1920, 1080),
                    os.path.join(TV_DIR, "EKRAN_TV_55_FHD_1920x1080_PLANSZA_ZBIORCZA_4W1.png"), 1920, 1080,
                    output_jpg_path=os.path.join(TV_DIR, "EKRAN_TV_55_FHD_1920x1080_PLANSZA_ZBIORCZA_4W1.jpg"))
        render_item(page, html_tv_screen_summary(3840, 2160),
                    os.path.join(TV_DIR, "EKRAN_TV_55_4K_3840x2160_PLANSZA_ZBIORCZA_4W1.png"), 3840, 2160,
                    output_jpg_path=os.path.join(TV_DIR, "EKRAN_TV_55_4K_3840x2160_PLANSZA_ZBIORCZA_4W1.jpg"))

        # Ulotka A6 3-in-1 Print (PDF + PNG + JPG)
        render_item(page, html_flyer_a6_summary(),
                    os.path.join(A6_DIR, "ULOTKA_A6_DRUK_300DPI_ZE_SPADAMI_ZBIORCZA_4W1.png"), 1287, 1795,
                    output_jpg_path=os.path.join(A6_DIR, "ULOTKA_A6_PODGLAD_HD_ZBIORCZA_4W1.jpg"),
                    pdf_path=os.path.join(A6_DIR, "ULOTKA_A6_DRUK_300DPI_ZBIORCZA_4W1.pdf"))

        # Social Media 3-in-1 (Square & Portrait for IG/FB)
        render_item(page, html_social_summary_square(),
                    os.path.join(IG_DIR, "INSTAGRAM_POST_KWADRAT_1080x1080_ZBIORCZY_4W1.png"), 1080, 1080,
                    output_jpg_path=os.path.join(IG_DIR, "INSTAGRAM_POST_KWADRAT_1080x1080_ZBIORCZY_4W1.jpg"))
        render_item(page, html_social_summary_square(),
                    os.path.join(FB_DIR, "FACEBOOK_POST_KWADRAT_1080x1080_ZBIORCZY_4W1.png"), 1080, 1080,
                    output_jpg_path=os.path.join(FB_DIR, "FACEBOOK_POST_KWADRAT_1080x1080_ZBIORCZY_4W1.jpg"))

        render_item(page, html_social_summary_portrait(),
                    os.path.join(IG_DIR, "INSTAGRAM_POST_PORTRET_1080x1350_ZBIORCZY_4W1.png"), 1080, 1350,
                    output_jpg_path=os.path.join(IG_DIR, "INSTAGRAM_POST_PORTRET_1080x1350_ZBIORCZY_4W1.jpg"))

        render_item(page, html_social_summary_stories(),
                    os.path.join(IG_DIR, "INSTAGRAM_STORIES_1080x1920_ZBIORCZY_4W1.png"), 1080, 1920,
                    output_jpg_path=os.path.join(IG_DIR, "INSTAGRAM_STORIES_1080x1920_ZBIORCZY_4W1.jpg"))

        browser.close()
    print("\nAll formats for all 4 products and summary boards rendered successfully!")

if __name__ == "__main__":
    main()

