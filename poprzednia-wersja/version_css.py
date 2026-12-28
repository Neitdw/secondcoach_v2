"""Dopisuje hash do linku style.css, zeby przegladarki po zmianie CSS pobraly nowa wersje."""
import hashlib, re
css = open('dist/assets/style.css','rb').read()
h = hashlib.md5(css).hexdigest()[:10]
p = 'dist/index.html'
s = open(p, encoding='utf8').read()
s, n = re.subn(r'assets/style\.css(\?v=[0-9a-f]+)?', 'assets/style.css?v=' + h, s)
assert n >= 1
open(p, 'w', encoding='utf8').write(s)
print('style.css?v=' + h)
