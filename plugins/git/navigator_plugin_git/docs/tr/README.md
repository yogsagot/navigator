# Git

git eklentisi git'i Navigator'a getirir: panellerde her dosyanın durumu ve dal, ayrıca PyCharm'ın git araçları --
dallarıyla birlikte bir deponun geçmişi, değişiklikleri hazırlayıp commit etmek için bir pencere ve dallar kutusu.
Etkin panelin bulunduğu depo üzerinde çalışır ve `git` komutunu kendisi çalıştırır; bu yüzden kurulu bir git dışında
hiçbir şeye ihtiyaç duymaz.

| Komut | Tuş | Ne açar |
|---|---|---|
| `Araçlar > Eklentiler > Git > Günlük` | `Ctrl+Shift+G` | [Günlük](#günlük) |
| `Araçlar > Eklentiler > Git > Commit...` | `Alt+Shift+G` | [Commit penceresi](#commit-penceresi) |
| `Araçlar > Eklentiler > Git > Dallar...` | `Ctrl+Shift+B` | [Dallar](#dallar) |

Başka bir eklentinin ya da kendi tuş atamalarınızın zaten kullandığı bir tuş boş bırakılır;
`Seçenekler > Yapılandırma > Tuş atamaları` pencerelerin tuşlarını *Git günlüğü* ve *Git commit* başlıkları altında
listeler. Bir deponun dışında komutlar gri görünür ve menü nedenini söyler. Paneldeki bir dosyanın sağ tık menüsünde
(*Eklentiler* altında) *Git: bu dosyanın geçmişi* bulunur; yalnızca o dosyanın günlüğünü açar.

## Günlük

Dallar soldadır: *Tüm dallar*, çalışılan dal (*HEAD*), yerel dallar, uzak depoya göre gruplanmış uzak dallar ve
etiketler. Birinin üzerinde `Enter` onun geçmişini gösterir.

Commit'ler sağdadır, en yenisi en üstte; her birinin yanında commit grafiği, onu gösteren dallar ve etiketler, konusu,
yazarı, tarihi ve kısa hash'i bulunur. Yazılanlar bunların üzerindeki *Filtre* satırına gider; bu satır, konusu,
yazarı ya da hash'i yazılan her sözcüğü içeren commit'leri bırakır. Günlük, `Seçenekler > Ayarlar > Git` ne kadar
diyorsa o kadar commit okur (başlangıçta 1000).

Commit'lerin altında imlecin üzerindeki commit (hash'i, yazarı, tarihi ve iletisinin tamamı) ve değiştirdiği
dosyalar bulunur. Bir dosyanın üzerinde `Enter` ya da `F3`, dosyayı commit'ten önceki sürümünün yanında gösterir.

| Tuş | Ne yapar |
|---|---|
| `Tab`, `Shift+Tab` | Dallar, commit'ler ve dosyalar arasında geçiş |
| `Enter` | Bir dalda geçmişini gösterir; bir commit'te dosyalarına gider; bir dosyada değişikliklerini gösterir |
| `F3` | İmlecin üzerindeki dosya, commit'ten önceki sürümünün yanında |
| `Ctrl+A` | Tüm dalların geçmişi |
| `Ctrl+R` | Depoyu yeniden okur |
| `Esc` | Pencereyi kapatır |

## Commit penceresi

Çalışma ağacındaki değişiklikler *Çakışmalar*, *Hazırlanan*, *Değişiklikler* ve *İzlenmeyen* başlıkları altındadır;
her dosyanın yanında panellerin ona verdiği harf bulunur: `M` değiştirilmiş, `A` eklenmiş, `D` silinmiş, `R` yeniden
adlandırılmış, `?` izlenmeyen, `U` çakışmada. Hem hazırlanan kısımda hem de sonrasında değiştirilmiş bir dosya iki
kez listelenir.

| Tuş | Ne yapar |
|---|---|
| `Space`, `Ins` | İmlecin üzerindeki dosyayı hazırlar ya da hazırlanmışsa hazırlığını geri alır; bir grubun başlığında tüm grubu. Çakışmadaki bir dosyayı hazırlamak onu çözülmüş olarak işaretler |
| `Gray +`, `Gray -` | Her değişikliği hazırlar, tüm hazırlığı geri alır |
| `Enter`, `F3` | Dosya, öbür sürümünün yanında: hazırlanmış bir dosya HEAD'dekinin, diğerleri hazırlanmış olanın yanında |
| `F4` | Dosyayı düzenler |
| `Ctrl+Enter` | Commit |
| `Ctrl+R` | Çalışma ağacını yeniden okur |

İletiyi *İleti* satırına yazın ya da tamamını *İleti...* düğmesiyle Navigator'ın düzenleyicisinde yazın: orada
kaydedin, pencere onu geri alır. Yeni bir commit oluşturmak yerine son commit'i değiştirmek için *Düzelt* kutusunu
işaretleyin; boş bir ileti bu durumda son commit'in iletisiyle doldurulur. Bir şey hazırlanana ve bir ileti olana
kadar *Commit* gri kalır. *Geri al...* düğmesi, sorduktan sonra imlecin üzerindeki dosyadaki (ya da başlığındayken
tüm gruptaki) değişiklikleri geri alır; git'in izlemediği dosyalara dokunulmaz.

Navigator bir dosyayı kaydettiğinde ya da kopyalamayı, taşımayı veya silmeyi bitirdiğinde pencere çalışma ağacını
yeniden okur.

Başka eklentiler, pencerenin *Git* menüsüne iletiyi yazmanın yollarını ekleyebilir: assistant eklentisinin *İleti öner (Asistan)...* öğesi, hazırlanmış olandan bir ileti yazar.

## Dallar

Dalların kutusu: başlığı çalışılan daldır, ardından *Yeni dal...*, *Etiket ya da sürüme geç...*, yerel dallar ve
uzak dallar gelir. Bir dalı seçmek, onunla yapılabilecekleri açar:

- *Çalışma dalı yap* o dala geçer. Uzak bir dal, onu izleyen yeni bir yerel dal olarak alınır.
- *Şundan yeni dal...* oradan başlayan bir dal oluşturur ve ona geçer.
- *Geçerli dala birleştir* onu çalışılan dala birleştirir. Birleştirme çakışmalarda durursa bir kutu bunu bildirir:
  çakışmaları çözün, dosyaları Commit penceresinde hazırlayın ve commit edin.
- *Yeniden adlandır...* yerel bir dalı yeniden adlandırır.
- *Sil* sorduktan sonra yerel bir dalı siler. Commit'leri başka hiçbir dalda bulunmayan bir dal ancak ikinci bir
  sorudan sonra silinir.

git reddettiğinde (örneğin çalışma ağacında dal değiştirmenin üzerine yazacağı değişiklikler olduğunda) git'in kendi
iletisi gösterilir. Her değişiklikten sonra paneller ve eklentinin açık pencereleri depoyu yeniden okur.

## Panellerde durum

Bir git çalışma ağacında panelin listelediği her dosya ve dizin, `Seçenekler > Renkler` içindeki *VCS* öğelerinin
renklerinde bir harfle biter:

| Harf | Anlamı |
|---|---|
| `M` | Değiştirilmiş |
| `A` | Eklenmiş (hazırlanmış) |
| `D` | Silinmiş |
| `R` | Yeniden adlandırılmış ya da kopyalanmış |
| `?` | İzlenmeyen |
| `!` | Yok sayılan |
| `U` | Birleştirilmemiş: çözülmesi gereken bir çakışma |

Bir dizin, altında değişenlerin en güçlü harfini alır (`U`, sonra `M`, `D`, `R`, `A`, `?`); yok sayılan bir dosya
dizini hakkında bir şey söylemez. Panelin başlığı dalı ve dalın upstream'inden ne kadar ileride ve geride olduğunu
gösterir (`main ↑2↓1`; ayrık bir HEAD commit'ini gösterir); başlığın ipucu aynı şeyi sözcüklerle söyler. Yol
okunamayacak kadar kısalmadan önce dal yer açar.

Git her listelemeden sonra, eklentinin kendi iş parçacığında okunur; bu yüzden yavaş bir `git status` paneli asla
bekletmez. *Panelleri otomatik yenile* açıkken (`Seçenekler > Dosya yöneticisi > Ayarlar`), Navigator dışında yapılan
bir `git add` ya da `git commit` hemen görülür. Yalnızca yerel disk okunur; hiçbir zaman bir arşiv ya da bir *Bul:*
listesi okunmaz.

## Ayarlar

`Seçenekler > Ayarlar > Git`:

| Ayar | Ne yapar |
|---|---|
| *Bir seferde okunan commit sayısı* | Günlüğün kaç commit okuduğu |
| *Commit grafiğini çiz* | Konuların yanındaki grafik |
| *Günlüğü tüm dallarda aç* | Günlük tüm dalların geçmişiyle açılır, aksi halde çalışılan dalla |
| *Git durumu* | Panellerde her dosyanın harfi ve dal ([Panellerde durum](#panellerde-durum)) |
