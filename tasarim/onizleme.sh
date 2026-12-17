#!/usr/bin/env bash
# Onaylanmamis tum degisiklikleri onizleme.html'de toplar (asil siteye dokunmaz).
set -e
cd "$(dirname "$0")/.."
python tasarim/perde/perde.py index.html onizleme.html
python tasarim/aile/aile.py onizleme onizleme.html
python tasarim/renk/renk.py onizleme onizleme.html
python tasarim/program/program.py onizleme onizleme.html
python tasarim/yazi/yazi.py onizleme onizleme.html
python tasarim/metin/metin.py onizleme onizleme.html
python tasarim/sayac/sayac.py onizleme onizleme.html
python tasarim/muzik/muzik.py onizleme.html
python tasarim/hero/hero.py onizleme.html
python tasarim/galeri/galeri.py onizleme onizleme.html
# onizlemede test icin sayfa listesini disari ac
python - <<'PY'
p='onizleme.html'; s=open(p,encoding='utf-8').read()
a="    sayfa = noktalar();\n"
assert s.count(a)==1
s=s.replace(a, a+"    window.__trSayfa = sayfa;\n")
open(p,'w',encoding='utf-8',newline='').write(s)
PY
# onizlemede perde her zaman dokunusu beklesin
python - <<'PY'
p='onizleme.html'; s=open(p,encoding='utf-8').read()
old='  function muzikCal() {\n'
s=s.replace(old,"  var __onizlemeIlk = true;\n  function muzikCal() {\n    if (__onizlemeIlk) { __onizlemeIlk = false; var e = new Error('onizleme'); e.name = 'NotAllowedError'; return Promise.reject(e); }\n",1)
open(p,'w',encoding='utf-8',newline='').write(s)
PY
