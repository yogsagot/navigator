# Arxivlər

Navigator arxivi qovluq kimi göstərir: zip və ya tar faylı üzərində `Enter` onun içinə keçir, içindəki fayllara baxmaq
və onları digərləri kimi çölə kopyalamaq olar. Bu səhifə arxivlərin açılması, yaradılması və çıxarılması haqqındadır.

## Arxivi açma

![Ətraflı görünüşdə panelində açılmış zip faylı: qovluqları və faylları ölçüsü, sıxılmış ölçüsü, nisbəti və tarixi ilə, kursorun altındakı faylın sıxılmış ölçüsü və nisbəti](shots/open-archive.svg)

Arxiv üzərində `Enter` və ya `Ctrl+PgDn` onun içinə keçir; yuxarıdakı `..` geri çıxarır. `Enter` arxivi adından tanıyır:
`.zip`, `.tar.gz`, `.7z`, `.deb` və bu kimilərdən. *Fayl > Arxiv > Arxivi aç* və ya `Ctrl+PgDn` kursorun altındakı
faylı adından asılı olmayaraq arxiv kimi açır; statik kitabxananın (`.a`) və ya `Enter`-in işə salacağı AppImage-in
içinə baxmaq belə olur. Parametrlərin [Fayl panelləri](settings.md#fayl-panelləri) səhifəsində *ENTER arxivi açır*
işarəsi götürülübsə, yalnız `Ctrl+PgDn` açır.

İçəridə `F5` faylları çölə kopyalayır. Formatın dəyişdirilə bildiyi yerdə `F8` faylları silir və fayllar içəri də
kopyalana bilər. Ətraflı görünüş hər faylın sıxılmış ölçüsünü və nə qədər sıxıldığını göstərir.

| Format | Nə tələb edir | Dəyişdirilə bilərmi |
|---|---|---|
| ZIP, TAR və gzip, bzip2 və ya xz ilə sıxılmış TAR | Heç nə | Bəli |
| gzip, bzip2, xz və ya lzma ilə sıxılmış tək fayl | Heç nə | Yalnız həmin bir fayl |
| zstd ilə sıxılmış TAR və ya tək fayl | `zstd` proqramı, Python 3.14-dən əvvəl | Bəli; tək fayl üçün yalnız həmin fayl |
| 7Z | 7-Zip (`7z`, `7zz` və ya `7za`) | Bəli |
| RAR | `unrar` və ya 7-Zip-in `7z` ya da `7zz`-i | Yalnız RARLAB-ın `rar`-ı ilə |
| Debian və RPM paketləri, CPIO, statik kitabxanalar (`.a`) | Heç nə | Xeyr |
| SquashFS imicləri və AppImage-lər | squashfs-tools-dan `unsquashfs` | Xeyr |

Proqram çatışmayanda `Enter` faylı işə salmaq əvəzinə hansını quraşdırmaq lazım olduğunu bildirir. Parollu arxiv
parol soruşur.

## Arxivi yoxlama

Arxivin içində *Fayl > Arxiv > Arxivi yoxla* seçilmiş faylları sona qədər oxuyur və hər birini yoxlayır, kursor
`..` üzərində olub heç nə işarələnməyibsə, bütün arxivi. Yoxlamadan keçməyən fayl adı ilə göstərilir. [Çıxar](#faylları-çıxarma)
pəncərəsindəki *Yalnız yoxla* eyni şeyi çöldən edir.

## Arxiv yaratma

`Shift+F1` və ya *Fayl > Arxiv > Arxiv yarat* seçməni yeni arxivdə yığır.

![Arxiv yarat pəncərəsi: arxivin adı, növü, sıxılma və üç seçim](shots/create-archive.svg)

- *Arxivə* arxivin adıdır. Sətir digər panelin qovluğu ilə açılır; qovluqsuz ad arxivi cari qovluqda yaradır. *Ağac*
  qovluğu ağacdan seçir. Arxiv artıq oradadırsa, ona əlavə etmək, yoxsa əvəz etmək soruşulur.
- *Arxiv növü* formatı seçir. Adın sonluğu növü izləyir və sonluq yazmaq növü seçir. Quraşdırmadığınız proqram
  tələb edən növ solğun göstərilir və düymələrin üstündəki sətir hansının lazım olduğunu bildirir.
- *Sıxılma* vaxtı ölçüyə dəyişir, *Yoxdur*-dan *Ultra*-ya qədər. Formatın olmayan səviyyələri solğundur; adi TAR-da
  heç biri yoxdur.
- *Parol* arxivi şifrələyir. O, 7-Zip quraşdırılıbsa ZIP və 7Z üçün, həmçinin RAR üçün mövcuddur. Onu ikinci dəfə
  yazmağınız xahiş olunur.

Seçimlər:

- *Yol adlarını saxla* hər faylın qovluqlarını arxivdə, təkcə adını yox, saxlayır.
- *Faylları köçür* fayllar arxivə düşdükdən sonra onları silir.
- *Linkləri izlə* linkin özünü yox, onun göstərdiyini yığır.

## Faylları çıxarma

![Faylları çıxar pəncərəsi: hara çıxarmaq, Yol adları ilə çıxar işarəli, Yalnız yoxla və OK, Ləğv et, Ağac və Kömək düymələri](shots/extract.svg)

Arxiv üzərində `Shift+F2` və ya *Fayl > Arxiv > Arxivi çıxar* onu göstərdiyiniz qovluğa açır. Arxivin içində
*Bura çıxar* seçməni açır.

- *Yol adları ilə çıxar* arxivin qovluqlarını yaradır. Onsuz hər fayl birbaşa hədəf qovluğa düşür.
- *Yalnız yoxla* arxivi xətalara görə yoxlayır və heç nə yazmır.

*Ağac* hədəf qovluğu ağacdan seçir.
