# Yol tarifi ve Anilarimiz butonlari: tam tur donmek yerine saga sola hafifce sallansin.
# (Onceden yalnizca Yol tarifi butonu 10 sn'de 0 -> 365 derece donuyordu.)
#   python tasarim/ikon/don.py onizleme.html    |    python tasarim/ikon/don.py index.html
import sys
f = sys.argv[1]; s = open(f, encoding='utf-8').read()
if 'tr-salla' in s: sys.exit('zaten uygulanmis')
ESKI = ('  [data-framer-name="CTA - Location"] [data-framer-name="Location icon"] {\n'
        '    animation: tr-don 10s cubic-bezier(.44, 0, .56, 1) infinite alternate;\n  }')
YENI = ('  [data-framer-name="CTA - Location"] [data-framer-name="Location icon"],\n'
        '  [data-framer-name="CTA 3 - Instagram"] [data-framer-name="Instagram Icon"] {\n'
        '    animation: tr-salla 1.6s cubic-bezier(.45, 0, .55, 1) infinite alternate;\n  }')
K = '@keyframes tr-don   { from { rotate: 0deg; }          to { rotate: 365deg; } }'
assert s.count(ESKI) == 1 and s.count(K) == 1
s = s.replace(ESKI, YENI)
s = s.replace(K, K + '\n@keyframes tr-salla { from { rotate: -12deg; }       to { rotate: 12deg; } }')
open(f, 'w', encoding='utf-8', newline='').write(s); print('iki buton sallaniyor:', f)
