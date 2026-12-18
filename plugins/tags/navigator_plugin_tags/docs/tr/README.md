# Etiketler

Etiketler eklentisi, dosyaları ve dizinleri kendi sözcüklerinizle ("iş", "faturalar", "okunacak") etiketlemenizi ve onları daha sonra etikete göre yeniden bulmanızı sağlar. Etiketler KDE'nin Dolphin'inin kullandığı etiketlerdir: her dosyayla birlikte, dosyanın `user.xdg.tags` genişletilmiş özniteliğinde tutulurlar; böylece Navigator'da verilen bir etiket Dolphin'de görünür, tersi de geçerlidir ve dosya aynı türden bir diskte kopyalandığında ya da taşındığında etiketler onunla birlikte gider.

## Etiketleri görmek

- Etiketli bir adın ardından panellerde `•` bulunur.
- *Sütun ayarları* kutusunda (`Alt+K`) ayrıntılı görünüm için, başlangıçta kapalı olan ve her dosyanın etiketlerini listeleyen bir *Etiketler* sütunu vardır.
- `Alt+B` (sıralama düzeni) *etiketlere göre* seçeneğini içerir: önce etiketli dosyalar, etiketlerine göre gruplanmış olarak, en sonda etiketsiz olanlar.

## Etiketleme

Dosyaları seçin (ya da imleci birinin üzerine getirin) ve `Araçlar > Eklentiler > Etiketler > Etiketle...` komutunu ya da panelin sağ tık menüsünde (*Eklentiler* altında) *Etiketler...* komutunu seçin. Kutu, dosyaların hepsinin ortak etiketlerini virgülle ayrılmış olarak gösterir. Bunları değiştirin ve `Enter` tuşuna basın:

- eklediğiniz bir etiket seçili her dosyaya eklenir;
- kaldırdığınız bir etiket seçili her dosyadan kaldırılır;
- her dosyanın diğer etiketlerine dokunulmaz.

Satırı temizlemek ortak etiketleri kaldırır. Bir etiket virgül içeremez.

Etiketler dosya öznitelikleri gibi yazılır (`Alt+E`); bu yüzden dosyalarınızı koruyan bir eklenti bunu reddedebilir ve izninizin yetmediği yerde *Root olarak* seçeneği sunulur. `Dosya > Geri al` (`Ctrl+Z`) etiketleri önceki hallerine döndürür.

## Etikete göre bulma

`Araçlar > Eklentiler > Etiketler > Etikete göre bul...` bir etiket sorar ve panelin dizini altında bu etikete sahip her dosyayı ve dizini, büyük/küçük harf ayrımı yapmadan listeler (`Red`, `red` etiketini bulur). Liste bir bulma listesidir: dosyalarla herhangi bir paneldeki gibi çalışın; `..` sizi geri götürür.

## Etiketlerin çalıştığı yerler

Yalnızca bu bilgisayarın diskindeki dosyalarda ve yalnızca dosya sisteminin genişletilmiş öznitelikleri tuttuğu yerlerde. Linux'un olağan dosya sistemleri tutar (ext4, Btrfs, XFS ve yeni çekirdeklerde tmpfs); FAT ve exFAT sürücüler tutmaz, bazı ağ paylaşımları da tutmaz. Oradaki bir dosyanın etiketi yoktur, o kadar. Arşivlerde ve uzak panellerde de etiket yoktur.
