# Fotoğraflar

Fotoğraflar eklentisi bir resmin EXIF verisinin söylediklerini panellerde gösterir, resimleri çekildikleri zamana göre
yeniden adlandırır ve birçok resmi bir kerede dönüştürür. Python resim kitaplığı Pillow'a ihtiyaç duyar
(`pip install Pillow`); o olmadan komutlar soluk görünür ve bunu belirtir.

## Panellerde

*Sütun ayarları* kutusunda (`Alt+K`) ayrıntılı görünüm için üç sütun vardır; hepsi başta kapalıdır:

| Sütun | Ne gösterir |
|---|---|
| *Çekilme* | Resmin ne zaman çekildiği, fotoğraf makinesinin kaydettiği gibi |
| *Kamera* | Fotoğraf makinesinin markası ve modeli |
| *Piksel* | Göründüğü haliyle genişliği ve yüksekliği (makinenin döndürülmüş olarak kaydettiği bir resim döndürülmüş gösterilir) |

`Alt+B` (sıralama düzeni) *çekim tarihine göre* seçeneğini içerir: en eskisinden başlayarak resimler, ardından ne zaman
çekildiğini söylemeyen dosyalar.

Resimler yalnızca bu sütunlardan biri gösterilirken ya da panel çekim tarihine göre sıralanmışken okunur; böylece
eklenti bunları kullanmadığınız bir dizinde hiçbir şeye mal olmaz. JPEG, TIFF, PNG, WebP ve (Pillow'un bunlar için
eklentileriyle) HEIC ve AVIF resimleri okunur.

## Çekim tarihine göre yeniden adlandırma

Resimleri seçin ve `Araçlar > Eklentiler > Fotoğraflar (EXIF) > Çekim tarihine göre yeniden adlandır...` komutunu ya
da bir resmin sağ tık menüsündeki aynı girdiyi (*Eklentiler* altında) seçin. Bu, toplu ad değiştirme kutusunu
(`Alt+A`) her resmin çekim tarihi zamanı olarak ve `[Y]-[M]-[D]_[h][m][s]` ad maskesiyle açar; böylece
`IMG_4021.jpg`, `2026-07-14_183302.jpg` olur. Kutunun yaptığı her şey oradadır: maskeyi değiştirin
(`[Y][M][D]_[C:3]`, `[N]_[Y]`...), herhangi bir şey yeniden adlandırılmadan önce her yeni adı görün ve yeniden
adlandırmayı `Ctrl+Z` ile geri alın. Ne zaman çekildiğini söylemeyen bir resim dosyasının zamanını kullanır.

Burada başladığınız maske kutunun kendi maskesi olarak saklanmaz: sonraki `Alt+A` orada en son kullandığınızdan
başlar.

## Resimleri dönüştürme

Resimleri seçin ve `Araçlar > Eklentiler > Fotoğraflar (EXIF) > Resimleri dönüştür...` komutunu seçin:

| Seçenek | Ne yapar |
|---|---|
| *Dik çevir* | Her resmi, fotoğraf makinesinin kaydettiği tutuşa göre çevirir; böylece her yerde doğru yönde görünür |
| *Küçült* | En uzun kenarı verilen piksel sayısından fazla olan bir resmi küçültür; daha küçük olan olduğu gibi kalır |
| *Üst verileri sil* | EXIF'i (makine, ayarlar, çekildiği yer) ve renk profilini dışarıda bırakır. Resimleri paylaşmadan önce bunu yapın |
| *Dosya zamanlarını koru* | Yeni dosyalar özgün dosyaların değiştirilme zamanlarını korur |
| *Dosya biçimi* | JPEG, PNG, WebP ya da TIFF olarak veya her birini kendi biçiminde kaydeder |
| *Nitelik* | JPEG ve WebP için: 95 özgününden zor ayırt edilir, daha düşüğü daha küçüktür |
| *Yaz* | Özgün dosyaların üzerine ya da adlarına sonek eklenmiş yeni dosyalar olarak (`photo_edited.jpg`) |

Bir JPEG'i yeniden kaydetmek, ne seçilirse seçilsin, her seferinde biraz nitelik kaybettirir. Başka bir biçime
dönüştürmek yeni bir dosya (`photo.png`) yazar ve özgün dosyayı bırakır. Her resim ya bütünüyle yazılır ya da hiç
yazılmaz: başarısız olan sonda listelenir, diğerleri yapılır.
