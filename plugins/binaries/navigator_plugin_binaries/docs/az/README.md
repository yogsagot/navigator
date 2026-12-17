# Binar fayllar

binaries plagini icra olunan faylın və ya kitabxananın nə olduğunu göstərir. Belə faylın üzərində `F3` onu ağac kimi
açır, eynilə `F3` JSON faylının verilənlərini göstərdiyi kimi: budağı `Enter` və ya `Right` ilə açın, `F7` ilə axtarın,
dəyəri `Ctrl+Shift+C` ilə kopyalayın. `Shift+F3` faylın baytlarına keçir, `Alt+F3` isə baytları əvvəldən göstərir.

Fayl adına görə deyil, ilk baytlarına görə tanınır, buna görə uzantısı olmayan proqram da açılır:

| Növ | Haradan gəlir |
|---|---|
| ELF | Linux, BSD sistemləri və digər Unix sistemlərinin çoxu: proqramlar, `.so` kitabxanaları, `.o` obyektləri, nüvə modulları |
| PE | Windows və EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS və iOS, o cümlədən bir neçə arxitekturanı saxlayan universal fayllar |

## Ağacda nə var

- **Fayl**: yol, ölçü və növ.
- **Başlıq**: 32 və ya 64 bit, baytların sırası, prosessor, tip (proqram, kitabxana, obyekt), giriş nöqtəsi. ELF üçün
  həm də proqram interpretatoru (dinamik əlaqələndirici).
- **Proqram başlıqları**, **Bölmələr** (ELF, PE), **Yükləmə əmrləri** və **Seqmentlər** (Mach-O): hər hissənin faylda
  və yaddaşda harada yerləşdiyi.
- **Dinamik** (ELF): faylın ehtiyac duyduğu kitabxanalar, onun öz soname-i və icra yolları.
- **Lazım olan kitabxanalar**: faylın yüklədiyi hər kitabxana və onun bu kompüterdə harada tapılacağı, ya da
  *tapılmadı*. ELF üçün bu, dinamik əlaqələndiricinin edəcəyi şeydir: icra yolları, `LD_LIBRARY_PATH`,
  `/etc/ld.so.cache` və standart qovluqlar, yalnız eyni prosessor və eyni mərtəbəlilik üçün olan kitabxana götürülür.
  **Bütün kitabxanalar yükləndi** `ldd` kimi kitabxanaların öz ehtiyaclarını da izləyir, heç nəyi işə salmadan.
  Windows faylı üçün yalnız onun öz qovluğunda axtarılır.
- **Simvollar**, **Dinamik simvollar** (ELF, Mach-O), **İdxal** və **İxrac** (PE): hər ad, onun növü və ünvanı, ya da
  onu başqa kitabxana təqdim edəndə *təyin olunmayıb*.
- **Sətirlər**: faylda oxuna bilən mətn ardıcıllıqları, `strings` onları necə tapırsa elə, hər biri öz sürüşməsinin
  altında.
- **Problemlər**: fayl zədələnəndə və ya yarımçıq kəsiləndə oxuna bilməyənlər. Oxuna bilənlər yenə də göstərilir.

Böyük fayl *Fayl oxunur* dialoq pəncərəsi altında oxunur, onu `Esc` ləğv edir. Yalnız diskdəki fayllar belə oxunur;
başqa sürücüdə `F3` baytları göstərir.

Panelin sağ klik menyusunda (*Plaginlər* altında) icra olunan faylın və ya kitabxananın üzərində *Binar fayl məlumatı*
bəndi var; o, `F3` baytları göstərməyə qurulduqda belə ağacı açır.

## Parametrlər

`Seçimlər > Parametrlər > Binar fayllar`:

| Parametr | Nə edir |
|---|---|
| *F3 icra olunan faylın məlumatını açır* | Söndürüləndə `F3` binar faylın baytlarını hər hansı fayldakı kimi göstərir; sağ klik menyusu (*Plaginlər* altında) ağacı yenə açır |
| *Ən qısa sətir* | Sətir sayılan ardıcıl simvolların ən az sayı (əvvəlcə 6) |
| *Siyahıda ən çox sətir* | Ağacın saxladığı sətirlərin ən çox sayı (əvvəlcə 50000); 0 heç birini siyahıya salmır və daha tez oxuyur |
