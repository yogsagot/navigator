# Redaktor

`F4` kursorun altındakı faylı redaktorda açır. Hər əmr *Redaktor* menyusunda da var; redaktor açıq olanda o,
menyu zolağındadır.

![Python faylında redaktor: mətn rənglənib, aşağı çərçivədə sətir, sütun, sətir sonu və kodlaşdırma göstərilir](shots/editor.svg)

## Düymələr

| Düymə | Nə edir |
|---|---|
| `F2` | Saxlayır |
| `Shift+F2` | Başqa adla saxlayır |
| `Ctrl+F4` | Redaktoru bağlayır; mətn dəyişdirilibsə əvvəlcə soruşur |
| `Alt+Backspace` | Geri qaytarır |
| `Alt+Shift+Backspace` | Təkrar edir |
| `Ctrl+Y` | Sətri silir |
| `Ctrl+Backspace` | Soldakı sözü silir |
| `Ctrl+N` | Sətir əlavə edir |
| `F7`, `Ctrl+F7` | [Tapmaq və əvəz etmək](#tapmaq-və-əvəz-etmək) |
| `Alt+G` | [Sətrə keçmək](#sətrə-keçmək) |
| `Alt+PgUp` | Əvvəl redaktə olunmuş faylları siyahılayır |

## Faylı açmaq

| Düymə və ya bənd | Nəyi açır |
|---|---|
| `F4` | Kursorun altındakı faylı |
| `Alt+F4`, `Ctrl+K`, *Fayl > Düzəlt > Alternativ redaktə* | Kursorun altındakı faylı digər redaktorda: aşağıya baxın |
| `Shift+F4`, *Fayl > Düzəlt > Yeni faylı redaktə et* | Adını verdiyiniz faylı [fayl pəncərəsində](dialogs.md#faylın-seçilməsi). Hələ olmayan ad saxlayanda yaradılır |
| *Fayl > Düzəlt > Aç* | Fayl pəncərəsində seçdiyiniz faylı, fayl menecerinə ehtiyac olmadan. Hələ olmayan ad saxlayanda yaradılır |
| `Alt+PgUp` | Əvvəl redaktə olunmuş faylların siyahısından bir faylı |

`F4` Navigator-in redaktorunu, *Alternativ redaktə* isə başqa proqramı işlədir: `editors.ini`-nin fayl üçün
göstərdiyini ([fayl assosiasiyaları](user-menu.md#fayl-əlaqələri)), o yoxdursa terminalda quraşdırılmış
redaktorların, məsələn `vim` və ya `nano`, siyahısını; seçdiyiniz redaktor öz pəncərəsində işləyir. Parametrlərin
[Sistem](settings.md#sistem) səhifəsində *Daxili redaktor* seçimi götürüləndə iki düymə yer dəyişir: `F4`
`editors.ini`-nin proqramını, o yoxdursa `$EDITOR`-u işlədir, *Alternativ redaktə* isə Navigator-in redaktorunu
işlədir. `Ctrl+K` ona görə var ki, bir çox pəncərə menecerləri `Alt+F4` ilə terminalı bağlayır.

Qovluqda `F4` onun [fayl atributlarını](file-operations.md#fayl-atributları) açır.

Əvvəl redaktə olunmuş fayl qaldığınız yerdə açılır.

## Bloklar və mübadilə buferi

Bloku işarələmək üçün kursoru hərəkət etdirərkən `Shift` düyməsini basılı saxlayın və ya siçanla sürüşdürün.

| Düymə | Nə edir |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Bloku köçürür |
| `Shift+Del`, `Ctrl+X` | Bloku kəsir |
| `Shift+Ins`, `Ctrl+V` | Yapışdırır |
| `Ctrl+Del` | Bloku silir |
| `Alt+Shift+I`, `Alt+Shift+O` | Bloku sağa və sola sürüşdürür (girinti artırır və azaldır) |
| `Alt+Shift+U`, `Alt+Shift+L` | Bloku böyük hərflərlə, kiçik hərflərlə edir |
| `Alt+T` | Blokun sətirlərini sıralayır |
| `Alt+H` | Bloku gizlədir və ya göstərir |

[Köçürmə və yapışdırma](clipboard.md) köçürmə və yapışdırma düymələrindən hansının hansı terminalda işlədiyini
izah edir.

*Seçimlər* alt menyusu bu pəncərənin davranışını, məsələn avtomatik girintini, sətir nömrələrini və sintaksis
rənglənməsini dəyişir. Yeni redaktorun nə ilə başladığı parametrlərin
[Redaktor/Baxış](settings.md#redaktorbaxış) səhifəsində təyin olunur.

## Tapmaq və əvəz etmək

`F7` mətni tapır, `Ctrl+F7` isə əvəz edir. `Shift+F7` sonuncu axtarışı, əvəzetməni də daxil olmaqla, təkrarlayır.

Pəncərə nəyi axtardığınız barədə təxminlə açılır: işarələnmiş mətn bir sətirdədirsə o, yoxsa kursorun altındakı söz.

![Redaktorun Əvəz et pəncərəsi: tapılacaq mətn, yeni mətn, seçimlər, istiqamət, əhatə və başlanğıc](shots/editor-replace.svg)

- *Axtarılan mətn* axtarılacaq mətndir. Sətirdə `Down` əvvəlki axtarışların tarixçəsini açır.
- *Yeni mətn* əvəz edəndə onun yerinə qoyulacaq mətndir.

### Seçimlər

- *Hərf registrinə həssas* böyük hərfləri kiçiklərdən fərqləndirir.
- *Yalnız tam sözlər* daha uzun sözün hissəsi olan uyğunluğu atlayır.
- *Əvəz edəndə soruş* hər əvəzetmədən əvvəl soruşur: *Bəli*, *Xeyr*, bu və sonrakıların hamısı üçün *Hamısı* və ya
  *Ləğv et*.

### Harada axtarmaq

- *İstiqamət*: mətnin sonuna doğru *İrəli* və ya əvvəlinə doğru *Geri*.
- *Əhatə*: *Qlobal* bütün mətni, *Seçilmiş mətn* yalnız işarələnmiş bloku axtarır.
- *Başlanğıc*: *Bütün əhatə* əhatənin əvvəlindən, *Kursordan* kursordan başlayır.

### Əvəz etmək

*OK* birinci uyğunluğu əvəz edir. *Hamısını dəyiş* hər birini əvəz edir və neçəsinin əvəz olunduğunu bildirir.
Hər əvəzetməni ayrıca geri qaytarmaq olar.

### Axtarış zolağı

`Ctrl+F` və `Ctrl+R` pəncərə əvəzinə redaktor pəncərəsinin içində zolaq açır. O, yazdıqca tapır, ekrandakı hər
uyğunluğu işıqlandırır və requlyar ifadə ilə axtara bilir.

## Sətrə keçmək

![Son yazılmış nömrə olan 120-nin sətrində göründüyü Sətrə keç pəncərəsi](shots/go-to-line.svg)

`Alt+G` sətir nömrəsi soruşur və kursoru həmin sətrə qoyur. Sətirlər 1-dən sayılır. Pəncərə sonuncu yazdığınız
nömrə ilə açılır.

## Kənarlar

![Kənarları formatla pəncərəsi: sol kənar 0, sağ kənar 72 və abzas girintisi 4](shots/margins.svg)

*Redaktor > Abzas > Kənarlar* abzasın formatlanmasının işlədiyi üç ədədi təyin edir. Onlar yalnız bu redaktor
pəncərəsinə aiddir; başlanğıc qiymətlər redaktor qurğusundan gəlir.

- *Sol kənar* hər sətrin başladığı sütundur.
- *Sağ kənar* sətrin çata biləcəyi son sütundur.
- *Abzas* abzasın birinci sətrinin başladığı sütundur.

Abzası formatlamaq üçün onu blok kimi işarələyin və onu enli etmək üçün `Alt+J`, sol kənara düzləmək üçün `Alt+L`,
sağ kənara düzləmək üçün `Alt+R` və ya ortalamaq üçün `Alt+C` basın. Bütün blok bir abzas sayılır.

## Sintaksis rənglənməsi

Redaktor və baxış proqramın, veb səhifənin, konfiqurasiya faylının və digərlərinin mətnini hər hissənin nə
olmasına görə rəngləyir. Faylın hansı rəngləməni alması onun adı ilə `highlight.ini`-də, tanınmış sonluğu olmayan
skript üçün isə birinci sətri, məsələn `#!/bin/sh`, ilə müəyyən olunur: *Seçimlər > Vurğulama faylını redaktə et*
həmin faylı redaktorda açır.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Hər bölmə [fayl maskasıdır](panels.md#fayl-maskaları). Fayla uyğun gələn və `lexer` göstərən ilk bölmə dili seçir;
  heç bir bölmənin götürmədiyi fayl Pygments-in təxminə buraxılır.
- `lexer` dilin adını Pygments-in verdiyi kimi göstərir (`python3 -m pygments -L lexers` onları sadalayır). `none`
  heç nəyi rəngləmir; `auto` Pygments-in addan və məzmundan təxmin etməsinə imkan verir.
- Bölmə həmin fayllar üçün redaktorun seçimlərini də, onların `navigator.ini`-nin `[editor]` bölməsindəki adları
  ilə təyin edə bilər: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` və digərləri. Hər biri onu təyin edən ilk uyğun bölmədən gəlir. Faylın öz şərhləri onların hamısını
  sadalayır. Əvvəl redaktə olunmuş fayl qaldığı seçimləri saxlayır.

Bir pəncərə üçün *Redaktor > Fayl növü* (`Ctrl+Shift+H`) başqa dil seçir, *Redaktor > Seçimlər > Sintaksis
rəngləmə* isə rəngləməni söndürür və yandırır. Rənglər mövzununkudur.

## Bölünmüş önbaxış

*Redaktor > Seçimlər > Bölünmüş önbaxış* (`Ctrl+Shift+P` və ya aşağı çərçivədəki `‖`) Markdown və ya HTML faylını
mətninin sağında render edilmiş şəkildə göstərir, `F3`-ün [markup görünüşü](viewer.md#xüsusi-göstərilənlər)
göstərdiyi kimi, və yazdıqlarınıza uyğun saxlayır. Render olunmuş tərəf mətni izləyir: onun yuxarısı ekrandakı
mətnin birinci sətrinin olduğu hissədir. İki tərəf arasındakı xətti sürüşdürərək hər tərəfi enli edin; cüt klik
onları yenidən bərabər bölür. Digər fayllar üçün bənd boz olur. Fayl yenidən bölünmə qaldığınız kimi açılır.

![Markdown faylında redaktor: solda mətn, sağda eyni qeydlər render edilmiş şəkildə](shots/editor-preview.svg)

## Dil serverləri

Dil serveri bir dili -- Python, C, Rust, Go, TypeScript və digərlərini -- başa düşən və mətn yazılarkən onda nəyin
səhv olduğunu deyən proqramdır. *Redaktor > Seçimlər > Dil serveri* açıq olanda redaktor mətni faylın növü üçün
serverdə açır, yazdıqlarınızı ona göndərir və server bildirdiyi yerləri altından xəttlə göstərir. *Sətir
nömrələri* açıq olanda nömrənin yanındakı işarə sətri göstərir: xəta, xəbərdarlıq və ya qeyd.

Server mətndəki adları da bilir: hər birinin harada təyin olunduğunu, harada işləndiyini və nə olduğunu.

| Düymə | Nə edir |
|---|---|
| `Alt+Down` | Növbəti problemə keçir, sonuncudan sonra birinciyə; mesajı yolüstü göstərilir |
| `Alt+Up` | Əvvəlkinə keçir |
| `F12` | Kursorun altındakı adın təyin olunduğu yerə keçir, başqa fayldadırsa onu açır -- layihədə layihə pəncərəsinin sekmasında; bir neçə yer olarsa pəncərədə təklif olunur |
| `Shift+F12` | Kursorun altındakı adın işləndiyi hər yeri pəncərədə göstərir; ora keçmək üçün birini seçin |
| `Ctrl+Alt+Left` | Sonuncu `F12` və ya istinadın götürüldüyü yerə qayıdır; yenidən basanda əvvəlkinə |
| `Ctrl+Shift+I` | Server kursorun altındakı ad barədə nə deyir -- növü, sənədləşdirməsi -- yanında, növbəti düyməyə qədər |
| `Ctrl+Space` | Kursorda ola biləcək adlar, altında pəncərədə; yazmaq siyahını daraldır, `Enter` seçilmişi başlanmış adın yerinə qoyur. Tək ad dərhal qoyulur |
| `Ctrl+Shift+Space` | Kursorun içində olduğu çağırış: parametrləri, yazılmaqda olan ayrıca göstərilir |
| `Ctrl+Alt+L` | Mətni server kimi düzür: girintilər, boşluqlar, sətir sonları. Blok işarələnibsə, server bacararsa, yalnız onun sətirləri |
| `Shift+F6` | Kursorun altındakı adı adlandırır: yeni ad soruşur, sonra işləndiyi hər yerdə dəyişir |
| `Alt+Enter` | Server burada nə etməyi təklif edir -- kursorun altındakı problemi düzəltmək, importları səliqəyə salmaq -- pəncərədə; etmək üçün birini seçin |

Bunların dəyişdirdiyi şey redaktorda dəyişir, heç vaxt birbaşa diskdə yox: dəyişikliyin çatdığı açıq olmayan fayl
öz pəncərəsində açılır, mətn dəyişdirilir və saxlanılmamış qalır, ona görə ona baxıb saxlaya bilərsiniz -- ya da
orada geri qaytara bilərsiniz, hər fayl üçün bir addım. İmport tələb edən tamamlama onu da gətirir, eyni geri
qaytarma addımında.

Bəziləri yazdıqca özü gəlir: `.`-dən sonra adlar pəncərəsi açılır, `(`-dən sonra isə çağırışın parametrləri
kursorun yanında göstərilir və vergülləri yazdıqca birindən digərinə keçir -- hansı simvolların bunu etdiyini server
seçir.

Hamısı *Redaktor > Dil serveri* menyusunda və mətndə sağ klik ilə *Dil serveri alətləri* bəndində var; ora
həmçinin *Problemlər* (`Ctrl+Alt+P`) daxildir, o, hər problemi pəncərədə sadalayır ki, birini seçəsiniz. Siçanı
altından xətt çəkilmiş sözün üstündə saxlamaq da onun mesajını göstərir. `Ctrl+Shift+I` və `Ctrl+Shift+Space`
Navigator-ə yalnız kitty klaviatura protokolunu başa düşən terminalda çatır; başqa yerdə menyudan istifadə edin.

Seçim yeni redaktor üçün bağlıdır; *Seçimlər > Konfiqurasiya > Redaktor/Baxış* içindəki *Dil serveri* onu hər biri
üçün açır. Hansı fayl üçün hansı serverin işləməsi `navigator.ini`-nin yanındakı `lsp.ini` faylındadır; onu
*Seçimlər > Dil serverləri faylını redaktə et* açır:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Hər bölmə [fayl maskasıdır](panels.md#fayl-maskaları); fayla uyğun gələn ilk bölmə serveri seçir.
- `command` serverin əmr sətridir. Boş və ya `none` həmin fayllar üçün server olmaması deməkdir.
- `language` dilin serverlərin tanıdığı adıdır.
- `roots` layihənin yuxarı qovluğunu bildirən fayl və ya qovluqların adlarını göstərir, faylın qovluğundan yuxarıya
  doğru axtarılır. Server hər layihə üçün bir dəfə başladılır, onun bütün faylları tərəfindən bölüşülür və son
  faylı bağlandıqdan bir dəqiqə sonra dayandırılır.

Fayl ümumi serverləri sadalayır: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` və `jdtls`. Onlar Navigator-in hissəsi deyil: istədiklərinizi
quraşdırın. Quraşdırılmamış server fayl ondan ilk dəfə istəyəndə bir dəfə bildirilir. Serverdə yalnız diskdəki
fayllar açılır; uzaq sürücüdəki və ya arxivdəki fayl əvvəlki kimi redaktə olunur.

## Layihələr

![Layihə: solda qovluğunun ağacı, sekmalarda iki fayl və ikincinin mətni](shots/project.svg)

*Fayl > Layihələr > Aç* [ağacdan](trees.md#qovluğun-dəyişdirilməsi) qovluq seçir və onu layihə kimi açır: solda qovluğun
fayllarından ibarət ağac və mətnin üstündə hər açıq fayl üçün sekma olan redaktor pəncərəsi. Qovluq diskdə və ya
panelin çatdığı hər yerdə, məsələn SFTP serverində, arxivdə və ya konteynerdə ola bilər; başqa sürücüdən fayl
gətirilir və `F4`-ün orada etdiyi kimi saxlayanda geri qoyulur.

| Düymə və ya siçan | Nə edir |
|---|---|
| Ağacda fayl üzərində `Enter` və ya cüt klik | Sekmada açır və ya onun sekmasını önə gətirir |
| Qovluqda `Enter`, `+`, `-` | Budağı açır və ya bağlayır |
| `Alt+F1` | Ağac ilə mətn arasında keçir |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Növbəti sekma, əvvəlki |
| Sekmaya klik | Faylını göstərir |
| Sekmanın `×` işarəsinə klik | Bağlayır; mətn dəyişdirilibsə əvvəlcə soruşur |
| Sekmanı sürüşdürmək | Zolaq boyunca yerini dəyişir |
| Sekmaya sağ klik | *Bağla*, *Hamısını bağla*, *Digərlərini bağla* |
| Ağac ilə mətn arasındakı xətti sürüşdürmək | Ağacı enli və ya dar edir; cüt klik onu yerinə qaytarır |
| Ağacda `Ctrl+R`, `Ctrl+H` | Ağacı yenidən oxuyur; nöqtə ilə başlayan faylları göstərir və ya gizlədir |

Hər sekma öz kursorunu, blokunu, nişanlarını və geri qaytarma tarixçəsini saxlayır, `F2`, axtarış və *Redaktor*
menyusu isə göstərilən sekmada işləyir. `Ctrl+F2` dəyişdirilmiş hər sekmanı saxlayır. Pəncərəni bağlamaq dəyişdirilmiş
hər fayl barədə növbə ilə soruşur.

*Fayl > Layihələr > Siyahı* əvvəl açılmış layihələri, ən yenisi birinci, əvvəl redaktə olunmuş faylların siyahısının
etdiyi kimi sadalayır (`Space` birini bərkidir, `Delete` unudur). Layihə qaldığınız kimi yenidən açılır: sekmaları,
göstərilən sekma, hər faylın yeri, ağacın eni və açıq budaqları. Açılmış son beş layihə *Layihələr* menyusunun
özünün sonunda da `1`-dən `5`-ə qədər nömrələnərək sadalanır.
