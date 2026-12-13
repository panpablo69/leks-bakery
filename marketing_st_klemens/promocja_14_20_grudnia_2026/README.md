# Kampania Promocyjna St Klemens (14.12 – 20.12.2026)
## Cukiernia & Kawiarnia · Park Handlowy BIG · Gorzów Wielkopolski

### Promowane produkty (spis promocji)
1. **Trójkąt z wiśnią**: 5,50 zł* → **4,20 zł**
2. **Bułka z guacamole**: 13,90 zł* → **10,90 zł**
3. **Ciasto tiramisu**: 58,00 zł* → **45,00 zł**

*Przypis prawny:* `Promocja obowiązuje od 14 do 20 grudnia 2026, lub do wyczerpania zapasów.` / `*najniższa cena z ostatnich 30 dni`

### Zdjęcia
- Wszystkie produkty: PRAWDZIWE zdjęcia z kawiarni – tiramisu (iPhone 12.12), trójkąt z wiśnią i bułka z guacamole
  (WhatsApp 13.12, stolik przy oknie) → kadr + ciepły grading w `scripts/compose_14_20.py`
  (oryginały i spis w `zdjecia_zrodlowe/`, poza repozytorium).
- Warianty zdjęć (flagi skryptu): trójkąt A wnętrze kawiarni / B `--trojkat-okno`; bułka A z rzodkiewką i szczypiorkiem /
  B `--bulka-jajko`; tiramisu A kawałek na wprost / B `--tiramisu-skos` / C `--tiramisu-cale`.
- Komplet: `python scripts/build_all_promo_14_20.py`, wzory: `--wzory`
- Motyw świąteczny v2: `scripts/xmas_theme2.py` – gałązki świerku w rogach, zdjęcie w łuku ze złotą ramką, cenówka-bombka
  na złotej nitce; zieleń świerku (domyślnie) albo `--bordo`; dawne kremowe tło: `--klasyczny`

### Pliki
#### 🎨 `01_WZORY_PROJEKTOW/`
- `WZOR_PORTRET_1080x1350_*` (także warianty `_BORDO`, `_fotoB_*`, `_fotoC_*`), `WZOR_KWADRAT_1080x1080_ZBIORCZY_3W1`

#### 📺 `01_EKRAN_TV_55_POZIOM/` (FHD + 4K, PNG i JPG)
- `EKRAN_TV_55_FHD_1920x1080_PLANSZA_ZBIORCZA_3W1.jpg`
- `EKRAN_TV_55_4K_3840x2160_PLANSZA_ZBIORCZA_3W1.jpg`
- `EKRAN_TV_55_FHD_1920x1080_01_TROJKAT.jpg`
- `EKRAN_TV_55_4K_3840x2160_01_TROJKAT.jpg`
- `EKRAN_TV_55_FHD_1920x1080_02_BULKA_GUACAMOLE.jpg`
- `EKRAN_TV_55_4K_3840x2160_02_BULKA_GUACAMOLE.jpg`
- `EKRAN_TV_55_FHD_1920x1080_03_TIRAMISU.jpg`
- `EKRAN_TV_55_4K_3840x2160_03_TIRAMISU.jpg`

#### 🖨️ `02_ULOTKA_A6_DRUK/` (300 DPI, spady 2 mm)
- `ULOTKA_A6_DRUK_300DPI_ZBIORCZA_3W1.pdf`
- `ULOTKA_A6_PODGLAD_HD_ZBIORCZA_3W1.jpg`
- `ULOTKA_A6_DRUK_300DPI_01_TROJKAT.pdf`
- `ULOTKA_A6_DRUK_300DPI_ZE_SPADAMI_01_TROJKAT.png`
- `ULOTKA_A6_PODGLAD_HD_01_TROJKAT.jpg`
- `ULOTKA_A6_DRUK_300DPI_02_BULKA_GUACAMOLE.pdf`
- `ULOTKA_A6_DRUK_300DPI_ZE_SPADAMI_02_BULKA_GUACAMOLE.png`
- `ULOTKA_A6_PODGLAD_HD_02_BULKA_GUACAMOLE.jpg`
- `ULOTKA_A6_DRUK_300DPI_03_TIRAMISU.pdf`
- `ULOTKA_A6_DRUK_300DPI_ZE_SPADAMI_03_TIRAMISU.png`
- `ULOTKA_A6_PODGLAD_HD_03_TIRAMISU.jpg`

#### 📱 `03_FACEBOOK/` (PNG i JPG)
- `FACEBOOK_POST_KWADRAT_1080x1080_ZBIORCZY_3W1.jpg`
- `FACEBOOK_POST_KWADRAT_1080x1080_01_TROJKAT.jpg`
- `FACEBOOK_POST_POZIOM_1200x630_01_TROJKAT.jpg`
- `FACEBOOK_POST_KWADRAT_1080x1080_02_BULKA_GUACAMOLE.jpg`
- `FACEBOOK_POST_POZIOM_1200x630_02_BULKA_GUACAMOLE.jpg`
- `FACEBOOK_POST_KWADRAT_1080x1080_03_TIRAMISU.jpg`
- `FACEBOOK_POST_POZIOM_1200x630_03_TIRAMISU.jpg`

#### 📸 `04_INSTAGRAM/` (feed + stories, PNG i JPG)
- `INSTAGRAM_POST_KWADRAT_1080x1080_ZBIORCZY_3W1.jpg`
- `INSTAGRAM_POST_PORTRET_1080x1350_ZBIORCZY_3W1.jpg`
- `INSTAGRAM_STORIES_1080x1920_ZBIORCZY_3W1.jpg`
- `INSTAGRAM_POST_PORTRET_1080x1350_01_TROJKAT.jpg`
- `INSTAGRAM_POST_KWADRAT_1080x1080_01_TROJKAT.jpg`
- `INSTAGRAM_STORIES_1080x1920_01_TROJKAT.jpg`
- `INSTAGRAM_POST_PORTRET_1080x1350_02_BULKA_GUACAMOLE.jpg`
- `INSTAGRAM_POST_KWADRAT_1080x1080_02_BULKA_GUACAMOLE.jpg`
- `INSTAGRAM_STORIES_1080x1920_02_BULKA_GUACAMOLE.jpg`
- `INSTAGRAM_POST_PORTRET_1080x1350_03_TIRAMISU.jpg`
- `INSTAGRAM_POST_KWADRAT_1080x1080_03_TIRAMISU.jpg`
- `INSTAGRAM_STORIES_1080x1920_03_TIRAMISU.jpg`

#### 📝 `05_TEKSTY_SOCIAL_MEDIA/`
- `POST_FACEBOOK.txt`, `POST_INSTAGRAM.txt`

#### 🎬 `06_ROLKA_INSTAGRAM/`
- `ROLKA_ZIMA_1080x1920.mp4` (18 s) + `ROLKA_ZIMA_OKLADKA_1080x1920.jpg` – rolka „Za oknem zima” z prawdziwych zdjęć
- `OPISY_ROLKA.txt` – koncept, oś czasu, wskazówki do muzyki, opisy IG/FB, Stories i pora publikacji
- Odtworzenie: `python scripts/compose_rolka_14_20.py` (kadry 9:16), potem
  `node marketing_st_klemens/promocja_14_20_grudnia_2026/06_ROLKA_INSTAGRAM/render_rolka_zima.js` (z folderu leks-bakery, `FFMPEG=` ścieżka do ffmpeg)

---
Podgląd w przeglądarce: [PODGLAD_PAKIETU_PROMO.html](PODGLAD_PAKIETU_PROMO.html)
