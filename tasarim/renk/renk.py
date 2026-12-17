# Sitedeki mat altin yazi rengini parlak altinla degistirir.
#   python tasarim/renk/renk.py onizleme onizleme.html  -> onizlemeye CSS ile uygular
#   python tasarim/renk/renk.py uygula                   -> index.html + modulde kalici degistirir
import sys
M = 'assets/-EtV02bq244NJB6hLOLjlLZw0jzJpUma8wXnNdeh1D8.Bz9OC1Ky.mjs'
ESKI, YENI = 'rgb(172, 149, 69)', 'rgb(232, 205, 122)'
mod = sys.argv[1]
if mod == 'onizleme':
    f = sys.argv[2]; s = open(f, encoding='utf-8').read()
    css = ('<style>/* ONIZLEME: parlak yazi rengi */[style*="%s"]{--extracted-r6o4lv:%s!important;'
           '--extracted-2gxw0f:%s!important;--border-color:%s!important}</style>') % (ESKI, YENI, YENI, YENI)
    s = s.replace('</head>', css + '</head>', 1)
    open(f, 'w', encoding='utf-8', newline='').write(s); print('onizleme rengi eklendi')
elif mod == 'uygula':
    s = open('index.html', encoding='utf-8').read()
    # perde stili kendi rengini tasiyor; ona dokunma
    a = s.index('<style id="tr-perde-css">'); b = s.index('</script>', s.index('<script id="tr-perde-js">'))
    n = s[:a].count(ESKI) + s[b:].count(ESKI)
    s = s[:a].replace(ESKI, YENI) + s[a:b] + s[b:].replace(ESKI, YENI)
    open('index.html', 'w', encoding='utf-8', newline='').write(s)
    m = open(M, encoding='utf-8').read(); k = m.count(ESKI)
    open(M, 'w', encoding='utf-8', newline='').write(m.replace(ESKI, YENI))
    print('uygulandi: html', n, 'modul', k)
