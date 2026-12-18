# HTTP dizinleri

HTTP dizinleri eklentisi, bir web sunucusunun dizin listesini bir panelde açar: Apache, nginx, lighttpd, Caddy ya da
`python -m http.server` uygulamalarının bir dizinden ürettiği sayfalar; örneğin bir dağıtımın yansısı, bir derleme
sunucusunun indirmeleri ya da bir iş arkadaşının paylaştığı klasör. Dosyaları bir dizinin dosyaları gibi listelenir.
`F3` birini görüntüler, `F5` dosyaları diğer panele kopyalar, `Enter` ise bir dizine girer.

## Açmak

- `Araçlar > Bağlantı > HTTP dizini...` ya da `Alt+F1`/`Alt+F2` kutusunda *Bağlantı* altındaki *HTTP dizini...*:
  adresi yazın, örneğin `https://mirror.example.org/pub/`.
- Başlangıçta komut satırında: `nav https://mirror.example.org/pub/`.

`Alt+H` (Bağlantıyı kes) onu, her bağlantıyı kapattığı gibi kapatır.

## Neler gösterilir

Adlar sayfanın bağlantılarından gelir: o dizindeki bir şeye giden her bağlantı bir girdidir ve `/` ile biten bir
dizindir. Başka yerlere giden bağlantılar, sayfanın sıralama bağlantıları ve üst dizini dışarıda bırakılır. Zaman ve
boyut, sayfanın gösterdiğidir. Pek çok sunucu boyutu yuvarlar (`12K`), bu yüzden paneldeki boyutlar yaklaşık
olabilir; görüntülerken ya da kopyalarken kullanılan boyut sunucunun tam boyutudur.

Sunucu izin verdiğinde `F3` büyük bir dosyayı parça parça okur, böylece büyük bir dosya hemen açılır. Aksi halde
dosya önce bütünüyle indirilir. Hiçbir şey yazılamaz: panele kopyalama, silme, yeniden adlandırma ve dizin oluşturma
devre dışıdır.

## Parolalar

Parola isteyen bir sunucu, adreste bir kullanıcı adı gerektirir: `https://ann@files.example.org/private/`. Navigator
ardından parolayı sorar ve *Anahtarlıkta sakla* onu masaüstünün anahtarlığında saklar. Parola yalnızca o sunucuya
gönderilir, sunucunun yönlendirdiği başka bir yere aktarılmaz.

Parola gerektiren her şey için `https://` adreslerini tercih edin: `http://` üzerinden parola şifrelenmeden iletilir.
