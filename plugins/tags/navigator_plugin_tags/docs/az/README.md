# Teqlər

Teqlər plagini fayl və qovluqlara öz sözlərinizlə ("iş", "fakturalar", "oxunacaq") teq qoymağa və onları teqə görə
yenidən tapmağa imkan verir. Teqlər KDE-nin Dolphin proqramının istifadə etdiyi teqlərdir: hər faylın yanında onun
`user.xdg.tags` genişlədilmiş atributunda saxlanılır, ona görə də Navigator-da qoyulan teq Dolphin-də görünür və əksinə,
fayl eyni növ diskdə köçürüləndə və ya daşınanda teqlər də onunla gedir.

## Teqləri görmək

- Teqli adın arxasında panellərdə `•` olur.
- *Sütunları qur* qutusunda (`Alt+K`) təfsilatlı görünüş üçün *Teqlər* sütunu var; o, əvvəlcə söndürülüdür və hər
  faylın teqlərini sadalayır.
- `Alt+B` (sıralama qaydası) *teqlərə görə* seçiminə malikdir: əvvəlcə teqli fayllar, teqlərinə görə qruplaşdırılmış,
  teqsizlər isə sonda.

## Teq qoymaq

Faylları seçin (və ya kursoru birinin üzərinə qoyun) və `Utilitlər > Plaginlər > Teqlər > Teq qoy...` və ya panelin
sağ klik menyusunda (*Plaginlər* altında) *Teqlər...* seçin. Qutu bütün faylların ortaq teqlərini vergüllə ayrılmış
şəkildə göstərir. Onları dəyişin və `Enter` basın:

- əlavə etdiyiniz teq hər seçilmiş fayla əlavə olunur;
- sildiyiniz teq hər seçilmiş fayldan götürülür;
- hər faylın digər teqlərinə toxunulmur.

Sətri təmizləmək ortaq teqləri götürür. Teqdə vergül ola bilməz.

Teqlər fayl atributları kimi yazılır (`Alt+E`), ona görə də fayllarınızı qoruyan plagin bundan imtina edə bilər, icazəniz
olmayan yerdə isə *Root kimi* təklif olunur. `Fayl > Geri al` (`Ctrl+Z`) teqləri əvvəlki halına qaytarır.

## Teqə görə axtarış

`Utilitlər > Plaginlər > Teqlər > Teqə görə axtar...` bir teq soruşur və panelin qovluğu altında həmin teqi olan hər
faylı və qovluğu, hərf registrindən asılı olmayaraq (`Red` `red`-i tapır), siyahıya alır. Siyahı axtarış siyahısıdır:
fayllarla istənilən paneldəki kimi işləyin, `..` isə sizi geri qaytarır.

## Teqlər harada işləyir

Yalnız bu kompüterin diskindəki fayllarda və yalnız fayl sisteminin genişlədilmiş atributları saxladığı yerdə. Linux-un
adi fayl sistemləri saxlayır (ext4, Btrfs, XFS və yeni nüvələrdə tmpfs); FAT və exFAT diskləri saxlamır, bəzi şəbəkə
paylaşımları da saxlamır. Oradakı faylın sadəcə teqi olmur. Arxivlərdə və uzaq panellərdə də olmur.
