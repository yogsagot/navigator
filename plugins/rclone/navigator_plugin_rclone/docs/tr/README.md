# rclone

rclone eklentisi, `rclone`'un bildiği her uzak birimi bir panelde açar -- Google Drive, OneDrive, Dropbox, Box,
pCloud, Mega, Backblaze B2, bir WebDAV sunucusu ve yetmiş kadar daha: onlara göz atın, dosyaları görüntüleyin ve
düzenleyin, `F5` ile içeri ve dışarı kopyalayın. `rclone` komutunu gerektirir; komut yoksa girişi soluk görünür.

## Bir uzak birimi açmak

`Araçlar > Bağlantı > rclone uzak birimi...` (ya da `Alt+F1`/`Alt+F2` kutusunda *Bağlantı* altındaki *rclone uzak
birimi*) diğer protokollerinki gibi bir bağlantı yöneticisi açar (Yardım'daki *Bağlantılar* sayfası). Kaydettiğiniz
bağlantıların altında, `rclone config` ile kurulmuş her uzak birimi türüyle birlikte listeler; birini seçin ve
*Bağlan* düğmesine basın. `Ctrl+R` listeyi yeniden okur.

- *Uzak birim*, uzak birimin adıdır; tam olarak `rclone config` ona hangi adı verdiyse.
- *Dizin*, panelin başladığı yerdir; boşsa uzak birimin köküdür.
- *Yapılandır...*, uzak birimleri kurmak, değiştirmek ya da kaldırmak için `rclone config` komutunu bir pencerede
  çalıştırır.

Şifreli tutulan bir rclone yapılandırması parolasını bir kez sorar; parola masaüstünün anahtarlığında saklanabilir.

Komut satırından: `nav rclone://REMOTE/dir`.

## Neler çalışır

Listeleme, görüntüleme, düzenleme, içeri ve dışarı kopyalama, dizin oluşturma, yeniden adlandırma ve silme, hizmetin
izin verdiği ölçüde diskte olduğu gibi çalışır: bir dizini yeniden adlandıramayan bir uzak birimde dizin kopyalanır
ve aslı silinir.
