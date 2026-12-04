# Diskdən başqa yerlər

Panel diskinizin qovluqlarından çoxunu göstərə bilər. Harada olmasından asılı olmayaraq, fayllara eyni qaydada
baxılır, onlar redaktə edilir, köçürülür və silinir.

## Arxivlər

Arxiv üzərində, məsələn zip və ya tar faylında, `Enter` qovluq kimi onun içinə daxil olur. Fayllardan onu çıxarmaq və ya
ona əlavə etmək `F5` ilə edilir. Yaratmaq və çıxarmaq [Arxivlər](archives.md) bölməsindədir.

## Serverlər, konteynerlər və cihazlar

*Utilitlər > Bağlantı* panelə başqa maşını və ya xidməti açır. Hər bənd yenidən qoşulmaq üçün etdiyiniz
qoşulmaların siyahısını saxlayır; onun pəncərəsi [Bağlantılar](connections.md) bölməsində təsvir olunub.

| Bənd | Nəyə çatır |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | SSH vasitəsilə server |
| *FTP* | FTP və ya FTPS serveri |
| *SMB* | Windows şəbəkə qovluğu |
| *S3* | S3-də və ya uyğun xidmətdə bucket |
| *Docker konteyneri*, *Podman konteyneri* | İşləyən konteynerin içindəki fayllar |
| *Android cihazı* | Telefon və ya planşet, `adb` vasitəsilə |
| *rclone uzaq yeri* | `rclone`-da qurulmuş istənilən uzaq yer, məsələn Google Drive və ya Dropbox |
| *GVfs/KIO bağlantısı* | İş masasının çata bildiyi hər şey, məsələn MTP ilə telefon və ya WebDAV serveri |

Bəndin ehtiyac duyduğu proqram quraşdırılmayıbsa, o boz olur; alət məsləhəti proqramın adını göstərir.

Qovluq soruşulan yerdə ünvan da yaza bilərsiniz, məsələn `sftp://user@host/dir` və ya `smb://host/share`.

*Utilitlər > Uzaq shell* serverdə, konteynerdə və ya cihazda shell açır. *Utilitlər > Ayrıl*, `Alt+H`, bağlantını
bağlayır; onu göstərən panel diskə qayıdır.

## Həcmlər

*Disk > Həcmlər* disklər və çıxarıla bilən daşıyıcıları sadalayır, onları qoşur, ayırır və çıxarır.

![Həcmlər pəncərəsi: üç həcm, onların növü, nə qədər dolu olduğu, boş yeri və ölçüsü](shots/volumes.svg)

### Disk obrazları

Disk obrazı, `.iso` və ya `.img` faylı, üzərində `Enter`, ya da kursor onun üzərində olanda *Disk > Obrazı qoş* onu
yalnız oxumaq üçün qoşur və paneldə açır. *Disk > Obrazı ayır*, obrazın içində və ya üzərində, onu yenidən ayırır və
onun içində olan panelləri obraz faylına qaytarır. Bu, əksər iş masalarında işləyən udisks2 tələb edir;
parametrlərin [Fayl panelləri](settings.md#fayl-panelləri) səhifəsindəki *ENTER disk obrazlarını qoşur* `Enter`-in bu
işini söndürür.

## Zibil qutusu

![Paneldə Zibil qutusu: bir qovluq və silinmiş dörd fayl, kursorun altındakının haradan gəldiyi və nə vaxt silindiyi](shots/trash.svg)

Parametrlərin [Fayl panelləri](settings.md#fayl-panelləri) səhifəsində *F8 Zibil qutusuna köçürür* işarələnibsə, `F8`
diskdəki faylları silmək əvəzinə Zibil qutusuna köçürür. Onda [Sil](file-operations.md#silmə) pəncərəsində *Zibil
qutusuna köçür* işarələnmiş olur; faylları birdəfəlik silmək üçün işarəni götürün. [Geri al](file-operations.md#geri-alma),
`Ctrl+Z`, Zibil qutusuna sonuncu köçürməni geri qaytarır.

*Disk > Zibil qutusu* və ya zibil qabına cüt klik Zibil qutusundakı faylları aktiv paneldə göstərir. Panelin altındakı
sətir kursorun altındakı faylın haradan gəldiyini və nə vaxt silindiyini deyir.

- *Fayl > Zibil qutusundan bərpa et* seçilmiş faylları gəldikləri yerə qaytarır.
- Orada `F8` onları birdəfəlik silir.
- `F5` onları hər hansı qovluqdan olduğu kimi kənara köçürür.

*Disk > Zibil qutusunu boşalt* soruşduqdan sonra Zibil qutusundakı hər şeyi birdəfəlik silir.

## Əlfəcinlər

`Alt+F1` və `Alt+F2` sol və sağ panel üçün, `Alt+C` isə aktiv panel üçün əlfəcinə qoyulmuş qovluqların siyahısını
açır. Siyahının düymələri [Əlfəcinlər](bookmarks.md) bölməsindədir.
