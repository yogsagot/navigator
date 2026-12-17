# Git

Git plagini git-i Navigator-a gətirir: hər faylın vəziyyəti və budaq panellərdə, həmçinin PyCharm-ın git alətləri --
deponun budaqları ilə birlikdə tarixçəsi, dəyişiklikləri hazırlamaq və commit etmək üçün pəncərə və budaqlar qutusu.
O, aktiv panelin olduğu depo üzərində işləyir və `git` əmrini özü işə salır, ona görə də yalnız quraşdırılmış git
tələb edir.

| Əmr | Düymə | Nəyi açır |
|---|---|---|
| `Utilitlər > Plaginlər > Git > Jurnal` | `Ctrl+Shift+G` | [Jurnal](#jurnal) |
| `Utilitlər > Plaginlər > Git > Commit...` | `Alt+Shift+G` | [Commit pəncərəsi](#commit-pəncərəsi) |
| `Utilitlər > Plaginlər > Git > Budaqlar...` | `Ctrl+Shift+B` | [Budaqlar](#budaqlar) |

Başqa plaginin və ya sizin öz düymə təyinatlarınızın artıq istifadə etdiyi düymə boş saxlanılır;
`Seçimlər > Konfiqurasiya > Düymə təyinatları` pəncərələrin düymələrini *Git jurnalı* və *Git commit* altında
sadalayır. Deponun xaricində əmrlər boz olur və menyu bunun səbəbini deyir. Paneldə faylın sağ klik menyusunda
(*Plaginlər* altında) *Git: bu faylın tarixçəsi* var, o, yalnız həmin faylın Jurnalını açır.

## Jurnal

Budaqlar soldadır: *Bütün budaqlar*, cari çıxarılmış budaq (*HEAD*), yerli budaqlar, uzaq budaqlar uzaq depolar üzrə
və teqlər. Birinin üzərində `Enter` onun tarixçəsini göstərir.

Commit-lər sağdadır, ən yenisi əvvəldə, hər birinin commit qrafiki, üzərindəki budaq və teqlər, mövzusu, müəllifi,
tarixi və qısa hash-i ilə. Yazılanlar onların üstündəki *Filtr* sətrinə düşür; bu sətir mövzusu, müəllifi və ya hash-i
yazılan hər sözü ehtiva edən commit-ləri saxlayır. Jurnal `Seçimlər > Parametrlər > Git` nə qədər deyirsə, o qədər commit
oxuyur (əvvəlcə 1000).

Commit-lərin altında kursorun altındakı commit (onun hash-i, müəllifi, tarixi və bütün mesajı) və onun dəyişdirdiyi
fayllar var. Fayl üzərində `Enter` və ya `F3` onu commit-dən əvvəlki versiyası ilə yan-yana göstərir.

| Düymə | Nə edir |
|---|---|
| `Tab`, `Shift+Tab` | Budaqlar, commit-lər və fayllar arasında keçir |
| `Enter` | Budaq üzərində onun tarixçəsini göstərir; commit üzərində onun fayllarına keçir; fayl üzərində onun dəyişikliklərini göstərir |
| `F3` | Kursorun altındakı fayl commit-dən əvvəlki versiyası ilə yan-yana |
| `Ctrl+A` | Bütün budaqların tarixçəsi |
| `Ctrl+R` | Deponu yenidən oxuyur |
| `Esc` | Pəncərəni bağlayır |

## Commit pəncərəsi

İş ağacındakı dəyişikliklər *Münaqişələr*, *Hazırlanmış*, *Dəyişikliklər* və *İzlənməyən* altında, hər fayl
panellərin ona verdiyi hərflə: `M` dəyişdirilib, `A` əlavə edilib, `D` silinib, `R` adı dəyişdirilib, `?` izlənmir,
`U` münaqişədədir. Həm hazırlananda, həm də ondan sonra dəyişdirilmiş fayl iki dəfə sadalanır.

| Düymə | Nə edir |
|---|---|
| `Space`, `Ins` | Kursorun altındakı faylı hazırlayır, hazırlanıbsa geri çəkir; qrupun başlığında bütün qrupu. Münaqişədəki faylı hazırlamaq onu həll edilmiş kimi işarələyir |
| `Gray +`, `Gray -` | Bütün dəyişiklikləri hazırlayır, hamısını geri çəkir |
| `Enter`, `F3` | Fayl digər versiyası ilə yan-yana: hazırlanmış fayl HEAD-dəki ilə, digərləri hazırlanmış ilə |
| `F4` | Faylı redaktə edir |
| `Ctrl+Enter` | Commit edir |
| `Ctrl+R` | İş ağacını yenidən oxuyur |

Mesajı *Mesaj* sətrində yazın və ya onun hamısını Navigator-un redaktorunda *Mesaj...* ilə yazın: onu orada saxlayın,
pəncərə onu geri götürür. Yeni commit yaratmaq əvəzinə sonuncu commit-i dəyişmək üçün *Düzəlt* qutusunu işarələyin; boş
mesaj onda sonuncu commit-in mesajı ilə doldurulur. Nəsə hazırlanana və mesaj olana qədər *Commit* boz qalır.
*Geri al...* soruşduqdan sonra kursorun altındakı faylın (və ya başlığında olduqda bütün qrupun) dəyişikliklərini geri
qaytarır; git-in izləmədiyi fayllara toxunulmur.

Pəncərə Navigator hər dəfə faylı saxlayanda və ya kopyalamanı, köçürməni və ya silməni bitirəndə iş ağacını yenidən
oxuyur.

Digər plaginlər pəncərənin *Git* menyusuna mesaj yazmaq üsulları əlavə edə bilər: assistant plaginin *Mesaj təklif et
(Assistent)...* əmri hazırlanmış dəyişikliklərdən mesaj yazır.

## Budaqlar

Budaqlar qutusu: cari çıxarılmış budaq onun başlığıdır, sonra *Yeni budaq...*, *Teqə və ya revizyaya keç...*, yerli
budaqlar və uzaq budaqlar. Budağı seçmək onunla nə etmək mümkün olduğunu açır:

- *Keç* ona keçir. Uzaq budaq onu izləyən yeni yerli budaq kimi çıxarılır.
- *Bundan yeni budaq...* oradan başlayan budaq yaradır və ona keçir.
- *Cari budağa birləşdir* onu cari çıxarılmış budağa birləşdirir. Birləşmə münaqişələrdə dayananda qutu bunu deyir:
  onları həll edin, faylları Commit pəncərəsində hazırlayın və commit edin.
- *Adını dəyiş...* yerli budağın adını dəyişir.
- *Sil* soruşduqdan sonra yerli budağı silir. Commit-ləri heç bir başqa budaqda olmayan budaq yalnız ikinci sualdan
  sonra silinir.

Git imtina edəndə (məsələn, iş ağacında keçidin üzərinə yazacağı dəyişikliklər olduqda), onun öz mesajı göstərilir.
Hər dəyişiklikdən sonra panellər və plaginin açıq pəncərələri deponu yenidən oxuyur.

## Panellərdə vəziyyət

Git iş ağacında panelin sadaladığı hər fayl və qovluq `Seçimlər > Rənglər` bölməsinin *VCS* elementlərinin rənglərində
bir hərflə bitir:

| Hərf | Mənası |
|---|---|
| `M` | Dəyişdirilib |
| `A` | Əlavə edilib (hazırlanıb) |
| `D` | Silinib |
| `R` | Adı dəyişdirilib və ya kopyalanıb |
| `?` | İzlənmir |
| `!` | Nəzərə alınmır |
| `U` | Birləşdirilməyib: həll edilməli münaqişə |

Qovluq altında dəyişənlərin ən güclü hərfini alır (`U`, sonra `M`, `D`, `R`, `A`, `?`); nəzərə alınmayan fayl öz
qovluğu barədə heç nə demir. Panelin başlığı budağı adlandırır və onun upstream budağından nə qədər irəlidə və geridə
olduğunu göstərir (`main ↑2↓1`; ayrılmış HEAD öz commit-ini göstərir), başlığın ipucu isə eyni şeyi sözlərlə deyir.
Yol oxunmayacaq qədər qısaldılmazdan əvvəl budaq yer verir.

Git hər siyahıdan sonra, plaginin öz axınında oxunur, ona görə də yavaş `git status` heç vaxt paneli saxlamır.
*Panelləri avtomatik yenilə* açıq olduqda (`Seçimlər > Fayl meneceri > Qur`), Navigator-dan kənarda edilmiş `git add`
və ya `git commit` dərhal görünür. Yalnız yerli disk oxunur, heç vaxt arxiv və ya *Tap:* siyahısı yox.

## Parametrlər

`Seçimlər > Parametrlər > Git`:

| Parametr | Nə edir |
|---|---|
| *Bir dəfəyə oxunan commit sayı* | Jurnalın neçə commit oxuduğu |
| *Commit qrafikini çək* | Mövzuların yanındakı qrafik |
| *Jurnalı bütün budaqlarda aç* | Jurnal bütün budaqların tarixçəsi ilə açılır, əks halda cari çıxarılmış budaqla |
| *Git vəziyyəti* | Hər faylın hərfi və budaq panellərdə ([Panellərdə vəziyyət](#panellərdə-vəziyyət)) |
