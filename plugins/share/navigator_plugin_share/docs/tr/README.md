# Web paylaşımı

Web paylaşımı eklentisi, dosyaları aynı ağdaki bir telefona, tablete ya da başka bir bilgisayara kablo, bulut veya
uygulama olmadan gönderir: Navigator dosyaları geçici bir web sayfasında sunar, diğer aygıt da bir QR kodunu tarayarak
bu sayfayı açar.

## Paylaşma

Dosyaları (ve dizinleri) seçin ve `Araçlar > Eklentiler > Web'de paylaş...` komutunu ya da sağ tık menüsünde
(*Eklentiler* altında) *Ağda paylaş...* komutunu seçin. Şunları içeren bir pencere açılır:

- bir QR kodu: sayfayı açmak için telefonun kamerasıyla tarayın;
- başka bir bilgisayarın tarayıcısına yazılacak adres (*Adresi kopyala* onu panoya koyar);
- bir şeyin kaç kez indirildiği, başlıkta ve adresin yanında.

Sayfa paylaşılanları listeler: her dosyayı indirmek için, her dizini içindekilerin bir zip'i olarak ve birden fazla öğe
varsa hepsini tek bir zip olarak. Paylaşımı bitirmek için pencereyi kapatın ya da *Paylaşımı durdur* düğmesine basın;
paylaşım Navigator kapandığında da sona erer. Paylaşım sürerken Navigator'da çalışmaya devam edebilirsiniz.

## Güvenlik hakkında bilinmesi gerekenler

- Adres rastgele bir kod içerir. Bu kodu bilmeyen — ya da yanlış kodla gelen — bir aygıt *not found* yanıtını alır ve
  ona hiçbir zaman başka bir şey sunulmaz: yalnızca seçtikleriniz, bilgisayarın diğer dosyaları asla. Paylaşılan bir
  dizinin içinde olup onun dışına çıkan bir bağlantı, o dizinin zip'ine alınmaz.
- Paylaşım yalnızca yerel ağdadır ve yalnızca penceresi açık kaldığı sürece devam eder.
- Sayfa HTTPS değil, düz HTTP'dir: aynı ağda adresi gören herkes dosyaları alabilir. Güvendiğiniz bir ağda kullanın
  (evde, bir kafenin Wi-Fi ağında değil).
- Bu bilgisayardaki bir güvenlik duvarı diğer aygıtları dışarıda tutabilir: adreste gösterilen bağlantı noktasına izin
  verin ya da sabit bir bağlantı noktası belirleyin (aşağıda) ve ona izin verin.

## Dosya almak

`allow_upload` açıkken sayfada *Send files here* (Dosyaları buraya gönder) da bulunur: telefondan gönderilen dosyalar
panelin dizinine kendi adlarıyla gelir (ad kullanılıyorsa numaralandırılır) ve her biri sınırdan büyük olamaz. Başta
kapalıdır.

## Ayarlar

`navigator.ini` içinde, `[plugin_share]` altında:

| Ayar | Ne yapar |
|---|---|
| `allow_upload` | Sayfa kendisine gönderilen dosyaları kabul eder (başta kapalı) |
| `max_upload_mib` | Gönderilebilecek en büyük dosya, MiB cinsinden (2048) |
| `address` | Paylaşımın yapılacağı adres; boşsa bu bilgisayarın yerel ağdaki adresi |
| `port` | Bağlantı noktası; 0 (başta) ise boştaki herhangi biri |

QR kodu için `segno` Python paketi gerekir; o olmadan pencere yalnızca adresi gösterir.
