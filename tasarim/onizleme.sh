#!/usr/bin/env bash
# Onaylanmamis degisiklikleri onizleme.html'de toplar (asil siteye dokunmaz).
# Bekleyen degisiklik scriptlerini asagiya ekle: python tasarim/<konu>/<konu>.py onizleme.html
set -e
cd "$(dirname "$0")/.."
cp index.html onizleme.html
python - <<'PY'
p='onizleme.html'; s=open(p,encoding='utf-8').read()
a="    sayfa = noktalar();\n"; assert s.count(a)==1
s=s.replace(a, a+"    window.__trSayfa = sayfa;\n")   # test icin sayfa listesini disari ac
s=s.replace('<title>','<title>[ÖNİZLEME] ',1)
open(p,'w',encoding='utf-8',newline='').write(s)
PY
# --- bekleyenler ---
