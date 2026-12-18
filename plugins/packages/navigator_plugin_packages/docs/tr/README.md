# Paketler

Paketler eklentisi bir dosyanın hangi kurulu paketten geldiğini söyler ve her paketin neler kurduğuna göz atmanızı
sağlar. Sistemin kendi paket veritabanını okur: Debian ve Ubuntu'da dpkg'ninkini, Arch'ta pacman'ınkini, Fedora ve
openSUSE'de rpm'inkini.

## Paket sütunu

*Sütun ayarları* kutusunda (`Alt+K`) ayrıntılı görünüm için başta kapalı olan bir *Paket* sütunu vardır: her dosyayı
kuran paket. Hiçbir paketin kurmadığı dosyalar ve birkaç paketin paylaştığı dizinler hiçbir şey göstermez. `Alt+B`
(sıralama düzeni) *pakete göre* seçeneğini içerir.

Sütun ilk kez gösterildiğinde paket veritabanı arka planda okunur; bu, çok paketli bir sistemde birkaç saniye sürer ve
okuma bitince sütun dolar. Veritabanı ancak paketler kurulduktan ya da kaldırıldıktan sonra yeniden okunur.

## Bu dosyanın paketi

Bir dosyanın sağ tık menüsündeki (*Eklentiler* altında) *Bu dosyanın paketi*, dosyayı hangi paketin kurduğunu sürümüyle
birlikte söyler ve o paketin tüm dosyalarını, görüntülemek ya da kopyalamak için bir arama listesi olarak listelemeyi
önerir; `..` dizine geri döner.

`/bin` dizininin `/usr/bin` dizinine bir bağlantı olduğu bir sistemde, paketi bu iki yoldan hangisini listelemiş olursa
olsun dosya bulunur.

## Kurulu paketler

`Araçlar > Bağlantı > Kurulu paketler...` ya da `pkg:///` adresi, kurulu her paketi kurulu boyutuyla birlikte gösteren
bir panel açar. Bir paketin içinde, kurduğu dosyalar dizinlerinde ve şu anda diskte oldukları gibi bulunur: `F3` birini
görüntüler, `F5` onu dışarı kopyalar. Orada hiçbir şey değiştirilemez.

O panelde, sağ tık menüsündeki (*Eklentiler* altında) *Diskteki dosyaya git*, paneli dosyanın gerçekte bulunduğu yere
götürür.
