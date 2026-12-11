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
