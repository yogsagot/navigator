# Panellər

Fayl meneceri yan-yana iki panel göstərir, hər biri bir qovluğun fayllarını sıralayır. Onlardan biri aktivdir:
kursor zolağı onda olur, əmrlər onun fayllarına tətbiq olunur və nəticənin yerləşdiriləcəyi yer kimi adətən digər
panelin qovluğu təklif edilir.

![Panel: əvvəlcə qovluqlar, sonra ölçüləri ilə fayllar və kursorun altındakı fayl haqqında üç sətir](shots/panel.svg)

## Gəzinti

| Düymə | Nə edir |
|---|---|
| `Tab` | Digər panelə keçir |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Kursoru hərəkət etdirir |
| `Enter` | Qovluğa və ya arxivə daxil olur, proqramı işlədir və ya faylı açır |
| `Backspace`, `Ctrl+PgUp` | Üst qovluğa keçir |
| `Ctrl+\` | Kök qovluğa keçir |
| `Ctrl+R` | Qovluğu yenidən oxuyur |
| `Alt+Backspace` | Daxil olduğunuz qovluqların siyahısını göstərir |
| `Alt+=` | Eyni qovluğu digər paneldə göstərir |
| `Ctrl+U` | İki paneli bir-biri ilə əvəz edir |

Hərflər yazdıqda onlar panellərin altındakı əmr sətrinə düşür; bax: [əmr sətri](console.md).

Qovluqda nəsə dəyişəndə panel onu özü yenidən oxuyur.

## Görünüşlər

`Ctrl+Y` panelin üç görünüşü arasında keçid edir:

![Təfsilatlı görünüşdə panel: hər faylın adı, ölçüsü, atributları və tarixi sütunlarla](shots/panel-detailed.svg)

- *Sadə*: adlar və ölçülər.
- *Təfsilatlı*: adlar ölçü, atributlar, sahib və tarixlə birlikdə sütunlarda. Sütunları `Alt+K` seçir.
- *Siyahı*: yalnız adlar, bir neçə sütunda.

Sadə və təfsilatlı görünüşlərdə `Left` və `Right` uzun adları sürüşdürür. Təfsilatlı görünüşdə sütunun başlığına
klik həmin sütun üzrə sıralayır, ikinci klik sıranı tərsinə çevirir.

`Ctrl+H` gizli faylları göstərir və ya gizlədir, `Alt+I` isə siyahının altındakı sətirləri göstərir və ya gizlədir.

## Sıralama

`Alt+B` panelin sırasını seçir: ada, uzantıya, ölçüyə, vaxta, atributlara, sahibə və ya növə görə, hər biri istənilən
istiqamətdə, ya da sıralanmamış. Qovluqlar fayllardan əvvəl göstərilir.

## Faylların işarələnməsi

Əmrlər işarələnmiş fayllara, heç biri işarələnməyibsə kursorun altındakı fayla tətbiq olunur.

| Düymə | Nə edir |
|---|---|
| `Ins`, ya da əmr sətri boş olanda `Space` | Faylı işarələyir və ya işarəsini götürür və aşağı keçir |
| `Gray +` | Maskaya uyğun faylları işarələyir |
| `Gray -` | Maskaya uyğun faylların işarəsini götürür |
| `Gray *` | İşarələri tərsinə çevirir |
| `Ctrl+A` | Hamısını işarələyir |

Siçanla orta düymə faylı işarələyir, onunla sürükləmək isə keçilən hər faylı işarələyir. Sol klik ilə birlikdə `Shift`
və ya `Ctrl` kursordan klik edilən fayla qədər olanları işarələyir.

Siyahının altındakı sətirlər neçə faylın işarələndiyini və onların ümumi ölçüsünü göstərir.

## Tez axtarış

`Ctrl+S` ad üzrə axtarışı başladır: ilk hərfləri yazın, kursor onlarla başlayan ilk ada keçir. Yenə `Ctrl+S` növbətiyə
keçir. `Esc` axtarışı bitirir; hər hansı digər düymə də onu bitirir və öz adi işini görür, belə ki `Enter` tapılmış
qovluğa dərhal daxil olur.

## Mübadilə buferi vasitəsilə köçürmə

`Ctrl+C` seçilmişləri köçürür, `Ctrl+X` isə kəsir; başqa qovluqda `Ctrl+V` faylları ora yerləşdirir və bunu
[Köçürmə və daşıma](file-operations.md#kopyalama-və-köçürmə) kimi soruşaraq edir. `Esc` faylları unudur. Bu düymələr əmr
sətri boş olanda panel üzərində işləyir.

## Digər tərəf

Aktiv olmayan tərəf panelin yerində başqa bir şey göstərə bilər:

| Düymə | Nə göstərir |
|---|---|
| `Ctrl+T` | Qovluqların ağacı |
| `Ctrl+Q` | Kursorun altındakı faylın sürətli baxışı |
| `Ctrl+L` | Qovluq, disk və kursorun altındakı fayl haqqında [məlumat](#məlumat-paneli) |

Eyni düymə paneli yerinə qaytarır. `Ctrl+F1` və `Ctrl+F2` sol və sağ tərəfi gizlədir, `Ctrl+P` aktiv olmayan tərəfi
gizlədir, `Alt+Left` və `Alt+Right` isə tərəflər arasındakı ayırıcını sürüşdürür.

`Alt+F12` Miller sütunlarına keçir: yol boyu hər qovluq üçün bir dar sütundan ibarət sıra və kursorun altındakının
önbaxışı.

![Miller sütunları: src qovluğu, onun içindəki navkit qovluğu (kursor widget.py üzərindədir) və widget.py mətninin başlanğıcı](shots/miller.svg)

## Məlumat paneli

`Ctrl+L` aktiv paneldə baş verənlər haqqında məlumatı digər panelin yerinə qoyur, yenə `Ctrl+L` paneli geri
qaytarır. O, siz hərəkət etdikcə aktiv panelin ardınca gedir:

![Məlumat paneli: qovluq və onun cəmləri, növü, ölçüsü, vaxtları, atributları, sahibi və linkləri ilə kursorun altındakı fayl, diskin ölçüsü, boş yeri və etiketi, həmçinin yaddaş](shots/info-panel.svg)

- qovluğun adı, neçə fayl saxladığı və onların ölçüsü;
- kursorun altındakı fayl: növü, ölçüsü, vaxtları, atributları, sahibi, linklərin sayı və inode. Şəkil, səs, video, PDF
  və proqram daha çox məlumat alır: piksellərlə ölçüsü, müddəti, axınları, səhifələri və ya proqramın ehtiyac
  duyduğu kitabxanalar. Səs və video üçün bu məlumat FFmpeg-in `ffprobe` proqramını tələb edir;
- qovluğun yerləşdiyi fayl sistemi: ölçüsü, boş yer, cihazı və ya etiketi. Serverdə server və qoşulma üsulu; arxivdə
  arxiv;
- kompüterin yaddaşı, proqramların hələ istifadə edə biləcəyi miqdar və Navigator-un özünün tutduğu;
- qovluğun məlumat faylı, `DirInfo` və ya `File_ID.DIZ`, əgər varsa.

Sığandan çox olduqda `Tab` klaviaturanı ora keçirir ki, oxlar, `PgUp` və `PgDn` ilə sürüşdürəsiniz; siçan təkəri də
sürüşdürür. Hansı sətirlərin göstəriləcəyini parametrlərin [Məlumat paneli](settings.md#məlumat-paneli) səhifəsi seçir.

## Birdən çox fayl meneceri

`Ctrl+F3` başqa fayl meneceri pəncərəsi açır. Pəncərələr arasında keçid üçün [Pəncərələr](windows.md) bölməsinə
baxın.

## Fayl maskaları

Bir neçə pəncərə fayl maskası qəbul edir. Maska `;` ilə ayrılmış bir və ya bir neçə nümunədən ibarətdir, burada `*`
istənilən mətni, `?` isə istənilən bir simvolu əvəz edir. `-` ilə başlayan nümunə uyğun gələnləri istisna edir və
ada uyğun gələn sonuncu nümunə qərar verir: `*;-*.bak` ehtiyat nüsxələrdən başqa hər fayldır.

## Panel seçimləri

`Alt+S` və ya *Panel > Paneli qur* aktiv panelin fayllarını necə siyahıya aldığını təyin edir. Hər yeni panel üçün eyni
seçimlər [parametrlərin](settings.md#panel-defoltları) *Panel defoltları* səhifəsindədir.

- *Sıralama* sıranı seçir: ada, uzantıya, ölçüyə, vaxta, atributlara, sahibə və ya növə görə, ya da sıralanmamış.
  *Tərs sıra* onu çevirir.
- *Qovluq ölçüsü* hər qovluğun ölçüsünü hesablayır və göstərir.
- *Cari fayl*, *Seçilmiş fayllar*, *Cəmlər* və *Boş yer* siyahının altında göstərilən sətirləri seçir.
- *Faylları vurğula* faylları növünə görə rəngləyir.
- *Əvvəl icra olunanlar* və *Əvvəl arxivlər* həmin faylları digərlərindən əvvəl göstərir.
- *Fayl maskası* paneli [maskaya](#fayl-maskaları) uyğun fayllarla məhdudlaşdırır.

## Filtr

`Alt+Del` və ya *Panel > Seçim > Təkmil filtr* panelin hansı faylları uzantılarına görə göstərəcəyini seçir. Pəncərə
`*` və qovluqda tapılan hər uzantı üçün bir maska sadalayır.

![Filtr pəncərəsi: qovluqdakı hər uzantı üçün bir maska, ikisi işarələnib](shots/filter.svg)

- `Space` və ya `Ins` maskanı işarələyir və növbətiyə keçir. `+` hamısını işarələyir, `-` heç birini, `*` isə
  işarələri tərsinə çevirir.
- *Göstər* paneli işarələnmiş maskaları göstərməyə məcbur edir, heç biri işarələnməyibsə kursorun altındakını.
- *Gizlət* paneli onları buraxmağa məcbur edir.
- *Bağla* pəncərəni bağlayır. *Göstər* və *Gizlət*-dən sonra o açıq qalır, belə ki seçməyə davam edə bilərsiniz.

`*` seçmək hər şeyi yenidən göstərir.

## Fayl axtarışı

`Alt+F7` və ya *Fayl > Tap* faylları ada və tərkibinə görə axtarır.

![Fayl tap pəncərəsi: fayl maskası, tapılacaq mətn, seçimlər və əhatə dairəsi](shots/find-file.svg)

- *Fayl maskası* hansı adların axtarılacağını göstərir. `*` və nöqtəsi olmayan sadə söz ondan başlayan hər adı tapır.
- *Axtarılan mətn* axtarışı həmin mətni saxlayan fayllarla məhdudlaşdırır. Yalnız ada görə axtarmaq üçün boş buraxın.

### Seçimlər

- *Təkmil axtarış* *Təkmil* düyməsi ilə təyin olunan məhdudiyyətləri də tətbiq edir.
- *Hərf registrinə həssas* mətndə böyük və kiçik hərfləri fərqləndirir.
- *Rekursiv axtarış* alt qovluqlara da baxır.
- *Tam sözlər* daha uzun sözün hissəsi olan mətni buraxır.
- *Requlyar ifadə* mətni requlyar ifadə kimi oxuyur və sətirlər boyu uyğunlaşdırır.

### Əhatə dairəsi

- *Bütün disk* panelin yerləşdiyi bütün diskdə axtarır.
- *Cari qovluq* panelin qovluğunda axtarır.
- *Bütün disklər* hər diskdə axtarır.

### Nəticələr

Tapılan fayllar paneldə *Tap:* və maska başlığı altında siyahıya alınır. Onlara baxa, onları redaktə edə, köçürə və
silə bilərsiniz, sanki hər hansı digər fayllardır; panelin altındakı sətir hər birinin hansı qovluqda olduğunu
göstərir. `..` üzərində `Enter` axtarışa başladığınız qovluğa qaytarır.

### Təkmil axtarış

*Təkmil* düyməsi *Təkmil axtarış* işarələnibsə tətbiq olunan məhdudiyyətləri təyin edir:

- *Tarix sonradır* və *Tarix əvvəldir* faylları dəyişdirilmə vaxtına görə məhdudlaşdırır. Tarixlər il-ay-gün
  şəklində yazılır, məsələn `2026-01-31`.
- *Ölçü böyükdür* və *Ölçü kiçikdir* onları ölçüyə görə məhdudlaşdırır.
- *Növ* onları icra olunanlar, simvolik linklər, gizli fayllar, yalnız oxunan fayllar və ya sınıq linklərlə
  məhdudlaşdırır.

*Hamısını sil* bütün məhdudiyyətləri götürür.

### Fayllarda əvəzetmə

`Alt+Shift+F7` eyni pəncərəni bir əlavə sətirlə, *Əvəz mətni* ilə açır. O, faylları eyni qaydada tapır və hər
birində mətni əvəz edir.

## Siyahı faylı yaratmaq

`Alt+L` və ya *Panel > Siyahı faylı yarat* işarələnmiş faylların adlarını mətn faylına yazır.

![Siyahı faylı yarat pəncərəsi: siyahının adı, hər fayl üçün əməliyyat və iki seçim](shots/make-list.svg)

- *Fayl adı* yazılacaq fayldır. O artıq varsa, ondan əvəz etmək, yoxsa sonuna əlavə etmək soruşulur.
- *Əməliyyat* doldurulubsa, siyahını skriptə çevirir: hər fayl üçün bir sətir, faylın adı sizin verdiyiniz mətnin
  içinə qoyulur. Hər fayl üçün bir neçə sətir `;` ilə ayrılır.
- *Yol adlarını siyahı faylında saxla* hər faylın adını yox, tam yolunu yazır.
- *Yol adlarını avtomatik təyin et* yolu yalnız siyahı faylının öz qovluğunda olmayan fayl üçün yazır.

Əməliyyatda bunlar faylın adının hissələrini əvəz edir:

| Yazırsınız | Nəyə çevrilir |
|---|---|
| `!` | Uzantısız ad |
| `.!` | Nöqtəsi ilə uzantı |
| `!\` | Faylın qovluğu, `/` ilə bitən |
| `!/` | Faylın qovluğu, sonundakı `/` olmadan |
| `!!` | Bir `!` |

Bunların heç biri olmayan əməliyyatın sonuna faylın adı əlavə olunur: `cp` `cp ad` olur.

## Qrup seçimi

`Gray +` panelin [fayl maskasına](#fayl-maskaları) uyğun fayllarını işarələyir, `Gray -` isə işarələrini götürür. Onlar
həm də *Panel* menyusunda *Qrup seç* və *Qrupun seçimini ləğv et* bəndləridir.

![Seç pəncərəsi: fayl maskası və İstisna maskası seçimi](shots/select-group.svg)

*İstisna maskası* maskanı çevirir: ona uyğun gəlməyən fayllar işarələnir və ya işarəsi götürülür.

## Sütunların qurulması

`Alt+K` və ya *Panel > Sütunları qur* təfsilatlı görünüşün hər adın yanında nəyi göstərəcəyini seçir: *Ölçü*,
*Atributlar*, *Bağlantılar*, *Sahib* və *Tarix*.

![Sütunları qur pəncərəsi: Ölçü və Tarix işarələnib](shots/columns-setup.svg)

- *OK* işarələnmiş sütunları göstərir.
- *Qısa* yalnız adları göstərir.
- *Tam* *Bağlantılar* istisna olmaqla hər sütunu göstərir.

Yeni panelin başladığı sütunlar parametrlərin [Sütunlar](settings.md#sütunlar) səhifəsindədir.

## Dublikatların tapılması

*Panel > Dublikatları tap* panelin qovluğunun altında eyni tərkibli faylları axtarır və axtarışda olduğu kimi onları
paneldə siyahıya alır.

![Dublikatları tap pəncərəsi: şəkillər üçün fayl maskası, minimum ölçü və işarələnmiş Alt qovluqlarda axtar](shots/find-duplicates.svg)

- *Fayl maskası* hansı faylların müqayisə ediləcəyini seçir.
- *Minimum ölçü* daha kiçik faylları buraxır.
- *Alt qovluqlarda axtar* aşağıdakı qovluqlara da baxır.

Ən çox yer israf edən qruplar birinci gəlir, qrupun faylları panelin sıralamasından asılı olmayaraq bir yerdə qalır.
Heç nə işarələnmir: istəmədiyiniz nüsxələri işarələyin və `F8` ilə silin. Simvolik linklər atlanır, bir faylın iki
sərt linkli adı isə dublikat sayılmır.

## Əmri panelə çıxarmaq

`Alt+Y` və ya *Panel > Əmri panelə çıxar* panelin qovluğunda shell əmri işlədir və onun çap etdiyi faylları, hər
sətirdə bir fayl adı, panelin siyahısı kimi göstərir. Bu, "hansı fayllar?" sualına cavab verən əmrlər üçündür:

![Əmri panelə çıxar pəncərəsi, git ls-files --modified yazılıb](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

`|` ilə başlayan əmr sətri pəncərəsiz eyni işi görür.

## Qovluqlar tarixçəsi

`Alt+BkSp` və ya *Panel > Qovluqlar tarixçəsi* panellərin getdiyi qovluqları, sonuncusu birinci olmaqla, sadalayır.
*Keç* kursorun altındakını aktiv paneldə açır, *Yazını sil* isə onu siyahıdan çıxarır.

![Qovluqlar tarixçəsi pəncərəsi: yeddi qovluq, sonuncu ziyarət edilən birinci, Keç, Yazını sil və Ləğv et düymələri](shots/directory-history.svg)

## Qovluğu yadda saxlamaq

*Panel > Bu qovluq üçün yadda saxla* panelin indi göstərdiyi sıralamanı, görünüşü və fayl maskasını yadda saxlayır və
panel həmin qovluqda olanda onları istifadə edir. *Onun alt qovluqları üçün də* aşağıdakı hər qovluğu eyni cür
göstərir, əgər biri öz parametrləri ilə yadda saxlanmayıbsa.

*Yadda saxlanmış qovluqlar* yadda saxlanmış qovluqları göstərir. `Enter` birinə keçir, `Del` onu unudur.
