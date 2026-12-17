# Ilk bolum (hero) iPhone SE gibi kisa ekranlarda 3 sayfaya bolunuyor; ortadaki sayfa ekrani
# doldurmak icin hafifce buyutuluyor ve kaydirirken buyuyup kuculme efekti olusuyor.
# Uzun ekranlarda (iPhone 16 vb.) 2 sayfaya sigdigi icin bu efekt hic gorunmuyordu.
# Kesimleri her ekranda en fazla 600 px'lik bir ekrana gore seciyoruz: her telefonda ayni 3 sayfa.
#   python tasarim/hero/hero.py onizleme.html    |    python tasarim/hero/hero.py index.html
import sys
f = sys.argv[1]; s = open(f, encoding='utf-8').read()
ESKI = "var oran = heroKesimleri(boy, vh);"
YENI = "var oran = heroKesimleri(boy, Math.min(vh, 600));   // her ekranda SE'deki gibi 3 sayfa"
if YENI in s: sys.exit('zaten uygulanmis')
assert s.count(ESKI) == 1
s = s.replace(ESKI, YENI)

# Davetiye sayfasi (aile yazilari + Can & Cansu): ekrandan kisa oldugu icin ortalaniyor ve
# ustte ilk bolumun alt seridi gorunuyordu. Bu sayfayi ust kenara hizaliyoruz; artan bosluk
# altta kaliyor (orasi ayni koyu desen).
A1 = "['[data-framer-name=\"Invite\"]',                 'tek'],"
B1 = "['[data-framer-name=\"Invite\"]',                 'tek', 'ust'],"
A2 = "        b.doldur = true;\n        b.metinEn = metinGenisligi(el);"
B2 = "        b.doldur = true;\n        b.ustHiza = SAHNE[i][2] === 'ust';\n        b.metinEn = metinGenisligi(el);"
A3 = "        return [{ k: b.ust - (vh / o - h) / 2, o: o }];"
B3 = "        return [{ k: b.ustHiza ? b.ust : b.ust - (vh / o - h) / 2, o: o }];"
A4 = "      var hedef = b.ust - (vh - h) / 2;     // tercih: ortala"
B4 = "      if (b.ustHiza) return [{ k: b.ust, o: 1 }];\n" + A4
# bloklari birlestiren adim yeni nesne kuruyor; isaret orada kaybolmasin
A5 = "                        hizala: temiz[t].hizala });"
B5 = "                        hizala: temiz[t].hizala, ustHiza: temiz[t].ustHiza });"
# Davetiye ust kenara hizalaninca artan bosluk altta kaliyor; ilk program kartinin balonu ve
# cercevesi oraya giriyordu. Kart bloguna ustten o bosluk kadar (+ balon payi) yer ac.
A6 = "    e.style.marginTop = pay + 'px';"
B6 = ("    var ustPay = pay, dav = document.querySelector('[data-framer-name=\"Invite\"]');\n"
      "    if (dav && gorunur(dav) && dav.offsetHeight < vh) ustPay = Math.max(pay, Math.ceil(vh - dav.offsetHeight) + 80);\n"
      "    e.style.marginTop = ustPay + 'px';")
for a, b in [(A1, B1), (A2, B2), (A3, B3), (A4, B4), (A5, B5), (A6, B6)]:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open(f, 'w', encoding='utf-8', newline='').write(s); print('hero 3 sayfa + davetiye ust hizali:', f)
