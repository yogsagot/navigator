# Plaginlər

Plagin Navigator-un müəlliflərindən başqa birinin yazdığı koddur və Navigator onu başlayanda yükləyir. Plagin əmrlər,
menyu bəndləri, pəncərələr, parametrlər, panel sütunları, bağlantılar və arxiv formatları əlavə edə, yaxud əməliyyatdan
imtina edə bilər (məsələn, plagin müəyyən faylların silinməsinə mane ola bilər). Plaginlər DOS Navigator-un hissəsi
deyil, onda heç biri yox idi.

**Plagin sizin hüquqlarınızla işləyir**: o, sizin bacardığınız hər şeyi oxuya və dəyişə bilər. Plaginləri kimsə
tərəfindən oxunmuş plaginləri olan kataloqdan, yaxud etibar etdiyiniz insanlardan quraşdırın.

Plaginlərdəki hər dəyişiklik Navigator növbəti dəfə başlayanda qüvvəyə minir. Navigator işləyərkən heç vaxt plagini
yükləmir və ya boşaltmır.

## Plaginlər menyulara harada əlavə edir

Plaginlər Navigator-un menyularını uzatmır. Oyun `≡ > Oyunlar`-dadır; o, oyun plagini quraşdırılan kimi *Oyun*-un
yerini tutur və Navigator-un öz oyunu birinci gəlir. Plaginin başqa menyuya əlavə etdiyi şey həmin menyunun
*Plaginlər* alt menyusundadır (`Utilitlər > Plaginlər`, `Disk > Plaginlər`), sağ klik menyusuna əlavə etdiyi şey də
həmin menyunun *Plaginlər* alt menyusunda olduğu kimi. Hər biri yalnız hansısa plagin ora nəsə qoyanda görünür.

[Navigator-un öz plaginlərindən](#navigator-un-öz-plaginləri) birinə çevrilməzdən əvvəl Navigator-un hissəsi olan
imkan köhnə yerində qalır: *Fayl > Layihələr*, *Fayl > Kodlaşdırma > Şifrələmə*, *Redaktor > Seçimlər > Bölünmüş önbaxış*, *Redaktor > Dil serveri*, *Disk > Qovluq ölçüləri*, həmçinin
*Utilitlər > Bağlantı* və *Utilitlər > Uzaq shell* bəndləri.

## Navigator-un öz plaginləri

Bu plaginləri də Navigator-un müəllifləri yazır, lakin onlar Navigator paketlərinin hissəsi deyil: birini
[kataloqdan](#kataloq) və ya `nav plugin install ID` ilə quraşdırın. Quraşdırıldıqdan sonra onun təlimatı Kömək
məzmununun sonunda *Plaginlər* altında göstərilir.

| Plagin | Nə əlavə edir |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP və FTPS serverləri, Windows və Samba paylaşımları, Amazon S3 və uyğun yaddaşlar, rclone-un bütün uzaq yaddaşları |
| `containers`, `k8s` | Docker və Podman konteynerləri, adb ilə Android cihazları, Kubernetes pod-ları |
| `documents` | `F3`-ün səhifə kimi göstərdiyi reStructuredText, PDF, EPUB, Word, OpenDocument və başqaları |
| `encryption` | GnuPG və ya age ilə *Fayl > Kodlaşdırma > Şifrələmə* |
| `dirsizes` | *Disk > Qovluq ölçüləri*: qovluğun altında yeri nə tutur |
| `preview` | *Redaktor > Seçimlər > Bölünmüş önbaxış*: Markdown və ya HTML mətnini yanında işlənmiş göstər |
| `lsp` | *Redaktor > Dil serveri*: Mətni lsp.ini-nin onun üçün adlandırdığı dil serverində aç |
| `api` | *Utilitlər > Plaginlər > API müştərisi*: Bruno kimi göndərilən və saxlanan HTTP sorğuları, mühitlər və tarixçə ilə; Postman, OpenAPI və cURL idxalı |
| `irc` | *Utilitlər > Plaginlər > IRC müştərisi*: mIRC kimi danışılan IRC, hər kanal və şəxsi söhbət üçün bir tab, jurnallar və DCC fayl ötürmələri ilə |
| `projects` | *Fayl > Layihələr*: redaktorun yanında qovluğun ağacı, faylları vərəqlərdə |
| `processes`, `services` | Proseslərin siyahısı və sistem monitoru; sistemin xidmətləri |
| `git`, `vcs` | git-in jurnalı, commit-ləri və budaqları; git, Mercurial, Subversion və Jujutsu üçün status hərfləri |

Qalanlarını kataloq göstərir: ehtiyat nüsxələr, snapşotlar, seyflər, teqlər, fotolar, musiqi, PDF alətləri, musiqi
pleyeri, cron tapşırıqları, veb paylaşım, assistent və oyunlar.

## Plaginlər pəncərəsi

`Seçimlər > Plaginlər` hər plagini versiyası və vəziyyəti ilə göstərir:

| Vəziyyət | Mənası |
|---|---|
| İşləyir | Yüklənib və işləyir |
| Söndür | Deaktivdir; Navigator onu yükləmir |
| Uğursuz oldu | Yüklənərkən və ya başlayarkən xəta verdi və kənarda qaldı. Siyahının altındakı sətirlər əvvəlcə səbəbini deyir; [`Niyə`](#plagin-uğursuz-olanda) bütün hesabatı göstərir |
| Bu Navigator üçün deyil | Navigator-un və ya onun plagin interfeysinin başqa versiyası üçün yazılıb və yüklənmir |
| Açılışda aktiv olacaq, Açılışda sönəcək, Açılışda silinəcək, Açılışda *versiya* olacaq | Navigator-un yenidən başlamasını gözləyən dəyişiklik |

Siyahının altındakı sətirlər kursorun altındakı plagin haqqındadır: uğursuz olubsa və ya kənarda qalıbsa niyə, sonra
onun təsviri, kateqoriyası və teqləri, sonra haradan gəldiyi: Navigator tərəfindən quraşdırılıb, pip ilə quraşdırılıb,
yaxud `navigator.ini`-nin yanındakı `plugins/`-də qovluqdur.

| Düymə | Nə edir |
|---|---|
| Aktivləşdir, Deaktivləşdir | Plagini növbəti açılışdan aktiv və ya deaktiv edir. Bu, `navigator.ini`-də `[plugins]` altında yazılır |
| Sil | Navigator-un quraşdırdığı plagini silir və onun parametrlərini, verilənlər bazasındakı cədvəllərini və fayllarını da silib-silməməyi soruşur. pip ilə quraşdırılmış plagin pip ilə silinir; `plugins/`-dəki isə qovluğunu silməklə |
| Quraşdır | Plagini fayldan və ya ünvandan quraşdırır (aşağıya baxın) |
| Kataloq | [Kataloqu](#kataloq) açır |
| Parametrlər | Belə səhifəsi olan işləyən plagin üçün `Seçimlər > Parametrlər`-də plaginin səhifəsini açır |
| Niyə | Uğursuz olan və ya kənarda qalan plagin üçün: [niyə](#plagin-uğursuz-olanda), tam şəkildə |
| Yenidən aç | Dəyişikliklərin qüvvəyə minməsi üçün masaüstündəki pəncərələri saxlayaraq Navigator-u yenidən başladır. Çıxışda olduğu kimi, saxlanmamış mətnlər və fondakı işlər haqqında soruşur |
| Bağla | Pəncərəni bağlayır. Düymələrin etdikləri qalır |

## Plagin uğursuz olanda

`Niyə` plaginin uğursuz olma səbəbini və onun altında Navigator-un plagin idxal edilərkən, qeydiyyatdan keçərkən və ya
başladılarkən xəta verəndə `errors.log`-a (verilənlər bazasının yanında) yazdığı hesabatı göstərən pəncərə açır: xəta və
onun gəldiyi kod sətirləri, sonuncu sətir isə xətanın özüdür. `Kopyala` səbəbi və hesabatı mübadilə buferinə qoyur ki,
plagini saxlayan şəxsə göndərəsiniz. Heç bir kodu işləməmişdən əvvəl kənarda qalan plaginin (`plugin.toml`-u oxuna
bilmədi, yaxud başqa Navigator üçündür) hesabatı yoxdur: yalnız səbəb var.

Tez-tez rast gəlinən səbəblər:

| Səbəb | Nə etməli |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Plaginə quraşdırılmamış kitabxana lazımdır. Onu ehtiyac duyduğunu quraşdıran kataloqdan yenidən quraşdırın, yaxud kitabxananı quraşdırın |
| `... is not an installed package` | Giriş nöqtəsi Python-un tapa bilmədiyi paketin adını çəkir: pip ilə silinmiş, lakin tam silinməmiş plagin. Onu pip ilə yenidən quraşdırın və ya silin |
| `... has the id` | İki plaginin eyni identifikatoru var; ilk tapılan yüklənir, digəri kənarda qalır |

## Kataloq

`Kataloq` plagin indeksini, yəni Navigator-un saxlayıcılarının oxuduğu plaginlərin siyahısını oxuyur və onları ekranın
imkan verdiyi qədər böyük cədvəldə göstərir. Adında, təsvirində və ya teqlərində yazılan hər sözü olan plaginləri
saxlamaq üçün `Tap`-a yazın (və ya sadəcə cədvəldə yazın). `Kateqoriya` bir növü saxlayır: fayllar və disklər, baxışlar
və sənədlər, proqramlaşdırma, sistem, multimedia, məhsuldarlıq, Sİ, oyunlar və ya hamısı. Hər sətir göstərir:

| Sütun | Nə göstərir |
|---|---|
| Vəziyyət | *Quraşdırılıb*, *Yeniləmə* (sizinkindən yeni buraxılış çıxıb), *Əlçatmaz* (bu Navigator-a, Python-a və ya kompüterə uyğun buraxılış yoxdur), yaxud heç nə: quraşdırılmayıb |
| Plagin, Ad | Plaginin identifikatoru və adı |
| Kateqoriya | Plaginin növü (kifayət qədər enli ekranda; əks halda cədvəlin altında göstərilir) |
| Ən yeni | Bu Navigator-a, Python-a və kompüterə uyğun ən yeni buraxılışı |
| Quraşdırılıb | Sizdə olan versiya, əgər varsa |
| Təsvir | Nə etdiyi (kifayət qədər enli ekranda; əks halda cədvəlin altında göstərilir) |

Quraşdırılmış plaginlər siyahının vurğulama rəngi ilə, yeniləmələr qalın, əlçatmazlar isə solğun çəkilir. Sütunun
başlığına klikləyin ki, ona görə sıralansın, yenə klikləyin ki, sıra tərsinə dönsün. Cədvəlin üstündəki sətir
göstərilən plaginləri, onlardan neçəsinin quraşdırıldığını və neçəsinin yeniləməsi olduğunu sayır. Cədvəlin altında
kursordakı plaginin təsviri, kateqoriyası və teqləri, həmçinin ondan nəyin quraşdırıldığı yazılır.

Yanındakı düymə nə edəcəyini deyir: `Quraşdır` ən yeni uyğun buraxılışı quraşdırır, `Yenilə` sizin versiyanı onunla
əvəz edir, ən yenisi sizdə olanda isə üstündə `Quraşdırılıb` yazılır (və heç nə etmir). Sətrə iki dəfə klikləmək və
ya onun üstündə Enter eyni şeyi edir. Kataloq açıq qalır, sətri *Quraşdırılıb* olur, beləliklə növbəti plaginə keçə
bilərsiniz. Yuxarıdakı `Hamısını yenilə` yeniləməsi olan hər plagini bir-birinin ardınca proqres zolağı altında
yeniləyir; `Ləğv et` quraşdırılan plagin bitən kimi dayanır, uğursuz olan plagin isə sonda deyilir, qalanları yenə də
yenilənir. Quraşdırılan Navigator-un növbəti açılışından işləyir: kataloqu bağlamaq Plaginlər pəncərəsinə qaytarır,
orada bunu `Yenidən aç` edir.

Hər plagin və onun ehtiyac duyduğu hər kitabxana yüklənir və indeksin verdiyi yoxlama cəminə qarşı yoxlanılır; fərqli
fayl rədd edilir. İndeks imzalanıb və `gpg` quraşdırılanda Navigator imzanı yoxlayır. Kataloqun altındakı sətir
indeksin təsdiqlənmədiyini deyəndə, Navigator onu yoxlaya bilməyib və təhlükəsiz bağlantıya və yoxlama cəmlərinə
güvənir.

## Fayldan quraşdırma

`Quraşdır` plaginin wheel-ini (`.whl` faylı), paketinin `.zip`-ini, yaxud bunlardan birinin `https://` ünvanını
soruşur. Bu yolla quraşdırılan plagini heç kim nəzərdən keçirməyib, ona görə Navigator onu quraşdırmazdan əvvəl
soruşur.

## Əmr sətrindən

`nav plugin` əmri Navigator-u açmadan eyni şeyi edir:

```
nav plugin list                    hər plagin və onun vəziyyəti
nav plugin search WORDS            kataloqun bu sözləri olan plaginləri (--category ID: bir növdən)
nav plugin install NAME            kataloqdan plagin (bir buraxılış üçün NAME==VERSION)
nav plugin install FILE.whl        fayldan və ya https:// ünvanından plagin, soruşduqdan sonra
nav plugin update                  kataloqun quraşdırdıqlarının yeni buraxılışları
nav plugin disable NAME            və enable
nav plugin remove NAME             --purge onun parametrlərini, cədvəllərini və fayllarını da silir
nav plugin info NAME               plaginin özü haqqında dedikləri və harada olduğu
```

`nav --no-plugins` Navigator-u heç bir plagin olmadan başladır; bu, plagin Navigator-un işləməsinə mane olanda kömək
edir.

## Plaginlər harada saxlanılır

Navigator quraşdırdığı plaginləri `~/.local/share/navigator/plugins/`-də (`$XDG_DATA_HOME` təyin olunanda onun
altında), plaginin öz fayllarını isə `~/.local/share/navigator/plugin-data/`-da saxlayır. Navigator başqa istifadəçinin
dəyişə bildiyi qovluqdan heç bir plagin yükləmir. Plaginin kömək səhifələri bu köməyin məzmun səhifəsində *Plaginlər*
altında göstərilir.
