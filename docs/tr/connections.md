# Bağlantılar

Bir panelin bir sunucuya nasıl konacağı ve kullandığınız bağlantıların nasıl saklanacağı. Her tür yerin ne olduğu
ve bir yere ulaşmanın diğer yolları [Disk dışındaki yerler](drives.md) sayfasındadır.

## Bağlantı yöneticisi

*Araçlar > Bağlantı* altındaki her öğe, örneğin *SSH (SFTP)* (`Alt+F11`), solda o protokol için saklanan
bağlantıları, sağda da bir bağlantının satırlarını açar.

![SSH bağlantı kutusu: solda kayıtlı üç bağlantı, sağda ilkinin adı, sunucusu, kullanıcısı, portu ve dizini](shots/link-manager.svg)

- Kutu satırlar boş olarak açılır. Saklanmayan bir bağlantı için satırları doldurup *Bağlan* düğmesine basın.
- Satırlara koymak için *Kayıtlı* altında bir bağlantı seçin. Çift tıklama ona bağlanır.
- *Yeni*, üzerine yazabileceğiniz bir ad altında saklanan bir bağlantı oluşturur. *Kaydet* değiştirdiğiniz şeyi
  saklar; değiştirilmiş bir bağlantı `*` ile imlenir ve ondan ayrılmak kaydedilip kaydedilmeyeceğini sorar. *Sil*
  bağlantıyı kaldırır.
- *Bağlan* etkin paneli oraya gönderir. *Araçlar > Uzak kabuk* altından açıldığında bunun yerine bir pencerede
  kabuk açar.

Satırlar [bir bağlantının](#bir-bağlantı) satırlarıdır. Her biri daha önce tuttuğunu hatırlar; bir satırda `Down`
onun geçmişini açar.

SSH yöneticisinde üç tane daha vardır:

- *ssh seçenek*, uzak kabuk açıldığında `ssh`'a verilir.
- *Yönlendirmeler* bağlantının [port yönlendirmelerini](#port-yönlendirmeleri) belirler.
- *Anahtar gönder*, ortak anahtarlarınızdan birini sunucuya koyar; böylece sonraki bağlantılar parola gerektirmez.

rclone yöneticisinin *Yapılandır* düğmesi, uzak hedefleri ayarlamak için `rclone config` çalıştırır.

## Bir bağlantı

![Doldurulmuş SSH bağlantı kutusu: sunucu, kullanıcı, port, dizin ve ad, ayrıca Bağlantı listesinde tut](shots/connect.svg)

| Satır | Ne olduğu |
|---|---|
| *Sunucu* | Sunucunun adı ya da adresi. SSH için `~/.ssh/config` içindeki bir `Host` adı da çalışır ve dosyanın söyledikleri boş bırakılan kullanıcıyı ve portu doldurur |
| *Kullanıcı* | Bağlanılacak kullanıcı |
| *Port* | Protokolün olağan portu değilse port |
| *Dizin* | Panelin sunucuda başlayacağı yer |
| *Ad* | Bağlantının saklanacağı ad |

Satırlar protokolden protokole biraz değişir: bir FTP bağlantısında onu FTPS yapan *TLS ile şifrele* vardır,
GVfs/KIO yerinde ise yalnızca *Ad* ve *URI* bulunur.

*Bağlantı listesinde tut*, bağlantıyı adıyla saklar; böylece tek adımda yeniden bağlanılabilir.

## Parolalar ve parola ifadeleri

Bir sunucunun parolası ya da özel bir anahtarın parola ifadesi, bağlantı gerektirdiğinde sorulur. *Anahtarlıkta
sakla*, onu masaüstünün anahtarlığında hatırlar; böylece bir daha sorulmaz. Yalnızca onu saklayacak bir anahtarlık
olduğunda gösterilir.

## Bilinmeyen bir sunucu anahtarı

Bir SSH sunucusuna ilk kez bağlandığınızda, onun sunucu anahtarı `~/.ssh/known_hosts` içinde değildir ve `ssh`'ın
sorduğu gibi devam edilip edilmeyeceği sorulur.

![Bilinmeyen SSH sunucusu sorusu: sunucu, anahtar türü ve parmak izi, ayrıca Kabul et, Kaydet ve İptal düğmeleri](shots/host-key.svg)

- *Kabul et* anahtara yalnızca bu bağlantı için güvenir.
- *Kaydet* onu ayrıca `~/.ssh/known_hosts` dosyasına yazar; böylece bir daha sorulmaz.
- *İptal* bağlanmaz.

Kabul etmeden önce gösterilen parmak izini sunucunun yöneticisinden aldığınızla karşılaştırın.

## Port yönlendirmeleri

SSH yöneticisindeki *Yönlendirmeler* bir bağlantının port yönlendirmelerini listeler. *Ekle*, *Düzenle* ve *Sil*
listeyi değiştirir; liste, bağlantıyı kaydettiğinizde onunla birlikte saklanır.

![Port yönlendirmeleri kutusu: iki yerel, bir uzak ve bir dinamik SOCKS yönlendirmesi, Ekle, Düzenle ve Sil ile](shots/port-forwards.svg)

| Tür | Ne yapar |
|---|---|
| *Yerel (-L)* | Bu makinedeki bir port, sunucudan ulaşılan hedefe götürür |
| *Uzak (-R)* | Sunucudaki bir port, bu makineden ulaşılan hedefe götürür |
| *Dinamik, SOCKS (-D)* | Bu makinedeki bir port, sunucu üzerinden bir SOCKS vekil sunucusudur |

*Dinleme adresi* ve *Dinleme portu* bağlantıları bekleyen uçtur; *Hedef sunucu* ve *Hedef portu* ise bağlantıların
gönderildiği yerdir. Dinamik bir yönlendirmenin hedefi yoktur.

## Kayıtlı bağlantılar

*Araçlar > Kayıtlı bağlantılar*, her protokolün saklanan bağlantılarını tek bir kutuda listeler. *Bağlan*
imleçtekini açar, *Düzenle* onu değiştirir, *Ekle* yenisini oluşturur ve *Sil* onu kaldırır. Değişiklikler
*Tamam* ile çıktığınızda saklanır.

![Kayıtlı bağlantılar kutusu: SFTP, FTP, SMB ve S3 üzerinden beş bağlantı, her biri adı, protokolü ve sunucusuyla](shots/saved-links.svg)

*Araçlar > Bağlantıyı kes*, `Alt+H`, bir bağlantıyı kapatır; onu gösteren panel diske geri döner.
