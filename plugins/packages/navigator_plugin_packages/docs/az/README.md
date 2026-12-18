# Paketlər

packages plagini faylın hansı quraşdırılmış paketdən gəldiyini sizə deyir və hər paketin nə quraşdırdığına baxmağa
imkan verir. O, sistemin öz paket bazasını oxuyur: Debian və Ubuntu-da dpkg-nin, Arch-da pacman-ın, Fedora və
openSUSE-də rpm-in bazasını.

## Paket sütunu

*Sütunları qur* qutusu (`Alt+K`) təfsilatlı görünüş üçün *Paket* sütununu verir, əvvəlcə söndürülüb: hər faylı
quraşdıran paket. Heç bir paketin quraşdırmadığı fayllar və bir neçə paketin paylaşdığı qovluqlar heç nə göstərmir.
`Alt+B` (sıralama qaydası) *paketə görə* verir.

Sütun ilk dəfə göstərildikdə paket bazası arxa planda oxunur; çoxlu paketi olan sistemdə bu bir neçə saniyə çəkir,
iş bitəndə sütun dolur. Baza yenidən yalnız paketlər quraşdırıldıqdan və ya silindikdən sonra oxunur.

## Bu faylın paketi

Faylın sağ klik menyusunda (*Plaginlər* altında) *Bu faylın paketi* onu hansı paketin quraşdırdığını versiyası ilə
deyir və həmin paketin bütün fayllarını axtarış siyahısı kimi göstərməyi təklif edir ki, onlara baxa və ya onları
köçürə biləsiniz; `..` qovluğa qaytarır.

`/bin` qovluğunun `/usr/bin` üçün keçid olduğu sistemdə fayl, paketinin iki yoldan hansını göstərməsindən asılı
olmayaraq tapılır.

## Quraşdırılmış paketlər

`Utilitlər > Bağlantı > Quraşdırılmış paketlər...` və ya `pkg:///` ünvanı hər quraşdırılmış paketi quraşdırılmış
ölçüsü ilə göstərən panel açır. Paketin içində onun quraşdırdığı fayllar öz qovluqlarında, indi diskdə olduqları kimi
durur: `F3` birinə baxır, `F5` isə onu kənara köçürür. Orada heç nə dəyişdirilə bilməz.

O paneldə sağ klik menyusundakı (*Plaginlər* altında) *Diskdəki fayla keç* paneli faylın həqiqətən olduğu yerə
aparır.
