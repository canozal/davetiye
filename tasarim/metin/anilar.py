# "Anilarimiz" bolumundeki "Fotograf yuklemek icin tiklayin" yerine davetkar bir aciklama.
#   python tasarim/metin/anilar.py onizleme onizleme.html
#   python tasarim/metin/anilar.py uygula
import sys, json
M = 'assets/-EtV02bq244NJB6hLOLjlLZw0jzJpUma8wXnNdeh1D8.Bz9OC1Ky.mjs'
ESKI = 'Fotoğraf yüklemek için tıklayın'
YENI = 'Fotoğraflarınızı bizimle paylaşın\nYüklemek için dokunun'
mod = sys.argv[1]
if mod == 'onizleme':
    f = sys.argv[2]; s = open(f, encoding='utf-8').read()
    js = ('<script>/* ONIZLEME: anilar yazisi */(function(){var E=%s,Y=%s;'
          'function d(n){if(n.nodeType===3){if(n.nodeValue.trim()===E)n.nodeValue=Y;return;}'
          'if(n.nodeType===1&&n.tagName!=="SCRIPT"&&n.tagName!=="STYLE")for(var c=n.firstChild;c;c=c.nextSibling)d(c);}'
          'new MutationObserver(function(ms){ms.forEach(function(m){if(m.type==="characterData")d(m.target);else m.addedNodes.forEach(d);})})'
          '.observe(document.documentElement,{subtree:true,childList:true,characterData:true});'
          'document.addEventListener("DOMContentLoaded",function(){d(document.body)});})();</script>') % (json.dumps(ESKI, ensure_ascii=False), json.dumps(YENI, ensure_ascii=False))
    i = s.index('<head>') + 6; s = s[:i] + js + s[i:]
    open(f, 'w', encoding='utf-8', newline='').write(s); print('onizleme anilar yazisi eklendi')
elif mod == 'uygula':
    h = open('index.html', encoding='utf-8').read(); m = open(M, encoding='utf-8').read()
    assert h.count('>' + ESKI + '<') == 1 and m.count('`' + ESKI + '`') >= 1  # modulde telefon gorunumu icin ikinci kopya var
    h = h.replace('>' + ESKI + '<', '>' + YENI + '<')
    m = m.replace('`' + ESKI + '`', '`' + YENI + '`')
    open('index.html', 'w', encoding='utf-8', newline='').write(h); open(M, 'w', encoding='utf-8', newline='').write(m)
    print('anilar yazisi uygulandi')
