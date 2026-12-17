# Geri sayim sayfasi: kutulu sayac (gun/saat/dakika/saniye), sus, tarih satiri,
# "Takvime ekle" butonu ve daha buyuk yazi.
#   python tasarim/sayac/sayac.py onizleme onizleme.html
#   python tasarim/sayac/sayac.py uygula            (index.html'e ekler)
import sys
HEDEF_UTC = 'Date.UTC(2027, 7, 14, 16, 0, 0)'  # 14.08.2027 19.00 Turkiye saati
TARIH = '14 Ağustos 2027 · Cumartesi · 19.00'
YER = 'Çankaya, Ankara'  # gecici; mekan belli olunca degisecek

BLOK = r'''<style id="tr-sayac-css">
.framer-1p7n4nt-container{display:none!important}
#tr-sayac{display:flex;flex-direction:column;align-items:center;gap:18px;width:100%;color:rgb(68,19,155)}
#tr-sayac .tr-s-sus{width:190px;height:22px;display:block}
#tr-sayac .tr-s-kutular{display:flex;justify-content:center;gap:10px}
#tr-sayac .tr-s-kutu{display:flex;flex-direction:column;align-items:center;width:70px;padding:10px 0 9px;border:1px solid rgba(68,19,155,.38);border-radius:14px;background:rgba(68,19,155,.05);box-shadow:inset 0 0 0 3px rgba(255,255,255,.35)}
#tr-sayac .tr-s-sayi{font-family:"Cormorant Upright","Cormorant",serif;font-size:40px;line-height:1;font-variant-numeric:lining-nums tabular-nums}
#tr-sayac .tr-s-etiket{margin-top:5px;font-family:"Alegreya","Cormorant",serif;font-size:11px;letter-spacing:.16em}
#tr-sayac .tr-s-tarih{font-family:"Alegreya","Cormorant",serif;font-size:18px;letter-spacing:.02em;text-align:center}
#tr-sayac .tr-s-takvim{display:inline-flex;align-items:center;gap:8px;padding:10px 22px;border:1px solid rgb(68,19,155);border-radius:999px;color:rgb(68,19,155);text-decoration:none;font-family:"Alegreya","Cormorant",serif;font-size:16px;letter-spacing:.04em;cursor:pointer;background:rgba(68,19,155,.04)}
#tr-sayac .tr-s-takvim:active{background:rgba(68,19,155,.12)}
#tr-sayac .tr-s-takvim svg{width:17px;height:17px}
.framer-18f5ri7-container,.framer-18f5ri7-container>.framer-185etpf{height:auto!important;overflow:visible!important}
.framer-8mqvhq p.framer-text{--framer-font-size:18px!important;--framer-line-height:1.5!important;font-size:18px!important;line-height:1.5!important}
@media (max-width:380px){#tr-sayac .tr-s-kutu{width:62px}#tr-sayac .tr-s-sayi{font-size:34px}}
</style>
<script id="tr-sayac-js">(function(){
  var HEDEF = __HEDEF__;
  var BASLIK = 'Cansu & Can Düğünü', YER = '__YER__';
  var SUS = '<svg class="tr-s-sus" viewBox="0 0 190 22" fill="none" stroke="currentColor" stroke-width="1.1" stroke-linecap="round">'
    + '<path d="M4 11H70"/><path d="M186 11H120"/>'
    + '<path d="M70 11c6 0 9-7 15-7 5 0 6 5 2 6-3 1-4-2-2-3"/><path d="M120 11c-6 0-9-7-15-7-5 0-6 5-2 6 3 1 4-2 2-3"/>'
    + '<path d="M70 11c6 0 9 7 15 7 5 0 6-5 2-6-3-1-4 2-2 3"/><path d="M120 11c-6 0-9 7-15 7-5 0-6-5-2-6 3-1 4 2 2 3"/>'
    + '<path d="M95 5l5 6-5 6-5-6z" fill="currentColor" fill-opacity=".25"/><circle cx="62" cy="11" r="1.3" fill="currentColor"/><circle cx="128" cy="11" r="1.3" fill="currentColor"/></svg>';
  var TAKVIM = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/><path d="M12 13v5M9.5 15.5h5"/></svg>';
  function iki(n){ return (n < 10 ? '0' : '') + n; }
  function kur(){
    if (document.getElementById('tr-sayac')) return;
    var yer = document.querySelector('.framer-1p7n4nt-container');
    if (!yer || !yer.parentNode) return;
    var d = document.createElement('div'); d.id = 'tr-sayac';
    d.innerHTML = SUS
      + '<div class="tr-s-kutular">'
      + ['GÜN','SAAT','DAKİKA','SANİYE'].map(function(e){ return '<div class="tr-s-kutu"><span class="tr-s-sayi">00</span><span class="tr-s-etiket">' + e + '</span></div>'; }).join('')
      + '</div><div class="tr-s-tarih">__TARIH__</div>'
      + '<a class="tr-s-takvim" target="_blank" rel="noopener">' + TAKVIM + '<span>Takvime ekle</span></a>';
    yer.parentNode.insertBefore(d, yer.nextSibling);
    var a = d.querySelector('.tr-s-takvim');
    var bas = new Date(HEDEF), bit = new Date(HEDEF + 6 * 3600e3);
    function z(t){ return t.toISOString().replace(/[-:]/g, '').replace(/\.\d+/, ''); }
    a.href = 'https://calendar.google.com/calendar/render?action=TEMPLATE&text=' + encodeURIComponent(BASLIK)
      + '&dates=' + z(bas) + '/' + z(bit) + '&location=' + encodeURIComponent(YER);
    a.addEventListener('click', function(ev){
      // iPhone/iPad: Google yerine telefonun kendi takvimine ekle (.ics)
      if (!/iPhone|iPad|iPod/.test(navigator.userAgent) && !(navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1)) return;
      ev.preventDefault();
      var ics = ['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//davetiye//TR','BEGIN:VEVENT','UID:cansu-can-2027@davetiye',
        'DTSTAMP:' + z(new Date()),'DTSTART:' + z(bas),'DTEND:' + z(bit),'SUMMARY:' + BASLIK,'LOCATION:' + YER,'END:VEVENT','END:VCALENDAR'].join('\r\n');
      location.href = URL.createObjectURL(new Blob([ics], {type: 'text/calendar'}));
    });
    guncelle();
  }
  function guncelle(){
    var d = document.getElementById('tr-sayac'); if (!d) return;
    var k = Math.max(0, Math.floor((HEDEF - Date.now()) / 1000));
    var v = [Math.floor(k / 86400), iki(Math.floor(k % 86400 / 3600)), iki(Math.floor(k % 3600 / 60)), iki(k % 60)];
    var s = d.querySelectorAll('.tr-s-sayi');
    for (var i = 0; i < 4; i++) if (s[i].firstChild.nodeValue != v[i]) s[i].firstChild.nodeValue = v[i];
  }
  function bak(){ kur(); guncelle(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bak); else bak();
  setInterval(bak, 1000);
})();</script>
'''.replace('__HEDEF__', HEDEF_UTC).replace('__TARIH__', TARIH).replace('__YER__', YER)

mod = sys.argv[1]
f = sys.argv[2] if mod == 'onizleme' else 'index.html'
s = open(f, encoding='utf-8').read()
if 'tr-sayac-js' in s: sys.exit('zaten ekli: ' + f)
assert s.count('</body>') == 1
s = s.replace('</body>', BLOK + '</body>')
open(f, 'w', encoding='utf-8', newline='').write(s); print('geri sayim eklendi:', f)
