# PDF alətləri

PDF alətləri paneldə seçilmiş PDF faylları üzərində işləyir: işarələnmiş fayllar və ya kursorun altındakı fayl. Onlar `Utilitlər > Plaginlər > PDF alətləri` altındadır; *Səhifələri döndər* və *Səhifələri çıxar* həm də PDF faylının sağ klik menyusundadır (*Plaginlər* altında).

Hər yeni fayl orijinalın yanına, eyni qovluğa yazılır və mövcud fayl heç vaxt üzərinə yazılmır: tutulmuş ada nömrə əlavə olunur, məsələn `merged (2).pdf`. Yeganə istisna *Orijinalı əvəz et* ilə *Səhifələri döndər*-dir. Fayl ya tam yazılır, ya da heç yazılmır; uzun əməliyyat gedişatını göstərir və dayandırıla bilər.

## Birləşdir

`Birləşdir...` seçilmiş PDF fayllarının (iki və ya daha çox) səhifələrini bir-birinin ardınca yeni fayla qoyur. Pəncərə onları səhifələrinin gələcəyi ardıcıllıqla sıralayır: birini *Yuxarı* və *Aşağı* ilə yerindən tərpədin və yeni fayla ad verin (əvvəlcə `merged.pdf`).

## Səhifələrə böl

Hər seçilmiş PDF faylının hər səhifəsi ayrıca fayl olur: `report.pdf` faylından `report-001.pdf`, `report-002.pdf` və s. alınır.

## Səhifələri çıxar

Hansı səhifələri soruşur, sonra onları yazıldıqları ardıcıllıqla, adı onlardan götürülən yeni fayla yazır: `report-p1-3,5.pdf`. Səhifələr çap pəncərəsindəki kimi yazılır: `1-3, 5, 8-` 1-dən 3-ə qədər səhifələr, 5-ci səhifə və 8-ci səhifədən sona qədərdir; `3,1` 3-cü səhifəni 1-ci səhifədən əvvəl qoyur.

## Səhifələri döndər

Hansı səhifələri (əvvəlcə hamısı) və hansı istiqamətə soruşur: saat əqrəbi istiqamətində 90 dərəcə, 180 dərəcə və ya saat əqrəbinin əksinə 90 dərəcə. Nəticə `report-rotated.pdf` faylına, *Orijinalı əvəz et* ilə isə faylın özünün üzərinə yazılır.

## Şifrələ və şifrəni aç

`Şifrələ...` parolu iki dəfə soruşur və `report-encrypted.pdf` yazır; bu fayl açılanda həmin parolu soruşur. `cryptography` Python paketi quraşdırılıbsa, AES-256 istifadə olunur; onsuz daha zəif RC4 istifadə olunur və bu barədə sizə xəbər verilir.

`Şifrəni aç...` seçilmiş şifrələnmiş PDF fayllarının parolunu soruşur və parolsuz `report-decrypted.pdf` yazır.

Parol tələb edən PDF faylı birləşdirilə, bölünə, ondan səhifə çıxarıla və ya döndərilə bilməz: əvvəlcə onun şifrəsini açın.
