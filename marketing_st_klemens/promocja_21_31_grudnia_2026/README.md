# Kampania Promocyjna St Klemens (21.12 – 31.12.2026)
## Cukiernia & Kawiarnia · Park Handlowy BIG · Gorzów Wielkopolski

### Promowane produkty (spis promocji)
1. **Croissant z mascarpone i owocami**: 16,00 zł* → **14,00 zł**
2. **Latte Pumpkin Spice**: 19,50 zł* → **16,00 zł**
3. **Sałatka grecka**: 15,00 zł* → **12,00 zł**

*Przypis prawny:* `Promocja obowiązuje od 21 do 31 grudnia 2026, lub do wyczerpania zapasów.` / `*najniższa cena z ostatnich 30 dni`

### Zdjęcia
- Wszystkie produkty: PRAWDZIWE zdjęcia z kawiarni (WhatsApp 18–19.12) → `scripts/compose_21_31.py`
  (oryginały i spis w `zdjecia_zrodlowe/`, poza repozytorium).
- Croissant i latte: tylko kadr + ciepły grading (prawdziwe tło kawiarni).
- Sałatka grecka: zdjęcie z otwartymi miseczkami; tło poprawione – ściana i krzesła nad krawędzią stolika
  zastąpione rozmytym blatem, cieplejsze drewno.
- Komplet: `python scripts/build_all_promo_21_31.py`, wzory: `--wzory`
- Motyw świąteczny v3: `scripts/xmas_theme3.py` – jak v2 (zieleń świerku, zdjęcie w łuku, cena na bombce), ale w rogach
  ozdoby na złotych nitkach zamiast pęków gałązek, każda okrągła cenówka jest bombką, data na złotej wstążce,
  dopisek „Świąteczne smaki do końca roku”; `--bordo` = bordowe tło, `--klasyczny` = dawne kremowe tło

### Pliki
#### 🎨 `01_WZORY_PROJEKTOW/`
- `WZOR_PORTRET_1080x1350_*`, `WZOR_KWADRAT_1080x1080_ZBIORCZY_3W1`

#### 📺 `01_EKRAN_TV_55_POZIOM/` (FHD + 4K, PNG i JPG)
- `EKRAN_TV_55_FHD_1920x1080_PLANSZA_ZBIORCZA_3W1.jpg`
- `EKRAN_TV_55_4K_3840x2160_PLANSZA_ZBIORCZA_3W1.jpg`
- `EKRAN_TV_55_FHD_1920x1080_01_CROISSANT.jpg`
- `EKRAN_TV_55_4K_3840x2160_01_CROISSANT.jpg`
- `EKRAN_TV_55_FHD_1920x1080_02_LATTE_PUMPKIN.jpg`
- `EKRAN_TV_55_4K_3840x2160_02_LATTE_PUMPKIN.jpg`
- `EKRAN_TV_55_FHD_1920x1080_03_SALATKA_GRECKA.jpg`
- `EKRAN_TV_55_4K_3840x2160_03_SALATKA_GRECKA.jpg`

#### 🖨️ `02_ULOTKA_A6_DRUK/` (300 DPI, spady 2 mm)
- `ULOTKA_A6_DRUK_300DPI_ZBIORCZA_3W1.pdf`
- `ULOTKA_A6_PODGLAD_HD_ZBIORCZA_3W1.jpg`
- `ULOTKA_A6_DRUK_300DPI_01_CROISSANT.pdf`
- `ULOTKA_A6_DRUK_300DPI_ZE_SPADAMI_01_CROISSANT.png`
- `ULOTKA_A6_PODGLAD_HD_01_CROISSANT.jpg`
- `ULOTKA_A6_DRUK_300DPI_02_LATTE_PUMPKIN.pdf`
- `ULOTKA_A6_DRUK_300DPI_ZE_SPADAMI_02_LATTE_PUMPKIN.png`
- `ULOTKA_A6_PODGLAD_HD_02_LATTE_PUMPKIN.jpg`
- `ULOTKA_A6_DRUK_300DPI_03_SALATKA_GRECKA.pdf`
- `ULOTKA_A6_DRUK_300DPI_ZE_SPADAMI_03_SALATKA_GRECKA.png`
- `ULOTKA_A6_PODGLAD_HD_03_SALATKA_GRECKA.jpg`

#### 📱 `03_FACEBOOK/` (PNG i JPG)
- `FACEBOOK_POST_KWADRAT_1080x1080_ZBIORCZY_3W1.jpg`
- `FACEBOOK_POST_KWADRAT_1080x1080_01_CROISSANT.jpg`
- `FACEBOOK_POST_POZIOM_1200x630_01_CROISSANT.jpg`
- `FACEBOOK_POST_KWADRAT_1080x1080_02_LATTE_PUMPKIN.jpg`
- `FACEBOOK_POST_POZIOM_1200x630_02_LATTE_PUMPKIN.jpg`
- `FACEBOOK_POST_KWADRAT_1080x1080_03_SALATKA_GRECKA.jpg`
- `FACEBOOK_POST_POZIOM_1200x630_03_SALATKA_GRECKA.jpg`

#### 📸 `04_INSTAGRAM/` (feed + stories, PNG i JPG)
- `INSTAGRAM_POST_KWADRAT_1080x1080_ZBIORCZY_3W1.jpg`
- `INSTAGRAM_POST_PORTRET_1080x1350_ZBIORCZY_3W1.jpg`
- `INSTAGRAM_STORIES_1080x1920_ZBIORCZY_3W1.jpg`
- `INSTAGRAM_POST_PORTRET_1080x1350_01_CROISSANT.jpg`
- `INSTAGRAM_POST_KWADRAT_1080x1080_01_CROISSANT.jpg`
- `INSTAGRAM_STORIES_1080x1920_01_CROISSANT.jpg`
- `INSTAGRAM_POST_PORTRET_1080x1350_02_LATTE_PUMPKIN.jpg`
- `INSTAGRAM_POST_KWADRAT_1080x1080_02_LATTE_PUMPKIN.jpg`
- `INSTAGRAM_STORIES_1080x1920_02_LATTE_PUMPKIN.jpg`
- `INSTAGRAM_POST_PORTRET_1080x1350_03_SALATKA_GRECKA.jpg`
- `INSTAGRAM_POST_KWADRAT_1080x1080_03_SALATKA_GRECKA.jpg`
- `INSTAGRAM_STORIES_1080x1920_03_SALATKA_GRECKA.jpg`

#### 📝 `05_TEKSTY_SOCIAL_MEDIA/`
- `POST_FACEBOOK.txt`, `POST_INSTAGRAM.txt`

#### 🎬 `06_ROLKA_INSTAGRAM/`
- `ROLKA_KONIEC_ROKU_1080x1920.mp4` (18,5 s) + `ROLKA_KONIEC_ROKU_OKLADKA_1080x1920.jpg` – rolka „Jak kończysz ten rok?” z prawdziwych zdjęć
- `OPISY_ROLKA.txt` – koncept, oś czasu, wskazówki do muzyki, opisy IG/FB, Stories i pora publikacji
- Odtworzenie: `python scripts/compose_rolka_21_31.py` (kadry 9:16), potem
  `node marketing_st_klemens/promocja_21_31_grudnia_2026/06_ROLKA_INSTAGRAM/render_rolka_koniec_roku.js` (z folderu leks-bakery, `FFMPEG=` ścieżka do ffmpeg)

---
Podgląd w przeglądarce: [PODGLAD_PAKIETU_PROMO.html](PODGLAD_PAKIETU_PROMO.html)
