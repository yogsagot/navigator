# Karşılaştırma

## Dizinleri karşılaştırma

*Panel > Dizinleri karşılaştır*, iki panelin dosyalarını adlarına göre karşılaştırır.

![Dizinleri karşılaştır kutusu: neyin karşılaştırılacağı ve farklı dosyalarla ne yapılacağı](shots/compare-directories.svg)

- *Boyutu karşılaştır*, *Zamanı karşılaştır*, *Öznitelik karşılaştır* ve *İçeriği karşılaştır*, aynı adlı iki
  dosyanın neye göre aynı sayılacağını seçer. Yalnızca *İçeriği karşılaştır* dosyaları okur ve daha uzun sürer.
- *Seç*, her panelde diğerinde eşi olmayan dosyaları işaretler. İşaretli dosyaları karşıya kopyalamak diğer dizini
  güncel hâle getirir.
- *Seçimi kaldır* bunun yerine o dosyaların işaretlerini kaldırır.
- *Pencere, özyinelemeli* dizinleri içlerindeki her şeyle birlikte karşılaştırır ve Eşitle penceresini açar.

## Eşitleme

Eşitle penceresi, yalnızca bir tarafta bulunan ya da farklı olan her dosyayı listeler; sol panelin dizini soldadır.
Her satırın bir eylemi vardır: sağa kopyala, sola kopyala, sil ya da atla. Pencere bir eylem önerir; *Eşitle*
menüsü bunu imleçteki satır için ya da tüm satırlar için birden değiştirir.

![Eşitle penceresi: farklı üç dosya, her biri kopyalanacağı yönle birlikte, ve iki taraftaki boyutlar ve tarihler](shots/synchronize.svg)

- *Eşitle*, `F5`, sorduktan sonra eylemleri uygular.
- *Dosyaları karşılaştır*, `Enter` ya da `F3`, satırın iki dosyasını yan yana gösterir.
- *Yeniden karşılaştır*, `Ctrl+R`, iki dizini yeniden okur.
- *Yalnızca soldakiler*, *Yalnızca sağdakiler*, *Farklılar* ve *Aynılar* hangi satırların listeleneceğini seçer.
- *Ağaç görünümü*, `Ctrl+T`, satırları bir dizin ağacı olarak listeler.
- *Seçenekler*, dosyaların nasıl karşılaştırılacağını ve hangi dosyalara bakılacağı için bir
  [dosya maskesi](panels.md#dosya-maskeleri) belirler.

### Seçenekler

Eşitle penceresindeki *Seçenekler* neyin ve nasıl karşılaştırılacağını belirler. *Tamam* iki dizini yeniden
karşılaştırır.

- *Maske* bakılacak dosyaları seçer; boşsa her şey karşılaştırılır. Desenler `;` ile ayrılır. Bir desenin önündeki
  `-` onun dosyalarını dışarıda bırakır, sonundaki `/` ise dizinleri adlandırır: `*.py;-.git/`.
- *Zamanlar aynıdır*, iki zamanın ne kadar yakın olması gerektiğini söyler: *Tam olarak, saniyesine*, *2 saniye
  içinde (FAT)* ya da *Bir dakika içinde (FTP)*.
- *Ya da tam bir saat farklı*, tam bir saat farklı zamanları da aynı sayar; yaz saati değişikliği FAT bir diske
  bunu yapar.
- *Asimetrik: sağ, solun kopyası olur*, yalnızca sağ tarafta bulunanı silmeyi ve farklı olan her dosyayı, hangisi
  daha yeni olursa olsun, sağa kopyalamayı önerir.

## Dosyaları karşılaştırma

*Dosya > Dosya karşılaştır*, iki dosyayı farkları imlenmiş olarak yan yana gösterir. Etkin paneldeki işaretli iki
dosyayı alır. Hiçbiri işaretli değilse imleçteki dosyayı ve diğer paneldeki aynı adlı dosyayı, o adda dosya yoksa
diğer panelin imlecindeki dosyayı alır.

![Bir dosyanın yan yana iki sürümü, değişen ve eklenen satırlar imlenmiş](shots/compare-files.svg)
