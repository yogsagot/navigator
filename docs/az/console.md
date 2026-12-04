# Əmr sətri və konsol

Panellərin altında əmr sətri, pəncərələrin arxasında isə konsol var: shell-inizin işlədiyi terminal.

## Əmr sətri

Panel klaviaturanı tutarkən yazdığınız hər şey əmr sətrinə düşür. `Enter` onu shell-də aktiv panelin qovluğunda
işlədir, nəticə isə konsolda görünür.

![Əmr sətrində yazılmış 'cat s' və onu tamamlayan iki adın siyahısı](shots/completion.svg)

| Düymə | Nə edir |
|---|---|
| `Enter` | Əmri işlədir |
| `Ctrl+Enter` | Kursorun altındakı faylın adını sətrə qoyur |
| `Ctrl+E`, `Ctrl+X` | Əvvəlki və sonrakı əmri geri çağırır |
| `Tab` | Sətirdə mətn olduqda yazılan sözü tamamlayır |
| `Esc` | Sətri təmizləyir |

Sətirdə mətn olarkən `Left`, `Right`, `Home` və `End` onu redaktə edir. Paneldə proqramın üzərində `Enter` onu
işlədir.

Əmrdən sonra panellər qovluqlarını yenidən oxuyur, əmr qovluğu dəyişibsə, aktiv panel shell-i izləyir.

## Konsol

`Ctrl+O` pəncərələri gizlədir və konsolu göstərir; `Ctrl+O` yenidən onları qaytarır. Pəncərələr gizli olarkən
düymələr shell-ə, ya da onun içində işləyən proqrama gedir.

![Konsol: shell-in dəvətində yazılmış iki əmr, ls -l və git status --short, onların çıxışı və aşağıda əmr sətri](shots/console.svg)

`Shift+PgUp` və `Shift+PgDn` konsolun göstərdiklərini geriyə doğru sürüşdürür, `Shift+Up` və `Shift+Down` isə
bir sətir sürüşdürür.

Proqram konsolda işləyərkən hər düyməni, o cümlədən `F1` və `F10`-u, o alır; əvvəlcə proqramdan onun öz yolu ilə
çıxın.

## Pəncərədə əmr

Əmr konsolda deyil, panellərin yanında öz pəncərəsində işləyə bilər. Əmr sətrini `&` ilə başladın və ya `Enter`
əvəzinə `Shift+Enter` basın.

![ssh backup@files.example.org adlı pəncərədə uzaq shell: serverin salamı və df əmri çıxışı ilə](shots/command-window.svg)

Pəncərədəki proqram başqa pəncərəni önə gətirən düymələrdən başqa hər düyməni alır. Proqram bitəndə pəncərə
çıxışı saxlayır, başlığı isə onun necə bitdiyini bildirir; `Esc` və ya `Enter` pəncərəni bağlayır. Proqram
işləyərkən pəncərəni bağlamaq proqramı dayandırır.

*Utilitlər > Uzaq shell* belə pəncərədə serverdə, konteynerdə və ya cihazda shell açır.

## Əmrin icrası

*Fayl > ƏS əmrini icra et* əmr sətrinin tarixçəsini paylaşan sətirdə əmr soruşur.

- *Pəncərədə* onu konsolda yox, öz pəncərəsində işlədir.
- *Böyüdülmüş* həmin pəncərəni bütün masaüstünün üzərində açır.
- *Modal* pəncərə bağlanana qədər klaviaturanı həmin pəncərədə saxlayır.

## Əmrlərin tarixçəsi

`Alt+F8` və ya *Utilitlər > Əmrlər tarixçəsi* yazdığınız əmrləri siyahılayır, ən yenisi sonda.

![Əmrlər tarixçəsi pəncərəsi: altı əmr, birincisi saxlanmış kimi işarələnib, və İşlət, At, Düzəlt, Kill və Ləğv et düymələri](shots/command-history.svg)

- *İşlət* və ya `Enter` kursorun altındakı əmri işlədir.
- *At* onu işlətmədən əmr sətrinə qoyur.
- *Düzəlt* onu pəncərədə dəyişir; dəyişdirilmiş əmr ən yeni olur.
- *Kill* və ya `Del` onu tarixçədən silir.

Siyahıda yazılan mətn onun üstündəki *Filtr* sətrinə düşür, siyahı isə mətni (hərf registrindən asılı olmayaraq)
ehtiva edən əmrləri göstərir; `Esc` onu təmizləyir, yanındakı *X* də təmizləyir.

*Utilitlər > Qeyri-dəqiq tarixçə axtarışı*, `Alt+Shift+F8`, burada və shell-də yazılmış əmrləri `fzf` ilə axtarır.

## Faylların tarixçələri

`Alt+PgDn` əvvəl baxılmış faylları, `Alt+PgUp` isə əvvəl redaktə olunmuş faylları siyahılayır; onlar *Utilitlər*
menyusunda *Fayl baxış tarixçəsi* və *Fayl redaktə tarixçəsi*-dir. *Aç* kursorun altındakı faylı yenidən açır,
*Yazını sil* isə onu siyahıdan çıxarır.
