#!/usr/bin/env bash
# Onaylanmamis degisiklikleri onizleme.html'de toplar (asil siteye dokunmaz).
# (Onceki turun scriptleri 2026-12-17'de index.html'e uygulandi; bu liste yalnizca bekleyenler.)
set -e
cd "$(dirname "$0")/.."
cp index.html onizleme.html
python tasarim/metin/anilar.py onizleme onizleme.html
python tasarim/ikon/don.py onizleme.html
python - <<'PY'
p='onizleme.html'; s=open(p,encoding='utf-8').read()
# test icin sayfa listesini disari ac
a="    sayfa = noktalar();\n"; assert s.count(a)==1
s=s.replace(a, a+"    window.__trSayfa = sayfa;\n")
s=s.replace('<title>','<title>[ÖNİZLEME] ',1)
# yeni buton ikonlari
js=('<script>/* ONIZLEME: yeni buton ikonlari */setInterval(function(){'
    '[["Location icon","./assets/ikon-konum.png"],["Instagram Icon","./assets/ikon-anilar.png"]].forEach(function(a){'
    'document.querySelectorAll(\'[data-framer-name="\'+a[0]+\'"] img\').forEach(function(im){if(im.getAttribute("src")!==a[1]){im.removeAttribute("srcset");im.setAttribute("src",a[1]);}});});},300);</script>')
s=s.replace('</head>',js+'</head>',1)
open(p,'w',encoding='utf-8',newline='').write(s)
PY
