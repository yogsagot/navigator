# Parametrlər

*Seçimlər > Parametrlər* bütün parametrləri on beş səhifədə toplayır. `Ctrl+PgUp` və `Ctrl+PgDn` səhifələri dəyişir;
*Seçimlər > Konfiqurasiya* və *Seçimlər > Fayl meneceri* altındakı bəndlər pəncərəni birbaşa öz səhifəsində açır.
Siçanı bir seçimin üstündə saxlasanız, onun nə etdiyi göstərilir.

*OK* dəyişiklikləri dərhal tətbiq edir və `navigator.ini` faylına yazır. *Ləğv et* onları ataraq bağlayır.

![Parametrlər pəncərəsi Təsdiqlər səhifəsində, səhifələrin tabları yuxarıda](shots/settings.svg)

## Sistem

![Parametrlər pəncərəsi Sistem səhifəsində: seçimlər, müvəqqəti qovluq, gözlənilməz nasazlıqda nə etmək, donma hesabatı və root girişi](shots/settings-system.svg)

- *Daxili redaktor* və *Daxili baxış*: `F4` və `F3` Navigator-un öz redaktorunu və baxışını işlədir. Söndürülübsə,
  `$EDITOR` və `$PAGER` dəyişənlərində göstərilən proqramı işə salır.
- *Sistem mübadilə buferini işlət*: masaüstünün mübadilə buferinə kopyalayır və oradan yapışdırır. Söndürülübsə,
  Navigator öz mübadilə buferini saxlayır.
- *Gizli faylları göstər*: yeni panel gizli faylları göstərir. `Ctrl+H` yalnız bir paneli dəyişir.
- *Kopyadan sonra sinxronlaşdır*: kopyalanmış hər fayl tamamlanmış sayılmazdan əvvəl diskə yazılır.
- *Daxili terminalı işlət*: `Ctrl+O` konsolu Navigator-un daxilində göstərir. Söndürülübsə, bütün terminalı
  shell-ə verir.
- *Əmr pəncərələri böyüdülmüş* və *Əmr pəncərələri modal*: öz pəncərəsində işə salınan əmrin necə açılacağını
  müəyyən edir.
- *Müvəqqəti qovluq*: müvəqqəti faylların yazıldığı yer. Boşdursa, `$TMPDIR` işlənir.
- *Gözlənilməz nasazlıqlar*: gözlənilməz xəta ya təfərrüatlı bir mesaj göstərir, ya da Navigator-u bağlayıb
  təfərrüatları çap edir.
- *Donmanı bildir, sonra*: Navigator-un neçə saniyə cavab verməməsinə icazə verilir; bundan sonra səbəb
  `errors.log` faylına yazılır.
- *Root girişi*: icazə verilməyən addımın root kimi yenidən necə yerinə yetirilə biləcəyi: `sudo` ilə, `pkexec` ilə
  və ya heç vaxt.
- *Boşda root-u açıq saxla*: root girişi son istifadədən sonra neçə dəqiqə açıq qalır. Bax:
  [Root kimi işləmək](as-root.md).

## Başlanğıc

![Parametrlər pəncərəsi Başlanğıc səhifəsində: başlanğıc və bağlanma seçimləri](shots/settings-startup.svg)

- *İstifadəçi menyusunu avtomatik aç*: Navigator başlayanda istifadəçi menyusu (`F2`) açılır.
- *Tarixçəni təmizlə*: bərkidilməmiş tarixçə yazıları hər başlanğıcda silinir.
- *Bir saatlıq fəaliyyətsizlikdə çıx*: bir saat ərzində heç bir düymə və ya klik olmasa, Navigator bağlanır.
- *Masaüstünü avtomatik saxla*: pəncərələr çıxanda saxlanılır və növbəti başlanğıcda geri qaytarılır.
- *Qovluğu saxla*: aktiv panel əmrdən sonra və bərpa olunmuş masaüstündə öz qovluğunu saxlayır.

## İnterfeys

![Parametrlər pəncərəsi İnterfeys səhifəsində: ekranın seçimləri, tarixçənin ölçüsü və ipucu gecikməsi, dil, rənglər, glif, nişanlar, yön, tablar və pəncərə zolağı](shots/settings-interface.svg)

- *Saat*, *Menyu zolağını gizlət*, *Vəziyyət sətrini gizlət*: menyu zolağındakı saat, `F10`-a qədər menyu zolağının
  özü və alt sətirdəki düymə zolağı.
- *İstifadəçi ekranı üçün ESC*: boş əmr sətrində `Esc` növbəti düyməyə qədər konsolu göstərir.
- *Əmr sətrini gizlət* və *Əmr sətrini avtomatik gizlət*: əmr sətrini həmişə və ya boş olduğu müddətdə gizlət.
- *Blok daxiletmə kursoru*: əmr sətrində blok kursor.
- *Redaktorun yerini saxla* və *Baxışın yerini saxla*: fayl yenidən açılanda qaldığı pəncərədə və qaldığı yerdə
  açılır.
- *Redaktə tarixçəsini izlə*, *Baxış tarixçəsini izlə*, *Qovluqları izlə*: `Alt+PgUp`, `Alt+PgDn` və
  `Alt+Backspace` ilə göstərilən siyahıları saxla.
- *Tarixçə ölçüsü*: hər tarixçə siyahısının neçə yazı saxladığı.
- *İpucu gecikməsi (ms)*: ipucu göstərilməzdən əvvəl siçanın nə qədər dayanmalı olduğu; 0 ipucunun olmaması
  deməkdir.
- *Dil*: başlıqların və mesajların dili.
- *Rənglər*: terminala neçə rəng göndərilir.
- *Glif*: terminalın şriftində hansı simvolların olduğu fərz edilir: sadə ASCII, Unicode və ya Nerd Font ikonları.
- *Dialoq arxası solğun*: dialoqun arxasındakı hər şey solğun çəkilir.
- *Nişanlar*: seçim qutularının və radio düymələrinin necə çəkildiyi.
- *Mətnin yönü*: soldan sağa, sağdan sola və ya dilin oxunduğu kimi.
- *Tabların yeri*: bu pəncərənin tablarının harada göstərildiyi.
- *Pəncərə zolağı*: açıq pəncərələrin menyu zolağında nömrə ilə və ya başlıqları ilə siyahıya alınıb-alınmadığı.

## Təsdiqlər

Hər bir qutu Navigator-un əməldən əvvəl soruşmasını təmin edir: bir faylın silinməsi, bir neçə faylın silinməsi,
boş olmayan qovluğun silinməsi, yalnız oxunan faylların silinməsi, kopyanın adını çəkdiyi qovluğun yaradılması,
sürüklə-və-burax, çıxış, redaktorda saxlama, əlfəcinin silinməsi və əmri hələ işləyən əmr pəncərəsinin bağlanması.

## Qoruyucular

![Parametrlər pəncərəsi Qoruyucular səhifəsində: seçilmiş və mövcud ekran qoruyucuları və birinin başlamasına qədər vaxt](shots/settings-savers.svg)

Ekran qoruyucusu heç bir düymə və ya klik olmadan müəyyən vaxt keçəndən sonra ekranı ələ alır.

- *Seçilmişlər* növbə ilə işləyir. *Əlavə et* birini *Mövcud qoruyucular* siyahısından köçürür, *Çıxar* isə onu
  siyahıdan çıxarır.
- *Vaxt* nə qədər gözləniləcəyidir və ya *Heç vaxt*.
- *Qoruyucunu siçanla çağır*: göstəricini yuxarı sağ küncə aparmaq qoruyucunu dərhal başladır; göstərici aşağı sağ
  küncdə olduqca heç biri başlamır.

## Ölkə

![Parametrlər pəncərəsi Ölkə səhifəsində: tarix formatı, vaxt, həftənin ilk günü, təqvim və nümunə](shots/settings-country.svg)

- *Tarix formatı*: tarixlərin yazılma sırası və ya formatın *Fərdi format* sətrində tam yazıldığı *Fərdi* seçimi.
- *Vaxt*: 12 saatlıq və ya 24 saatlıq saat.
- *Həftə başlayır*: təqvimlərdə həftənin ilk günü.
- *Təqvim sistemi* və *Təqvim görünüşü*: Təqvim pəncərəsinin hansı təqvimi göstərdiyi və onun Qriqori təqviminin
  yanında dayanıb-dayanmadığı.

*Nümunə* seçilmiş qaydada yazılmış tarix və vaxtı göstərir.

## Redaktor/Baxış

![Parametrlər pəncərəsi Redaktor/Baxış səhifəsində: redaktorun seçimləri, baxışın seçimləri, kənarlar, tab ölçüsü, sətir sonu və ehtiyat kodlaşdırma](shots/settings-editor-viewer.svg)

Yeni redaktor və ya baxış pəncərəsinin nə ilə başladığı. Redaktorun seçimlərinin əksəriyyətini bir pəncərə üçün onun
*Seçimlər* menyusundan dəyişmək olar.

Redaktorun seçimləri:

- *Ehtiyat faylları yarat*: `F2` ilə saxlamaq köhnə faylı `NAME.bak` kimi saxlayır.
- *Backspace girintini azaldır*: baş boşluqlarda `Backspace` yuxarıdakı sətrin girintisinə qayıdır.
- *Avtomötərizə*: `(`, `{` və ya `[` yazmaq onun cütünü də yazır.
- *Avto girinti*: `Enter` yeni sətri yuxarıdakı kimi girintiləndirir.
- *Avto keçid* və *Keçiddə düzləndir*: sağ kənardan o yana yazılan sətir növbəti sətrə keçirilir, arxada qalan sətir
  isə kənara qədər genişləndirilir.
- *Şaquli bloklar*: bloklar sütun kimi nişanlanır.
- *Optimal doldurma*: tab dayanacağına çatan boşluqlar tab kimi yazılır.
- *Sətri vurğula* və *Sütunu vurğula*: kursorun sətri və sütunu vurğulanır.
- *Daimi bloklar*: kursor hərəkət edəndə blok nişanlı qalır. *Blokların üzərinə yaz*, bu söndürüləndə: yazmaq və
  yapışdırmaq blokun yerinə keçir.
- *Faylı kilidlə*: redaktor öz faylında digər proqramların görə biləcəyi kilid saxlayır.
- *Tab düyməsi tab yazır*: `Tab` boşluq yox, tab simvolu yazır.
- *Sətir nömrələri*: sətirlər solda nömrələnir.
- *Dil serveri*: yeni redaktor mətnini `lsp.ini` faylının onun üçün göstərdiyi
  [dil serverinə](editor.md#dil-serverləri) açır. Proqram işə saldığı üçün standart olaraq söndürülüdür.
- *Seçimlər zolağı*: alt çərçivə pəncərənin seçimlərini göstərir və klik birini dəyişir.

Baxışın seçimləri: *Hex rejimi* faylları hex-də açır, *Sətirləri keçir* uzun sətirləri keçirir, *Seçimlər zolağı*
isə redaktorunku kimidir.

- *Sol kənar*, *Sağ kənar*, *Abzas*: [abzas formatlaşdırması](editor.md#kənarlar) üçün kənarlar.
- *Tab ölçüsü*: tabın eni.
- *Sətir sonu (redaktor)*: yeni fayla verilən sətir sonu.
- *Ehtiyat kodlaşdırma*: fayl UTF-8 deyilsə, redaktorun onu hansı kodlaşdırmada oxuduğu.

## Baxış növləri

![Parametrlər pəncərəsi Baxış növləri səhifəsində: F3-ün xüsusi göstərdiyi hər fayl növü, onu açıb-bağlamaq üçün qutu və fayl maskaları](shots/settings-viewer-types.svg)

`F3`-ün mətni əvəzinə başqa şey kimi göstərdiyi fayllar: Markdown, reStructuredText və HTML səhifə kimi, PDF öz mətni
kimi, şəkillər şəkil kimi, CSV və TSV cədvəl kimi, strukturlaşdırılmış fayllar (JSON, YAML, TOML, XML) isə ağac
kimi. Hər birinin onu açmaq üçün qutusu və hansı fayllara aid olduğunu bildirən [fayl maskaları](panels.md#fayl-maskaları)
sətri var. *SQLite bazaları* verilənlər bazası kimi açılacaq fayllar üçün maskadır.

## Fayl panelləri

![Parametrlər pəncərəsi Fayl panelləri səhifəsində: panellərin davranış və görünüş seçimləri, sağ düymə və qovluq parametrlərinin yadda saxlanması](shots/settings-file-manager.svg)

Davranış:

- *Qovluğu avtomatik dəyiş*: panel yanındakı ağacda kursoru izləyir.
- *Sütunlardan sürüklə-və-burax*: faylları siçanla paneldən kənara sürükləmək olar.
- *Kopyadan sonra siqnal*: kopya bitəndə terminalın zəngi çalınır.
- *ENTER arxivi açır*: arxivdə `Enter` onun içinə qovluq kimi daxil olur.
- *ENTER disk obrazlarını qoşur*: `.iso` və ya `.img` faylında `Enter` onu qoşur və açır.
- *SPACE seçimi dəyişir*, *DEL fayl(lar)ı silir*, *BS - yuxarı qovluğa*: əmr sətri boş olduqda bu düymələr panel
  üzərində işləyir.
- *←/→ düymələrini işlət*: oxlar, `Home` və `End` mətni olan əmr sətrini redaktə edir. Söndürülübsə, bunu `Shift`
  ilə edir.
- *Panelləri avtomatik yenilə*: qovluq diskdə dəyişəndə panel onu yenidən oxuyur.
- *F8 Zibil qutusuna köçürür*: `F8` faylları silmək əvəzinə Zibil qutusuna köçürür.
- *Digər faylları masaüstünə ver*: özü üçün proqram təyin edilməmiş fayldə `Enter` onu masaüstünün proqramında
  açır.
- *Kursorun son yerinə qayıt*: qovluğa qayıdanda kursor qaldığı yerə qoyulur.
- *Miller sütununun eni*: Miller görünüşündə sütunun eni.

Görünüş:

- *Sütun başlıqları*: sütunların üstündə başlıq sətri.
- *Məlumat ayırıcısı*: siyahının altındakı cəmlərin üstündə xətt.
- *İşarə simvolu* və *Nişan*: işarələnmiş fayl nişanla qeyd olunur və hansı nişanla.
- *Link hədəfi sətri*: panelin altındakı sətir simvolik linkin hara göstərdiyini bildirir.
- *Seçim bayraqları*: alt çərçivə panelin seçimlərini göstərir və klik birini dəyişir.
- *Git vəziyyəti*: git iş ağacında hər faylın vəziyyəti və başlıqda budaq göstərilir.

*Sağ düymə* siçanın sağ düyməsinin paneldə nə etdiyini seçir: kontekst menyusunu açmaq və ya faylları işarələmək.
*Qovluq parametrlərini yadda saxla* hansı qovluqların öz sıralamasını, görünüşünü, sütunlarını və fayl maskasını
saxladığını seçir.

## Məlumat paneli

![Parametrlər pəncərəsi Məlumat paneli səhifəsində: məlumat panelinin göstərdiyi sətirlər, hamısı seçilmiş](shots/settings-drive-info.svg)

Məlumat panelinin (`Ctrl+L`) hansı sətirləri göstərdiyi: qovluğun adı, onun cəmləri, kursorun altındakı fayl, media
təfərrüatları, həcmin ölçüsü, boş yeri və etiketi, maşının yaddaşı və qovluğun məlumat faylı.

## Panel defoltları

![Parametrlər pəncərəsi Panel defoltları səhifəsində: sıralama, siyahının altındakı sətirlər, sol panel və panel rejimi](shots/settings-panel-defaults.svg)

Yeni fayl menecerinin panellərinin necə başladığı.

- *Sıralama* və *Tərs sıra*: faylların siyahıya alındığı sıra.
- *Qovluq ölçüsü*: hər qovluğun ölçüsü hesablanır və göstərilir.
- *Cari fayl*, *Seçilmiş fayllar*, *Cəmlər*, *Boş yer*: siyahının altındakı sətirlər.
- *Faylları vurğula*: fayllar növünə görə rənglənir.
- *Əvvəl icra olunanlar* və *Əvvəl arxivlər*: bu fayllar digərlərindən əvvəl siyahıya alınır.
- *Yeni menecerdə sol panel olacaq*: fayl paneli, məlumat paneli, ağac və ya heç nə.
- *Panel rejimi*: sadə, ətraflı və ya siyahı görünüşü.

## Sütunlar

![Parametrlər pəncərəsi Sütunlar səhifəsində: disk, fayl axtarışı və arxiv üçün sütunlar](shots/settings-column-defaults.svg)

Panelin ətraflı görünüşündə hansı sütunları göstərdiyi, üç növ siyahı üçün ayrıca təyin olunur. `Alt+K` onları bir
panel üçün dəyişir; bax: [Sütunların qurulması](panels.md#sütunların-qurulması).

- *Disk*: diskdəki və ya serverdəki qovluq. Sütunlar: *Ölçü*, *Atributlar*, *Linklər* (faylın neçə adı olduğu),
  *Sahib* və *Tarix*.
- *Axtarış*: [Fayl axtarışı](panels.md#fayl-axtarışı) panelə doldurduğu siyahı. Eyni sütunlar.
- *Arxivlər*: arxivin içində. *Əsl ölçü*, *Sıxılmış ölçü*, *Nisbət* (nə qədər sıxıldığı), *Atributlar*, *Sahib* və
  *Tarix*.

## Vurğulama

![Parametrlər pəncərəsi Vurğulama səhifəsində: panellərin rəngləndirdiyi beş qrupun fayl maskaları](shots/settings-highlight-groups.svg)

Panellərin rəngləndirdiyi beş qrupun [fayl maskaları](panels.md#fayl-maskaları): *Şəkillər*, *Audio və video*,
*Sənədlər*, *Mənbə kodu* və *Müvəqqəti fayllar*. Qrupun maskasına uyğun gələn fayl, panel üçün *Faylları vurğula*
seçilmiş olduqca, həmin qrupun rəngi ilə siyahıya alınır. Rənglərin özləri mövzuya aiddir və *Seçimlər > Rənglər*
altında dəyişdirilir ([Rənglər](customizing.md#rənglər)).

Bu qruplar panellərdə adları rəngləndirir; baxışda və redaktorda faylın daxilindəki mətnin hansı rəngləri alacağı
`highlight.ini` faylında təyin olunur ([Sintaksis vurğulaması](editor.md#sintaksis-rənglənməsi)).

## Rabitə

![Parametrlər pəncərəsi Rabitə səhifəsində: bağlantıların vaxtları, gətirilmiş fayllar, masaüstü inteqrasiyası, ssh seçimləri və bildirişlər](shots/settings-remote.svg)

- *Keep-alive hər*: serverə bağlantını açıq saxlamaq üçün mesajın nə tez-tez göndərildiyi.
- *Qoşulma gözləyir*: serverin cavabı üçün nə qədər gözləmək.
- *Boş bağlantını bağla*: istifadə olunmayan bağlantının nə qədər açıq qaldığı.
- *Dəyişiklikləri yoxla hər*: serverin qovluğunda dəyişiklikləri nə tez-tez yoxlamaq.
- *Proqramın dəyişdiyi gətirilmiş fayl geri gedir*: belə faylın yenidən yüklənib-yüklənməməsi: soruşduqdan sonra,
  həmişə və ya heç vaxt.
- *Masaüstü inteqrasiyası*: həcmlər, linklər və faylların açılması üçün hansı masaüstünün xidmətlərindən istifadə
  olunur.
- *Uzaq shell-in ssh seçimləri*: hər uzaq shell-in `ssh` əmrinə əlavə edilən sözlər.
- *Uzun əməliyyat izlənmədən bitəndə xəbər ver*: terminal arxa planda olarkən uzun əməliyyatın bitdiyinin
  masaüstünə necə bildirildiyi.

## Alətlər

![Parametrlər pəncərəsi Alətlər səhifəsində: age-in identifikasiya faylları və proses siyahısının, xidmətlərin və sistem monitorunun nə tez-tez oxuduğu](shots/settings-tools.svg)

- *Age identifikasiya faylları*: `age`-in şifrəni açdığı açar faylları.
- *Proses siyahısı oxuyur hər*, *Xidmətlər oxunur hər*, *Sistem monitoru oxuyur hər*: bu pəncərələrin nə tez-tez
  yeniləndiyi.
- *Xidmət meneceri*: Xidmətlər pəncərəsinin hansı xidmət meneceri ilə danışdığı.
- *F3 jurnal sətirləri*: `F3`-ün xidmətin jurnalını nə qədər açdığı.
