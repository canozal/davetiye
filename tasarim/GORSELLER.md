# Yenilenecek görseller

Bitmiş görselleri buradaki isimlerle `tasarim/yeni/` klasörüne koy (ya da sohbete ekle). Siteye yerleştirmeyi ben yapacağım.
Referans görseller `tasarim/referans/` klasöründe. Promptla birlikte yapay zekâya bunları yükle. Bu klasör git'e gitmiyor.

## 1. Çizimler (çiftin fotoğraflarından yeniden çizilecek)

| Dosya adı | Nerede | Referans | Boyut | Arka plan |
|---|---|---|---|---|
| `hero-teklif.png` | Açılışın 2. ekranı: yüzük-şelale, tepeler, nehir ve diz çöken çift | `ref-hero-teklif.png` | Orijinali 3269×3090 px (yaklaşık kare, 1,06:1). En az 1600 px genişlik olsun; 1024×1024 de olur, ben oturturum. | **Saydam** (PNG, alfa kanallı) |
| `kart-nikah.png` | Düğün Programı, Nikâh Töreni kartı | `ref-kart-nikah.png` | 1696×2528 px, **dikey 2:3**. ChatGPT'nin 1024×1536 dikey çıktısı tam bu oranda. | Dolu zemin (zeytin yeşili). Kartta oval çerçeveyle kırpılıyor. |
| `kart-dugun-yemegi.png` | Düğün Programı, Düğün Yemeği kartı | `ref-kart-dugun-yemegi.png` | 1696×2528 px, **dikey 2:3**. 1024×1536 olur. | Dolu zemin (koyu mor). Ovalle kırpılıyor. |

Notlar:
- **Hero'daki çift telefonda çok küçük görünüyor** (yaklaşık 70×105 px). Yüz benzerliğinden çok saç rengi, saç şekli ve kıyafet tanıtıyor.
- **Kart görselleri ekranda yaklaşık 244×369 px boyutunda, oval bir çerçeve içinde duruyor.** Köşeler kesiliyor. Kafalar ve eller ortada kalmalı, köşelere önemli bir şey konmamalı.
- **"Yol tarifi" madalyonundaki dönen çark** (`ref-yol-tarifi-carki.png`) için ayrıca görsel gerekmiyor. İçindeki yuvarlak çift resimlerini iki yeni karttan ben keseceğim.

## 2. Fotoğraflar (doğrudan yüklenecek, çizim yok)

| Dosya adı | Nerede | Boyut |
|---|---|---|
| `galeri-1.jpg` … `galeri-4.jpg` | Fotoğraf galerisi (oval çerçeve, kaydırmalı) | **Dikey 4:5, en az 1080×1350 px**, JPEG. Ekranda yaklaşık 247×314 px oval içinde görünüyor; kenarlar kırpılıyor, kişiler ortada olsun. |

Galerideki sırayı dosya numarası belirler.

---

## Promptlar

Her görsel için ayrı bir sohbet aç. Önce **referans görseli** ve **çiftin net, yüzü görünen 2-3 fotoğrafını** ekle, sonra promptu yapıştır.
İngilizce prompt daha iyi sonuç veriyor. Köşeli parantezli kısımları istersen doldur, istemezsen sil.

### hero-teklif.png

```
The first attached image is a reference illustration; the other photos show a real couple.
Recreate the reference illustration with the exact same composition, framing, art style,
colors and paper texture, but replace the bride and groom with the couple in the photos.
Match their face shape, hair color and hairstyle, skin tone, facial hair [and glasses] so they
are recognizable, but keep them drawn in the illustration's style — not photorealistic.

Style: soft watercolor storybook illustration, muted sand, olive and pale-blue tones,
delicate painted edges like torn watercolor paper.
Scene: the groom kneels on one knee holding up a ring to the smiling bride, who stands in a
simple white gown. They are on soft sandy hills with small pine trees, beside a winding pale
blue river. Behind them are mountains and a giant silver diamond ring whose stone pours a
waterfall down onto the mountain.
[Outfits: dress them like in the attached photos.]

Output: PNG with a fully TRANSPARENT background — everything outside the painted landscape
must be transparent. Nearly square (slightly wider than tall). No text, no logos, no watermark.
```

### kart-nikah.png

```
The first attached image is a reference illustration; the other photos show a real couple.
Recreate the reference illustration with the same composition, poses, art style, colors and
texture, but replace the bride and groom with the couple in the photos. Match their face
shape, hair color and hairstyle, skin tone, facial hair [and glasses] so they are
recognizable, but keep them in the illustration's style — not photorealistic.

Style: mid-century folk-art gouache on textured paper, flat colors, thin dark-brown outlines,
fine grain. Olive/chartreuse background full of curling vines with red roses, a yellow parrot,
a green parrot and small red and black swallows.
Scene: the groom on the left in a black tuxedo with a bow tie and pocket square gently places a
diamond ring on the bride's finger; the bride on the right wears a high-neck, long-sleeve lace
wedding gown with a long sheer veil and smiles at him.
[Outfits: dress them like in the attached photos.]

Output: vertical 2:3 portrait, full-bleed, no border or frame. The image will be shown inside
an oval frame, so keep both heads and the hands in the center area and nothing important in
the corners. No text, no logos, no watermark.
```

### kart-dugun-yemegi.png

```
The first attached image is a reference illustration; the other photos show a real couple.
Recreate the reference illustration with the same composition, poses, art style, colors and
texture, but replace the bride and groom with the couple in the photos. Match their face
shape, hair color and hairstyle, skin tone, facial hair [and glasses] so they are
recognizable, but keep them in the illustration's style — not photorealistic.

Style: storybook gouache illustration with fine grain and soft shading. Deep aubergine / dark
purple background with climbing vines of dark red roses, green parrots, small vintage stage
spotlights, and a vintage camera at the bottom center.
Scene: the groom on the left in a navy suit with a gold patterned waistcoat and a navy tie; the
bride on the right in a white gown with lace sleeves, long loose hair, eyes closed and smiling,
holding a small red rose bouquet. They are clinking cocktail glasses.
[Outfits: dress them like in the attached photos.]

Output: vertical 2:3 portrait, full-bleed, no border or frame. The image will be shown inside
an oval frame, so keep both heads and the glasses in the center area and nothing important in
the corners. No text, no logos, no watermark.
```

### İpuçları
- Yüz benzemezse aynı sohbette şunu yaz: *"Make the faces look more like the people in the photos, keep everything else the same."*
- Saydam arka plan gelmezse: *"Regenerate with a transparent background (PNG alpha)."*
- Birden fazla deneme yap, en beğendiğini gönder.
