# Carklardaki 6 yuvarlak resmi madalyon-*.png gorselleriyle yeniden olusturur.
# Taban: tasarim/yedek/<cark>.webp (eski cark; zemin, kenar ve golgeler korunur)
# Kullanim: python tasarim/cark/cark.py
import math
from PIL import Image, ImageDraw, ImageFilter
import numpy as np

KOK = __file__.replace('\\', '/').rsplit('/tasarim/', 1)[0]
CARKLAR = [('yol-tarifi-carki.webp', 'madalyon-konum-1.png', 'madalyon-konum-2.png'),
           ('paylas-carki.webp', 'madalyon-paylas-2.png', 'madalyon-paylas-1.png')]  # paylasta delikte 2 dursun
W = 2167; MERKEZ = W / 2; HALKA = 333; R = 168; SS = 4  # SS: kenar yumusatma icin buyuk cizim

def madalyon(yol):
    im = Image.open(yol).convert('RGB')
    s = im.width
    # yuzler buyuk gorunsun: merkezin biraz ustunden %92'lik kare
    k = int(s * 0.92); x0 = (s - k) // 2; y0 = int((s - k) * 0.35)
    im = im.crop((x0, y0, x0 + k, y0 + k))
    D = 2 * R * SS
    im = im.resize((D, D), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    yy, xx = np.mgrid[0:D, 0:D]
    r = np.hypot(xx - D / 2 + .5, yy - D / 2 + .5) / (D / 2)
    # eskisindeki gibi kenara dogru hafif koyulasma
    kat = np.clip(1 - np.clip((r - 0.80) / 0.20, 0, 1) ** 2 * 0.45, 0, 1)
    a *= kat[..., None]
    # koyu ince kenar (~4 px)
    kenar = (r > 1 - 4.5 / R) & (r <= 1)
    a[kenar] = (25, 31, 38)
    alfa = (r <= 1).astype(np.uint8) * 255
    out = Image.fromarray(np.dstack([a.clip(0, 255).astype(np.uint8), alfa]), 'RGBA')
    return out

for cark, m1, m2 in CARKLAR:
    taban = Image.open(f'{KOK}/tasarim/yedek/{cark}').convert('RGBA')
    md = [madalyon(f'{KOK}/assets/{m1}'), madalyon(f'{KOK}/assets/{m2}')]
    for i in range(6):
        aci = 60 * i  # saat yonunde, ustten; resim 1 ustte (dinlenme konumunda delikte)
        m = md[i % 2].rotate(-aci, resample=Image.BICUBIC, expand=False)
        m = m.resize((2 * R, 2 * R), Image.LANCZOS)
        cx = MERKEZ + HALKA * math.sin(math.radians(aci))
        cy = MERKEZ - HALKA * math.cos(math.radians(aci))
        taban.alpha_composite(m, (round(cx - R), round(cy - R)))
    taban.save(f'{KOK}/assets/{cark}', 'WEBP', quality=88, method=6)
    print('yazildi', cark)
