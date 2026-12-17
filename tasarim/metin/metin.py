# Baslik metinleri: Anilarimiz, Cansu & Can, tek satir Yol tarifi, TANISIN yerine EVLENIYORUZ; foto ve harita linki.
#   python tasarim/metin/metin.py onizleme onizleme.html
#   python tasarim/metin/metin.py uygula
import sys, json
M = 'assets/-EtV02bq244NJB6hLOLjlLZw0jzJpUma8wXnNdeh1D8.Bz9OC1Ky.mjs'
# Gecici: gercek Drive klasoru linki gelince burayi degistir (index.html'de FOTO_YUKLEME_LINKI)
FOTO_LINKI = 'https://drive.google.com/'
# Gecici: mekan belli olunca degisecek (Yol tarifi > Haritayi acmak icin tiklayin)
HARITA_LINKI = 'https://www.google.com/maps/search/?api=1&query=%C3%87ankaya%2C%20Ankara'
# (ekrandaki metin, yeni metin, index.html kalibi, modul kalibi)
YAZILAR = [
    ('Anları Paylaşın', 'Anılarımız', '>Anları Paylaşın<', 'children:`Anları Paylaşın`'),
    # baslik kutusu telefonda da 479px sabit ve satiri kendisi bolmuyor: eski gibi iki satir
    ('Gelin & Damat', 'Cansu &\nCan', '>Gelin &amp; Damat<', 'children:`Gelin & Damat`'),
    ('TANIŞIN', 'EVLENİYORUZ', '>TANIŞIN<', 'children:`TANIŞIN`'),
    ('Yol', 'Yol tarifi', '>Yol<', 'children:`Yol`'),
    ('tarifi', '', '>tarifi<', 'children:`tarifi`'),
]
mod = sys.argv[1]
if mod == 'onizleme':
    f = sys.argv[2]; s = open(f, encoding='utf-8').read()
    harita = {a: b for a, b, _, _ in YAZILAR}
    js = ('<script>/* ONIZLEME: baslik metinleri */(function(){var H=%s;'
          'function d(n){if(n.nodeType===3){var t=n.nodeValue.trim();if(t&&H.hasOwnProperty(t))n.nodeValue=H[t];return;}'
          'if(n.nodeType===1&&n.tagName!=="SCRIPT"&&n.tagName!=="STYLE")for(var c=n.firstChild;c;c=c.nextSibling)d(c);}'
          'new MutationObserver(function(ms){ms.forEach(function(m){if(m.type==="characterData")d(m.target);else m.addedNodes.forEach(d);})})'
          '.observe(document.documentElement,{subtree:true,childList:true,characterData:true});'
          'document.addEventListener("DOMContentLoaded",function(){d(document.body)});})();</script>') % json.dumps(harita, ensure_ascii=False)
    js += ('<script>/* ONIZLEME: harita linki */setInterval(function(){var a=document.querySelector(\'[data-framer-name="Location icon"]\');'
           'if(a&&a.getAttribute("href")!==%s){a.setAttribute("href",%s);}},500);</script>') % (json.dumps(HARITA_LINKI), json.dumps(HARITA_LINKI))
    i = s.index('<head>') + 6; s = s[:i] + js + s[i:]
    assert s.count("var FOTO_YUKLEME_LINKI = '';") == 1
    s = s.replace("var FOTO_YUKLEME_LINKI = '';", "var FOTO_YUKLEME_LINKI = '%s';" % FOTO_LINKI)
    open(f, 'w', encoding='utf-8', newline='').write(s); print('onizleme baslik metinleri eklendi')
elif mod == 'uygula':
    h = open('index.html', encoding='utf-8').read(); m = open(M, encoding='utf-8').read()
    for _, yeni, hk, mk in YAZILAR:
        assert h.count(hk) == 1, (hk, h.count(hk)); assert m.count(mk) >= 1, mk
        h = h.replace(hk, '>' + yeni.replace('&', '&amp;') + '<')
        m = m.replace(mk, 'children:`' + yeni + '`')
    assert h.count('href="https://missingpiecedesign.com/"') == 1 and m.count('Q8mzaMJPJ:`missingpiecedesign.com`') == 1
    h = h.replace('href="https://missingpiecedesign.com/"', 'href="' + HARITA_LINKI.replace('&', '&amp;') + '"')
    m = m.replace('Q8mzaMJPJ:`missingpiecedesign.com`', 'Q8mzaMJPJ:`' + HARITA_LINKI + '`')
    h = h.replace("var FOTO_YUKLEME_LINKI = '';", "var FOTO_YUKLEME_LINKI = '%s';" % FOTO_LINKI)
    open('index.html', 'w', encoding='utf-8', newline='').write(h); open(M, 'w', encoding='utf-8', newline='').write(m)
    print('uygulandi')
