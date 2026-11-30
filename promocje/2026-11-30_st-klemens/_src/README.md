# Źródła – promocja St Klemens 30.11–06.12.2026

- `build_html.py` – dane produktów/cen i generowanie szablonów HTML (ulotka A6, plakat A3, ekran TV, FB).
- `style.css`, `fonts.css` + `fonts/` (Playfair Display, Outfit – Google Fonts, licencja OFL).
- `paczki_bite.png` – zdjęcie produktu z `src/img/polcukiernicze_bite.png`.
- `deser_granola.svg`, `chmurka_czekoladowa.svg` – ilustracje poglądowe (do podmiany na zdjęcia).
- Render: `python3 build_html.py && node render.js` (FB: zmniejszenie 2x→1080 px w PIL).

Podmiana zdjęcia: wrzuć plik do `_src/` i zmień `img=` / `kind="photo"` w `build_html.py`.
