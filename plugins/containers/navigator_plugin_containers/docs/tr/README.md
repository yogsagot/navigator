# Kapsayıcılar ve Android

Kapsayıcılar ve Android eklentisi, çalışan bir Docker ya da Podman kapsayıcısının içindeki veya bir Android telefon
ya da tabletteki dosyaları bir panelde açar: onlara göz atın, görüntüleyin ve düzenleyin, `F5` ile dosyaları içeri
ve dışarı kopyalayın. Orada bir kabuk da açar. Her adım bir komut çalıştırır: `docker exec`, `podman exec` ya da
`adb shell`; bu yüzden komutun kurulu olması gerekir. Komutu eksik olan bir öğe gri gösterilir ve ipucu neyin
kurulacağını söyler.

## Bir kapsayıcıyı ya da aygıtı açmak

`Araçlar > Bağlantı > Docker kapsayıcısı...`, *Podman kapsayıcısı...* ya da *Android aygıtı (adb)...* (bunlar
`Alt+F1`/`Alt+F2` kutusunda *Bağlantı* altında da bulunur) diğer protokollerinki gibi bir bağlantı yöneticisi açar.
Kayıtlı bağlantılarınızın altında şu anda orada olanları listeler: çalışan kapsayıcıları imajlarıyla ya da takılı
aygıtları modelleriyle. Birini seçin ve *Bağlan* düğmesine basın. `Ctrl+R` listeyi yeniden okur, *Yeni* ise seçileni
kayıtlı bir bağlantı olarak saklar.

| Satır | Nedir |
|---|---|
| *Kapsayıcı* | Kapsayıcının adı ya da kimliği (ID) |
| *Kullanıcı* | Kapsayıcının içinde kim olarak çalıştırılacağı (`exec -u`). Boşsa kapsayıcının kendi kullanıcısıdır |
| *Seri numarası* | Aygıtın seri numarası, `adb devices` onu nasıl listeliyorsa öyle. Ağdaki bir aygıtın portu da vardır |
| *Dizin* | Panelin başladığı yer. Boşsa kapsayıcının çalışma dizini, aygıtta ise `/sdcard` |

Komut satırından: `nav docker://web/srv`, `nav podman://box/` ya da `nav adb://R58M123ABC/sdcard/DCIM`.

Aygıtta USB hata ayıklamanın açık olması ve bu bilgisayara izin verilmiş olması gerekir. Henüz izin vermemiş bir
aygıt *unauthorized* olarak listelenir; aygıtta izin verin, sonra yeniden deneyin.

## Neler çalışır

Görüntüleme, düzenleme, içeri ve dışarı kopyalama, dizin oluşturma, yeniden adlandırma, silme, öznitelikler ve
bağlantılar, bir sunucuda olduğu gibi hepsi çalışır. Bir kapsayıcının dosyalarının okunabilmesi için onda bir kabuk
(`sh`) ve olağan araçlar (`ls`, `stat`, `cat`) bulunmalıdır; bunlar olmadan oluşturulmuş bir kapsayıcı açılamaz ve
Navigator bunu söyler. Gösterilirken duran bir kapsayıcı bağlantıyı kapatır ve panel diske geri döner.

## Orada bir kabuk

`Araçlar > Uzak kabuk > Docker kapsayıcısı...`, *Podman kapsayıcısı...* ya da *Android aygıtı (adb)...* aynı
bağlantı yöneticisinde bir yer seçer ve orada bir pencerede kabuk açar: kullanıcının oturum açma kabuğuyla
`docker exec -it` ya da `adb shell`, seçilen dizinde. Kabuk sona erdiğinde pencere kapanır; komutun kendisi başarısız
olduysa nedenini okuyabilmeniz için açık kalır.
