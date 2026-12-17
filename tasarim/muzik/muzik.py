# Muzik butonu ekranin 620. pikselinde sabitti; yazilarin ustune biniyordu.
# Artik her ekranda alt kenara yakin (alttan 80 px) duruyor.
#   python tasarim/muzik/muzik.py onizleme.html    |    python tasarim/muzik/muzik.py index.html
import sys
f = sys.argv[1]; s = open(f, encoding='utf-8').read()
ESKI = "muzikUst = mz ? (parseFloat(getComputedStyle(mz).top) || 620) : 620;"
YENI = "muzikUst = Math.max(160, window.innerHeight - 80);   // alt kenara yakin: yazilarin ustune binmesin"
if YENI in s: sys.exit('zaten uygulanmis')
assert s.count(ESKI) == 1
s = s.replace(ESKI, YENI)
# ekran boyu degisince yeniden hesaplansin
K = "  function kur() {\n    kok = document.querySelector('[data-framer-root]');"
assert s.count(K) == 1
s = s.replace(K, "  function kur() {\n    muzikUst = null;\n    kok = document.querySelector('[data-framer-root]');")
# sayfa olceksizken de (o=1) konumu uygula: eski kod o=1'de 620'ye birakiyordu
open(f, 'w', encoding='utf-8', newline='').write(s); print('muzik butonu alta alindi:', f)
