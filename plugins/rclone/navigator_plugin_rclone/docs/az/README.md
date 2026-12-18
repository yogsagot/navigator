# rclone

rclone plagini `rclone`-un tanıdığı istənilən uzaq yeri paneldə açır -- Google Drive, OneDrive, Dropbox, Box, pCloud,
Mega, Backblaze B2, WebDAV serveri və daha yetmişə yaxın: onlara baxın, faylları göstərin və redaktə edin, `F5` ilə
onları içəri və çölə köçürün. Ona `rclone` əmri lazımdır; o olmadan bəndi boz olur.

## Uzaq yerin açılması

`Utilitlər > Bağlantı > rclone uzaq yeri...` (və ya `Alt+F1`/`Alt+F2` qutusunda *Bağlantı* altında *rclone uzaq yeri*)
digər protokollarınkı kimi bağlantı meneceri açır (Köməkdə *Bağlantılar* səhifəsi). Saxlanmış bağlantılarınızın
altında o, `rclone config`-in qurduğu hər uzaq yeri növü ilə birlikdə göstərir; birini seçin və *Qoşul* düyməsini
basın. `Ctrl+R` siyahını yenidən oxuyur.

- *Uzaq yer* uzaq yerin adıdır, `rclone config` onu necə adlandırıbsa, eynilə elə.
- *Qovluq* panelin başladığı yerdir; boş olanda uzaq yerin kökü olur.
- *Konfiqurasiya...* uzaq yerləri qurmaq, dəyişmək və ya silmək üçün `rclone config`-i pəncərədə işə salır.

Şifrələnmiş saxlanan rclone konfiqurasiyası parolunu bir dəfə soruşur və onu masaüstünün açar dəstəsində saxlamaq
olar.

Əmr sətrindən: `nav rclone://REMOTE/dir`.

## Nə işləyir

Siyahı, baxış, redaktə, içəri və çölə köçürmə, qovluq yaratma, adını dəyişmə və silmə xidmətin icazə verdiyi qədər
diskdəki kimi işləyir: qovluğun adını dəyişə bilməyən uzaq yerdə qovluq köçürülür və orijinalı silinir.
