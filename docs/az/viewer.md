# Baxış

`F3` kursorun altındakı faylı dəyişdirmədən göstərir. Fayl nə qədər böyük olsa da, dərhal açılır.

![Python faylında baxış: mətni rənglənib, faylda mövqe isə alt çərçivədə göstərilir](shots/viewer.svg)

## Düymələr

| Düymə | Nə edir |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Sürüşdürür |
| `F2` | Uzun sətirləri bölür və ya bölməni dayandırır |
| `F4` | Mətn, hex və dump rejimləri arasında keçid edir |
| `F5` | Ünvana keçir |
| `F6` | Simvol filtrini dəyişir |
| `F7` | Axtarır; `Shift+F7` yenidən axtarır, `Ctrl+F7` geriyə doğru axtarır |
| `Shift+F3` | Markdown, HTML və ya oxşar faylı tərtib olunmuş halda və ya mənbə kimi göstərir |
| `Shift+F4` | Faylı redaktə edir |
| `Shift+F5` | Faylı başqa adla saxlayır |
| `Shift+F6` | Mətnin oxunduğu kodlaşdırmanı seçir |
| `Ctrl+T` | Böyüməkdə olan faylın sonunu izləyir |
| `Ctrl+G` | Yalnız mətnə uyğun gələn sətirləri göstərir |
| `Alt+PgDn` | Əvvəl baxılmış faylların siyahısını göstərir |
| `Esc`, `F3` | Baxışı bağlayır |

![Eyni fayl hex rejimində: ofset, baytlar və onların təmsil etdiyi simvollar](shots/viewer-hex.svg)

Eyni əmrlər *Bax* menyusunda da var; baxış açıq olduqda həmin menyu menyu zolağında görünür.

Hex rejimində baytları dəyişə bilərsiniz: onların üzərinə hex rəqəmlər yazın və ya `Tab` basıb simvollar yazın.
`Shift+F2` dəyişiklikləri fayla yazır.

## Faylın açılması

| Düymə və ya bənd | Nə edir |
|---|---|
| `F3`, *Fayl > Bax > Olduğu kimi* | Kursorun altındakı faylı növünə ən uyğun üsulla göstərir (aşağıya baxın) |
| `Alt+F3`, *Fayl > Bax > Alternativ baxış* | Faylı Navigator-un baxışında göstərir; heç vaxt cədvəl, arxiv və ya `viewers.ini`-dəki proqram kimi yox |
| *Fayl > Bax > Mətn kimi*, *Hex kimi* | Baxışı mətn və ya hex rejimində açır |
| *Fayl > Bax > Verilənlər bazası kimi* | dBase və ya SQLite faylını adından asılı olmayaraq [cədvəl](#cədvəllər) kimi açır |
| *Fayl > Bax > Elektron cədvəl kimi* | CSV və ya TSV faylını cədvəl kimi açır |
| *Fayl > Bax > Aç* | Seçdiyiniz faylı [fayl pəncərəsində](dialogs.md#faylın-seçilməsi) göstərir; fayl menecerinə ehtiyac yoxdur |
| `Alt+PgDn` | Əvvəl baxılmış faylların siyahısından fayl göstərir |

`F3` dBase, SQLite və ya CSV faylını cədvəl kimi açır və `Enter` kimi arxivin içinə daxil olur. Əks halda,
`viewers.ini` fayl üçün proqram göstərirsə, faylı həmin proqram göstərir ([fayl əlaqələri](user-menu.md#fayl-əlaqələri)),
yoxsa Navigator-un baxışı göstərir. Parametrlərin [Sistem](settings.md#sistem) səhifəsində *Daxili baxış* işarəsi
götürülübsə, `F3` `viewers.ini`-dəki proqramı, o yoxdursa `$PAGER`-i işə salır.

Qovluqda `F3` onun içindəki hər şeyin ölçüsünü hesablayır.

## Xüsusi göstərilənlər

Bəzi fayllar mətni kimi yox, başqa şəkildə göstərilir. `Shift+F3` və ya *Bax > Markup görünüşü* həmin görünüş ilə
faylın öz mətni arasında keçid edir; alt çərçivədəki `{Markdown}` kimi nişan mətni görərkən üstündən xətt çəkilmiş
olur, ona klik etmək də keçid edir.

![Səhifə kimi göstərilən Markdown faylı: altından xətt çəkilmiş başlıq, abzas, nöqtəli siyahı, cədvəl və alt çərçivədə {Markdown}](shots/markup-view.svg)

- **Markdown və HTML** səhifə kimi göstərilir: başlıqlar, siyahılar, cədvəllər, sitatlar və kod
  blokları düzülür, abzaslar isə pəncərənin eninə görə bölünür. Terminalınız səhifədəki linki aça bilər.
  `F7` ilə axtarış faylın öz mətnində aparılır və yeri səhifədə göstərir.
- *documents* [plagini](plugins.md) ilə **reStructuredText, EPUB, Word və OpenDocument faylları** da səhifə kimi göstərilir,
  **PDF** isə səhifə-səhifə mətni kimi: içindəki şəkillər buraxılır, `F7` isə PDF-in mətnini tapmır, çünki
  o, faylın içində sıxılmış şəkildə saxlanılır.
- **ANSI qrafikası** (`.ans`) DOS ekranının və ya BBS-in çəkdiyi kimi öz rəngləri ilə çəkilir: kod səhifəsi 437-nin
  blokları və xətləri, on altı VGA rəngi və kursor hərəkətləri. `Shift+F3` əvəzinə onun escape kodlarını göstərir.
- **Şəkil** onu çəkə bilən terminalda kitty qrafika protokolu və ya sixel vasitəsilə şəkil kimi çəkilir. Şəkillərin
  əksər növləri Pillow Python paketini tələb edir (`pip install navigator-fm[images]`); o olmadan yalnız kitty-də
  PNG çəkilir. Başqa yerlərdə şəklin baytları göstərilir. Terminaldan soruşmaq səhv nəticə verəndə, terminalın
  nə edə biləcəyini [əmr sətrindəki](command-line.md#rənglər-və-simvollar) `--graphics` bildirir.
- **JSON, YAML, TOML, XML və property list-lər** mətn kimi açılır, `Shift+F3` isə onları [verilənlər
  ağacı](#verilənlər-ağacı) kimi göstərir.
- **dBase, SQLite və CSV faylları** öz pəncərəsində yazıların [cədvəli](#cədvəllər) kimi açılır.

4 MB-dan böyük fayl, yaxud 64 MB-dan böyük şəkil mətni kimi göstərilir. Hansı növlərin xüsusi göstərildiyini
və hansı fayl maskaları ilə olduğunu [Baxış növləri](settings.md#baxış-növləri) parametrləri bildirir.

## Sürətli baxış

`Ctrl+Q` kursorun altındakı faylı digər panelin yerində göstərir və kursor hərəkət etdikcə onu izləyir. `Tab`
klaviaturanı baxışa keçirir; orada baxışın düymələri işləyir.

![Sürətli baxış sağ panelin yerində: sol panelin kursoru altındakı LICENSE faylının mətni](shots/quick-view.svg)

## Axtarış

`F7` faylda axtarır. `Shift+F7` yenidən axtarır, `Ctrl+F7` geriyə doğru axtarır.

![Baxışın Axtarış pəncərəsi: mətn, eyni mətn hex baytlar kimi, seçimlər və istiqamət](shots/viewer-find.svg)

- *Axtarılan* axtarılacaq mətndir. *Hex* eyni axtarışın hex rəqəmlərlə baytlar kimi yazılışıdır; axtardığınıza
  uyğun olan sətirdə yazın.
- *Hərf registrinə həssas* böyük və kiçik hərfləri fərqləndirir.
- *Tam sözlər* mətnin daha uzun sözün hissəsi olduğu yerləri keçir.
- *İstiqamət*: *İrəli* faylın sonuna, *Geri* isə əvvəlinə doğrudur.

Böyük faylda axtarış gedişini göstərir; onu *Dayan*, `Esc` və ya `Enter` bitirir.

## Ünvana keçid

Hex rejimində `F5` *Ünvan* soruşur; bu, faylda hex yazılmış mövqedir, və faylı oradan göstərir.

## Sətirlərin filtri

`Ctrl+G` və ya *Bax > Sətirləri filtrlə* yalnız mətni olan sətirləri göstərir.

![Sətirləri filtrlə pəncərəsi: error mətni, Requlyar ifadə, Hərf registrinə həssas və Tərsinə seçimləri](shots/filter-lines.svg)

- *Requlyar ifadə* mətni requlyar ifadə kimi qəbul edir.
- *Hərf registrinə həssas* böyük və kiçik hərfləri fərqləndirir.
- *Tərsinə (uyğun gəlməyən sətirlər)* mətni olmayan sətirləri göstərir.

## Verilənlər ağacı

JSON, YAML, TOML, XML və ya property-list faylında `Shift+F3` verilənləri ağac kimi göstərir, yenidən `Shift+F3`
mətnə qaytarır. Aşağıdakı sətir kursorun altındakı düyünün yoludur.

![JSON faylının verilənlər ağacı: açarlar və dəyərlər, açıq panels və servers budaqları və aşağıda kursorun altındakı düyünün yolu olan .panels](shots/data-tree.svg)

| Düymə | Nə edir |
|---|---|
| `F7` | Açarlarda və dəyərlərdə axtarır; `Shift+F7` yenidən axtarır |
| `Ctrl+S` | Açarı yazdıqca tapır |
| `Ctrl+Ins` | Düyünün yolunu mübadilə buferinə köçürür |
| `Ctrl+Shift+C` | Düyünün dəyərini mübadilə buferinə köçürür |
| `Shift+F4` | Faylı redaktə edir |
| `Esc` | Pəncərəni bağlayır |

*Verilənlər* menyusunda eyni əmrlər və *Hamısını aç* var.

## Cədvəldə axtarış

Cədvəldə `F7` yazılarda mətn axtarır. `Shift+F7` axtarışı təkrarlayır.

- *Axtarılan mətn* axtarılacaq mətndir.
- *Hərf registrinə həssas* böyük və kiçik hərfləri fərqləndirir.
- *Əhatə*: *Kursor sahəsində* yalnız kursorun olduğu sütunda, *Bütün sahələr* isə hər sütunda axtarır.
- *İstiqamət*: *İrəli* kursordan sonuncu yazıya doğru, *Geri* birinci yazıya doğru, *Bütün əhatə* isə birinci
  yazıdan başlayaraq axtarır.

## Cədvəllər

dBase, SQLite və ya CSV faylı yazıların cədvəli kimi açılır.

![Cədvəl kimi CSV faylı: beş sütunlu başlıq sətri və səkkiz yazı, alt çərçivədə 1/8](shots/table-view.svg)

- `F2` cədvəlin quruluşunu göstərir: sahələri və onların növlərini.
- Memo sahəsində `F3` memonun mətnini pəncərədə göstərir; orada baxışın düymələri işləyir.
- SQLite faylında `F6` sorğu soruşur. Yalnız oxuyan sorğu icra olunur; fayl heç vaxt dəyişdirilmir.
- CSV və ya TSV faylında `Shift+F6` onun xanalara necə bölünməsini təyin edir: *Ayırıcı* (*Vergül*, *Nöqtəli vergül*,
  *Tab*, *Payp* və ya yanında simvol yazılan *Digər*), *İlk sətir başlıqdır* və *Kodlaşdırma*.
