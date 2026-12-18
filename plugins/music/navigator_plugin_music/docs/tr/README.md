# Müzik

Müzik eklentisi şarkılarınızın etiketlerini okur -- MP3, FLAC, Ogg, Opus, M4A ve diğerleri --, bunları panellerde
gösterir, şarkıları bunlara göre yeniden adlandırır ve bunları düzenler.

## Panellerde

*Sütun ayarları* kutusunda (`Alt+K`) ayrıntılı görünüm için *Sanatçı*, *Albüm*, *Başlık*, *Parça* (`3/12`) ve *Uzunluk*
(`3:45`) sütunları vardır; hepsi başta kapalıdır. `Alt+B` (sıralama düzeni) *albüme ve parçaya göre* seçeneğini içerir:
albüm sanatçısına, albüme, diske ve parçaya göre, bir albümün çalındığı sırayla.

Şarkılar yalnızca bu sütunlardan biri gösterilirken ya da panel albüme göre sıralanmışken okunur; böylece bunları
kullanmadığınız bir dizin hiçbir şeye mal olmaz.

## Etiketlere göre yeniden adlandırma

Şarkıları seçin ve `Araçlar > Eklentiler > Müzik etiketleri > Etiketlere göre yeniden adlandır...` komutunu seçin
(`Dosya > Ad araçları` içinde de bulunur). Bu, toplu ad değiştirme kutusunu (`Alt+A`) her şarkının etiketleri ad
maskesinin alanları olarak açar; maske `[F:track] - [F:title]` ile başlar: `track01.mp3`, `01 - Hells Bells.mp3`
olur. Maskeyi istediğiniz gibi değiştirin:

| Alan | Yerine koyduğu |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Sanatçı, albümün sanatçısı |
| `[F:album]`, `[F:title]`, `[F:genre]` | Albüm, şarkının başlığı, türü |
| `[F:track]`, `[F:disc]` | İki basamak genişliğinde parça numarası (`03`); disk numarası |
| `[F:year]` | Yıl |

Bir etiketteki `/` (`AC/DC`) `_` olur ve etiketi olmayan bir şarkı o alanı boş bırakır. Kutunun yaptığı her şey
oradadır: her yeni adın önizlemesi, denetimler ve `Ctrl+Z`.

## Etiketleri düzenleme

`Araçlar > Eklentiler > Müzik etiketleri > Etiketleri düzenle...` ya da bir şarkının sağ tık menüsündeki
*Müzik: etiketleri düzenle...* (*Eklentiler* altında) başlığı, sanatçıyı, albümü, albüm sanatçısını, yılı, parçayı,
diski ve türü gösterir. Birkaç şarkı seçiliyken bir alan hepsinde ortak olanı gösterir ve farklı oldukları yerde
boştur: yalnızca değiştirdiğiniz alanlar, seçili her şarkıya yazılır. Hepsinde bulunan bir alanı boşaltmak o etiketi
kaldırır.

Şarkılar ayrı bir iş parçacığında yazılır, çok sayıda şarkı için bir ilerleme kutusuyla. `Dosya > Geri al`
(`Ctrl+Z`) eski etiketleri geri koyar.

Eklenti `mutagen` Python paketine ihtiyaç duyar; o olmadan komutlar soluk görünür ve bunu belirtir.
