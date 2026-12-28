# Second Coach: strona secondcoach.pl

Statyczna strona sprzedażowa cyfrowego asystenta trenera (Player's Code). HTML, CSS i JavaScript bez zewnętrznych bibliotek.

## Struktura
- `src/`: strona (`index.html`, `styles.css`, `main.js`), zgody, statystyki i formularz (`pomiar.js`), zdjęcia, fonty, karty ćwiczeń PDF
- `public/`: `config.js` (GA_ID, Supabase), `contact.php` (kopia zgłoszenia na e-mail), `privacy.html`, `.htaccess`, karta „Dzień przed meczem”
- `dist/`: gotowa strona, którą serwuje nazwa.pl. Nie edytuj jej ręcznie
- `build.py`: składa `dist/` z `public/` i `src/`, dopisuje hash do CSS i JS
- `poprzednia-wersja/`: źródła strony sprzed 28 grudnia 2026

## Budowanie
```
python3 build.py
python3 -m http.server 8080 -d dist
```
Wysłanie formularza lokalnie zapisuje prawdziwe zgłoszenie w Supabase. Do testów użyj atrapy.

## Workflow zmian
1. Osobny branch z aktualnego `main`
2. Zmiany w `src/` lub `public/`, potem `python3 build.py` (commitujemy też `dist/`)
3. Pull Request do `main`
4. Po merge serwer (CRON na nazwa.pl) pobiera `main` co godzinę o :15

## Formularz i zgody
Zgłoszenie zapisuje się w Supabase (`leads`) i jest wysyłane e-mailem przez `public/contact.php` (odbiorca w stałej `TO_EMAIL`).
Google Analytics i Pixel OpenAI ładują się dopiero po zgodzie na cookies.

## Do uzupełnienia
- dane administratora w `public/privacy.html`
- przegląd ćwiczeń przez trenera (wymiary pól, czasy, punktacja to przykłady)

Karty PDF pochodzą z repozytorium `second-coach-landing` (`karty-zrodlo/`).
