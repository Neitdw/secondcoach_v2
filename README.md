# Second Coach – landing page (secondcoach.top)

Sprzedażowy landing page asystenta AI dla trenerów piłkarskich (Player's Code).
Projekt wizualny: Stitch („Second Coach Design System”), tylko jasne widoki desktop i mobile.

## Struktura
- `src/desktop.html`, `src/mobile.html` – kod wyeksportowany ze Stitch (źródło)
- `build.py` – przekształca kod ze Stitch w produkcyjny `dist/index.html` (zdjęcia, SEO, GA4, formularz)
- `tracking.html` – baner cookies + GA4 (Consent Mode v2) + zdarzenia
- `public/` – `config.js` (GA_ID, FORM_ENDPOINT), `privacy.html`, obrazy
- `dist/` – gotowa strona do wgrania na hosting (nazwa.pl)
- `design/` – makiety i DESIGN.md

## Budowanie
```
npm install
npm run build
npm run serve   # http://localhost:8080
```

## Do uzupełnienia przed publikacją
- `public/config.js`: `GA_ID` (G-XXXXXXXXXX) i `FORM_ENDPOINT`
- potwierdzić liczby i obietnice z makiet (statystyki, ROI, ceny), dane firmy w `privacy.html`
