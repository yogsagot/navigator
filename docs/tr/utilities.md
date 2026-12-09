# Araçlar

## Süreç listesi

*Araçlar > Süreç listesi* çalışan süreçleri gösterir.

![Süreç listesi penceresi: kullanıcısı, durumu, CPU payı, belleği ve komutuyla sekiz süreç](shots/process-list.svg)

| Tuş | Ne yapar |
|---|---|
| Yazmak, `F4` | Listeyi komutu, adı, kullanıcısı ya da numarası metni içeren süreçlerle sınırlar; `Esc` filtreyi temizler |
| `Ctrl+T` | Süreçleri ebeveynler ve çocuklardan oluşan bir ağaç olarak gösterir |
| `Ctrl+H` | Yalnızca kendi süreçlerinizi gösterir |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Numaraya, kullanıcıya, duruma, CPU yüküne, belleğe, komuta göre sıralar |
| `Left`, `Right` | Uzun komutları kaydırır |
| `F3` | Bir sürecin ayrıntılarını gösterir |
| `F7` | Seçtiğiniz bir sinyali gönderir |
| `F8`, `Del` | Sorduktan sonra süreci sonlandırır |
| `Ctrl+R` | Listeyi yeniden okur |

Bir sütunun başlığına tıklamak o sütuna göre sıralar. Bir sinyal izin yetersizliğinden reddedildiğinde onu root
olarak göndermeniz önerilir.

## Hizmetler

*Araçlar > Hizmetler* sistemin hizmetlerini listeler ve onları systemd, OpenRC, runit ya da SysVinit üzerinden
denetler.

![Hizmetler penceresi: durumlarıyla ve açılışta başlayıp başlamadıklarıyla yedi birim](shots/services.svg)

| Tuş | Ne yapar |
|---|---|
| `Enter` | Bir hizmetin ayrıntılarını gösterir |
| `F3` | Günlüğünü gösterir ve izler |
| `F4` | Yapılandırmasını düzenler |
| `F5`, `F6`, `F7` | Başlatır, yeniden başlatır, yeniden yükler |
| `F8`, `Del` | Sorduktan sonra durdurur |
| `Ctrl+E`, `Ctrl+D` | Açılışta başlamayı etkinleştirir ve devre dışı bırakır |
| `Ctrl+U` | Kendi hizmetlerinizi gösterir |
| `Ctrl+A` | Her türden birimi gösterir |
| `Ctrl+S` | Listeyi filtreler |
| `Ctrl+R` | Listeyi yeniden okur |

Bir sistem hizmetini değiştirmek genellikle root gerektirir; bu size önerilir.

## Sistem monitörü

*Araçlar > Sistem monitörü* her işlemcinin yükünü, kullanılan belleği ve takas alanını, makinenin bildirdiği
sıcaklıkları ve fan hızlarını gösterir.

![Sistem monitörü penceresi: her işlemci, bellek ve takas için birer çubuk ve iki sıcaklık](shots/system-monitor.svg)

## Ortamı düzenlemek

*Araçlar > Ortamı düzenle*, Navigator'dan başlatılan programlara verilen ortam değişkenlerini gösterir ve onları
değiştirmenizi sağlar.

![Ortam değişkenleri düzenleyicisi: bir listede değişkenler ve imlecin altındakinin değeri](shots/environment.svg)

- *Değişkenler* adları listeler. İmlecin altındakinin değeri *Değer* satırındadır; orada düzenleyebilirsiniz.
- *Yeni ad* değişkene başka bir ad verir.
- *Sona ekle* yeni bir değişken ekler.
- *Sil* imlecin altındaki değişkeni kaldırır.
- *Tamam* değişiklikleri korur; *İptal* hepsini atar.

Değişiklikler Navigator'ın o andan sonra başlattığı programlara ulaşır: harici görüntüleyici ve düzenleyici,
kullanıcı menüsünün komutları ve konsoldaki kabuk. Navigator'dan çıkana kadar geçerli kalırlar.

## Sistem bilgisi

*Araçlar > Sistem bilgisi* makinenin ne olduğunu gösterir: *Anakart* ve işlemci, *Disk sürücüleri*, *Bellek* ve
*Diğer* altında sistem, çekirdeği, makinenin adı ve ne kadar süredir açık olduğu.

![Sistem bilgisi kutusu: anakart, diskler, bellek ve sistem](shots/system-information.svg)

## Takvim

*Araçlar > Takvim* bugünü işaretli olarak bir ayı gösterir. Haftaların altında imlecin altındaki gün,
[Ülke](settings.md#ülke) ayarlarının tarih biçiminde yazılır.

![Ocak 2026'yı gösteren Takvim penceresi](shots/calendar.svg)

| Tuş | Ne yapar |
|---|---|
| Ok tuşları | Günden güne gider |
| `PgUp`, `PgDn` | Önceki ve sonraki ay |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Önceki ve sonraki yıl |
| `M`, `Y` | Bir listeden ay ya da yıl seçer |
| `T` | Bugüne gider; *Bugüne git* düğmesi de aynısını yapar |
| `C` | Diğer takvimle Gregoryen takvim arasında geçiş yapar |
| `Esc` | Takvimi kapatır |

*Takvim* menüsünde aynı komutlar ve iki komut daha vardır. *Takvim sistemi* ayı İbrani, İslami ya da İran takvimi
gibi başka bir takvimde gösterir. *Takvim görünümü* o takvimden Gregoryen ayın yanında neyin gösterileceğini
belirler: yalnızca ayı, Gregoryen ayın altında o takvimde yazılmış gün, altında Gregoryen günün yazıldığı o takvimin
ayı ya da yan yana iki ay.

## Karakter tablosu

`Ctrl+B` ya da *Araçlar > Karakter tablosu* bir karakter bulur ve onu imlecin bulunduğu yere yazar.

![Karakter tablosu kutusu: solda bloklar, Basic Latin'in karakterleri ve seçilenin adı ile kodları](shots/character-table.svg)

- *Ara* karakterleri `arrow` ya da `euro` gibi adlarıyla bulur.
- Soldaki liste bir karakter grubu seçer, altındaki satır ise grupları adlarına göre daraltır.
- Sağdaki ızgara grubu gösterir. İmlecin altındaki karakter en altta tanımlanır.
- *Ekle* karakteri yazar, *Kopyala* ise onu panoya koyar.

Düz ASCII karakterlerine ayarlanmış bir terminalde tablo, DOS Navigator'ın *ASCII tablosu*'dur: 256 karakter ve
imlecin altındakinin onluk ve hex kodu.

## SmartPad

`Alt+Q` ya da `≡` menüsündeki *SmartPad*, bir oturumdan diğerine saklanan bir not defteri açar. Her açılışında
sona tarih ve saati içeren bir satır ekler ve imleci onun altına koyar; böylece not defteri bir günlük gibi okunur.
Bir [düzenleyici](editor.md) penceresidir ve kapattığınızda kendini kaydeder.

## Sistem menüsü

Menü çubuğunun sol ucundaki `≡` menüsü, Navigator'ın bütününe ait olanları içerir.

| Öğe | Ne yapar |
|---|---|
| *Hakkında* | Sürümü, lisansı ve yazarı gösterir |
| *Komut paleti* | Herhangi bir [komutu](windows.md#komut-paleti) birkaç harfinden bulur |
| *Ekranı yenile* | Başka bir programın üzerinde bıraktıklarının üstüne tüm ekranı yeniden çizer |
| *Ekran dinlendirme* | Ekran koruyucuyu hemen başlatır |
| *Ekran görüntüsü al*, `Shift+Alt+Ins` | Ekranın dikdörtgen bir parçasını panoya kopyalar |
| *Kullanıcı ekranı*, `Alt+F5` | Bir tuşa basılana kadar [konsolu](console.md#konsol) gösterir |
| *Çıktı penceresi*, `Ctrl+O` | Konsolda yazmak için pencereleri kaldırır ve geri getirir |
| *SmartPad*, `Alt+Q` | [Not defterini](#smartpad) açar |
| *Çöp kutusu aç/kapa* | Silmek için dosyaların üzerine bırakıldığı çöp kutusunu gösterir ya da gizler |
| *Oyunlar > Tetris ve Pentix*, `Alt+F9` | [Oyunu](game.md) açar |

`Alt+X` Navigator'dan çıkar. Önce sorar; sorudaki *Bir daha sorma* ya da [Onaylar](settings.md#onaylar)
sayfasındaki *Çıkış onayı* soruyu kapatır.
