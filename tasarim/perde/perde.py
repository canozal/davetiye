# Acilis perdesini susler. Kullanim:
#   python tasarim/perde/perde.py index.html onizleme.html   (onizleme)
#   python tasarim/perde/perde.py index.html index.html      (uygula)
import math, random, re, sys

src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
if 'tr-kanat' in s:
    sys.exit('Bu dosyada perde zaten suslu.')

# ---------- mum muhur kenari (duzensiz damla) ----------
random.seed(4)
pts = []
for i in range(28):
    t = i / 28 * 2 * math.pi
    r = 54 + 3.2 * math.sin(t * 5 + 1) + random.uniform(-2.2, 2.2)
    pts.append((60 + r * math.cos(t), 60 + r * math.sin(t)))
def cr(p):
    n = len(p); d = 'M%.1f %.1f' % p[0]
    for i in range(n):
        p0, p1, p2, p3 = p[i - 1], p[i], p[(i + 1) % n], p[(i + 2) % n]
        d += ' C%.1f %.1f %.1f %.1f %.1f %.1f' % (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6,
                                                  p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1])
    return d + 'Z'
MUHUR_KENAR = cr(pts)

KOSE = ('<svg class="tr-kose" viewBox="0 0 90 90" aria-hidden="true">'
        '<path d="M8 1l7 7-7 7-7-7z" fill="currentColor"/>'
        '<path d="M18 8C34 8 42 1 53 7C61 12 56 22 48 19C42 16 46 9 52 11M8 18C8 34 1 42 7 53C12 61 22 56 19 48C16 42 9 46 11 52" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/>'
        '<path d="M15 15C26 18 33 26 34 36C24 34 17 26 15 15Z" fill="currentColor" opacity=".85"/>'
        '<path d="M53 7Q68 11 88 8M7 53Q11 68 8 88" fill="none" stroke="currentColor" stroke-width="1" stroke-linecap="round"/>'
        '<circle cx="24" cy="38" r="1.8" fill="currentColor"/><circle cx="38" cy="24" r="1.8" fill="currentColor"/>'
        '</svg>')

ORTA = ('<svg class="tr-orta %s" viewBox="0 0 160 40" aria-hidden="true">'
        '<path d="M80 6C70 20 52 24 40 16C30 9 38 0 46 6C52 11 46 18 40 16" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/>'
        '<path d="M80 6C90 20 108 24 120 16C130 9 122 0 114 6C108 11 114 18 120 16" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/>'
        '<path d="M2 3H36M124 3H158" stroke="currentColor" stroke-width="1"/>'
        '<path d="M80 12l7 9-7 9-7-9z" fill="currentColor"/><circle cx="80" cy="36" r="2" fill="currentColor"/>'
        '</svg>')

def ayrac(cls):
    return ('<svg class="tr-ayrac %s" viewBox="0 0 220 24" aria-hidden="true">' % cls +
            '<path d="M4 12H82M138 12H216" stroke="currentColor" stroke-width="1"/>'
            '<path d="M82 12C90 12 92 4 99 6C104 8 101 14 97 12M138 12C130 12 128 20 121 18C116 16 119 10 123 12" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round"/>'
            '<path d="M110 3l8 9-8 9-8-9z" fill="currentColor"/>'
            '<circle cx="4" cy="12" r="2" fill="currentColor"/><circle cx="216" cy="12" r="2" fill="currentColor"/>'
            '</svg>')

MUHUR = ('<svg class="tr-muhur" viewBox="0 0 120 120" aria-hidden="true">'
         '<defs><radialGradient id="trMum" cx="40%" cy="35%" r="70%">'
         '<stop offset="0" stop-color="#8f2329"/><stop offset=".55" stop-color="#641419"/><stop offset="1" stop-color="#3b080c"/></radialGradient>'
         '<linearGradient id="trAltin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6e4a2"/><stop offset=".5" stop-color="#c9a24c"/><stop offset="1" stop-color="#8e6d22"/></linearGradient></defs>'
         '<path d="' + MUHUR_KENAR + '" fill="url(#trMum)"/>'
         '<circle cx="60" cy="60" r="38" fill="none" stroke="#2a0507" stroke-width="3" opacity=".6"/>'
         '<circle cx="60" cy="60" r="36" fill="none" stroke="#b4474b" stroke-width="1" opacity=".3"/>'
         '<circle cx="60" cy="60" r="31" fill="none" stroke="url(#trAltin)" stroke-width="1.4" stroke-dasharray="2 3"/>'
         '<text x="60" y="70" text-anchor="middle" font-size="30" fill="#1e0305" opacity=".7" transform="translate(1 1.5)">C&amp;C</text>'
         '<text x="60" y="70" text-anchor="middle" font-size="30" fill="url(#trAltin)">C&amp;C</text>'
         '<ellipse cx="44" cy="36" rx="14" ry="7" fill="#fff" opacity=".09" transform="rotate(-30 44 36)"/>'
         '</svg>')

YILDIZLAR = ''.join('<i class="tr-yildiz" style="left:%d%%;top:%d%%;--g:%.1fs;--b:%dpx"></i>' % v for v in [
    (14, 16, 0.0, 16), (80, 12, 1.1, 20), (88, 34, 2.3, 12), (10, 44, 0.7, 13), (18, 76, 1.8, 17), (84, 68, 0.4, 15),
    (70, 88, 2.8, 12), (30, 90, 1.4, 13), (36, 10, 3.1, 11), (66, 22, 2.0, 10), (24, 28, 0.9, 9), (78, 50, 3.4, 9),
    (52, 94, 2.5, 9), (92, 84, 1.6, 10), (6, 60, 3.0, 8)])

MARKUP = ('<div id="tr-perde" aria-hidden="true">'
          '<div class="tr-kanat tr-sol"><i></i></div><div class="tr-kanat tr-sag"><i></i></div>'
          '<div class="tr-icerik">' + YILDIZLAR +
          '<div class="tr-cerceve">' + KOSE * 4 + ORTA % 'tr-orta-ust' + ORTA % 'tr-orta-alt' + '</div>'
          '<div class="tr-ust">düğünümüze davetlisiniz</div>' + ayrac('tr-ayrac-ust') +
          '<div class="tr-ad">Can</div><div class="tr-ve">&amp;</div><div class="tr-ad">Cansu</div>' + ayrac('tr-ayrac-alt') +
          '<div class="tr-tarih">14 · 08 · 2027</div>' + MUHUR +
          '<div class="tr-cizgi"></div><div class="tr-dokun-yazi">Davetiyeyi açmak için dokunun</div>'
          '</div></div>')

CSS = r'''
/* ---- Suslu perde (tasarim/perde/perde.py) ----
   Zemin iki kanattan olusur; dokununca icerik soner, muhur kirilir,
   kanatlar ortadan iki yana acilir. Alttaki hero ayni yildizli maviyle
   basladigi icin acilis dikis vermez. */
html.tr-perde #tr-perde { background: transparent; transition: visibility 0s linear 1.5s; }
html.tr-perde.tr-acildi #tr-perde { opacity: 1; }
#tr-perde .tr-kanat { position: absolute; top: 0; bottom: 0; width: 50.5%; overflow: hidden;
  transition: transform 1.15s cubic-bezier(.7,0,.2,1) .25s; }
#tr-perde .tr-sol { left: 0; } #tr-perde .tr-sag { right: 0; }
#tr-perde .tr-kanat i { position: absolute; top: 0; bottom: 0; width: 198%;
  background: radial-gradient(ellipse 70% 55% at 50% 45%, rgba(214,180,90,.16), rgba(214,180,90,0) 70%),
              radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(3,22,34,.55) 100%),
              url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='260' height='260'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.75' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='.32'/%3E%3C/svg%3E"),
              url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='700' height='700'%3E%3Cfilter id='m'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.006' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .6 -.22'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23m)' opacity='.35'/%3E%3C/svg%3E"),
              rgb(17, 73, 98); }
#tr-perde .tr-sol i { left: 0; } #tr-perde .tr-sag i { right: 0; }
html.tr-perde.tr-acildi #tr-perde .tr-sol { transform: translateX(-102%); }
html.tr-perde.tr-acildi #tr-perde .tr-sag { transform: translateX(102%); }
html.tr-perde.tr-acildi #tr-perde .tr-kanat { box-shadow: 0 0 40px rgba(0,0,0,.45); }
/* eski kural (acilinca butun cocuklar soner) kanatlari etkilemesin */
html.tr-perde.tr-acildi #tr-perde > .tr-kanat { opacity: 1 !important; transition: transform 1.15s cubic-bezier(.7,0,.2,1) .25s; }
html.tr-perde.tr-acildi #tr-perde > .tr-icerik { transition: opacity .3s ease, transform .5s ease; }

#tr-perde .tr-icerik { position: relative; z-index: 1; width: 100%; max-width: 460px; height: 100%;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  transition: opacity .35s ease, transform .5s ease; }
html.tr-perde.tr-acildi #tr-perde .tr-icerik { opacity: 0; transform: scale(1.04); }

#tr-perde .tr-cerceve { position: absolute; inset: 16px; border: 1px solid rgba(214,180,90,.55);
  outline: 1px solid rgba(214,180,90,.25); outline-offset: -7px; pointer-events: none; color: rgb(207, 174, 86); }
#tr-perde .tr-kose { position: absolute; width: 92px; height: 92px; }
#tr-perde .tr-orta { position: absolute; left: 50%; width: 150px; height: 38px; margin-left: -75px; }
#tr-perde .tr-orta-ust { top: -4px; } #tr-perde .tr-orta-alt { bottom: -4px; transform: scaleY(-1); }
#tr-perde .tr-kose:nth-child(1) { top: -1px; left: -1px; }
#tr-perde .tr-kose:nth-child(2) { top: -1px; right: -1px; transform: scaleX(-1); }
#tr-perde .tr-kose:nth-child(3) { bottom: -1px; left: -1px; transform: scaleY(-1); }
#tr-perde .tr-kose:nth-child(4) { bottom: -1px; right: -1px; transform: scale(-1); }

#tr-perde .tr-ust, #tr-perde .tr-tarih, #tr-perde .tr-dokun-yazi { font-family: "Inter", system-ui, -apple-system, "Segoe UI", sans-serif; font-weight: 400; }
#tr-perde .tr-ust { font-size: 12px; letter-spacing: .32em; text-transform: uppercase; color: rgba(232,214,150,.85);
  margin-bottom: 10px; padding-left: .32em; }
#tr-perde .tr-ayrac { width: 190px; height: 22px; color: rgb(207, 174, 86); }
#tr-perde .tr-ayrac-ust { margin-bottom: 18px; }
#tr-perde .tr-ayrac-alt { margin-top: 16px; transform: scaleY(-1); }
#tr-perde .tr-ad { font-size: 64px; }
#tr-perde .tr-ve { font-size: 36px; }
#tr-perde .tr-ad, #tr-perde .tr-ve {
  background: linear-gradient(100deg, #a8843a 0%, #d9bb66 30%, #fff1bf 45%, #d9bb66 60%, #a8843a 100%);
  background-size: 260% 100%; -webkit-background-clip: text; background-clip: text; color: transparent;
  filter: drop-shadow(0 2px 6px rgba(0,0,0,.35));
  animation: tr-parilti 5s ease-in-out infinite; }
#tr-perde .tr-tarih { margin-top: 14px; font-size: 17px; letter-spacing: .24em; color: rgba(232,214,150,.92); }
#tr-perde .tr-muhur { width: 104px; height: 104px; margin-top: 30px; font-family: inherit;
  filter: drop-shadow(0 6px 10px rgba(0,0,0,.45)) drop-shadow(0 0 18px rgba(226,196,112,.25)); transition: transform .45s cubic-bezier(.3,1.6,.5,1), opacity .4s ease; }
html.tr-dokun #tr-perde .tr-muhur { animation: tr-muhur-nabiz 2.4s ease-in-out infinite; }
html.tr-perde.tr-acildi #tr-perde .tr-muhur { animation: none; transform: scale(1.25) rotate(-8deg); opacity: 0; }
#tr-perde .tr-cizgi { margin-top: 22px; }
#tr-perde .tr-dokun-yazi { margin-top: 16px; font-size: 15px; letter-spacing: .02em; }

#tr-perde .tr-yildiz { position: absolute; width: var(--b); height: var(--b); background: radial-gradient(circle, #fff6d0 0 18%, rgb(226, 196, 112) 40%);
  clip-path: polygon(50% 0, 61% 39%, 100% 50%, 61% 61%, 50% 100%, 39% 61%, 0 50%, 39% 39%);
  animation: tr-isilti 3.6s ease-in-out var(--g) infinite; opacity: .3; }

@keyframes tr-parilti { 0%, 15% { background-position: 100% 0; } 60%, 100% { background-position: 0 0; } }
@keyframes tr-isilti { 0%, 100% { opacity: .25; transform: scale(.7) rotate(0); } 50% { opacity: 1; transform: scale(1.15) rotate(45deg); } }
@keyframes tr-muhur-nabiz { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.06); } }
@media (max-height: 640px) {
  #tr-perde .tr-ad { font-size: 52px; } #tr-perde .tr-muhur { width: 76px; height: 76px; margin-top: 18px; }
  #tr-perde .tr-ust { font-size: 11px; }
}
@media (prefers-reduced-motion: reduce) {
  #tr-perde .tr-ad, #tr-perde .tr-ve, #tr-perde .tr-yildiz, html.tr-dokun #tr-perde .tr-muhur { animation: none; }
  #tr-perde .tr-kanat { transition: none; }
  html.tr-perde.tr-acildi #tr-perde > .tr-kanat { transform: none; opacity: 0 !important; transition: opacity .6s ease; }
}
'''

# 1) isaretleme
eski = re.search(r'<div id="tr-perde" aria-hidden="true">.*?<div class="tr-dokun-yazi">[^<]*</div></div>', s)
assert eski, 'perde isaretlemesi bulunamadi'
s = s[:eski.start()] + MARKUP + s[eski.end():]
# 2) stil: mevcut perde stilinin sonuna ekle (sonra gelen kurallar ustun gelir)
i = s.index('</style><script id="tr-perde-js">')
s = s[:i] + CSS + s[i:]
# 2b) Inter (ust satir, tarih, dokunun yazisi)
INTER = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400&display=swap">')
i = s.index('<style id="tr-perde-css">')
s = s[:i] + INTER + s[i:]
eski_yukle = """document.fonts.load('54px "TR Perde"').then(yaziHazir, yaziHazir);"""
assert s.count(eski_yukle) == 1
s = s.replace(eski_yukle, """Promise.all([document.fonts.load('54px "TR Perde"'), document.fonts.load('400 15px "Inter"')]).then(yaziHazir, yaziHazir);""")
# 3) kanatlar acilana kadar perdeyi kaldirma
assert s.count('}, 1000);\n  }') == 1
s = s.replace('}, 1000);\n  }', '}, 1600);\n  }', 1)
# 4) yazi tipi hazir sinifi yeni yazilari da kapsasin
s = s.replace('#tr-perde .tr-ad, #tr-perde .tr-ve { opacity: 0; transition: opacity .6s ease; }',
              '#tr-perde .tr-ad, #tr-perde .tr-ve, #tr-perde .tr-ust, #tr-perde .tr-tarih { opacity: 0; transition: opacity .6s ease; }')
s = s.replace('html.tr-perde-yazi #tr-perde .tr-ad, html.tr-perde-yazi #tr-perde .tr-ve { opacity: 1; }',
              'html.tr-perde-yazi #tr-perde .tr-ad, html.tr-perde-yazi #tr-perde .tr-ve, html.tr-perde-yazi #tr-perde .tr-ust, html.tr-perde-yazi #tr-perde .tr-tarih { opacity: 1; }')
if dst != src:
    s = s.replace('<title>', '<title>[ÖNİZLEME] ', 1)
open(dst, 'w', encoding='utf-8', newline='').write(s)
print('yazildi:', dst)
