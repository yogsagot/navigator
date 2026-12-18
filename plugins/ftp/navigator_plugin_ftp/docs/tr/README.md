# FTP

FTP eklentisi, bir FTP ya da FTPS sunucusunun dosyalarını bir panelde açar: onlara göz atın, dosyaları görüntüleyin
ve düzenleyin, `F5` ile içeri ve dışarı kopyalayın. Hiçbir şeyin kurulmasını gerektirmez: FTP, Python'un bir
parçasıdır.

## Bir sunucuyu açmak

`Araçlar > Bağlantı > FTP...` (ya da `Alt+F1`/`Alt+F2` kutusunda *Bağlantı* altındaki *FTP*) diğer protokollerinki
gibi bir bağlantı yöneticisi açar (Yardım'daki *Bağlantılar* sayfası), bir satır fazlasıyla:

- *TLS ile şifrele (FTPS)*: işaretliyse oturum ve veriler TLS üzerinden gider (`ftps://`); işaretli değilse düz FTP
  (`ftp://`). Yeni bir bağlantı işaretsiz başlar.

Boş bırakılan bir *Kullanıcı* anonim olarak oturum açar. Sunucu bir parola isterse parola sorulur ve masaüstünün
anahtarlığında saklanabilir.

Komut satırından: `nav ftp://user@host/dir` ya da `nav ftps://host/`.

## Neler çalışır

Listeleme, görüntüleme, düzenleme, içeri ve dışarı kopyalama, dizin oluşturma, yeniden adlandırma, silme ve izinleri
değiştirme diskte olduğu gibi çalışır. Dosyalarını `MLSD` ile listeleyen bir sunucu bunların tam zamanlarını verir;
daha eski bir sunucunun `LIST` çıktısı elden geldiğince iyi okunur. Sunucunun düşürdüğü bir bağlantı yeniden kurulur.
