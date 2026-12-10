# Qovluq ağacları

Ağac qovluqları göstərir, içindəkilər isə onların altında girinti ilə düzülür.

| Düymə | Nə edir |
|---|---|
| `Up`, `Down` | Kursoru hərəkət etdirir |
| `Right` | Qovluğu açır və ona daxil olur |
| `Left` | İçində olduğu qovluğa keçir |
| `+`, `-` və ya `Space` | Qovluğu açır və ya bağlayır |
| `*` | Bütün qovluqları açır |
| `Enter` | Qovluğu seçir |
| `Ctrl+S` | Axtarış: adın başlanğıcını yazın; `/` tapılan qovluğun içində davam edir |

Panel gizli qovluqları göstərəndə ağac da onları göstərir (`Ctrl+H`).

## Panelin yanındakı ağac

`Ctrl+T` aktiv olmayan panelin yerinə ağac qoyur. O, aktiv panelin ardınca gedir, panel isə onun ardınca: ağacda
kursoru qovluq üzərində saxlamaq həmin qovluğu paneldə göstərir. Parametrlərin [Fayl panelləri](settings.md#fayl-panelləri)
səhifəsində *Qovluğu avtomatik dəyiş* işarəsi götürülübsə, yalnız `Enter` bunu edir.

![Panelin yerindəki qovluq ağacı, qovluğun yolu və onun altında sayılan fayllar](shots/tree-panel.svg)

## Qovluğun dəyişdirilməsi

`Alt+T` aktiv panelin qovluğunu seçmək üçün pəncərədə ağac açır. *MkDir* kursorun altında qovluq yaradır, *Yenilə* isə
ağacı yenidən oxuyur.

![Qovluq seç pəncərəsi: solda kursor src üzərində olan ağac, sağda onun düymələri](shots/change-directory.svg)

## Ağac pəncərəsi

![Qovluq ağacı pəncərəsi: layihənin qovluqları, src açılıb və kursorun altındadır, aşağıda içindəki faylların sayı və ölçüsü](shots/tree-window.svg)

*Disk > Qovluq ağacı* ağacı masaüstündə öz pəncərəsində açır, siz başqa yerdə işlədiyiniz müddətdə o açıq qalır.
Qovluq üzərində `Enter` aktiv fayl menecerinin aktiv panelini ora göndərir. Pəncərənin öz *Ağac* menyusu var, onda
*Yenilə* (`Ctrl+R`), *Tez axtarış* (`Ctrl+S`) və *Bağla* bəndləri var; `Esc` də onu bağlayır.
