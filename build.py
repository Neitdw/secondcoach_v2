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

import os, shutil
os.makedirs('dist', exist_ok=True)
open('dist/index.html', 'w', encoding='utf8').write(s)
shutil.copytree('public', 'dist', dirs_exist_ok=True)
print('ok', len(s))
