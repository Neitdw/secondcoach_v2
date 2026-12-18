import re, io
s = open('src/desktop.html', encoding='utf8').read()

def rep(old, new, count=1):
    global s
    assert old in s, 'brak wzorca: ' + old[:60]
    s = s.replace(old, new, count)

def sub1(pat, rep, flags=re.S, count=1):
    global s
    n = len(re.findall(pat, s, flags))
    assert n >= 1, pat
    s = re.sub(pat, rep, s, count=count, flags=flags)

# 1. Tailwind CDN -> compiled CSS
sub1(r'<script src="https://cdn\.tailwindcss\.com[^"]*"></script>', '<link rel="stylesheet" href="assets/style.css"/>')
sub1(r'<script id="tailwind-config">.*?</script>', '')
sub1(r'<meta content="web_standard" name="shell-type"/>', '')

# 2. head: title, meta
sub1(r'<title>.*?</title>', '''<title>Second Coach – asystent AI dla trenerów piłkarskich | Player's Code</title>
<meta name="description" content="Second Coach to asystent trenerski, który łączy Twoją wiedzę, materiały i kontekst zespołu: planowanie treningów, analiza rywala i rozwój zawodników. Umów konsultację."/>
<link rel="canonical" href="https://secondcoach.pl/"/>
<meta property="og:type" content="website"/><meta property="og:locale" content="pl_PL"/>
<meta property="og:title" content="Second Coach – Twój drugi trener"/>
<meta property="og:description" content="Planowanie treningów, analiza rywala i rozwój zawodników w jednym miejscu. Umów konsultację."/>
<meta property="og:url" content="https://secondcoach.pl/"/><meta property="og:image" content="https://secondcoach.pl/assets/hero.jpg"/>
<meta name="twitter:card" content="summary_large_image"/>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%2315803d'/%3E%3Ctext x='16' y='22' font-size='16' font-weight='800' text-anchor='middle' fill='white' font-family='sans-serif'%3ESC%3C/text%3E%3C/svg%3E"/>
<link rel="preload" as="image" href="assets/hero.webp" fetchpriority="high"/>
<script src="config.js"></script>
<script>
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}
gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500});
try{var c=localStorage.getItem('sc_consent');if(c==='granted'){gtag('consent','update',{analytics_storage:'granted'});}}catch(e){}
</script>
<script>
(function (w, d, s, u) {
  if (w.oaiq) return;
  var q = function () { q.q.push(arguments); };
  q.q = [];
  w.oaiq = q;
  var js = d.createElement(s);
  js.async = true;
  js.src = u;
  var f = d.getElementsByTagName(s)[0];
  f.parentNode.insertBefore(js, f);
})(window, document, "script", "https://bzrcdn.openai.com/sdk/oaiq.min.js");
var openAIMeasurementConsent = false;
try { openAIMeasurementConsent = localStorage.getItem('sc_consent') === 'granted'; } catch (e) {}
oaiq("consent", openAIMeasurementConsent);
oaiq("init", { pixelId: "PcYpmUYDuT5C6HxdXgT1P2" });
</script>''')

# 3. images
sub1(r'<img alt="Second Coach - Trener z holograficznym panelem taktycznym" class="([^"]*)" src="[^"]*"/>',
     r'<img alt="Trener piłkarski z tabletem i holograficznym panelem taktycznym Second Coach" width="1024" height="576" fetchpriority="high" decoding="async" class="\1" src="assets/hero.webp"/>')
sub1(r"background-image: url\('https://lh3[^']*'\)", "background-image: url('assets/about.webp')")
sub1(r'(<a aria-current="page" class="[^"]*") data-path="korzysci" href="#">', r'\1 data-path="korzysci" href="#mozliwosci">')

# 4. form
sub1(r'<form class="flex flex-col gap-5" id="second-coach-lead-form" onsubmit="[^"]*">',
     '<form class="flex flex-col gap-5" id="second-coach-lead-form" novalidate>\n<input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" class="hidden"/>\n<input type="hidden" name="utm_source"/><input type="hidden" name="utm_medium"/><input type="hidden" name="utm_campaign"/><input type="hidden" name="utm_content"/><input type="hidden" name="page_url"/>')
for fid, name in [('coach-name','name'),('coach-email','email'),('coach-role','role'),('coach-message','message')]:
    sub1(r'(id="%s")' % fid, r'\1 name="%s"' % name)
sub1(r'(<button class="w-full py-3\.5)', '''<label class="flex items-start gap-2.5 text-xs text-slate-600 leading-relaxed cursor-pointer">
<input type="checkbox" name="consent" id="coach-consent" required class="mt-0.5 rounded border-slate-300 text-primary focus:ring-primary/40"/>
<span>Zgadzam się na kontakt w sprawie Second Coach. Administratorem danych jest Player's Code. Szczegóły w <a href="privacy.html" class="underline text-primary" target="_blank" rel="noopener">polityce prywatności</a>.</span>
</label>
<p id="form-error" class="hidden p-3 rounded-lg bg-red-50 text-red-800 border border-red-200 text-sm" role="alert"></p>
\\1''')
rep('id="form-feedback"', 'id="form-feedback" role="status"')

# 5. fake contact data -> config-driven
s = re.sub(r'<div class="flex items-center gap-3 p-3 rounded-lg bg-slate-50 border border-slate-200">\s*<span class="material-symbols-outlined text-primary text-\[22px\]">call</span>.*?</div>\s*</div>', '', s, count=1, flags=re.S)
rep('Warszawa / Football Lab • Dostępność online', 'Spotkanie online, w dogodnym dla Ciebie terminie')
rep('kontakt@secondcoach.pl', 'kontakt@secondcoach.pl')
s = re.sub(r'<div class="flex items-center gap-2 text-slate-800">\s*<span class="material-symbols-outlined text-\[16px\] text-primary">call</span>\s*<span>[^<]*</span>\s*</div>', '', s, count=1)
rep('Warszawa / Football Lab', 'Konsultacje online')
rep('© 2025', '© 2026')
rep('<li class="hover:text-primary transition-colors cursor-pointer">Polityka prywatności</li>', '<li><a class="hover:text-primary transition-colors" href="privacy.html">Polityka prywatności</a></li>')

# 5b. sekcja Second Brain (src/second-brain.html) przed #mozliwosci
sb = open('src/second-brain.html', encoding='utf8').read()
rep('<section class="w-full py-16 lg:py-20 relative bg-white" id="mozliwosci">', sb + '\n<section class="w-full py-16 lg:py-20 relative bg-white" id="mozliwosci">')

# 6. CTA tracking attributes: all in-page links to #kontakt and pricing buttons
s = re.sub(r'<a ([^>]*href="#kontakt"[^>]*)>', r'<a data-cta="consultation" \1>', s)

# 7. cookie banner + tracking, before </body>
extra = open('tracking.html', encoding='utf8').read()
rep('</body>', extra + '\n</body>')
rep('html, body { margin: 0;', 'html { scroll-behavior: smooth; } html, body { margin: 0;')

# 8. hero: mobile = text then image block; desktop = full-bleed
rep('<section class="relative w-full overflow-hidden min-h-[640px] lg:min-h-[720px] flex items-center bg-gradient-to-b',
              '<section class="relative w-full overflow-hidden lg:min-h-[720px] flex flex-col lg:flex-row lg:items-center bg-gradient-to-b',1)
rep('<div class="absolute inset-0 z-0 overflow-hidden pointer-events-none">',
              '<div class="order-2 relative h-72 sm:h-96 lg:h-auto lg:absolute lg:inset-0 z-0 overflow-hidden pointer-events-none">',1)
rep('class="w-full h-full object-cover object-center scale-100 opacity-95"', 'class="w-full h-full object-cover object-[75%_25%] lg:object-center opacity-95"',1)
rep('bg-gradient-to-r from-white via-white/80 to-transparent lg:w-3/5', 'hidden lg:block bg-gradient-to-r from-white via-white/80 to-transparent lg:w-3/5',1)
rep('<div class="relative z-10 w-full max-w-[1440px] mx-auto px-4 md:px-8 lg:px-12 py-12 md:py-16">',
              '<div class="order-1 relative z-10 w-full max-w-[1440px] mx-auto px-4 md:px-8 lg:px-12 py-10 md:py-16">',1)
# 9. icon font: no ligature-text flash / overflow before it loads
rep('</head>', """<style>:where(.material-symbols-outlined){display:inline-block;width:1em;height:1em;overflow:hidden;visibility:hidden;white-space:nowrap}.icons-ready :where(.material-symbols-outlined){visibility:visible}</style>
<script>(function(){var d=document.documentElement;function ok(){d.classList.add('icons-ready')}try{document.fonts.load('24px "Material Symbols Outlined"').then(function(){ok()},function(){})}catch(e){}})();</script>
</head>""",1)

rep('<div class="flex items-center gap-6 font-label-sm text-xs sm:text-sm">','<div class="flex flex-wrap items-center gap-x-6 gap-y-1 font-label-sm text-xs sm:text-sm">',1)
rep('body { overscroll-behavior: none; }','body { overscroll-behavior: none; overflow-x: clip; }',1)


# ===== treść: usunięcie niepotwierdzonych twierdzeń (decyzja użytkownika) + wspólna treść desktop/mobile =====
rep('AI Tactical Assistant • UEFA Pro Standards', 'Asystent AI dla trenerów piłkarskich')
STRIP = '''<section class="w-full bg-slate-50 py-4 border-b border-slate-200">
<div class="w-full max-w-[1440px] mx-auto px-4 md:px-8 lg:px-12 flex flex-wrap items-center gap-x-8 gap-y-2 font-label-sm text-xs sm:text-sm uppercase tracking-wider font-semibold text-slate-700">
<span class="flex items-center gap-2"><span class="material-symbols-outlined text-primary text-[20px]">person</span>Trenerzy indywidualni</span>
<span class="flex items-center gap-2"><span class="material-symbols-outlined text-primary text-[20px]">groups</span>Sztaby szkoleniowe</span>
<span class="flex items-center gap-2"><span class="material-symbols-outlined text-primary text-[20px]">domain</span>Akademie i kluby</span>
</div>
</section>'''
s, n = re.subn(r'<section class="w-full bg-slate-50 py-4 border-b border-slate-200">.*?</section>', lambda m: STRIP, s, count=1, flags=re.S); assert n==1, 'strip'
PAIRS = [('DOKŁADNOŚĆ FAZY','MODUŁ'),('100% SPÓJNOŚĆ','TRENING'),('CZAS ANALIZY','MODUŁ'),('&lt; 3 MINUTY','RYWAL'),
 ('KARTOTEKA PIŁKARZA','MODUŁ'),('PROFIL 360°','ZAWODNIK'),('SYMULACJE JEDENASTKI','MODUŁ'),('DYNAMIC MATRIX','KADRA'),
 ('Baza UEFA Pro','Baza wiedzy Twojego sztabu'),('Prywatność danych klubu','Materiały w jednym miejscu'),
 ('Prywatne repozytorium','Baza materiałów sztabu'),
 ("Player's Code Protocol","Player's Code"),('Dedykowany Trenerom UEFA','Narzędzie dla trenerów'),
 ('Autonomiczna inteligencja taktyczna wspierająca sztaby szkoleniowe, trenerów oraz dyrektorów sportowych w analizie meczowej, modelowaniu sesji i podejmowaniu decyzji pod presją meczową.',
  'Asystent AI dla trenerów piłkarskich: planowanie treningów, analiza rywala, rozwój zawodników i decyzje kadrowe.'),
 ('Dedykowany serwer i ochrona danych RODO/NDA','Wsparcie przy wdrożeniu w całej akademii'),
 ('Pełne wdrożenie modelu gry sztabu w cenie','Wdrożenie modelu gry sztabu z naszym wsparciem'),
 ('Dedykowany doradca taktyczny klubu','Indywidualne wsparcie przy wdrożeniu w klubie'),
 ('Dziękujemy za kontakt! Konsultant taktyczny Second Coach odezwie się do 24 godzin.','Dziękujemy! Odezwiemy się, aby umówić konsultację.'),
 ('Cztery proste kroki, które skracają proces decyzyjny z godzin do sekund. Pełna kontrola zawsze pozostaje po stronie trenera.','Cztery proste kroki od pytania do decyzji. Pełna kontrola zawsze pozostaje po stronie trenera.'),
 ('RADAR PRZYGOTOWANIA MECZOWEGO','PRZYKŁADOWY RADAR MECZOWY (DANE POGLĄDOWE)'),
 ('ROI &amp; Efektywność Sztabu','Orientacyjne wyliczenie'),
 ('Wskaźnik ROI: ~820% zwrotu','Założona stawka: 90 zł/h'),
 ('Cennik &amp; ROI','Plany')]
for a,b in PAIRS:
    rep(a, b)
s = s.replace('kontakt@secondcoach.pl', 'kontakt@secondcoach.pl')
s = re.sub(r'>lock</span>(\s*<span[^>]*>)Szyfrowanie end-to-end', r'>schedule</span>\1Dostęp 24/7', s, count=1); assert 'Dostęp 24/7' in s
s, n = re.subn(r"\s*const baseCost = [^\n]*\n\s*const roiVal = [^\n]*\n", "\n", s, count=1); assert n==1, 'roi js'
rep("`Wskaźnik ROI: ~${Math.max(180, roiVal)}% zwrotu`", "`Założona stawka: ${rate} zł/h`")
for a,b in [('Pytanie','Konkretne zapytanie trenerskie'),('Twoje materiały','Analiza bazy Twojego klubu'),('Propozycja','Gotowa propozycja na boisko'),('Decyzja trenera','Pełna autonomia i decyzja')]:
    s, n = re.subn(r'(<h3[^>]*>\s*)%s(\s*</h3>)' % re.escape(a), lambda m, b=b: m.group(1)+b+m.group(2), s, count=1); assert n==1, a
s, n = re.subn(r'(id="kontakt".*?<h2[^>]*>)\s*Kontakt\s*(</h2>)', lambda m: m.group(1)+'Umów konsultację'+m.group(2), s, count=1, flags=re.S); assert n==1, 'h2 kontakt'
s, n = re.subn(r'<a [^>]*data-path="korzysci"[^>]*>Korzyści</a>\s*', '', s, count=1); assert n==1, 'nav'
s, n = re.subn(r'<div class="flex items-center gap-2 pt-1">\s*<span[^>]*>\s*<span[^>]*></span>\s*TACTICAL SYSTEM 4\.0\s*</span>.*?</div>', '', s, count=1, flags=re.S); assert n==1, 'badges'
s, n = re.subn(r'<div class="flex items-center gap-4">\s*<span>PITCH CODE PROTOCOL</span>.*?</div>', '', s, count=1, flags=re.S); assert n==1, 'bottom'
rep('<!-- 3 Structured Deployment Packages / Collaboration Cards (Clean White) -->', '''<div class="flex flex-col gap-2 max-w-2xl pt-6">
<h2 class="font-headline-lg text-2xl sm:text-3xl text-slate-900 tracking-tight font-extrabold">Wybierz plan dla swojego zespołu.</h2>
<p class="font-body-lg text-base text-slate-600">Dopasujemy zakres do wielkości sztabu. Zapytaj o szczegóły podczas konsultacji.</p>
</div>
<!-- Plany -->''')

# ===== poprawki z code review =====

# B. kolejność nagłówków w stopce
s = s.replace('<h4 class="font-label-lg', '<h3 class="font-label-lg').replace('</h4>', '</h3>')
# C. stopka: atrapy linków -> prawdziwe kotwice, usunięcie nieistniejących podstron
nav = {'Korzyści trenerskie':'#mozliwosci','Jak działa algorytm':'#jak-dziala','Możliwości i moduły':'#mozliwosci','Cennik licencji':'#cennik'}
for label, href in nav.items():
    rep('<li class="hover:text-primary transition-colors cursor-pointer">%s</li>' % label, '<li><a class="hover:text-primary transition-colors" href="%s">%s</a></li>' % (href, label))
for label in ['Baza wiedzy &amp; Konspekty','Regulamin platformy','Standardy bezpieczeństwa danych','Zarządzanie licencjami klubu','Wdrożenia akademii']:
    rep('<li class="hover:text-primary transition-colors cursor-pointer">%s</li>' % label, '')
rep('<li><a class="hover:text-primary transition-colors" href="privacy.html">Polityka prywatności</a></li>',
    '<li><a class="hover:text-primary transition-colors" href="privacy.html">Polityka prywatności</a></li>\n<li><button type="button" id="cookie-settings" class="hover:text-primary transition-colors underline-offset-2 hover:underline">Ustawienia cookies</button></li>')
# D. atrapy: ikony social w stopce i awatar w nagłówku
s, n1 = re.subn(r'<div class="flex items-center gap-2 pt-2">\s*(<div class="w-8 h-8 rounded-full[^>]*cursor-pointer[^>]*>.*?</div>\s*){3}</div>', '', s, count=1, flags=re.S); assert n1==1, 'social'
s, n2 = re.subn(r'<div class="w-9 h-9 rounded-full bg-green-50 border border-green-200 flex items-center justify-center text-primary font-bold shadow-xs">\s*<span class="material-symbols-outlined text-\[20px\]">person</span>\s*</div>', '', s, count=1, flags=re.S); assert n2==1, 'avatar'
# E. nagłówek: CTA widoczne także na mobile + spójny język CTA
rep('class="hidden sm:inline-flex items-center justify-center gap-2 px-5 py-2.5', 'class="inline-flex items-center justify-center gap-1.5 px-3.5 sm:px-5 py-2 sm:py-2.5')
rep('<span class="material-symbols-outlined text-[18px]">chat_bubble</span>\n<span>Porozmawiaj o Second Coach</span>', '<span class="material-symbols-outlined text-[18px] hidden sm:inline-block">chat_bubble</span>\n<span>Umów konsultację</span>')
rep('<span>Zobacz, jak działa Second Coach</span>', '<span>Umów konsultację</span>')
rep('<span>Porozmawiaj o Second Coach</span>', '<span>Umów konsultację</span>')
rep('Wybierz pakiet trenera', 'Zapytaj o pakiet dla trenera')
s = re.sub(r'(<a data-cta="consultation" )([^>]*>\s*Zapytaj o pakiet dla trenera)', r'\1data-plan="individual" \2', s, count=1)
s = re.sub(r'(<a data-cta="consultation" )([^>]*>\s*Umów demo sztabowe)', r'\1data-plan="first-team" \2', s, count=1)
s = re.sub(r'(<a data-cta="consultation" )([^>]*>\s*Porozmawiaj o licencji klubu)', r'\1data-plan="academy" \2', s, count=1)
assert s.count('data-plan=')==3
# F. zastrzeżenie przy kalkulatorze
rep('<!-- CTA Directing to Contact Form -->', '<p class="text-[11px] leading-snug text-slate-600">Wyliczenie orientacyjne, oparte na założonych stawkach godzinowych i średnim czasie pracy sztabu. Nie stanowi oferty ani gwarancji wyniku.</p>\n<!-- CTA Directing to Contact Form -->')
# G. kontrast ikon
rep('text-slate-400 text-[22px] group-hover:text-primary', 'text-slate-600 text-[22px] group-hover:text-primary', 99)
rep('text-[16px] text-slate-400">location_on', 'text-[16px] text-slate-600">location_on')
# H. focus + theme-color + JSON-LD
rep('</head>', """<meta name="theme-color" content="#15803d"/>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"Player's Code","url":"https://secondcoach.pl/","brand":{"@type":"Brand","name":"Second Coach"}}</script>
<style>:focus-visible{outline:2px solid #15803d;outline-offset:2px}</style>
</head>""")
# autocomplete w formularzu
rep('id="coach-name" name="name"', 'id="coach-name" name="name" autocomplete="name"')
rep('id="coach-email" name="email"', 'id="coach-email" name="email" autocomplete="email"')
# L. podzbiór ikon Material Symbols (mniejszy transfer)
icons = sorted(set(re.findall(r'material-symbols-outlined[^>]*>([a-z_0-9]+)<', s)))
rep('family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap', 'family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@24,400,0,0&amp;icon_names=%s&amp;display=block' % ','.join(icons))

rep('tracking-tight font-extrabold">SC</span>', 'tracking-tight font-extrabold hidden sm:inline">SC</span>')
rep('<span class="font-headline-sm text-lg text-primary tracking-tight font-extrabold">Second Coach</span>', '<span class="font-headline-sm text-lg text-primary tracking-tight font-extrabold whitespace-nowrap">Second Coach</span>')
rep('px-3.5 sm:px-5 py-2 sm:py-2.5', 'px-3.5 sm:px-5 py-2 sm:py-2.5 whitespace-nowrap')

# ===== CR #2: cele dotykowe, przyciski, martwe klasy, skip link, aria-pressed =====
s = s.replace('class="phase-btn px-3 py-1.5', 'type="button" class="phase-btn px-3.5 py-2.5')
s = s.replace('phase-btn px-3 py-1.5', 'phase-btn px-3.5 py-2.5')
rep("if (!btn) return;", "if (!btn) return;\n        btn.setAttribute('aria-pressed', String(k === phaseKey));", 1)
s = s.replace(' shadow-2xs', '').replace(' shadow-xs', '')
rep('px-3.5 sm:px-5 py-2 sm:py-2.5', 'px-3.5 sm:px-5 py-2.5')
s = s.replace('<li><a class="hover:text-primary transition-colors" href=', '<li><a class="inline-block py-1.5 hover:text-primary transition-colors" href=')
rep('id="cookie-settings" class="hover:text-primary', 'id="cookie-settings" class="py-1.5 hover:text-primary')
rep('class="mt-0.5 rounded border-slate-300', 'class="mt-0.5 w-5 h-5 shrink-0 rounded border-slate-300')
rep('<main class="w-full pt-20', '<main id="main" class="w-full pt-20')
s, n = re.subn(r'(<body[^>]*>)', lambda m: m.group(1)+'\n<a href="#main" class="sr-only focus:not-sr-only focus:fixed focus:top-2 focus:left-2 focus:z-[70] focus:bg-white focus:px-4 focus:py-2 focus:rounded focus:shadow-lg">Przejdź do treści</a>', s, count=1); assert n==1, 'body'

for k,v in (('attack','true'),('defense','false'),('transition','false')):
    rep('id="phase-btn-%s"' % k, 'id="phase-btn-%s" aria-pressed="%s"' % (k, v))


# ===== Poprawki P0/P1 z audytu secondcoach.pl (2026-12-16) =====
# Bez wymyślonych cen, danych firmy i opinii: plany jako wycena indywidualna.

# scroll-margin pod sticky header (kotwice nie chowają nagłówków, baner cookies jest na dole)
rep('</head>', '<style>section[id]{scroll-margin-top:96px}</style>\n</head>')

# P0-3: kalkulator ma własne id, kotwica planów ląduje na planach
rep('id="cennik">', 'id="kalkulator">')
rep('data-path="cennik" href="#cennik">Plany</a>', 'data-path="plany" href="#plany">Plany</a>')
rep('<div class="flex flex-col gap-2 max-w-2xl pt-6">',
    '<div class="flex flex-col gap-2 max-w-2xl pt-6" id="plany">')
# stare linki #cennik też mają lądować na planach, nie na kalkulatorze
rep('id="plany">', 'id="plany"><span id="cennik" aria-hidden="true"></span>')
rep('Wybierz plan dla swojego zespołu.', 'Plany dla Twojego zespołu')
rep('Dopasujemy zakres do wielkości sztabu. Zapytaj o szczegóły podczas konsultacji.',
    'Ceny ustalamy indywidualnie, zależnie od wielkości sztabu i zakresu wdrożenia. Napisz, który plan Cię interesuje, a przygotujemy wycenę.')

# P0-2 wariant B: wycena indywidualna przy każdym planie, bez obietnicy cennika
rep('<span class="font-label-sm text-xs text-slate-500">Wdrożenie online i wsparcie taktyczne</span>',
    '<span class="font-label-sm text-sm text-slate-900 font-bold">Wycena indywidualna</span>\n<span class="font-label-sm text-xs text-slate-500">Wdrożenie online i wsparcie taktyczne</span>')
rep('<span class="font-label-sm text-xs text-primary font-semibold">Wdrożenie modelu gry sztabu z naszym wsparciem</span>',
    '<span class="font-label-sm text-sm text-slate-900 font-bold">Wycena indywidualna</span>\n<span class="font-label-sm text-xs text-primary font-semibold">Wdrożenie modelu gry sztabu z naszym wsparciem</span>')
rep('<span class="font-label-sm text-xs text-slate-500">Indywidualne wsparcie przy wdrożeniu w klubie</span>',
    '<span class="font-label-sm text-sm text-slate-900 font-bold">Wycena indywidualna</span>\n<span class="font-label-sm text-xs text-slate-500">Indywidualne wsparcie przy wdrożeniu w klubie</span>')
rep('>Cennik licencji</a>', '>Plany i wycena</a>')
s = s.replace('href="#cennik">Plany i wycena</a>', 'href="#plany">Plany i wycena</a>')
rep('>Jak działa algorytm</a>', '>Jak działa</a>')
rep('Instruktaż &amp; Prawo', 'Prawo')
rep('Centrum Kontaktu', 'Kontakt')

# P1-3: uczciwe CTA (nie ma wideo ani kalendarza)
rep('<span>Krótki podgląd</span>', '<span>Zobacz, jak działa</span>')
s = s.replace('Umów konsultację', 'Poproś o konsultację')
rep('Umów demo sztabowe', 'Poproś o demo sztabowe')
rep('Odbierz ofertę skrojoną pod Twój sztab', 'Poproś o wycenę dla sztabu')
s, n = re.subn(r'(<a data-cta="consultation" )([^>]*>\s*<span>Poproś o wycenę dla sztabu</span>)',
               r'\1data-plan="first-team" \2', s, count=1); assert n == 1, 'cta kalkulatora'

# P1-4: klikalny e-mail w kontakcie i stopce
rep('<span class="text-slate-900 font-semibold">kontakt@secondcoach.pl</span>',
    '<a class="text-slate-900 font-semibold underline-offset-2 hover:underline" href="mailto:kontakt@secondcoach.pl">kontakt@secondcoach.pl</a>')
rep('<span>kontakt@secondcoach.pl</span>',
    '<a class="underline-offset-2 hover:underline" href="mailto:kontakt@secondcoach.pl">kontakt@secondcoach.pl</a>')

# P1-5/P1-6/P2: zakres planów, duplikat, ikony, fair use, twierdzenia, język
for a, b in [
    ('NAJCZĘŚCIEJ WYBIERANY SZTAB', 'DLA SZTABÓW'),
    ('Akademia &amp; Klub', 'Akademia i Klub'),
    ('Dla Akademii &amp; Klubów', 'Dla Akademii i Klubów'),
    ('Trener Główny', 'trener główny'),
    ('Centralny panel Dyrektora Szkolenia', 'Centralny panel dyrektora szkolenia'),
    ('Nieograniczone generowanie konspektów', 'Generowanie konspektów bez limitu liczby*'),
    ('Nielimitowana liczba trenerów i roczników', 'Liczba trenerów i roczników bez limitu*'),
    ('Pełny moduł analizy rywala &amp; stałych fragmentów', 'Moduł analizy rywala i stałych fragmentów'),
    ('Wsparcie przy wdrożeniu w całej akademii', 'Wspólna metodologia dla roczników'),
    ('dostępny 24/7 na telefonie', 'dostępny na telefonie'),
    ('>Dostęp 24/7<', '>Telefon, tablet i laptop<'),
    ('0.42 / akcję', '0,42 / akcję'),
    ('metricVal: "0.42 / akcję"', 'metricVal: "0,42 / akcję"'),
]:
    rep(a, b)
s = s.replace('>check_circle</span>', '>check</span>')
# nota o zakresie modułów i fair use pod kartami planów
rep('</div>\n</section>\n<!-- ========================================================================= -->\n<!-- SECTION: KONTAKT',
    '''<p class="text-sm text-slate-600 leading-relaxed max-w-3xl">Zakres planów: plan indywidualny obejmuje konspekty i prywatną bazę; moduł analizy rywala jest w planie Sztab Szkoleniowy; raporty rozwoju 360° są w planie Akademia i Klub. Moduły z kalkulatora (analiza wideo, raporty indywidualne) dobieramy przy wycenie. *Bez limitu liczby w ramach zasad fair use ustalonych w umowie.</p>
</div>
</section>
<!-- FAQ -->
<section class="w-full py-16 lg:py-20 relative bg-white border-t border-slate-200" id="faq">
<div class="w-full max-w-[1440px] mx-auto px-4 md:px-8 lg:px-12">
<div class="flex flex-col gap-2 max-w-3xl pb-8">
<h2 class="font-headline-lg text-3xl sm:text-4xl text-slate-900 tracking-tight font-extrabold">Najczęstsze pytania</h2>
<p class="font-body-lg text-base text-slate-600">Jeśli nie znajdziesz odpowiedzi, napisz na <a class="underline text-primary" href="mailto:kontakt@secondcoach.pl">kontakt@secondcoach.pl</a>. Odpowiadamy w ciągu 1 dnia roboczego.</p>
</div>
<div class="grid grid-cols-1 lg:grid-cols-2 gap-4 max-w-6xl">
<details class="rounded-xl border border-slate-200 bg-slate-50 p-5"><summary class="font-bold text-slate-900 cursor-pointer">Ile kosztuje Second Coach?</summary><p class="pt-2 text-sm text-slate-600 leading-relaxed">Ceny ustalamy indywidualnie, zależnie od planu, wielkości sztabu i zakresu wdrożenia. Wyślij formularz z wybranym planem, a przygotujemy wycenę.</p></details>
<details class="rounded-xl border border-slate-200 bg-slate-50 p-5"><summary class="font-bold text-slate-900 cursor-pointer">Na jakich materiałach pracuje asystent?</summary><p class="pt-2 text-sm text-slate-600 leading-relaxed">Na materiałach Twojego sztabu: treningach, raportach o rywalach, testach, danych GPS i klipach. Konkretne formaty plików potwierdzamy przy wdrożeniu, na podstawie tego, czym już pracujesz.</p></details>
<details class="rounded-xl border border-slate-200 bg-slate-50 p-5"><summary class="font-bold text-slate-900 cursor-pointer">Co z bezpieczeństwem danych klubu i zawodników?</summary><p class="pt-2 text-sm text-slate-600 leading-relaxed">Materiały sztabu trzymamy w jednym miejscu, a zakres dostępu ustalamy przy wdrożeniu. Szczegóły przetwarzania danych, w tym danych zawodników, ustalamy w umowie przed startem współpracy.</p></details>
<details class="rounded-xl border border-slate-200 bg-slate-50 p-5"><summary class="font-bold text-slate-900 cursor-pointer">Jak wygląda wdrożenie?</summary><p class="pt-2 text-sm text-slate-600 leading-relaxed">Zaczynamy od konsultacji i jednego przypadku na Twoich materiałach. Potem ustalamy zakres planu, wgrywamy bazę wiedzy sztabu i szkolimy użytkowników. Harmonogram ustalamy przy wycenie.</p></details>
<details class="rounded-xl border border-slate-200 bg-slate-50 p-5"><summary class="font-bold text-slate-900 cursor-pointer">Jak działa wsparcie?</summary><p class="pt-2 text-sm text-slate-600 leading-relaxed">Kontakt przez formularz i e-mail kontakt@secondcoach.pl; odpowiadamy w ciągu 1 dnia roboczego. Zakres i godziny wsparcia dla sztabu lub akademii ustalamy w umowie.</p></details>
<details class="rounded-xl border border-slate-200 bg-slate-50 p-5"><summary class="font-bold text-slate-900 cursor-pointer">Czy mogę zrezygnować i zabrać swoje dane?</summary><p class="pt-2 text-sm text-slate-600 leading-relaxed">Warunki wypowiedzenia i eksportu Twoich materiałów ustalamy w umowie przed startem, żeby było jasne, co dzieje się z bazą wiedzy po zakończeniu współpracy.</p></details>
<details class="rounded-xl border border-slate-200 bg-slate-50 p-5"><summary class="font-bold text-slate-900 cursor-pointer">Czy asystent zastępuje trenera?</summary><p class="pt-2 text-sm text-slate-600 leading-relaxed">Nie. Dostajesz propozycję ułożoną z Twoich materiałów wraz ze źródłami, do weryfikacji. Decyzja zawsze należy do trenera, a odpowiedzi AI mogą wymagać korekty, zwłaszcza przy niepełnych danych.</p></details>
</div>
</div>
</section>
<!-- ========================================================================= -->
<!-- SECTION: KONTAKT''')

# P0-5/P0-6: kalkulator — jawna, konserwatywna formuła
for a, b in [
    ('Kalkulator Oszczędności <span class="text-primary">Sztabu</span>',
     'Kalkulator oszczędności <span class="text-primary">sztabu</span>'),
    ('Sprawdź, ile godzin i budżetu zyskuje Twój klub w skali miesiąca i sezonu dzięki automatyzacji konspektów, analizy wideo i raportów rywala.',
     'Oszacuj, ile czasu pracy biurowej może odzyskać Twój sztab. Założenia wypisaliśmy pod kalkulatorem, żebyś mógł je zweryfikować.'),
    ('Parametry Twojego Sztabu', 'Parametry sztabu'),
    ('LIVE CALCULATOR', 'KALKULATOR'),
    ('id="calc-coaches-val">8 osób</span>', 'id="calc-coaches-val">5 osób</span>'),
    ('id="calc-coaches-slider" max="12" min="1" oninput="updateStaffCalculator()" step="1" type="range" value="8"',
     'id="calc-coaches-slider" max="12" min="1" oninput="updateStaffCalculator()" step="1" type="range" value="5"'),
    ('id="calc-sessions-val">10 jednostek</span>', 'id="calc-sessions-val">6 jednostek</span>'),
    ('id="calc-sessions-slider" max="14" min="2" oninput="updateStaffCalculator()" step="1" type="range" value="10"',
     'id="calc-sessions-slider" max="14" min="2" oninput="updateStaffCalculator()" step="1" type="range" value="6"'),
    ('14 (Mikrocykl Pro)', '14 (mikrocykl)'),
    ('Ekstraklasa / PRO', 'Ekstraklasa'),
    ('feedback dla rodziców', 'informacje zwrotne dla rodziców'),
    ('WYNIK SZACUNKU EFEKTYWNOŚCI', 'SZACUNEK ORIENTACYJNY'),
    ('id="calc-hours-result">240</span>', 'id="calc-hours-result">84</span>'),
    ('>godz. / mc</span>', '>h/mc</span>'),
    ('id="calc-season-hours">+2 400 roboczogodzin w sezonie</span>',
     'id="calc-season-hours">840 h w sezonie (10 miesięcy)</span>'),
    ('Ekwiwalent wartości pracy', 'Szacunkowa wartość odzyskanego czasu'),
    ('id="calc-pln-result">36 000</span>', 'id="calc-pln-result">7 560</span>'),
    ('>PLN / mc</span>', '>zł/mc</span>'),
    ('id="calc-roi-metric">Założona stawka: 90 zł/h</span>',
     'id="calc-roi-metric">Założona stawka: 90 zł/h</span>'),
    ('id="calc-days-result">+30 pełnych dni roboczych dla sztabu</span>',
     'id="calc-formula-note">Jak liczymy: 15 min na osobę i jednostkę + moduły z etykiet</span>'),
    ('Czas przeniesiony z żmudnego formatowania PDF na bezpośrednią pracę z piłkarzami.',
     'Wynik nie odejmuje kosztu Second Coach i nie jest gwarancją oszczędności.'),
]:
    rep(a, b)
# usuń wymyślony podział czasu pracy (procenty bez źródła)
s, n = re.subn(r'<!-- Progress Ratio Bar -->.*?</div>\n</div>\n(?=<p class="text-\[11px\])',
               '</div>\n', s, count=1, flags=re.S); assert n == 1, 'ratio bar'
# założenia zwykłą czcionką zamiast drobnego druku
rep('<p class="text-[11px] leading-snug text-slate-600">Wyliczenie orientacyjne, oparte na założonych stawkach godzinowych i średnim czasie pracy sztabu. Nie stanowi oferty ani gwarancji wyniku.</p>',
    '<p class="text-sm leading-relaxed text-slate-700">Założenia: 15 minut odzyskanej pracy biurowej na osobę i jednostkę treningową oraz moduły dokładnie według etykiet (+8 h i +4 h tygodniowo). Miesiąc = 4,33 tygodnia, sezon = 10 miesięcy. Stawki godzinowe są założone (akademia 90 zł/h, liga 150 zł/h, Ekstraklasa 260 zł/h) i możesz je podmienić na własne. Wyliczenie orientacyjne, nie stanowi oferty ani gwarancji wyniku.</p>')
# przyciski poziomu: aria-pressed
for tier, pressed in [('academy', 'true'), ('league', 'false'), ('pro', 'false')]:
    rep('data-tier="%s" onclick="setStaffTier(\'%s\')"' % (tier, tier),
        'data-tier="%s" aria-pressed="%s" onclick="setStaffTier(\'%s\')"' % (tier, pressed, tier))
# nowa logika kalkulatora (jedna formuła, moduły = etykiety)
s, n = re.subn(r'    function setStaffTier\(tier\) \{.*?\n    \}\n\n    function updateStaffCalculator\(\) \{.*?\n    \}\n',
    '''    function setStaffTier(tier) {
      currentStaffTier = tier;
      document.querySelectorAll('.tier-pill').forEach(pill => {
        const active = pill.getAttribute('data-tier') === tier;
        pill.setAttribute('aria-pressed', String(active));
        pill.className = active
          ? "tier-pill py-2 px-2 rounded-md text-xs font-label-sm font-bold bg-primary text-white transition-all text-center"
          : "tier-pill py-2 px-2 rounded-md text-xs font-label-sm font-semibold text-slate-600 hover:text-slate-900 transition-all text-center";
      });
      updateStaffCalculator();
    }

    // Jawna formuła: tygodniowo = osoby x jednostki x 0,25 h + moduły (+8 h / +4 h wg etykiet).
    // Miesiąc = 4,33 tygodnia, sezon = 10 miesięcy. Stawki są założone, wynik nie odejmuje kosztu produktu.
    function updateStaffCalculator() {
      const coachesInput = document.getElementById('calc-coaches-slider');
      const sessionsInput = document.getElementById('calc-sessions-slider');
      if (!coachesInput || !sessionsInput) return;
      const coaches = parseInt(coachesInput.value, 10);
      const sessions = parseInt(sessionsInput.value, 10);
      const hasVideo = document.getElementById('toggle-video-analysis').checked;
      const hasReports = document.getElementById('toggle-individual-reports').checked;
      document.getElementById('calc-coaches-val').textContent = coaches === 1 ? '1 osoba' : `${coaches} osób`;
      document.getElementById('calc-sessions-val').textContent = `${sessions} ${sessions >= 5 ? 'jednostek' : 'jednostki'}`;
      const weeklyHours = coaches * sessions * 0.25 + (hasVideo ? 8 : 0) + (hasReports ? 4 : 0);
      const monthlyHours = Math.round(weeklyHours * 4.33);
      const seasonHours = monthlyHours * 10;
      const rate = TIER_HOURLY_RATES[currentStaffTier] || 90;
      document.getElementById('calc-hours-result').textContent = monthlyHours;
      document.getElementById('calc-season-hours').textContent = `${seasonHours.toLocaleString('pl-PL')} h w sezonie (10 miesięcy)`;
      document.getElementById('calc-pln-result').textContent = (monthlyHours * rate).toLocaleString('pl-PL');
      document.getElementById('calc-roi-metric').textContent = `Założona stawka: ${rate} zł/h`;
    }
''', s, count=1, flags=re.S); assert n == 1, 'logika kalkulatora'
# martwe stałe procentów podziału czasu
s, n = re.subn(r'\n    const TIER_PITCH_EFFICIENCY = \{.*?\};\n', '\n', s, count=1, flags=re.S); assert n == 1, 'tier efficiency'

# P1-1/P1-2: formularz — plan, wymagane pola, neutralna rola, czas odpowiedzi
rep('<label class="font-label-md text-xs sm:text-sm font-semibold text-slate-700" for="coach-name">Imię i nazwisko</label>',
    '<label class="font-label-md text-xs sm:text-sm font-semibold text-slate-700" for="coach-name">Imię i nazwisko *</label>')
rep('<label class="font-label-md text-xs sm:text-sm font-semibold text-slate-700" for="coach-email">Adres e-mail</label>',
    '<label class="font-label-md text-xs sm:text-sm font-semibold text-slate-700" for="coach-email">Adres e-mail *</label>')
rep('<label class="font-label-md text-xs sm:text-sm font-semibold text-slate-700" for="coach-message">Wiadomość</label>',
    '<label class="font-label-md text-xs sm:text-sm font-semibold text-slate-700" for="coach-message">Wiadomość *</label>')
rep('''<div class="flex flex-col gap-1.5">
<label class="font-label-md text-xs sm:text-sm font-semibold text-slate-700" for="coach-role">Rola w klubie / Kategoria</label>''',
    '''<div class="flex flex-col gap-1.5">
<label class="font-label-md text-xs sm:text-sm font-semibold text-slate-700" for="coach-plan">Interesuje mnie plan</label>
<select class="w-full px-4 py-2.5 rounded-lg bg-white text-slate-900 font-body-md text-sm focus:outline-none focus:ring-2 focus:ring-primary/40 focus:border-primary transition-all border border-slate-300" id="coach-plan" name="plan">
<option value="">Jeszcze nie wiem / chcę porozmawiać</option>
<option value="individual">Indywidualny Trener</option>
<option value="first-team">Sztab Szkoleniowy</option>
<option value="academy">Akademia i Klub</option>
</select>
</div>
<div class="flex flex-col gap-1.5">
<label class="font-label-md text-xs sm:text-sm font-semibold text-slate-700" for="coach-role">Rola w klubie / Kategoria *</label>''')
rep('id="coach-role" name="role">', 'id="coach-role" name="role" required>')
rep('<option value="first-team">Pierwszy Zespół (Seniorzy Pro / Pół-pro)</option>',
    '<option value="">Wybierz rolę</option>\n<option value="first-team">Pierwszy zespół</option>')
rep('<span>Dziękujemy! Odezwiemy się, aby umówić konsultację.</span>',
    '<span>Dziękujemy! Odpowiadamy w ciągu 1 dnia roboczego.</span>')
rep('Masz pytania lub chcesz porozmawiać o Second Coach? Napisz do nas – odezwiemy się, aby omówić szczegóły i przeprowadzić demonstrację w Twoim sztabie.',
    'Masz pytania lub chcesz porozmawiać o Second Coach? Napisz do nas. Odpowiadamy w ciągu 1 dnia roboczego i umówimy konsultację w dogodnym terminie.')
rep('<span>Wyślij wiadomość</span>', '<span>Wyślij wiadomość</span>')
rep('<!-- Feedback Notification -->',
    '<p class="text-xs text-slate-500">Pola oznaczone * są wymagane. Odpowiadamy w ciągu 1 dnia roboczego.</p>\n<!-- Feedback Notification -->')


import os, shutil
os.makedirs('dist', exist_ok=True)
open('dist/index.html', 'w', encoding='utf8').write(s)
shutil.copytree('public', 'dist', dirs_exist_ok=True)
print('ok', len(s))

# Karta „Dzień przed meczem” (Player's Code) — trwały link do bio/DM.
# PDF trzymany w repo jako base64 (public/*.pdf.b64), dekodowany przy buildzie.
import base64 as _b64
_b64_path = 'dist/karta-dzien-przed-meczem.pdf.b64'
if os.path.exists(_b64_path):
    _pdf = _b64.b64decode(open(_b64_path, encoding='ascii').read())
    assert _pdf.startswith(b'%PDF'), 'karta PDF: zły nagłówek po dekodowaniu'
    open('dist/karta-dzien-przed-meczem.pdf', 'wb').write(_pdf)
    os.remove(_b64_path)
    print('karta PDF:', len(_pdf), 'bajtów')
