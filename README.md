# Second Coach – landing page (secondcoach.pl)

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

## Workflow zmian
Każda zmiana to osobny branch (`feature/...`, `fix/...`, `content/...`), zrobiony z aktualnego `main`.
1. `git checkout main && git pull && git checkout -b feature/nazwa-zmiany`
2. zmiany + `python3 build.py` (commitujemy też `dist/`)
3. push brancha i Pull Request do `main`
4. po akceptacji merge do `main`; serwer (CRON na nazwa.pl) pobiera `main` co godzinę o :15

## Formularz kontaktowy
Zgłoszenie zapisuje się w Supabase (`leads`) i jest wysyłane e-mailem przez `public/contact.php`
(odbiorca ustawiony w stałej `TO_EMAIL` w tym pliku).


## Cache CSS
`npm run build` dopisuje hash do `style.css?v=...` (`version_css.py`), a `.htaccess` ma dla html/js/css `no-cache`. Dzieki temu po zmianie wygladu przegladarki pobieraja nowy CSS.
