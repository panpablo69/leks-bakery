# Kampania Promocyjna St Klemens (07.12 – 13.12.2026)
## Cukiernia & Kawiarnia · Park Handlowy BIG · Gorzów Wielkopolski

### Promowane produkty (spis promocji)
1. **Tartaletka z malinami i kruszonką** (3654): 9,50 zł* → **7,50 zł**
2. **Smoothie żółte** (3374): 12,90 zł* → **10,00 zł**
3. **Gofr Camembert & Prosciutto** (3712): 25,00 zł* → **19,00 zł**
4. **Gofr Mozzarella & Pomodoro** (3713): 25,00 zł* → **19,00 zł**

*Przypis prawny:* `Promocja obowiązuje od 7 do 13 grudnia 2026 lub do wyczerpania zapasów.` / `*najniższa cena z ostatnich 30 dni (przed obniżką)`

### Zdjęcia
- Gofry: prawdziwe zdjęcia z kawiarni (WhatsApp 03.12.2026), bez obróbki → `00_ZDJECIA_PRODUKTOW/gofr_camembert.jpg`, `gofr_mozzarella.jpg`
  (oryginały i spis w `zdjecia_zrodlowe/`, poza repozytorium).
- Tartaletka i smoothie: prawdziwe zdjęcia z kawiarni (WhatsApp 05.12.2026), kadr + ciepły grading → `scripts/compose_07_13.py`
  (tartaletka wariant A = na drewnianym stole, wariant B = ze świeżymi malinami na wierzchu: `--tartaletka-maliny`).
- Plansze zbiorcze: 3 karty – oba gofry (ta sama cena 19 zł) w jednej karcie „Gofry na wytrawnie” (`gofry_duo_*.jpg`).

#### 🎨 `01_WZORY_PROJEKTOW/` (do akceptacji)
- `WZOR_PORTRET_1080x1350_*` (4 produkty + tartaletka wariant B), `WZOR_KWADRAT_1080x1080_ZBIORCZY_4W1`, `PODGLAD_WZOROW.jpg`
- `python scripts/build_all_promo_07_13.py --wzory` (komplet formatów: bez flagi – po akceptacji)

### Pliki

#### 🎬 `06_ROLKA_INSTAGRAM/`
- `ROLKA_GOFRY_NA_WYTRAWNIE_1080x1920.mp4` (19 s) + `ROLKA_GOFRY_OKLADKA_1080x1920.jpg`
- `OPISY_ROLKA.txt` – koncept, momenty pod muzykę, teksty IG/FB/Stories
- Odtworzenie: `node marketing_st_klemens/promocja_07_13_grudnia_2026/06_ROLKA_INSTAGRAM/render_rolka_gofry.js` (z folderu leks-bakery, `FFMPEG=` ścieżka do ffmpeg)
