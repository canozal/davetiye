# Ilk ekrandaki "Can ile Cansu" basligi: Framer'in harf harf bulaniktan netlesme efekti
# kaldirilir, uc satir duz yazi olarak ayni anda gorunur. (iPhone Safari'de "ile" ve "Cansu"
# efekt yuzunden hic gelmiyor ya da sonradan beliriyordu.)
# Onceki surumun gecici guvence blogu (tr-baslik-css/js) da index.html'den silinir.
#   python tasarim/baslik/baslik.py
import re
M = 'assets/-EtV02bq244NJB6hLOLjlLZw0jzJpUma8wXnNdeh1D8.Bz9OC1Ky.mjs'
m = open(M, encoding='utf-8').read()
n = m.count('effect:Dn,') + m.count('effect:On,')
assert n == 3, n   # Abhishek (Can), weds (ile), Kanika (Cansu)
m = m.replace('effect:Dn,', '').replace('effect:On,', '')
# telefon gorunumunde "Can" satirina efekt ayrica veriliyor
m = m.replace('children:`Jatin`})}),effect:On}},b,T)', 'children:`Jatin`})})}},b,T)')
open(M, 'w', encoding='utf-8', newline='').write(m)
h = open('index.html', encoding='utf-8').read()
h, k = re.subn(r'<style id="tr-baslik-css">.*?</style><script id="tr-baslik-js">.*?</script>', '', h, flags=re.S)
open('index.html', 'w', encoding='utf-8', newline='').write(h)
print('efekt kaldirildi:', n, '| guvence blogu silindi:', k)
