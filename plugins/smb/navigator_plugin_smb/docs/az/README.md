# SMB (Windows paylaşımı)

SMB plagini Windows və ya Samba paylaşımının fayllarını paneldə açır: onlara baxın, faylları göstərin və redaktə edin,
`F5` ilə onları içəri və çölə köçürün. Ona `smbprotocol` Python paketi lazımdır, onu plaginin quraşdırılması gətirir.

## Paylaşımın açılması

`Utilitlər > Bağlantı > SMB (Windows paylaşımı)...` (və ya `Alt+F1`/`Alt+F2` qutusunda *Bağlantı* altında *SMB*) digər
protokollarınkı kimi bağlantı meneceri açır (Köməkdə *Bağlantılar* səhifəsi). *Paylaşım/qovluq* sətrinin ilk adı
paylaşımdır, ondan sonra gələn isə onun içindəki qovluqdur: `public/docs`. Boş qalsa, panel serverin paylaşımlarını
siyahılayır.

Server istədikdə parol soruşulur və onu masaüstünün açar dəstəsində saxlamaq olar. *İstifadəçi* olmadan Navigator qonaq
kimi və ya artıq əlinizdə olan Kerberos bileti ilə qoşulur.

Əmr sətrindən: `nav smb://user@server/share/dir`.

## Nə işləyir

Siyahı, baxış, redaktə, içəri və çölə köçürmə, qovluq yaratma, adını dəyişmə və silmə diskdəki kimi işləyir. Windows
icazələri göstərilmir və dəyişdirilmir.
