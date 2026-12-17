# iPhone'da bir kaydirma iki sayfa gidiyordu.
# Sebep: parmak kalkinca (touchend) kod hedef sayfaya scrollTo yapiyor, ama Safari'nin kendi
# kaydirmasi ve ivmesi (momentum) de devam edip bir sonraki snap noktasina, yani bir sayfa
# daha ileri goturuyordu. Artik dikey parmak hareketinde tarayicinin kendi kaydirmasi
# engelleniyor (touchmove preventDefault); sayfayi yalnizca bizim gecisimiz degistiriyor.
# Yatay hareketlere (galeri kaydirma) dokunulmuyor.
#   python tasarim/kaydirma/kaydirma.py index.html
import sys
f = sys.argv[1]; s = open(f, encoding='utf-8').read()
if '__trDokunmaKilidi' in s: sys.exit('zaten uygulanmis')
A1 = """  var dokBas = null, dokSayfa = 0;
  window.addEventListener('touchstart', function (e) {
    if (e.touches.length !== 1) { dokBas = null; return; }
    dokBas = e.touches[0].clientY;
    dokSayfa = Math.round(window.scrollY / adim());
  }, { passive: true });
"""
B1 = """  var dokBas = null, dokBasX = 0, dokSayfa = 0;
  window.__trDokunmaKilidi = true;
  window.addEventListener('touchstart', function (e) {
    if (e.touches.length !== 1) { dokBas = null; return; }
    dokBas = e.touches[0].clientY;
    dokBasX = e.touches[0].clientX;
    // gecis surerken yeni jest: hedef sayfadan devam et
    dokSayfa = indeks >= 0 ? indeks : Math.round(window.scrollY / adim());
  }, { passive: true });

  // Dikey surukleme: tarayicinin kendi kaydirmasini (ve ivmesini) durdur.
  // Yoksa parmak kalkinca bizim gecisimizin ustune Safari bir sayfa daha kaydiriyor.
  window.addEventListener('touchmove', function (e) {
    if (dokBas === null || !sayfa.length || e.touches.length !== 1) return;
    var t = e.touches[0];
    if (Math.abs(dokBas - t.clientY) >= Math.abs(dokBasX - t.clientX) && e.cancelable) e.preventDefault();
  }, { passive: false });
"""
A2 = """    var hedef = sinirla(dokSayfa + (fark > 0 ? 1 : -1));
    gecis(hedef, false);                       // gorsel gecisi hemen baslat
    window.scrollTo({ top: hedef * adim(), behavior: 'auto' });
  }, { passive: true });"""
B2 = """    var yatay = son ? Math.abs(dokBasX - son.clientX) : 0;
    if (yatay > Math.abs(fark)) return;       // yatay hareket (galeri), sayfa degil
    var hedef = sinirla(dokSayfa + (fark > 0 ? 1 : -1));
    if (hedef === indeks) return;
    gecis(hedef, false);                       // gorsel gecisi hemen baslat
    window.scrollTo({ top: hedef * adim(), behavior: 'auto' });
  }, { passive: true });"""
for a, b in [(A1, B1), (A2, B2)]:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open(f, 'w', encoding='utf-8', newline='').write(s); print('dokunma duzeltildi:', f)
