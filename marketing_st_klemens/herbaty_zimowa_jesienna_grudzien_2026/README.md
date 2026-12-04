# St Klemens – Herbata zimowa i Herbata jesienna (grudzień 2026)

Cena: **18,00 zł** za każdą herbatę. Stylistyka świąteczna: butelkowa zieleń, złoto, bombki w kolorze burgundu, płatki śniegu.

| Folder | Plik | Format |
|---|---|---|
| 01_EKRAN_TV_55_POZIOM | EKRAN_TV_55_4K_3840x2160_HERBATY_ZIMOWA_JESIENNA.jpg / .png | TV 4K (do emisji) |
| 01_EKRAN_TV_55_POZIOM | EKRAN_TV_55_FHD_1920x1080_HERBATY_ZIMOWA_JESIENNA.jpg / .png | TV Full HD |
| 02_PLAKAT_A4_DRUK | PLAKAT_A4_DRUK_300DPI_HERBATY_ZIMOWA_JESIENNA.pdf | A4 210×297 mm + spady 2 mm (2528×3555 px, 300 DPI) |
| 03_PLAKAT_A6_DRUK | PLAKAT_A6_DRUK_300DPI_HERBATY_ZIMOWA_JESIENNA.pdf (+ PNG) | A6 105×148 mm + spady 2 mm (1287×1795 px, 300 DPI) |
| 04_FACEBOOK | FACEBOOK_POST_KWADRAT_1080x1080_… (= kwadrat IG), FACEBOOK_POST_POZIOM_1200x630_… | post FB |
| 05_INSTAGRAM | INSTAGRAM_POST_PORTRET_1080x1350_…, INSTAGRAM_POST_KWADRAT_1080x1080_…, INSTAGRAM_STORIES_1080x1920_… | post IG + relacja |
| 06_TEKSTY_SOCIAL_MEDIA | POST_FACEBOOK.txt, POST_INSTAGRAM.txt | treści postów |
| 07_ROLKA_INSTAGRAM | ROLKA_HERBATY_ZIMOWA_JESIENNA_1080x1920.mp4 (17,4 s) + OKLADKA, OPISY_ROLKA.txt | rolka IG/FB „Zimowa czy jesienna?” |

Podglądy: `PLAKAT_A4_PODGLAD_…jpg`, `PLAKAT_A6_PODGLAD_…jpg`.

Zdjęcia: prawdziwe zdjęcia z kawiarni (WhatsApp 02.12.2026). Herbata jesienna: rozmyte tło z krzesłami,
usunięte zawieszki torebek z logo marek. Herbata zimowa: tylko lekka korekta kolorów.

Odtworzenie:
```
python scripts/compose_herbaty_grudzien.py   # zdjęcia -> 00_ZDJECIA_PRODUKTOW
python scripts/build_herbaty_grudzien.py     # TV + A4 + A6 + social (--social = tylko FB/IG)
node marketing_st_klemens/herbaty_zimowa_jesienna_grudzien_2026/07_ROLKA_INSTAGRAM/render_rolka_herbaty.js   # rolka (FFMPEG=ścieżka)
```
