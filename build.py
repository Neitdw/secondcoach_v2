"""Buduje dist/ z public/ (konfiguracja, formularz PHP, prywatność) i src/ (strona).
Dopisuje hash do CSS i JS, żeby przeglądarki po zmianie pobrały nowe pliki."""
import hashlib, re, shutil
from pathlib import Path

DIST = Path('dist')
shutil.copytree('public', DIST, dirs_exist_ok=True)
shutil.copytree('src', DIST, dirs_exist_ok=True, ignore=shutil.ignore_patterns('.DS_Store'))

page = DIST / 'index.html'
html = page.read_text(encoding='utf8')
for name in ('styles.css', 'main.js', 'pomiar.js', 'config.js'):
    digest = hashlib.md5((DIST / name).read_bytes()).hexdigest()[:10]
    html, n = re.subn(r'(href|src)="%s"' % re.escape(name), r'\1="%s?v=%s"' % (name, digest), html)
    assert n == 1, name
page.write_text(html, encoding='utf8')
print('dist/ gotowe')
