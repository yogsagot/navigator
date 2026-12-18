# Musiqi

music plagini mahnılarınızın teqlərini oxuyur – MP3, FLAC, Ogg, Opus, M4A və başqaları –, onları panellərdə göstərir, mahnıların adını onlara görə dəyişir və onları redaktə edir.

## Panellərdə

*Sütunları qur* qutusu (`Alt+K`) təfsilatlı görünüş üçün *İfaçı*, *Albom*, *Başlıq*, *Trek* (`3/12`) və *Uzunluq* (`3:45`) sütunlarını verir, əvvəlcə hamısı söndürülüb. `Alt+B` (sıralama qaydası) *alboma və trekə görə* verir: albomun ifaçısına, alboma, diskə və trekə görə, albomun səsləndiyi ardıcıllıqla.

Mahnılar yalnız bu sütunlardan biri göstərilərkən və ya panel alboma görə sıralanarkən oxunur, buna görə onlardan istifadə etmədiyiniz qovluq heç nəyə başa gəlmir.

## Teqlərə görə adını dəyiş

Mahnıları işarələyin və `Utilitlər > Plaginlər > Mahnı teqləri > Teqlərə görə adını dəyiş...` seçin (`Fayl > Ad dəyişmə alətləri` içində də var). O, çoxlu ad dəyişmə pəncərəsini (`Alt+A`) açır; hər mahnının teqləri ad maskasının sahələri olur, maska `[F:track] - [F:title]` ilə başlayır: `track01.mp3` `01 - Hells Bells.mp3` olur. Maskanı istədiyiniz kimi dəyişin:

| Sahə | Nə qoyur |
|---|---|
| `[F:artist]`, `[F:albumartist]` | İfaçını, albomun ifaçısını |
| `[F:album]`, `[F:title]`, `[F:genre]` | Albomu, mahnının adını, onun janrını |
| `[F:track]`, `[F:disc]` | Trek nömrəsini, iki rəqəm enində (`03`); disk nömrəsini |
| `[F:year]` | İli |

Teqdəki `/` (`AC/DC`) `_` olur, həmin teqi olmayan mahnı isə o sahəni boş qoyur. Pəncərənin etdiyi hər şey yerindədir: hər yeni adın önizləməsi, yoxlamalar və `Ctrl+Z`.

## Teqləri redaktə et

`Utilitlər > Plaginlər > Mahnı teqləri > Teqləri redaktə et...` və ya mahnının sağ klik menyusunda (*Plaginlər* altında) *Musiqi: teqləri redaktə et...* başlığı, ifaçını, albomu, albomun ifaçısını, ili, treki, diski və janrı göstərir. Bir neçə mahnı işarələndikdə sahə hamısında olanı göstərir, fərqləndikləri yerdə isə boş olur: yalnız dəyişdiyiniz sahələr yazılır, hər işarələnmiş mahnıya. Hamısında olan sahəni boşaltmaq həmin teqi silir.

Mahnılar ayrıca axında yazılır, çox olduqda irəliləyiş pəncərəsi ilə. `Fayl > Geri al` (`Ctrl+Z`) köhnə teqləri qaytarır.

Plaginə `mutagen` Python paketi lazımdır; onsuz əmrlər boz olur və bunu bildirir.
