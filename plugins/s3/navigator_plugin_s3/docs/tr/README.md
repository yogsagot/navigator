# Amazon S3

S3 eklentisi kovaları bir panelde açar: Amazon S3'te ya da onun protokolünü konuşan herhangi bir hizmette, örneğin
MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi ya da DigitalOcean Spaces. Onlara göz atın, dosyaları görüntüleyin ve
düzenleyin, `F5` ile dosyaları içeri ve dışarı kopyalayın. `boto3` Python paketini gerektirir; eklentiyi kurmak onu
da getirir.

## Bir kovayı açmak

`Araçlar > Bağlantı > S3 (Amazon S3)...` (ya da `Alt+F1`/`Alt+F2` kutusunda *Bağlantı* altındaki *S3*) diğer
protokollerinki gibi bir bağlantı yöneticisi açar (Yardım'daki *Bağlantılar* sayfası); satırları şunlardır:

| Satır | Nedir |
|---|---|
| *Uç nokta* | Hizmetin adresi. Yeni bir bağlantı Amazon'unkiyle, `s3.amazonaws.com` ile başlar; `s3.eu-west-1.amazonaws.com` gibi bölgesel bir adres de çalışır. `minio.lan:9000` gibi başka herhangi bir adres ayrı bir hizmettir |
| *Erişim anahtarı* | Kim olduğunuz. Boşsa zaten kurulu AWS kimlik bilgileri kullanılır (ortam, `~/.aws`, bir örneğin rolü); bir `~/.aws` profilinin adı o profili kullanır; başka her şey bir erişim anahtarı kimliğidir ve gizli anahtarı parola olarak sorulur |
| *Kova/dizin* | Panelin başladığı kova ve içindeki bir dizin. Boşsa kovalar listelenir |
| *TLS ile şifrele (HTTPS)* | İşaretliyse hizmete HTTPS üzerinden ulaşılır (`s3://`); işaretli değilse düz HTTP üzerinden (`s3+http://`); yandaki makinede çalışan bir MinIO çoğu zaman böyledir |

Gizli anahtar sorulduğunda masaüstünün anahtarlığında saklanabilir; başka hiçbir yere yazılmaz.

Komut satırından: `nav s3://s3.amazonaws.com/bucket/dir` ya da `nav s3+http://KEY@minio.lan:9000/bucket`.

## Neler gösterilir

Kök, hesabın kovalarını listeler. Onları listeleme izni olmayan bir anahtar da bir kovayı adıyla açabilir. Bir
kovanın içinde dizinler, nesnelerin bir `/` işaretine kadarki önekleridir.

- İçeri kopyalanan bir dosya bütün olarak yüklenir: büyük bir dosya okundukça parçalar hâlinde gönderilir.
- Bir dosyayı yeniden adlandırmak onu sunucuda kopyalar ve aslını siler. Bir dizin kopyalanır, sonra silinir.
- Nesnelerin ayarlanabilecek izinleri, sahipleri ya da bağlantıları yoktur; zamanları yüklendikleri andır.

## Başarısız olduğunda

Ulaşılamayan bir uç nokta bağlantıyı kapatır ve panel diske geri döner. Yanlış bir gizli anahtar yeniden sorulur. Hiç
kimlik bilgisi yoksa Navigator bir erişim anahtarı vermenizi ya da `~/.aws` içinde bir tane kurmanızı söyler.
