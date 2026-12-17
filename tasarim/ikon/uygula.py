# Yeni buton ikonlarini siteye yerlestirir (index.html + modul).
#   Location icon  FMx33N0QNZEN9o98413jFSazlw.png -> assets/ikon-konum.png
#   Instagram Icon gdmN2dDmg0szS1jwXPJFJZ0xsIE.png -> assets/ikon-anilar.png
import re
M = 'assets/-EtV02bq244NJB6hLOLjlLZw0jzJpUma8wXnNdeh1D8.Bz9OC1Ky.mjs'
ESLE = [('FMx33N0QNZEN9o98413jFSazlw', './assets/ikon-konum.png'),
        ('gdmN2dDmg0szS1jwXPJFJZ0xsIE', './assets/ikon-anilar.png')]
for f in ['index.html', M]:
    s = open(f, encoding='utf-8').read(); n = 0
    for ad, yeni in ESLE:
        desen = r'(?:https://framerusercontent\.com/images/|\./assets/)' + ad + r'\.png(?:\?width=\d+(?:&amp;|&)height=\d+)?'
        s, k = re.subn(desen, yeni, s); n += k
        assert ad not in s, (f, ad)
    open(f, 'w', encoding='utf-8', newline='').write(s); print(f, n, 'baglanti degisti')
