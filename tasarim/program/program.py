# Duğun Programı kartlarindaki sablon bilgilerini gecici gercek bilgilerle degistirir.
#   python tasarim/program/program.py onizleme onizleme.html
#   python tasarim/program/program.py uygula
import sys, json
M = 'assets/-EtV02bq244NJB6hLOLjlLZw0jzJpUma8wXnNdeh1D8.Bz9OC1Ky.mjs'
TARIH = '14 Ağustos 2027, Cumartesi'
YAZILAR = [
    ('Villa Bella Rose, Como, İtalya', 'Çankaya, Ankara'),
    ('8 Mart 2026, Cuma', TARIH), ('9 Mart 2026, Cuma', TARIH),
    ('10 Mart 2026, Cuma', TARIH), ('11 Mart 2026, Cuma', TARIH),
    ("18.00'den itibaren", "19.00'dan itibaren"),
    # Cormorant Upright 'â'nin sapkasini 'h'nin ustune kaydiriyor
    ('Nikâh Töreni', 'Nikah Töreni'),
]
# Kartlardaki tarih / yer / saat / Yol tarifi yazilari 14px'ti, telefonda cok kucuk kaliyordu
CSS = ('<style id="tr-program-css">.framer-t9x8jy p.framer-text,.framer-1omarjm p.framer-text,.framer-1s5joo0 p.framer-text,'
       '.framer-t9x8jy a,.framer-1omarjm a,.framer-1s5joo0 a{--framer-font-size:17px!important;font-size:17px!important;'
       '--framer-line-height:1.4!important}</style>')
mod = sys.argv[1]
if mod == 'onizleme':
    f = sys.argv[2]; s = open(f, encoding='utf-8').read()
    js = ('<script>/* ONIZLEME: program kartlari */(function(){var H=%s;'
          'function d(n){if(n.nodeType===3){var t=n.nodeValue.trim();if(H.hasOwnProperty(t))n.nodeValue=H[t];return;}'
          'if(n.nodeType===1&&n.tagName!=="SCRIPT"&&n.tagName!=="STYLE")for(var c=n.firstChild;c;c=c.nextSibling)d(c);}'
          'new MutationObserver(function(ms){ms.forEach(function(m){if(m.type==="characterData")d(m.target);else m.addedNodes.forEach(d);})})'
          '.observe(document.documentElement,{subtree:true,childList:true,characterData:true});'
          'document.addEventListener("DOMContentLoaded",function(){d(document.body)});})();</script>') % json.dumps(dict(YAZILAR), ensure_ascii=False)
    i = s.index('<head>') + 6; s = s[:i] + js + s[i:]
    s = s.replace('</head>', CSS + '</head>', 1)
    open(f, 'w', encoding='utf-8', newline='').write(s); print('onizleme program kartlari eklendi')
elif mod == 'uygula':
    for f in ['index.html', M]:
        s = open(f, encoding='utf-8').read(); n = 0
        for a, b in YAZILAR:
            n += s.count(a); s = s.replace(a, b)
        if f == 'index.html' and 'tr-program-css' not in s: s = s.replace('</head>', CSS + '</head>', 1)
        open(f, 'w', encoding='utf-8', newline='').write(s); print(f, n, 'degisiklik')
