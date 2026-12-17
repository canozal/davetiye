# "Evleniyoruz" (Meet the...) bolumu ~615px; telefon ekranindan kisa oldugu icin
# sayfasi ortalaniyor ve ustte Yol tarifi'nin (cark) alti, altta galerinin
# basi gorunuyordu. Ekran uzadikca (buyuk telefonlar, WhatsApp/Instagram ici
# tarayici) bu ara gorunum buyuyordu. Bolumu en az bir ekran boyu yapiyoruz;
# icerik zaten dikeyde ortali (flex, justify-content:center), arka plan da
# arkadaki zeminden geliyor. Boylece sayfa tam bolumun ust kenarindan basliyor,
# komsu bolumler hic gorunmuyor.
#   python tasarim/sayfa/arada.py onizleme.html | index.html
import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
a = "    kartAraliginiAc();\n    sayfa = noktalar();\n"
assert s.count(a) == 1, 'kur() bulunamadi'
assert 'tr-tamekran-css' not in s, 'zaten uygulanmis'
yeni = ("    kartAraliginiAc();\n"
        "    // Kisa bolumler (Evleniyoruz) tam bir ekran boyu olsun: komsular gorunmesin.\n"
        "    var te = document.getElementById('tr-tamekran-css');\n"
        "    if (!te) { te = document.createElement('style'); te.id = 'tr-tamekran-css'; document.head.appendChild(te); }\n"
        "    te.textContent = '';\n"
        "    var mt = document.querySelector('#main [data-framer-name=\"Meet the...\"]');\n"
        "    var s3 = mt && mt.parentElement && mt.parentElement.parentElement;\n"
        "    if (mt && s3) {\n"
        "      // Saran 'Section 3' sabit boylu: Evleniyoruz uzadiginda o da ayni kadar uzasin,\n"
        "      // yoksa alttaki Anilarimiz bolumu galerinin ustune biniyor.\n"
        "      var fark = Math.max(0, Math.ceil(sayfaYuk - mt.offsetHeight));\n"
        "      var s3sinif = [].filter.call(s3.classList, function (c) { return /^framer-[a-z0-9]+$/.test(c); }).pop();\n"
        "      if (fark > 0 && s3sinif) te.textContent =\n"
        "        '#main [data-framer-name=\"Meet the...\"]{min-height:' + sayfaYuk + 'px !important;box-sizing:border-box !important}' +\n"
        "        '#main .' + s3sinif + '{height:' + (s3.offsetHeight + fark) + 'px !important}';\n"
        "    }\n"
        "    sayfa = noktalar();\n")
s = s.replace(a, yeni)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('tamam', p)
