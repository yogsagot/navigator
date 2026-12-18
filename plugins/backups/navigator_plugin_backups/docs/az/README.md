# Ehtiyat nüsxələr

Backups plagini [restic](https://restic.net) və [BorgBackup](https://www.borgbackup.org) depolarını paneldə açır.
Deponun snapşotları qovluqlar kimi göstərilir, hər birinin içində isə onun saxladıqları var. `F3` faylı o vaxt olduğu
kimi göstərir, `F5` isə faylları və qovluqları digər panelə köçürür: bütün snapşotu bərpa etmədən yalnız sizə lazım
olanı bərpa edə bilərsiniz. Buradan depoda heç nə dəyişdirilə bilməz.

Plagin `restic` və ya `borg` əmrini özü işə salır, ona görə də istifadə etdiyiniz quraşdırılmış olmalıdır. Əmr yoxdursa,
onun menyu bəndi boz olur və nəyi quraşdırmaq lazım olduğunu deyir.

## Deponun açılması

- `Utilitlər > Bağlantı > restic deposu...` və ya `borg deposu...`, yaxud `Alt+F1`/`Alt+F2` qutusunda *Bağlantı*
  altındakı eyni bəndlər. Deponu alətə verdiyiniz kimi yazın: `/srv/backup` kimi qovluq və ya
  `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` yaxud `ssh://ann@nas/./borg` kimi uzaq depo.
- Paneldə deponun qovluğunun üzərində sağ klik menyusunun *Plaginlər > Ehtiyat nüsxə deposu kimi aç* bəndi.

`Alt+H` (Ayrıl) onu, istənilən bağlantı kimi, bağlayır.

## Nə göstərilir

| Harada | Nə |
|---|---|
| Kök | restic: hər snapşot, çəkildiyi vaxt və qısa id-si ilə adlanır (`2026-12-08_101500_ab12cd34`). borg: hər arxiv öz adı ilə |
| Snapşotun içində | Onun saxladığı fayllar və qovluqlar, ölçüləri, vaxtları və icazələri ilə; linklər hara göstərdiklərini bildirir |

restic bir dəfəyə bir qovluq sadalayır, ona görə də hətta nəhəng snapşot da tez açılır. borg isə arxivi yalnız bütöv
sadalaya bilir, buna görə borg arxivinə ilk daxil olma onun bütün fayl adlarını oxuyur (bir dəfə: siyahı saxlanılır).
Böyük arxiv bir qədər vaxt apara bilər.

`F3` əvvəlcə bütün faylı gətirir, çünki alətlərin heç biri faylın bir hissəsini oxuya bilmir.

## Parollar

Depo şifrələnibsə, Navigator onun parolunu soruşur (borg onu parol ifadəsi adlandırır), *Açar dəstəsində saxla* isə
onu masaüstünün açar dəstəsində saxlayır. Parol alətə onun mühiti vasitəsilə (`RESTIC_PASSWORD`, `BORG_PASSPHRASE`)
çatır, heç vaxt digər proqramların görə biləcəyi əmr sətrində yox.

Mühitiniz alətə parolunu artıq verirsə (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`, `BORG_PASSCOMMAND` və
bənzərləri), heç nə soruşulmur.

Plagin restic depolarını onları kilidləmədən oxuyur (`--no-lock`), ona görə də ehtiyat nüsxə çıxarılarkən də baxa
bilir. borg üçün 1.x əmr sətri istifadə olunur.
