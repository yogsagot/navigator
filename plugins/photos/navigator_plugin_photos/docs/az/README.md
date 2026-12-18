# Fotolar

photos plagini şəklin EXIF məlumatlarında yazılanları panellərdə göstərir, şəkillərin adını çəkildikləri vaxta görə dəyişir və çoxlu şəkli bir dəfəyə çevirir. Ona Pillow, Python-un şəkil kitabxanası lazımdır (`pip install Pillow`); onsuz əmrlər boz olur və bunu bildirir.

## Panellərdə

*Sütunları qur* qutusu (`Alt+K`) təfsilatlı görünüş üçün üç sütun verir, əvvəlcə hamısı söndürülüb:

| Sütun | Nə göstərir |
|---|---|
| *Çəkilib* | Şəklin nə vaxt çəkildiyini, kameranın yazdığı kimi |
| *Kamera* | Kameranın istehsalçısını və modelini |
| *Piksel* | Onun enini və hündürlüyünü, göründüyü kimi (kameranın döndərilmiş kimi yazdığı şəkil döndərilmiş göstərilir) |

`Alt+B` (sıralama qaydası) *çəkilmə tarixinə görə* verir: əvvəlcə ən köhnədən başlayaraq şəkillər, sonra nə vaxt çəkildiyini bildirməyən fayllar.

Şəkillər yalnız bu sütunlardan biri göstərilərkən və ya panel çəkilmə tarixinə görə sıralanarkən oxunur, buna görə onlardan istifadə etmədiyiniz qovluqda plagin heç nəyə başa gəlmir. JPEG, TIFF, PNG, WebP və (Pillow-un onlar üçün plaginləri ilə) HEIC və AVIF şəkilləri oxunur.

## Çəkilmə tarixinə görə adını dəyişmək

Şəkilləri işarələyin və `Utilitlər > Plaginlər > Fotolar (EXIF) > Çəkilmə tarixinə görə adını dəyiş...` seçin və ya şəklin sağ klik menyusunda (*Plaginlər* altında) eyni bəndi seçin. O, çoxlu ad dəyişmə pəncərəsini (`Alt+A`) açır; hər şəklin çəkilmə tarixi onun vaxtı olur, ad maskası isə `[Y]-[M]-[D]_[h][m][s]`, beləliklə `IMG_4021.jpg` `2026-07-14_183302.jpg` olur. Pəncərənin etdiyi hər şey yerindədir: maskanı dəyişin (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), heç nəyin adı dəyişdirilməmişdən əvvəl hər yeni adı görün və ad dəyişməni `Ctrl+Z` ilə geri alın. Nə vaxt çəkildiyini bildirməyən şəkil öz faylının vaxtından istifadə edir.

Burada başladığınız maska pəncərənin öz maskası kimi saxlanmır: növbəti `Alt+A` orada sonuncu dəfə istifadə etdiyinizdən başlayır.

## Şəkilləri çevirmək

Şəkilləri işarələyin və `Utilitlər > Plaginlər > Fotolar (EXIF) > Şəkilləri çevir...` seçin:

| Seçim | Nə edir |
|---|---|
| *Düz çevir* | Hər şəkli kameranın onun necə tutulduğunu yazdığı kimi döndərir, beləliklə o hər yerdə düz görünür |
| *Kiçilt* | Ən uzun tərəfi verilmiş piksel sayından çox olan şəkli kiçildir; daha kiçik şəkil olduğu kimi qalır |
| *Metaməlumatı sil* | EXIF-i (kamera, parametrlər, çəkildiyi yer) və rəng profilini çıxarır. Şəkilləri paylaşmazdan əvvəl bunu edin |
| *Fayl vaxtlarını saxla* | Yeni fayllar orijinalların dəyişdirilmə vaxtlarını saxlayır |
| *Fayl formatı* | JPEG, PNG, WebP və ya TIFF kimi, yaxud hər birini öz formatında saxlayır |
| *Keyfiyyət* | JPEG və WebP üçün: 95 orijinaldan çətin seçilir, daha aşağısı daha kiçikdir |
| *Yaz* | Orijinalların üzərinə və ya adlarına şəkilçi əlavə olunmuş yeni fayllar kimi (`photo_edited.jpg`) |

JPEG-i yenidən saxlamaq hər dəfə, nə seçilməsindən asılı olmayaraq, keyfiyyətdən bir az itirir. Başqa formata çevirmək yeni fayl (`photo.png`) yazır və orijinalı saxlayır. Hər şəkil ya tam yazılır, ya da heç yazılmır: alınmayan şəkil sonda sadalanır, qalanları isə hazırlanır.
