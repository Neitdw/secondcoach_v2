import re, io
s = open('src/desktop.html', encoding='utf8').read()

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
<link rel="canonical" href="https://secondcoach.top/"/>
<meta property="og:type" content="website"/><meta property="og:locale" content="pl_PL"/>
<meta property="og:title" content="Second Coach – Twój drugi trener"/>
<meta property="og:description" content="Planowanie treningów, analiza rywala i rozwój zawodników w jednym miejscu. Umów konsultację."/>
<meta property="og:url" content="https://secondcoach.top/"/><meta property="og:image" content="https://secondcoach.top/assets/hero.jpg"/>
<meta name="twitter:card" content="summary_large_image"/>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%2315803d'/%3E%3Ctext x='16' y='22' font-size='16' font-weight='800' text-anchor='middle' fill='white' font-family='sans-serif'%3ESC%3C/text%3E%3C/svg%3E"/>
<link rel="preload" as="image" href="assets/hero.webp" fetchpriority="high"/>
<script src="config.js"></script>
<script>
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}
gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500});
try{var c=localStorage.getItem('sc_consent');if(c==='granted'){gtag('consent','update',{analytics_storage:'granted'});}}catch(e){}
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
s = s.replace('id="form-feedback"', 'id="form-feedback" role="status"')

# 5. fake contact data -> config-driven
s = re.sub(r'<div class="flex items-center gap-3 p-3 rounded-lg bg-slate-50 border border-slate-200">\s*<span class="material-symbols-outlined text-primary text-\[22px\]">call</span>.*?</div>\s*</div>', '', s, count=1, flags=re.S)
s = s.replace('Warszawa / Football Lab • Dostępność online', 'Spotkanie online, w dogodnym dla Ciebie terminie')
s = s.replace('kontakt@secondcoach.pl', 'kontakt@secondcoach.top')
s = re.sub(r'<div class="flex items-center gap-2 text-slate-800">\s*<span class="material-symbols-outlined text-\[16px\] text-primary">call</span>\s*<span>[^<]*</span>\s*</div>', '', s, count=1)
s = s.replace('Warszawa / Football Lab', 'Konsultacje online')
s = s.replace('© 2025', '© 2026')
s = s.replace('<li class="hover:text-primary transition-colors cursor-pointer">Polityka prywatności</li>', '<li><a class="hover:text-primary transition-colors" href="privacy.html">Polityka prywatności</a></li>')
s = s.replace('Wybierz fazę gry do symulacji:', 'Wybierz fazę gry do symulacji:')

# 6. CTA tracking attributes: all in-page links to #kontakt and pricing buttons
s = re.sub(r'<a ([^>]*href="#kontakt"[^>]*)>', r'<a data-cta="consultation" \1>', s)
s = s.replace('lang="pl"><head>', 'lang="pl"><head>', 1)

# 7. cookie banner + tracking, before </body>
extra = open('tracking.html', encoding='utf8').read()
s = s.replace('</body>', extra + '\n</body>')
s = s.replace('html, body { margin: 0;', 'html { scroll-behavior: smooth; } html, body { margin: 0;')

# 8. hero: mobile = text then image block; desktop = full-bleed
s = s.replace('<section class="relative w-full overflow-hidden min-h-[640px] lg:min-h-[720px] flex items-center bg-gradient-to-b',
              '<section class="relative w-full overflow-hidden lg:min-h-[720px] flex flex-col lg:flex-row lg:items-center bg-gradient-to-b',1)
s = s.replace('<div class="absolute inset-0 z-0 overflow-hidden pointer-events-none">',
              '<div class="order-2 relative h-72 sm:h-96 lg:h-auto lg:absolute lg:inset-0 z-0 overflow-hidden pointer-events-none">',1)
s = s.replace('class="w-full h-full object-cover object-center scale-100 opacity-95"', 'class="w-full h-full object-cover object-[75%_25%] lg:object-center opacity-95"',1)
s = s.replace('bg-gradient-to-r from-white via-white/80 to-transparent lg:w-3/5', 'hidden lg:block bg-gradient-to-r from-white via-white/80 to-transparent lg:w-3/5',1)
s = s.replace('<div class="relative z-10 w-full max-w-[1440px] mx-auto px-4 md:px-8 lg:px-12 py-12 md:py-16">',
              '<div class="order-1 relative z-10 w-full max-w-[1440px] mx-auto px-4 md:px-8 lg:px-12 py-10 md:py-16">',1)
# 9. icon font: no ligature-text flash / overflow before it loads
s = s.replace('</head>', """<style>.material-symbols-outlined{display:inline-block;width:1em;height:1em;overflow:hidden;visibility:hidden;white-space:nowrap}.icons-ready .material-symbols-outlined{visibility:visible}</style>
<script>(function(){var d=document.documentElement;function ok(){d.classList.add('icons-ready')}try{document.fonts.load('24px "Material Symbols Outlined"').then(function(){ok()},function(){})}catch(e){}})();</script>
</head>""",1)

s = s.replace('<div class="flex items-center gap-6 font-label-sm text-xs sm:text-sm">','<div class="flex flex-wrap items-center gap-x-6 gap-y-1 font-label-sm text-xs sm:text-sm">',1)
s = s.replace('body { overscroll-behavior: none; }','body { overscroll-behavior: none; overflow-x: clip; }',1)

import os, shutil
os.makedirs('dist', exist_ok=True)
open('dist/index.html', 'w', encoding='utf8').write(s)
shutil.copytree('public', 'dist', dirs_exist_ok=True)
print('ok', len(s))
