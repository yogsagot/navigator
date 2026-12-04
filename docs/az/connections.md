# Bağlantılar

Panelin serverə necə qoyulduğu və istifadə etdiyiniz bağlantıların necə saxlandığı. Hər yer növünün nə olduğu və ona
çatmağın digər yolları [Diskdən başqa yerlər](drives.md) səhifəsindədir.

## Bağlantı meneceri

*Utilitlər > Bağlantı*-nın hər bəndi, məsələn *SSH (SFTP)* (`Alt+F11`), sol tərəfdə həmin protokol üçün saxlanmış
bağlantıları, sağ tərəfdə isə bir bağlantının sətirlərini açır.

![SSH link pəncərəsi: solda üç saxlanmış bağlantı, sağda birincinin adı, hostu, loginı, portu və qovluğu](shots/link-manager.svg)

- Pəncərə boş sətirlərlə açılır. Saxlanmayan bağlantı üçün onları doldurun və *Qoşul* düyməsini basın.
- Bağlantını sətirlərə qoymaq üçün *Saxlanmış* altından seçin. İkiqat klik ona qoşulur.
- *Yeni* üzərinə yaza biləcəyiniz adla saxlanan bağlantı yaradır. *Saxla* dəyişdirdiyinizi saxlayır; dəyişdirilmiş
  bağlantı `*` ilə qeyd olunur və ondan çıxarkən saxlamaq soruşulur. *Sil* bağlantını silir.
- *Qoşul* aktiv paneli ora göndərir. *Utilitlər > Uzaq shell*-dən o, əvəzinə pəncərədə shell açır.

Sətirlər [bağlantının](#bağlantı) sətirləridir. Hər biri əvvəl nə saxladığını xatırlayır; sətirdə `Down` onun
tarixçəsini açır.

SSH menecerində daha üçü var:

- *ssh seçimləri* uzaq shell açıldıqda `ssh`-a ötürülür.
- *Yönləndirmələr* bağlantının [port yönləndirmələrini](#port-yönləndirmələri) təyin edir.
- *Açarı kopyala* açıq açarlarınızdan birini serverə qoyur ki, sonrakı bağlantılar parol tələb etməsin.

rclone menecerinin *Konfiqurasiya* düyməsi remote-ları qurmaq üçün `rclone config` işlədir.

## Bağlantı

![Doldurulmuş SSH link pəncərəsi: host, login, port, qovluq və ad, və Bağlantı siyahısında saxla](shots/connect.svg)

| Sətir | Nədir |
|---|---|
| *Host* | Serverin adı və ya ünvanı. SSH üçün `~/.ssh/config`-dakı `Host` adı işləyir və faylın dediyi boş buraxılmış login və portu doldurur |
| *Login* | Qoşulacaq istifadəçi |
| *Port* | Protokolun adi portu olmadıqda port |
| *Qovluq* | Panelin serverdə başladığı yer |
| *Ad* | Bağlantının saxlandığı ad |

Sətirlər protokollar arasında bir qədər fərqlənir: FTP bağlantısında FTPS edən *TLS ilə şifrələ* var, GVfs/KIO
yerində isə yalnız *Ad* və *URI* var.

*Bağlantı siyahısında saxla* bağlantını adı ilə saxlayır ki, bir addımda yenidən qoşulasınız.

## Parollar və parol ifadələri

Serverin parolu və ya şəxsi açarın parol ifadəsi bağlantı tələb etdikdə soruşulur. *Açar dəstəsində saxla* onu
masaüstünün açar dəstəsində yadda saxlayır, ona görə yenidən soruşulmur. O yalnız onu saxlayacaq açar dəstəsi olan
yerdə göstərilir.

## Naməlum host açarı

SSH serverinə ilk dəfə qoşulduqda onun host açarı `~/.ssh/known_hosts`-da olmur və `ssh`-ın soruşduğu kimi davam
etmək soruşulur.

![Naməlum SSH hostu sualı: host, açarın növü və barmaq izi, və Qəbul et, Saxla və Ləğv et düymələri](shots/host-key.svg)

- *Qəbul et* açara yalnız bu bağlantı üçün etibar edir.
- *Saxla* onu həm də `~/.ssh/known_hosts`-a yazır, ona görə yenidən soruşulmur.
- *Ləğv et* qoşulmur.

Qəbul etməzdən əvvəl göstərilən barmaq izini server administratorundan aldığınızla müqayisə edin.

## Port yönləndirmələri

SSH menecerindəki *Yönləndirmələr* bağlantının port yönləndirmələrini siyahılayır. *Əlavə et*, *Düzəlt* və *Sil*
siyahını dəyişir, o isə saxladığınız zaman bağlantı ilə birlikdə saxlanır.

![Port yönləndirmələri pəncərəsi: iki yerli yönləndirmə, bir uzaq və bir dinamik SOCKS, Əlavə et, Düzəlt və Sil ilə](shots/port-forwards.svg)

| Növ | Nə edir |
|---|---|
| *Yerli (-L)* | Bu maşındakı port serverdən çatılan təyinata aparır |
| *Uzaq (-R)* | Serverdəki port bu maşından çatılan təyinata aparır |
| *Dinamik, SOCKS (-D)* | Bu maşındakı port server vasitəsilə SOCKS proksisidir |

*Dinləmə ünvanı* və *Dinləmə portu* bağlantıları gözləyən uc, *Təyinat hostu* və *Təyinat portu* isə onların
göndərildiyi yerdir. Dinamik yönləndirmənin təyinatı yoxdur.

## Saxlanmış bağlantılar

*Utilitlər > Saxlanmış bağlantılar* hər protokolun saxlanmış bağlantılarını bir pəncərədə siyahılayır. *Qoşul*
kursorun altındakını açır, *Düzəlt* onu dəyişir, *Əlavə et* yenisini yaradır, *Sil* isə silir. Dəyişikliklər
*OK* ilə çıxdıqda saxlanır.

![Saxlanmış bağlantılar pəncərəsi: SFTP, FTP, SMB və S3 üzərindən beş bağlantı, hər biri adı, protokolu və serveri ilə](shots/saved-links.svg)

*Utilitlər > Ayrıl*, `Alt+H`, bağlantını bağlayır; onu göstərən panel diskə qayıdır.
