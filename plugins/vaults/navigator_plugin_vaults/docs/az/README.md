# Seyflər

Seyflər plagini şifrələnmiş seyfləri paneldə açır: siz parolu verirsiniz, panel isə içindəki faylları şifrəsi açılmış
halda göstərir ki, onlarla istənilən qovluqdakı kimi işləyəsiniz. Seyfi kilidləmək onu yenidən bağlayır.

| Növ | Seyf nədir | Nə lazımdır |
|---|---|---|
| gocryptfs | İçində `gocryptfs.conf` olan qovluq | `gocryptfs` və FUSE |
| CryFS | İçində `cryfs.config` olan qovluq | `cryfs` və FUSE |
| VeraCrypt | Həcm faylı, `.hc` (və ya TrueCrypt-in `.tc` faylı) | `veracrypt` və qoşmaq icazəsi (onu sudo vasitəsilə soruşur) |

Proqramı quraşdırılmamış növ nəyi quraşdırmaq lazım olduğunu deyir.

## Açmaq

- Seyfin `gocryptfs.conf` və ya `cryfs.config` faylında, yaxud VeraCrypt həcmində `Enter`.
- `Disk > Plaginlər > Şifrələnmiş seyflər > Seyfi aç...`: kursorun altındakı seyf, ya da panelin içində olduğu seyf
  qovluğu.
- Seyfin sağ klik menyusunda (*Plaginlər* altında) *Seyfi aç...*.

Parol dialoq pəncərəsində soruşulur (səhv olubsa, yenidən) və alətə gizli şəkildə ötürülür: o heç vaxt digər
istifadəçilərin görə biləcəyi əmr sətrində görünmür. Seyf Navigator-un şəxsi qovluğunda açılır və panel ora keçir.
Açıq seyflər `Alt+F1`/`Alt+F2` siyahısında göstərilir.

## Kilidləmək

`Disk > Plaginlər > Şifrələnmiş seyflər > Seyfi kilidlə` panelin içində olduğu seyfi kilidləyir (bir neçəsi açıqdırsa,
hansını soruşur), *Hamısını kilidlə* isə hamısını kilidləyir. Onun içindəki hər panel əvvəlcə seyfin olduğu qovluğa
qayıdır ki, heç nə onu açıq saxlamasın; bir anlıq hələ məşğul olan seyf üçün cəhd yenidən edilir.

Navigator bağlananda açdığı seyflər kilidlənir. Normal bitməmiş seansın açıq qoyduğu seyf növbəti başlanğıcda
səliqəyə salınır.

## Parametrlər

`navigator.ini` faylında, `[plugin_vaults]` altında:

| Parametr | Nə edir |
|---|---|
| `enter_opens_vault` | Seyfin konfiqurasiya faylında və ya həcmində `Enter` seyfi açır (əvvəlcə yandırılıb); söndürüləndə `Enter` onu istənilən fayl kimi açır |
| `lock_on_exit` | Navigator bağlananda açıq seyfləri kilidlə (əvvəlcə yandırılıb) |
