# Govde yazilarini (kucuk Cormorant yazilari) ve aile yazilarini Alegreya'ya cevirir; basliklara dokunmaz.
#   python tasarim/yazi/yazi.py onizleme onizleme.html
import sys, json

FONT_LINK = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
             '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@0,400;0,500;1,400&display=swap">')
# Cormorant, Alegreya'dan belirgin kucuk gorunur; x-yuksekligini esitleyip satir kirilmalarini korur
CSS = ('<style>/* ONIZLEME: govde yazisi Alegreya */'
       '.tr-govde-k{--framer-font-family:"Alegreya","Alegreya Placeholder",serif!important;font-size-adjust:.40}'
       '.tr-govde-alegreya{font-family:"Alegreya","Alegreya Placeholder",serif!important;font-size-adjust:.40}</style>')
AILE = ['Özel & Şahin Aileleri', 'Bu en mutlu günümüzde', 'aramızda olmanız dileğiyle...', '14.08.2027 Cumartesi', 'Saat 19.00']
JS = '''<script>/* ONIZLEME: govde yazisi Alegreya */(function(){
var A=%s;
function k(){
  var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),n;
  while(n=w.nextNode()){if(A.indexOf(n.nodeValue.trim())>-1&&n.parentElement)n.parentElement.classList.add("tr-govde-alegreya");}
  /* yalnizca kucuk (26px alti) Cormorant yazilari; basliklar ayni kalir */
  document.querySelectorAll('[style*="Cormorant Placeholder"]').forEach(function(e){
    if(e.classList.contains("tr-govde-k"))return;
    var p=e.querySelector("p,span")||e;
    if(parseFloat(getComputedStyle(p).fontSize)<26)e.classList.add("tr-govde-k");
  });
}
/* yalnizca yeni eleman eklenince ve 400 ms sakinlikten sonra tara; sayaclarin her saniyeki degisimi ve
   gecis animasyonu sirasinda sayfayi taramak kaydirmayi takiltiyordu */
var bekle=null;new MutationObserver(function(ms){
  for(var i=0;i<ms.length;i++){var t=ms[i].target;if(t.closest&&t.closest(".framer-1p7n4nt-container,#tr-sayac"))continue;
    for(var j=0;j<ms[i].addedNodes.length;j++)if(ms[i].addedNodes[j].nodeType===1){clearTimeout(bekle);bekle=setTimeout(k,400);return;}}
}).observe(document.documentElement,{subtree:true,childList:true});
document.addEventListener("DOMContentLoaded",k);
})();</script>''' % json.dumps(AILE, ensure_ascii=False)

mod = sys.argv[1]
if mod == 'onizleme':
    f = sys.argv[2]; s = open(f, encoding='utf-8').read()
    s = s.replace('</head>', FONT_LINK + CSS + JS + '</head>', 1)
    open(f, 'w', encoding='utf-8', newline='').write(s); print('onizleme yazi tipi eklendi')
elif mod == 'uygula':
    f = 'index.html'; s = open(f, encoding='utf-8').read()
    if 'govde yazisi Alegreya' in s: sys.exit('zaten uygulanmis')
    blok = (FONT_LINK + CSS + JS).replace('ONIZLEME: ', '')
    s = s.replace('</head>', blok + '</head>', 1)
    open(f, 'w', encoding='utf-8', newline='').write(s); print('Alegreya uygulandi')
