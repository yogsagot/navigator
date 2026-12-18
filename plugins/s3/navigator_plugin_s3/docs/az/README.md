# Amazon S3

S3 plagini bucket-ləri paneldə açır: Amazon S3-də və ya onun protokolunu danışan istənilən xidmətdə, məsələn MinIO,
Ceph, Cloudflare R2, Backblaze B2, Wasabi və ya DigitalOcean Spaces. Onlara baxın, faylları göstərin və redaktə edin,
`F5` ilə faylları içəri və çölə köçürün. Ona `boto3` Python paketi lazımdır, onu plaginin quraşdırılması gətirir.

## Bucket-in açılması

`Utilitlər > Bağlantı > S3 (Amazon S3)...` (və ya `Alt+F1`/`Alt+F2` qutusunda *Bağlantı* altında *S3*) digər
protokollarınkı kimi bağlantı meneceri açır (Köməkdə *Bağlantılar* səhifəsi), bu sətirlərlə:

| Sətir | Nədir |
|---|---|
| *Son nöqtə* | Xidmətin ünvanı. Yeni bağlantı Amazon-un ünvanı ilə, `s3.amazonaws.com` ilə başlayır; `s3.eu-west-1.amazonaws.com` kimi regional ünvan da işləyir. İstənilən başqa ünvan, məsələn `minio.lan:9000`, ayrıca xidmətdir |
| *Giriş açarı* | Kim olduğunuz. Boş olanda artıq qurulmuş AWS etimadnamələri istifadə olunur (mühit, `~/.aws`, instansiyanın rolu); `~/.aws` profilinin adı həmin profili istifadə edir; qalan hər şey giriş açarının ID-sidir və onun gizli açarı parol kimi soruşulur |
| *Bucket/qovluq* | Panelin başladığı bucket və onun içindəki qovluq. Boş olanda bucket-lər siyahılanır |
| *TLS ilə şifrələ (HTTPS)* | İşarələnibsə, xidmətə HTTPS üzərindən (`s3://`) qoşulur; işarələnməyibsə, adi HTTP üzərindən (`s3+http://`), qonşu maşındakı MinIO çox vaxt belə olur |

Gizli açar soruşulanda onu masaüstünün açar dəstəsində saxlamaq olar; o, başqa heç yerə yazılmır.

Əmr sətrindən: `nav s3://s3.amazonaws.com/bucket/dir` və ya `nav s3+http://KEY@minio.lan:9000/bucket`.

## Nə göstərilir

Kök hesabın bucket-lərini siyahılayır. Onları siyahılamağa icazəsi olmayan açar yenə də bucket-i adı ilə aça bilər.
Bucket-in içində qovluqlar obyektlərin `/` işarəsinə qədər olan prefiksləridir.

- Fayl içəri köçürüləndə bütöv yüklənir: böyük fayl oxunduqca hissə-hissə yüklənir.
- Faylın adını dəyişmək onu serverdə köçürür və orijinalı silir. Qovluq köçürülür, sonra silinir.
- Obyektlərin təyin ediləcək icazələri, sahibləri və ya bağları yoxdur, vaxtları isə yükləndikləri vaxtdır.

## Uğursuz olanda

Əlçatmaz son nöqtə bağlantını bağlayır və panel diskə qayıdır. Səhv gizli açar yenidən soruşulur. Heç bir etimadnamə
olmadıqda Navigator giriş açarı verməyi və ya onu `~/.aws`-də qurmağı deyir.
