# FTP

FTP plagini FTP və ya FTPS serverinin fayllarını paneldə açır: onlara baxın, faylları göstərin və redaktə edin,
`F5` ilə onları içəri və çölə köçürün. Heç nə quraşdırmaq lazım deyil: FTP Python-un bir hissəsidir.

## Serverin açılması

`Utilitlər > Bağlantı > FTP...` (və ya `Alt+F1`/`Alt+F2` qutusunda *Bağlantı* altında *FTP*) digər protokollarınkı kimi
bağlantı meneceri açır (Köməkdə *Bağlantılar* səhifəsi), bir əlavə sətirlə:

- *TLS ilə şifrələ (FTPS)*: işarələnibsə, sessiya və məlumatlar TLS üzərindən gedir (`ftps://`); işarələnməyibsə,
  adi FTP (`ftp://`). Yeni bağlantı işarəsiz başlayır.

Boş qalan *İstifadəçi* anonim (anonymous) kimi daxil olur. Server istədikdə parol soruşulur və onu masaüstünün açar
dəstəsində saxlamaq olar.

Əmr sətrindən: `nav ftp://user@host/dir` və ya `nav ftps://host/`.

## Nə işləyir

Siyahı, baxış, redaktə, içəri və çölə köçürmə, qovluq yaratma, adını dəyişmə, silmə və icazələrin dəyişdirilməsi
diskdəki kimi işləyir. Fayllarını `MLSD` ilə siyahılayan server onların dəqiq vaxtlarını verir; köhnə serverin
`LIST` siyahısı bacarıldığı qədər oxunur. Serverin kəsdiyi bağlantı yenidən qurulur.
