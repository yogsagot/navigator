# SMB (Windows paylaşımı)

SMB eklentisi, bir Windows ya da Samba paylaşımının dosyalarını bir panelde açar: onlara göz atın, dosyaları
görüntüleyin ve düzenleyin, `F5` ile içeri ve dışarı kopyalayın. `smbprotocol` Python paketini gerektirir; eklentiyi
kurmak onu da getirir.

## Bir paylaşımı açmak

`Araçlar > Bağlantı > SMB (Windows paylaşımı)...` (ya da `Alt+F1`/`Alt+F2` kutusunda *Bağlantı* altındaki *SMB*)
diğer protokollerinki gibi bir bağlantı yöneticisi açar (Yardım'daki *Bağlantılar* sayfası). *Paylaşım/dizin*
satırındaki ilk ad paylaşımdır, ardından gelen ise onun içindeki bir dizindir: `public/docs`. Boş bırakılırsa panel
sunucunun paylaşımlarını listeler.

Sunucu bir parola isterse parola sorulur ve masaüstünün anahtarlığında saklanabilir. *Kullanıcı* verilmezse Navigator
konuk olarak ya da zaten sahip olduğunuz bir Kerberos biletiyle bağlanır.

Komut satırından: `nav smb://user@server/share/dir`.

## Neler çalışır

Listeleme, görüntüleme, düzenleme, içeri ve dışarı kopyalama, dizin oluşturma, yeniden adlandırma ve silme diskte
olduğu gibi çalışır. Windows izinleri gösterilmez ve değiştirilmez.
