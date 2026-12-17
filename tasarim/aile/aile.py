# Aile/davet bolumunun yazilarini degistirir.
#   python tasarim/aile/aile.py onizleme onizleme.html   -> sadece onizleme sayfasina metin degistirici betik ekler
#   python tasarim/aile/aile.py uygula                    -> index.html + modulu kalici olarak degistirir
import sys

M = 'assets/-EtV02bq244NJB6hLOLjlLZw0jzJpUma8wXnNdeh1D8.Bz9OC1Ky.mjs'
# (eski metin, yeni metin, moduldeki ornek ozelligi)
YAZILAR = [
    ('Şahin Ailesi', 'Özel &amp; Şahin Aileleri', 'Özel & Şahin Aileleri', 'z8Etn2ctK'),
    ('Sizi aramızda görmekten onur duyarız ', 'Bu en mutlu günümüzde', 'Bu en mutlu günümüzde', 'vHsJLcDe4'),
    ('Oğullarının düğün töreninde', 'aramızda olmanız dileğiyle...', 'aramızda olmanız dileğiyle...', 'BshHh42hy'),
    ('Kızları', '14.08.2027 Cumartesi', '14.08.2027 Cumartesi', 'gYtHAhAat'),
    ('Özel Ailesi', 'Saat 19.00', 'Saat 19.00', 'M0b6PSgQY'),
]

mod = sys.argv[1]
if mod == 'onizleme':
    dosya = sys.argv[2]
    s = open(dosya, encoding='utf-8').read()
    import json
    harita = {eski.strip(): duz for eski, _, duz, _ in YAZILAR}
    js = ('<script>/* ONIZLEME: aile bolumu yazilari */(function(){var H=%s;'
          'function d(n){if(n.nodeType===3){var t=n.nodeValue.trim();if(H.hasOwnProperty(t))n.nodeValue=H[t];return;}'
          'if(n.nodeType===1&&n.tagName!=="SCRIPT"&&n.tagName!=="STYLE")for(var c=n.firstChild;c;c=c.nextSibling)d(c);}'
          'new MutationObserver(function(ms){ms.forEach(function(m){if(m.type==="characterData")d(m.target);else m.addedNodes.forEach(d);})})'
          '.observe(document.documentElement,{subtree:true,childList:true,characterData:true});'
          'document.addEventListener("DOMContentLoaded",function(){d(document.body)});})();</script>') % json.dumps(harita, ensure_ascii=False)
    i = s.index('<head>') + 6
    s = s[:i] + js + s[i:]
    open(dosya, 'w', encoding='utf-8', newline='').write(s)
    print('onizleme yazilari eklendi')
elif mod == 'uygula':
    h = open('index.html', encoding='utf-8').read()
    m = open(M, encoding='utf-8').read()
    for eski, yeni_html, yeni_duz, ozellik in YAZILAR:
        a = '<p class="framer-text"'
        # index.html: statik <p> icerigi (stil ozellikleri arada olabilir)
        n = h.count('>' + eski + '</p>')
        assert n == 1, (eski, n)
        h = h.replace('>' + eski + '</p>', '>' + yeni_html + '</p>')
        # modul: yalnizca sayfadaki ornek ozelligi (bilesenin varsayilanlari degil)
        hedef = ozellik + ':`' + eski + '`'
        assert m.count(hedef) == 1, (hedef, m.count(hedef))
        m = m.replace(hedef, ozellik + ':`' + yeni_duz + '`')
    open('index.html', 'w', encoding='utf-8', newline='').write(h)
    open(M, 'w', encoding='utf-8', newline='').write(m)
    print('uygulandi')
