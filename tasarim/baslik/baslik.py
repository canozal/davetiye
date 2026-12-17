# iPhone Safari'de ilk ekrandaki "Can ile Cansu" basliginda yalnizca "Can" gorunuyordu.
# Uc satirin ucunde de Framer'in harf harf bulaniktan netlesme efekti var; "ile" ve "Cansu"
# satirlari farkli bir efekt ayariyla (repeat:false, startDelay:0) calisiyor ve iPhone'da
# harfler hic gorunur olmuyor (saydam ve bulanik kaliyor). Efekt calistigi yerde degisen bir
# sey olmasin diye efekte dokunmuyoruz; perde acildiktan 2.5 sn sonra (ya da sayfa
# yuklendikten 6 sn sonra) basligin harflerini her durumda gorunur yapiyoruz.
#   python tasarim/baslik/baslik.py index.html
import sys
f = sys.argv[1]; s = open(f, encoding='utf-8').read()
if 'tr-baslik-css' in s: sys.exit('zaten uygulanmis')
SEC = ['[data-framer-name="Abhishek"]', '[data-framer-name="weds"]', '[data-framer-name="Kanika"]']
css = ','.join('html.tr-baslik-goster ' + x + ' ' + y for x in SEC for y in ('span', 'p'))
BLOK = ('<style id="tr-baslik-css">' + css + '{opacity:1!important;filter:none!important;transform:none!important;'
        'transition:opacity .8s ease,filter .8s ease,transform .8s ease!important}</style>'
        '<script id="tr-baslik-js">(function(){var h=document.documentElement,t0=Date.now(),acik=0;'
        'var z=setInterval(function(){var perde=document.getElementById("tr-perde");'
        'if(!acik&&(h.classList.contains("tr-acildi")||!perde))acik=Date.now();'
        'if((acik&&Date.now()-acik>2500)||Date.now()-t0>6000&&!perde){h.classList.add("tr-baslik-goster");clearInterval(z);}},250);})();</script>')
assert s.count('</head>') == 1
s = s.replace('</head>', BLOK + '</head>', 1)
open(f, 'w', encoding='utf-8', newline='').write(s); print('baslik guvencesi eklendi:', f)
