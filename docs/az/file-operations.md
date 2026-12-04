# Fayl əməliyyatları

Kopyalama, köçürmə, link yaratma, bölmə və kodlaşdırma seçmə üzərində işləyir: aktiv panelin işarələnmiş fayllarında,
heç nə işarələnməyibsə kursorun altındakı faylda. Əksəriyyəti nəticənin qoyulacağı yer kimi digər panelin qovluğu ilə
açılır.

## Kopyalama və köçürmə

`F5` seçməni kopyalayır, `F6` isə adını dəyişir və ya köçürür. Hər ikisi eyni pəncərəni açır: hara köçürüləcəyini
bildirən sətir, kopyalama rejimləri və dörd seçim.

![Kopya pəncərəsi: hara kopyalamaq, orada artıq olan fayllarla nə etmək və dörd seçim](shots/copy.svg)

### Hara

Sətirdə yazdığınız şey nəyin baş verəcəyini müəyyən edir:

| Yazdığınız | Mənası |
|---|---|
| Mövcud qovluq və ya `/` ilə bitən ad | Fayllar həmin qovluğa qoyulur |
| `*` və ya `?` olan ad | Hər faylın adı gedəcəyi yerdə bu maskaya görə dəyişdirilir |
| Bir fayl seçilibsə, hər hansı başqa ad | Faylın yeni adı |
| Bir neçə fayl seçilibsə, hər hansı başqa ad | Yaradılacaq və içinə kopyalanacaq qovluq |

Maska ada və genişlənməyə ayrı-ayrılıqda tətbiq olunur: `*.bak` hər fayla `bak` genişlənməsini verir. Nöqtəsi olmayan
maska bütün adı əhatə edir, ona görə `*` hər adı olduğu kimi saxlayır.

`F10` və ya *Ağac* düyməsi qovluğu ağacdan seçir. Sətirdə `Down` əvvəllər kopyaladığınız yerlərin tarixçəsini açır.

### Orada artıq olan fayllarla nə etmək

| Rejim | Nə edir |
|---|---|
| *Bütün mövcud faylların üzərinə yaz* | Soruşmadan əvəz edir |
| *Bütün mövcud fayllara əlavə et* | Hər faylı orada olanın sonuna əlavə edir |
| *Üzərinə yazmağı soruş* | Hər biri üçün soruşur. Cavab qalanların hamısı üçün də qüvvədə qala bilər |
| *Bütün mövcud faylları burax* | Onlara toxunmur və qalanları kopyalayır |
| *Köhnə faylları yenilə* | Faylı yalnız kopyalanan daha yeni olduqda əvəz edir |

Soruşduqda *Ad dəyiş* kopyaya başqa ad verməyə imkan verir.

### Seçimlər

- *Boş disk yerini yoxla* hədəfdə yer azdırsa, kopyalamadan əvvəl dayandırır.
- *Atributları qoru* kopyalarda icazələri, sahibi və vaxtları saxlayır. Saxlanıla bilməyənlər bildirilir; kopyalama
  özü uğurla başa çatır.
- *Linkləri izlə* linkin özünü yox, onun göstərdiyini kopyalayır.
- *Mənbə fayllarını sil* orijinalları kopyalandıqdan sonra silir, beləliklə kopyalama köçürməyə çevrilir.

Rejim və seçimlər Navigator-dan çıxanadək yadda qalır.

### İş gedərkən

İrəliləyiş pəncərəsi sürəti və qalan vaxtı göstərir. *Fon* kopyalamanı arxa plana göndərir ki, işləməyə davam
edəsiniz: menyu zolağında faiz görünür, ona klik pəncərəni geri qaytarır. Kopyalamanın arxa planda olarkən sualı
olarsa, faizin yanında `?` görünür və sizi gözləyir. *Dayandır* kopyalamadan əl çəkməzdən əvvəl soruşur.

Kopyalanmış fayllar işarəsini itirir; buraxılmış fayllar işarəsini saxlayır.

`Ctrl+Z` kopyalamanı geri qaytarır; bax: [Geri alma](#geri-alma).

## Qovluq yaratma

`F7` aktiv paneldə qovluq yaradır. Yoldakı bütün qovluqları yaratmaq üçün `a/b/c` kimi yol yazın, bir neçəsini
yaratmaq üçün isə adları `;` ilə ayırın.

![Qovluq yarat pəncərəsi, ad üçün sətirlə](shots/make-directory.svg)

## Tez ad dəyişmə

`Shift+F6` və ya *Fayl > Ad dəyişmə alətləri > Tez ad dəyişmə* kursorun altındakı faylın yeni adını kiçik pəncərədə
soruşur. O, bir faylın adını olduğu yerdə dəyişir; faylı köçürmək və ya bir neçəsinin adını maska ilə dəyişmək üçün
`F6` işlədin.

## Çoxlu ad dəyişmə

`Alt+A` və ya *Fayl > Ad dəyişmə alətləri > Çoxlu ad dəyişmə* işarələnmiş faylların adını bir nümunə ilə dəyişir.
Aşağı yarıdakı siyahı heç nə edilməzdən əvvəl hər yeni adı göstərir, onun altındakı sətir isə ad işlənə bilmədikdə
nəyin səhv olduğunu bildirir: boş ad, içində `/` olan ad, iki fayla verilmiş eyni ad və ya artıq tutulmuş ad.

![Çoxlu ad dəyişmə pəncərəsi: maskalar, axtarış və əvəzləmə, seçimlər, sayğac, köhnə və yeni adların siyahısı](shots/multi-rename.svg)

Yeni ad üç addımda düzəldilir.

**Maskalar.** *Ad maskası* adı, *Genişlənmə maskası* isə genişlənməni qurur. Mətn olduğu kimi götürülür, kvadrat
mötərizədəki yer tutucu isə əvəz olunur:

| Yer tutucu | Mənası |
|---|---|
| `[N]` | Genişlənməsiz köhnə ad |
| `[N3]` | Onun üçüncü simvolu |
| `[N2-5]` | Onun ikinci–beşinci simvolları |
| `[N2-]` | İkinci simvoldan başlayaraq |
| `[N2,4]` | İkincidən başlayaraq dörd simvol |
| `[N-3-]` | Son üç simvol |
| `[E]` | Köhnə genişlənmə, eyni üsullarla kəsilir |
| `[P]` | Faylın olduğu qovluğun adı, eyni üsullarla kəsilir |
| `[C]` | *Sayğac*, *Addım* və *Rəqəmlər*-dən alınan sayğac |
| `[C10+5:3]` | 10-dan başlayan, 5 addımla artan və üç rəqəmli sayğac: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Faylın dəyişdirilmə tarixi və vaxtı |
| `[[]` `[]]` | `[` və `]` |

Boş genişlənmə maskası adı nöqtəsiz qoyur.

**Axtarış və əvəzləmə.** *Axtarılan* və *Əvəz mətni* maskaların düzəltdiyi bütün ad üzərində işləyir.

- *Requlyar ifadə* axtarışı requlyar ifadə kimi qəbul edir; onda əvəzləmədə qrup üçün `\1` işlətmək olar.
- *Hərf registrinə həssas* böyük və kiçik hərfləri fərqləndirir.
- *Yalnız ilk uyğunluq* hər addə hamısını yox, bir uyğunluğu əvəz edir.

**Registr.** *Dəyişməz*, *kiçik*, *BÖYÜK*, *Sözlər Böyük* və ya *Yalnız ilk*.

*Adları təmizlə* adları üç addımdan əvvəl düzəldir: UTF-8 olmayan baytlar seçdiyiniz *Kod səhifəsi*-ndə oxunur,
idarəetmə simvolları `_` olur, bir qovluqda yalnız registrlə fərqlənən adlar nömrələnir.

Adı eyni çıxan fayla toxunulmur. Fayllar arasında yer dəyişən adlar, yəni `a`-dan `b`-yə və `b`-dən `a`-ya, düzgün
dəyişdirilir.

### Təmizlənməsi lazım olan adlar

*Fayl > Ad dəyişmə alətləri > Pis adları seç* paneldə adını *Adları təmizlə*-nin dəyişəcəyi hər faylı işarələyir:
adı etibarlı UTF-8 olmayan, parçalanmış Unicode formasında yazılmış, içində idarəetmə simvolu olan və yalnız
böyük-kiçik hərflə başqasından fərqlənən adlar. İşarəsi qoyulmuş *Adları təmizlə* ilə `Alt+A` sonra onların adını dəyişir.

## Silmə

`F8` və ya boş əmr sətri ilə `Del` soruşduqdan sonra seçməni silir. `Shift+F8`, `Shift+Del` və ya *Fayl > Tək faylı
sil* nəyin işarələndiyindən asılı olmayaraq kursorun altındakı faylı silir.

![Sil pəncərəsi faylın silinib-silinməyəcəyini soruşur, Rekursiv silmə seçimi ilə](shots/erase.svg)

- *Rekursiv silmə* qovluqları içindəkilərlə birlikdə hər biri barədə soruşmadan silir.
- *Zibil qutusuna köçür* [Zibil qutusu](drives.md#zibil-qutusu) işlədildikdə göstərilir. İşarəsi götürülsə, fayllar birdəfəlik silinir.

*Rekursiv silmə* olmadan boş olmayan qovluq və yazma icazəniz olmayan fayllar barədə soruşulur; hər sual qalanların
hamısı üçün cavablandırıla bilər. Hansı sualların verildiyi parametrlərin [Təsdiqlər](settings.md#təsdiqlər)
səhifəsində təyin olunur.

Uzun silmə, kopyalama kimi, arxa plana göndərilə bilər.

## Geri alma

`Ctrl+Z` və ya *Fayl > Fayl əməliyyatını geri al* son fayl əməliyyatını, yenidən basdıqda ondan əvvəlkini geri
qaytarır, əlliyə qədər. Nə edəcəyini bildirir və əvvəlcə soruşur.

| Əməliyyat | Geri alma nə edir |
|---|---|
| Kopyalama, `F5` və ya yapışdırma | Kopyalamanın yaratdığını silir, lakin yalnız o vaxtdan heç nəyin dəyişmədiyi faylları: diskdə Zibil qutusuna, başqa yerdə birdəfəlik |
| Köçürmə, `F6` və ya kəs və yapışdır | Faylları geri köçürür |
| Ad dəyişmə, `F6`, `Alt+F6`, `Shift+F6` və ya `Alt+A` | Köhnə adları qaytarır |
| [Zibil qutusu](drives.md#zibil-qutusu)-na silmə | Faylları Zibil qutusundan bərpa edir |
| `F7`-nin yeni qovluğu | Hələ boşdursa, onu silir |

Kopyalama və ya köçürmənin əvəz etdiyi fayl birdəfəlik itir və sual neçə belə fayl olduğunu bildirir. Birdəfəlik
silmə, atributlar və linklər geri alına bilməz, arxivə və ya arxivdən kopyalama və köçürmə də. Əməliyyatlar siyahısı
Navigator-dan çıxanadək qalır və bütün fayl meneceri pəncərələri üçün ortaqdır. Əmr sətrində mətn olarkən `Ctrl+Z`
əmr sətrinə buraxılır.

## Fayl atributları

`Alt+E` seçmənin atributlarını dəyişir. Yalnız dəyişdirdiyiniz tətbiq olunur, ona görə başqa cəhətlərdən fərqli
fayllar öz fərqlərini saxlayır. *Rekursiv* dəyişikliyi qovluqların içindəkilərə də tətbiq edir.

![Fayl atributları pəncərəsi Rejim səhifəsində: icazə bitləri, səkkizlik rejim, istifadəçi, qrup və tarix](shots/file-attributes.svg)

- *Rejim* icazələri saxlayır: sahib, qrup və digərləri üçün oxuma, yazma və icra şəbəkəsi, eyni zamanda səkkizlik
  ədəd, sahib və qrup, tarix və vaxt. Şəbəkədə `R`, `W` və `X` bütün sətri işarələyir.
- *ACL* rejimdən əlavə giriş nəzarət qeydlərini siyahılayır, əlavə edir, düzəldir və silir.
- *Xattr* genişlədilmiş atributları siyahılayır.
- *Bayraqlar* fayl sisteminin dəyişməz və yalnız əlavə edilən kimi bayraqlarını saxlayır.

`?` göstərən xana faylların orada fərqləndiyini bildirir; hər faylı olduğu kimi saxlamaq üçün ona toxunmayın.

### ACL qeydləri

*ACL* səhifəsində *Əlavə et* və *Düzəlt* bir qeydi açır. *Növ* onun istifadəçi, yoxsa qrup olduğunu, *Ad* hansı
olduğunu bildirir, *İcazələr* isə *Oxu*, *Yaz* və *İcra*-dır. *Defolt, yeni fayllar miras alır* onu qovluğun defolt
qeydi edir: qovluğun içində yaradılanlar onu miras alır.

### Genişlədilmiş atributlar

*Xattr* səhifəsində *Əlavə et* və *Düzəlt* bir atributu, onun *Ad* və *Dəyər*-ini açır. Dəyər mətn, yaxud `0x` və
onaltılıq rəqəmlər, yaxud `0s` və base64-dür. Dəyərin ətrafındakı dırnaqlar onu mətn saxlayır.

## Linklər

`Shift+F5` seçmənin linklərini göstərdiyiniz qovluqda yaradır.

![Link yarat pəncərəsi: linkin hara düşəcəyi, simvolik və ya sərt, və Nisbi link seçimi](shots/links.svg)

- *Simvolik link* orijinalın yolunu saxlayan kiçik fayl yaradır. O, qovluğa və başqa diskə işarə edə bilər.
- *Sərt link* fayla ikinci ad verir. Yalnız fayllar üçün və yalnız eyni fayl sistemində işləyir.
- *Nisbi link* yolu linkə nisbətən yazır, ona görə link və orijinal birlikdə köçürülə bilər. Yalnız simvolik
  linklərə tətbiq olunur.

*Fayl > Bağlantılar* daha çoxunu verir: linkin hara göstərdiyini düzəltmək, linkləri nisbi və ya mütləq etmək, qırıq
linkləri işarələmək və sərt linkli faylın hər adını göstərmək.

### Linklərin hara göstərdiyini dəyişmə

*Fayl > Bağlantılar > Linkin hədəfini düzəlt* seçilmiş simvolik linkləri dəyişir.

- Bir link seçiləndə, sətir onun hədəfini düzəltmək üçün saxlayır. *Nisbi link* yeni hədəfi linkə nisbətən yazır.
- Bir neçəsi seçiləndə, *Axtarılan* və *Əvəz mətni* hər hədəfin eyni hissəsini dəyişir, köçmüş ağacın tələb etdiyi
  budur.

*Nisbi et* və *Mütləq et* hər seçilmiş linkin hədəfini, eyni fayla çatmaqla, o biri formada yenidən yazır. *Qırıq
linkləri seç* paneldə heç yerə göstərməyən hər linki işarələyir: nişanlar göstərilmədikdə siyahıda `!` ilə qeyd
olunanları.

### Faylın hər adı

Sərt linkləri olan faylın bir neçə adı var, bəlkə də müxtəlif qovluqlarda. *Fayl > Bağlantılar > Sərt linkləri
göstər* kursorun altındakı faylın fayl sistemindəki hər adını tapır və onları paneldə siyahılayır, necə ki [Fayl
axtar](panels.md#fayl-axtarışı) tapdıqlarını siyahılayır; `..` üzərində `Enter` geri qayıdır. Oxuya bilmədiyiniz
qovluqlar keçilir, ona görə faylın olduğundan az ad tapıla bilər. Ətraflı görünüşün *Bağlantılar* sütunu faylın
neçə adı olduğunu göstərir.

## Bölmə və birləşdirmə

*Fayl > Böl/birləşdir* kursorun altındakı faylla işləyir və ikisindən hansını edəcəyini faylın adı müəyyən edir.

### Bölmə

İstənilən adi fayl göstərdiyiniz qovluqda `NAME.001`, `NAME.002` və s. adlı hissələrə bölünür.

![Faylı böl pəncərəsi: hissələrin harada olacağı, hissənin ölçüsü və yoxlama cəmi faylı seçimi](shots/split.svg)

- *Hissə ölçüsü* hər hissənin ölçüsüdür: bayt sayı, yaxud `100M` və ya `1.44M` kimi ədəd və ardınca `K`, `M` və ya
  `G`.
- *Yoxlama cəmi faylı yaz (.crc)* həm də faylın adını, ölçüsünü və yoxlama cəmini saxlayan `NAME.crc` yazır. Onunla
  birləşdirilmiş fayl yoxlana bilər.

Bir hissədən böyük olmayan fayl bölünmür. Bu hissələri Total Commander, Double Commander və 7-Zip birləşdirə bilər.

### Birləşdirmə

Dəstin hissəsində (`NAME.001`) və ya `NAME.crc`-sində əmr faylı göstərdiyiniz qovluqda yenidən bir yerə yığır. O,
hissələri biri çatışmayanadək sıra ilə oxuyur. `.crc` faylı ilə nəticəni də yoxlayır; yoxlama cəmi uyğun gəlmirsə,
fayl saxlanılır və sizə bildirilir.

## UU kodlaşdırma və deşifrə

UU kodlaşdırma istənilən faylı yalnız mətnə icazə verilən yerə göndərilə bilən sadə mətnə çevirir.

### Kodlaşdırma

`Ctrl+F7` kursorun altındakı faylı `NAME.uue` faylına kodlaşdırır. Böyük fayl hər biri ayrı fayl olmaqla hissələrlə
yazılır.

![UU kodlaşdırma pəncərəsi: yazılacaq fayl, prefikslər, yoxlama səviyyəsi, hissədə sətir sayı və sətir sonları](shots/uu-encode.svg)

- *Prefikslər* verilənlərdən əvvəl sətirlər əlavə edir: faylın tarixi və vaxtı, işlədilən simvol cədvəli və
  statistika.
- *Yoxlama səviyyəsi* deşifrə zamanı zədənin tapılması üçün yoxlama cəmləri əlavə edir: yoxdur, bütün fayl üçün, hər
  hissə üçün, hər sətir üçün və ya 64 bitlik.
- *Hissədə sətir sayı* bir hissəyə neçə verilən sətri düşdüyüdür.
- *Hədəf faylın formatı* sətirlərin necə bitdiyini seçir: DOS-da olduğu kimi və ya UNIX-də olduğu kimi.

### Deşifrə

`Ctrl+F8` kursorun altındakı faylı göstərdiyiniz qovluğa deşifrə edir. Bir fayl bir neçə kodlaşdırılmış faylı və
onların hissələrini istənilən ardıcıllıqla saxlaya bilər.

- *Mövcud faylları yoxla* artıq orada olan faylı əvəz etməzdən əvvəl soruşur.
- *Xəta mesajlarını göstər* verilənlərdə tapılan hər xətanı göstərir.
- *Zədələnmiş faylları saxla* verilənləri zədələnmiş olsa belə faylı yazır.

## Yoxlama cəmləri

Yoxlama cəmi siyahısı hər faylın özətini saxlayır ki, fayllar sonradan zədə və ya dəyişiklik üçün yoxlanıla bilsin.

![Yoxlama cəmlərini hesabla pəncərəsi: beş alqoritm, bir siyahı və ya hər fayla bir siyahı, və siyahının adı](shots/checksums.svg)

*Fayl > Kodlaşdırma > Yoxlama cəmləri > Hesabla* işarələnmiş faylları və işarələnmiş qovluğun içindəki hər şeyi
hash-ləyir.

- *Alqoritm* *MD5*, *SHA-1*, *SHA-256*, *SHA-512* və ya *BLAKE2b*-dir.
- *Bütün fayllar üçün bir siyahı* *Siyahı faylı* sətrində adı verilən bir siyahı yazır. *Hər fayla öz siyahısı* hər
  faylın yanında siyahı yazır.

*Yoxla* işarələnmiş siyahıları və ya kursorun altındakı siyahını oxuyur, onların adını çəkdiyi faylları yenidən
hash-ləyir və neçəsinin uyğun gəldiyini bildirir. Uyğun gəlməyən və ya çatışmayan fayllar *Problemlər* altında
siyahılanır.

Siyahılar `md5sum`, `sha256sum` və onların qohumlarının yazdığı və yoxladığı siyahılardır, ona görə hər iki tərəf
digərininkini yoxlaya bilər. Siyahının alqoritmi `.sha256sum`, `.sha256` və ya `SHA256SUMS` kimi adından, yoxsa
özətlərinin uzunluğundan bilinir.

## Şifrələmə

*Fayl > Kodlaşdırma > Şifrələmə* faylları GnuPG (`gpg`) və ya `age` ilə şifrələyir və deşifrə edir. Quraşdırılmamış
proqram solğun göstərilir.

![Faylları şifrələ pəncərəsi: proqram, parol ifadəsi və ya alıcıların açarları və iki seçim](shots/encryption.svg)

*Şifrələ* işarələnmiş faylları və işarələnmiş qovluğun içindəki hər şeyi şifrələyir. Hər fayl öz yanında
`NAME.gpg` və ya `NAME.age` kimi yazılır.

- *Proqram* *GnuPG (gpg)* və ya *age*-dir.
- *Kimə şifrələ* iki dəfə yazılan *Parol ifadəsi*-nə və ya *Alıcıların açarları*-na. Alıcılar boşluqla ayrılır: gpg
  üçün açar ID-ləri və ya barmaq izləri, age üçün açarlar və ya açar faylları. *Açarlar...* gpg-nin açarlarından
  seçir.
- *ASCII zireh* şifrələnmiş faylları mətn kimi yazır; gpg onları `NAME.asc` adlandırır.
- *Orijinalları sil* şifrələnmiş nüsxə yazıldıqdan sonra hər faylı silir.

*Deşifrə et* işarələnmiş şifrələnmiş faylları və ya kursorun altındakıları emal edir və hər birini öz yanında
sonluqsuz adla geri yazır. Parol ifadəsi yalnız fayl tələb etdikdə və hamısı üçün bir dəfə soruşulur.

## Mətni çevirmə

*Fayl > Kodlaşdırma > Mətni çevir* işarələnmiş mətn fayllarını və ya kursorun altındakını başqa kodlaşdırmada və ya
başqa sətir sonları ilə yenidən yazır. Hər fayl olduğu yerdə dəyişdirilir.

![Mətn fayllarını çevir pəncərəsi: yazılacaq kodlaşdırma, digər faylların necə oxunacağı və sətir sonları](shots/convert-text.svg)

- *Kodlaşdırma* faylların yazıldığı kodlaşdırmadır.
- *UTF-8 olmayanı belə oxu* UTF-8 olmayan və bayt sırası işarəsi olmayan fayl üçün qəbul edilən kodlaşdırmadır.
  Heç biri seçilməyibsə, belə fayla toxunulmur.
- *Sətir sonları*: *Hər sətrinkini saxla*, *LF (Unix)*, *CRLF (DOS, Windows)* və ya *CR (klassik Mac)*.
- *Fayl vaxtlarını saxla* hər yenidən yazılmış fayla əvvəlki vaxtını verir.

İkilik görünən fayla, seçilmiş kodlaşdırmanın mətnini yaza bilmədiyi fayla və çox böyük fayla toxunulmur və səbəb
bildirilir. Dəyişməz çıxacaq fayl yazılmır.

## Bununla aç

*Fayl > Bununla aç* kursorun altındakı faylı masaüstünün tətbiqlərindən birində açır; tətbiq onun növünü emal
edənlərin siyahısından, adi olanı birinci olmaqla seçilir.

- *Digər tətbiqlər* quraşdırılmış hər digər tətbiqi siyahılayır.
- *Defolt et* növün bundan sonra hansı tətbiqdə açılacağını seçir və heç nə açmır.
- *Əmr...* öz əmr sətrinizi soruşur. İçindəki `!.!` faylı bildirir; o olmasa, faylın adı sona qoyulur. Əmr konsolda
  işləyir və hər genişlənmə işlədilən əmrlərin tarixçəsini saxlayır.

O, masaüstünün `gio`-sunu və ya KDE alətlərini tələb edir; parametrlərin [Rabitə](settings.md#rabitə)
səhifəsində *Masaüstü inteqrasiyası* bölməsinə baxın. Serverdəki fayl əvvəlcə gətirilir. Tətbiqin dəyişdirdikləri geri
göndərilmir; *Əmr...*-in dəyişdirdikləri isə əmr bitəndən sonra göndərilir.

`extensions.ini`-də heç bir qeydin qəbul etmədiyi fayl üzərində `Enter` də onu masaüstünün tətbiqində açır, bunun
üçün [Fayl panelləri](settings.md#fayl-panelləri) səhifəsində *Digər faylları masaüstünə ver* işarələnməlidir.

## Çap

`Ctrl+F9` və ya *Fayl > Çap et* soruşduqdan sonra seçilmiş faylları çap edir. Onlar sistemin printerinə `lp`,
`lp` olmayan yerdə `lpr` vasitəsilə gedir, bunlar `$PRINTER` və ya defolt printerdə çap edir. Qovluqlar keçilir və
hər fayl printerə getdikdən sonra işarəsi götürülür. Redaktor mətnini `F8` ilə çap edir.
