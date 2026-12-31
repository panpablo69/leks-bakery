# Kampania Promocyjna St Klemens (04.01 – 17.01.2027)
## Cukiernia & Kawiarnia · Park Handlowy BIG · Gorzów Wielkopolski

### Promowane produkty (spis promocji)
1. **Tortilla z mozzarellą**: 16,90 zł* → **13,00 zł**
2. **Matcha Mango**: 24,00 zł* → **18,00 zł**
3. **Croissant z mascarpone i owocami**: 16,00 zł* → **14,00 zł**

*Przypis prawny:* `Promocja obowiązuje od 4 do 17 stycznia 2027, lub do wyczerpania zapasów.` / `*najniższa cena z ostatnich 30 dni`

### Zdjęcia
- Wszystkie produkty: PRAWDZIWE zdjęcia z kawiarni → `scripts/compose_04_17.py`
  (oryginały i spis w `zdjecia_zrodlowe/`, poza repozytorium).
- Tortilla z mozzarellą (WhatsApp 31.12): w tle lady stały świąteczne ozdoby – tło nad deską odbarwione i rozmyte,
  tortille i deska bez zmian. Skład w opisach (mozzarella, pomidor, sałata, pesto) odczytany ze zdjęcia – do potwierdzenia.
- Matcha Mango (WhatsApp 31.12): ujęcie przy ladzie, kadr + lekki grading, dwa paprochy z blatu usunięte.
- Croissant z mascarpone i owocami: to samo zdjęcie co w promocji 21–31.12.
- Komplet: `python scripts/build_all_promo_04_17.py`, wzory: `--wzory` (systemowy Python 3.13)
- Motyw zimowy: `scripts/winter_theme.py` – granat zimowego wieczoru, płatki śniegu w rogach, zdjęcie w łuku
  z lodową ramką i zaspą śniegu, cenówka = miedziany krążek z czapą śniegu, data na lodowej wstążce,
  dopisek „Zimowe smaki stycznia”; `--klasyczny` = dawne kremowe tło

### Pliki
#### 🎨 `01_WZORY_PROJEKTOW/`
- `WZOR_PORTRET_1080x1350_*`, `WZOR_KWADRAT_1080x1080_ZBIORCZY_3W1`

#### 📺 `01_EKRAN_TV_55_POZIOM/` (FHD + 4K, PNG i JPG)
- `EKRAN_TV_55_FHD_1920x1080_PLANSZA_ZBIORCZA_3W1.jpg`
- `EKRAN_TV_55_4K_3840x2160_PLANSZA_ZBIORCZA_3W1.jpg`
- `EKRAN_TV_55_FHD_1920x1080_01_TORTILLA.jpg`
- `EKRAN_TV_55_4K_3840x2160_01_TORTILLA.jpg`
- `EKRAN_TV_55_FHD_1920x1080_02_MATCHA_MANGO.jpg`
- `EKRAN_TV_55_4K_3840x2160_02_MATCHA_MANGO.jpg`
- `EKRAN_TV_55_FHD_1920x1080_03_CROISSANT.jpg`
- `EKRAN_TV_55_4K_3840x2160_03_CROISSANT.jpg`

#### 🖨️ `02_ULOTKA_A6_DRUK/` (300 DPI, spady 2 mm)
- `ULOTKA_A6_DRUK_300DPI_ZBIORCZA_3W1.pdf`
- `ULOTKA_A6_PODGLAD_HD_ZBIORCZA_3W1.jpg`
- `ULOTKA_A6_DRUK_300DPI_01_TORTILLA.pdf`
- `ULOTKA_A6_DRUK_300DPI_ZE_SPADAMI_01_TORTILLA.png`
- `ULOTKA_A6_PODGLAD_HD_01_TORTILLA.jpg`
- `ULOTKA_A6_DRUK_300DPI_02_MATCHA_MANGO.pdf`
- `ULOTKA_A6_DRUK_300DPI_ZE_SPADAMI_02_MATCHA_MANGO.png`
- `ULOTKA_A6_PODGLAD_HD_02_MATCHA_MANGO.jpg`
- `ULOTKA_A6_DRUK_300DPI_03_CROISSANT.pdf`
- `ULOTKA_A6_DRUK_300DPI_ZE_SPADAMI_03_CROISSANT.png`
- `ULOTKA_A6_PODGLAD_HD_03_CROISSANT.jpg`

#### 📱 `03_FACEBOOK/` (PNG i JPG)
- `FACEBOOK_POST_KWADRAT_1080x1080_ZBIORCZY_3W1.jpg`
- `FACEBOOK_POST_KWADRAT_1080x1080_01_TORTILLA.jpg`
- `FACEBOOK_POST_POZIOM_1200x630_01_TORTILLA.jpg`
- `FACEBOOK_POST_KWADRAT_1080x1080_02_MATCHA_MANGO.jpg`
- `FACEBOOK_POST_POZIOM_1200x630_02_MATCHA_MANGO.jpg`
- `FACEBOOK_POST_KWADRAT_1080x1080_03_CROISSANT.jpg`
- `FACEBOOK_POST_POZIOM_1200x630_03_CROISSANT.jpg`

#### 📸 `04_INSTAGRAM/` (feed + stories, PNG i JPG)
- `INSTAGRAM_POST_KWADRAT_1080x1080_ZBIORCZY_3W1.jpg`
- `INSTAGRAM_POST_PORTRET_1080x1350_ZBIORCZY_3W1.jpg`
- `INSTAGRAM_STORIES_1080x1920_ZBIORCZY_3W1.jpg`
- `INSTAGRAM_POST_PORTRET_1080x1350_01_TORTILLA.jpg`
- `INSTAGRAM_POST_KWADRAT_1080x1080_01_TORTILLA.jpg`
- `INSTAGRAM_STORIES_1080x1920_01_TORTILLA.jpg`
- `INSTAGRAM_POST_PORTRET_1080x1350_02_MATCHA_MANGO.jpg`
- `INSTAGRAM_POST_KWADRAT_1080x1080_02_MATCHA_MANGO.jpg`
- `INSTAGRAM_STORIES_1080x1920_02_MATCHA_MANGO.jpg`
- `INSTAGRAM_POST_PORTRET_1080x1350_03_CROISSANT.jpg`
- `INSTAGRAM_POST_KWADRAT_1080x1080_03_CROISSANT.jpg`
- `INSTAGRAM_STORIES_1080x1920_03_CROISSANT.jpg`

#### 📝 `05_TEKSTY_SOCIAL_MEDIA/`
- `POST_FACEBOOK.txt`, `POST_INSTAGRAM.txt`

#### 🎬 `06_ROLKA_INSTAGRAM/`
- `ROLKA_POSTANOWIENIA_1080x1920.mp4` (18 s) + `ROLKA_POSTANOWIENIA_OKLADKA_1080x1920.jpg` – rolka „Postanowienia, które smakują” z prawdziwych zdjęć
- `OPISY_ROLKA.txt` – koncept, oś czasu, wskazówki do muzyki, opisy IG/FB, Stories i pora publikacji
- Odtworzenie: `python scripts/compose_rolka_04_17.py` (kadry 9:16), potem
  `node marketing_st_klemens/promocja_04_17_stycznia_2027/06_ROLKA_INSTAGRAM/render_rolka_postanowienia.js` (z folderu leks-bakery, `FFMPEG=` ścieżka do ffmpeg)

---
Podgląd w przeglądarce: [PODGLAD_PAKIETU_PROMO.html](PODGLAD_PAKIETU_PROMO.html)
