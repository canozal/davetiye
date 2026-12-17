# Galeri fotograflari ekranda ~247x314 px gorunuyor ama telefon her seferinde 1080 px'lik
# tam boy dosyayi kucultuyordu (slayt kayarken tarayici hizli/kalitesiz kucultme yapiyor,
# durunca netlestiriyor). Ekran boyuna uygun 600/800 px surumleri uretilir ve tarayiciya
# fotografin gercek ekran genisligi (sizes=260px) soylenir.
#   python tasarim/galeri/galeri.py uret
#   python tasarim/galeri/galeri.py onizleme onizleme.html
#   python tasarim/galeri/galeri.py uygula
import sys, re
from PIL import Image
M = 'assets/-EtV02bq244NJB6hLOLjlLZw0jzJpUma8wXnNdeh1D8.Bz9OC1Ky.mjs'
N = [1, 2, 3, 4]; ENLER = [600, 800]
def srcset(n): return ','.join('./assets/galeri-%d-%d.jpg %dw' % (n, w, w) for w in ENLER) + ',./assets/galeri-%d.jpg 1080w' % n
mod = sys.argv[1]
if mod in ('uret', 'onizleme', 'uygula'):
    for n in N:
        im = Image.open('assets/galeri-%d.jpg' % n).convert('RGB')
        for w in ENLER:
            h = round(im.height * w / im.width)
            im.resize((w, h), Image.LANCZOS).save('assets/galeri-%d-%d.jpg' % (n, w), quality=86, optimize=True, progressive=False)
if mod == 'onizleme':
    f = sys.argv[2]; s = open(f, encoding='utf-8').read()
    js = ('<script>/* ONIZLEME: galeri boyutlari */setInterval(function(){document.querySelectorAll(\'img[src*="assets/galeri-"]\').forEach(function(im){'
          'var m=(im.getAttribute("src")||"").match(/galeri-(\\d)\\.jpg/);if(!m||im.dataset.trG)return;im.dataset.trG=1;'
          'im.sizes="260px";im.srcset="./assets/galeri-"+m[1]+"-600.jpg 600w,./assets/galeri-"+m[1]+"-800.jpg 800w,./assets/galeri-"+m[1]+".jpg 1080w";});},400);</script>')
    s = s.replace('</head>', js + '</head>', 1)
    open(f, 'w', encoding='utf-8', newline='').write(s); print('onizleme galeri eklendi')
elif mod == 'uygula':
    h = open('index.html', encoding='utf-8').read(); m = open(M, encoding='utf-8').read()
    for n in N:
        eski = './assets/galeri-%d.jpg 819w,./assets/galeri-%d.jpg 1080w' % (n, n)
        assert eski in h and eski in m, n
        # html: img etiketlerinde sizes + srcset
        h = re.sub(r'sizes="[^"]*"( srcset=")' + re.escape(eski), r'sizes="260px"\g<1>' + srcset(n), h)
        h = h.replace(eski, srcset(n))
        m = m.replace('sizes:`540px`,src:`./assets/galeri-%d.jpg`,srcSet:`%s`' % (n, eski),
                      'sizes:`260px`,src:`./assets/galeri-%d.jpg`,srcSet:`%s`' % (n, srcset(n)))
        m = m.replace(eski, srcset(n))
    open('index.html', 'w', encoding='utf-8', newline='').write(h); open(M, 'w', encoding='utf-8', newline='').write(m)
    print('galeri uygulandi')
