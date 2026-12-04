# Sazlamalar

*Parametrler > Sazlamalar* ähli sazlamany on bäş sahypada saklaýar. `Ctrl+PgUp` we `Ctrl+PgDn` sahypalary çalyşýar;
*Parametrler > Konfigurasiýa* we *Parametrler > Faýl dolandyryjysy* astyndaky elementler penjiräni öz sahypasynda
açýar. Syçany bir opsiýanyň üstünde saklasaňyz, onuň näme edýändigi görkezilýär.

*OK* üýtgeşmeleri derrew ulanýar we olary `navigator.ini` faýlyna ýazýar. *Bes et* olary taşlaýar.

![Sazlamalar penjiresi Tassyklamalar sahypasynda, sahypalaryň bölümleri ýokarda](shots/settings.svg)

## Ulgam

![Sazlamalar penjiresi Ulgam sahypasynda: opsiýalar, wagtlaýyn bukja, garaşylmadyk ýalňyşlykda näme etmeli, dykylma barada habar we root girişi](shots/settings-system.svg)

- *Içki redaktor* we *Içki görüji*: `F4` we `F3` Navigator-yň öz redaktoryny we görüjisini ulanýar. Öçük bolsa,
  `$EDITOR` we `$PAGER` içinde görkezilen programmany işledýärler.
- *Ulgam buferi*: iş stolunyň buferine göçürmek we ondan goýmak. Öçük bolsa, Navigator öz buferini saklaýar.
- *Gizlin faýllary görkezmek*: täze panel gizlin faýllary görkezýär. `Ctrl+H` bir paneli çalyşýar.
- *Göçürilenden soň sinhronlamak*: her göçürilen faýl taýýar hasaplanmazyndan öň diske çenli ýazylýar.
- *Içki terminal*: `Ctrl+O` konsoly Navigator-yň içinde görkezýär. Öçük bolsa, ähli terminaly gabyga berýär.
- *Buýruk penjireleri uly* we *Buýruk penjireleri modal*: aýratyn penjirede işledilen buýrugyň nähili açylýandygy.
- *Wagtlaýyn bukja*: wagtlaýyn faýllar nirä goýulýar. Boş bolsa, `$TMPDIR` ulanylýar.
- *Garaşylmadyk ýalňyşlyk*: garaşylmadyk ýalňyşlyk ýa-da jikme-jiklikli habar görkezýär, ýa-da Navigator-y
  ýapyp, olary çap edýär.
- *Dykylma barada habar*: Navigator jogap bermese, näçe sekuntdan soň sebäbi `errors.log` faýlyna ýazylýar.
- *Root girişi*: rugsat berilmedik ädimi root hökmünde gaýtadan etmegiň usuly: `sudo` arkaly, `pkexec` arkaly ýa-da
  hiç haçan.
- *Boş wagty root açyk galsyn*: root girişi soňky ulanylyşyndan soň näçe minut açyk galýar. [Root hökmünde
  işlemek](as-root.md) sahypasyna serediň.

## Başlamak

![Sazlamalar penjiresi Başlamak sahypasynda: başlamak we çykmak opsiýalary](shots/settings-startup.svg)

- *Ulanyjy menýusyny awto açmak*: Navigator başlanda ulanyjy menýusy (`F2`) açylýar.
- *Taryhy arassalamak*: bekidilmedik taryh ýazgylary her başlanda aýrylýar.
- *Işsiz bir sagatdan soň çykmak*: bir sagat içinde düwme ýa-da basyş bolmasa, Navigator çykýar.
- *Iş stoluny awto ýazmak*: penjireler çykanyňyzda ýazylýar we indiki başlanda gaýtarylýar.
- *Bukjany saklamak*: işjeň panel buýrukdan soň we gaýtarylan iş stolunda öz bukjasyny saklaýar.

## Interfeýs

![Sazlamalar penjiresi Interfeýs sahypasynda: ekranyň opsiýalary, taryhyň ölçegi we maslahatyň gijikdirilmesi, dil, reňkler, glifler, bellikler, ugur, bölümler we penjire zolagy](shots/settings-interface.svg)

- *Sagat*, *Menýu zolagyny gizlemek*, *Ýagdaý setirini gizlemek*: menýu zolagyndaky sagat, `F10` basylýança menýu
  zolagynyň özi we aşaky setirdäki düwme zolagy.
- *Ulanyjy ekrany üçin ESC*: boş buýruk setirinde `Esc` indiki düwmä çenli konsoly görkezýär.
- *Buýruk setirini gizlemek* we *Buýruk setirini awtogizlemek*: buýruk setirini hemişe ýa-da boş wagty gizlemek.
- *Blok Insert kursory*: buýruk setirinde blok görnüşli kursor.
- *Redaktoryň ornuny saklamak* we *Görüjiniň ornuny saklamak*: faýl soňky galan penjiresinde we ýerinde gaýtadan
  açylýar.
- *Düzediş taryhyny ýöretmek*, *Göriş taryhyny ýöretmek*, *Bukjalar taryhy*: `Alt+PgUp`, `Alt+PgDn` we
  `Alt+Backspace` görkezýän sanawlary saklamak.
- *Taryhyň ölçegi*: her taryh sanawy näçe ýazgyny saklaýar.
- *Maslahat (ms)*: maslahat görkezilýänçä syçan näçe wagt durmaly; 0 bolsa, maslahat ýok.
- *Dil*: ýazgylaryň we habarlaryň dili.
- *Reňkler*: terminala näçe reňk iberilýär.
- *Glifler*: terminalyň şriftinde haýsy nyşanlar bar diýip hasaplanýar: ýönekeý ASCII, Unicode ýa-da Nerd Font-yň
  nyşanlary.
- *Dialogyň aňyrsyny garalt*: dialogyň aňyrsyndaky zat solgun çekilýär.
- *Bellikler*: belgi gutularynyň we radio düwmeleriň nähili çekilýändigi.
- *Tekst ugry*: çepden saga, sagdan çepe ýa-da dilde okalyşy ýaly.
- *Sazlama bölümi*: bu penjire öz bölümlerini nirede görkezýär.
- *Penjire zolagy*: açyk penjireler menýu zolagynda sanaw bilen ýa-da atlary bilen görkezilýärmi.

## Tassyklamalar

Her gutu Navigator-yň degişli hereketden öň soramagyny üpjün edýär: bir faýly pozmak, birnäçe faýly pozmak, boş
bolmadyk bukjany pozmak, diňe okalýan faýllary pozmak, göçürmek atlandyrýan bukjany döretmek, süýräp taşlamak,
çykmak, redaktorda ýazmak, belligi pozmak we buýrugy henizem işleýän buýruk penjiresini ýapmak.

## Goragçylar

![Sazlamalar penjiresi Goragçylar sahypasynda: saýlanan we elýeterli ekran goragçylary hem-de olaryň başlamagyna çenli wagt](shots/settings-savers.svg)

Ekran goragçysy düwme ýa-da basyş bolmadyk wagtdan soň ekrany eýeleýär.

- *Saýlananlar* nobat bilen çalyşýar. *Goşmak* birini *Elýeterlikler* sanawyndan getirýär, *Aýyrmak* bolsa ony
  aýyrýar.
- *Wagt* näçe garaşmalydygyny görkezýär, ýa-da *Hiç haçan*.
- *Goragçyny syçan bilen çagyrmak*: görkezgiji ýokarky sag burça äkitseňiz, goragçy derrew başlanýar; aşaky sag
  burçda durka hiç biri başlanmaýar.

## Ýurt

![Sazlamalar penjiresi Ýurt sahypasynda: sene formaty, wagt, hepdäniň ilkinji güni, senenama we mysal](shots/settings-country.svg)

- *Sene formaty*: seneleriň ýazylyş tertibi, ýa-da formaty aşakdaky setirde ýazylýan *Öz formaty*.
- *Wagt*: 12 sagatlyk ýa-da 24 sagatlyk sagat.
- *Hepde başy*: senenamalarda hepdäniň ilkinji güni.
- *Senenama ulgamy* we *Senenama görnüşi*: Senenama penjiresiniň haýsy senenamany görkezýändigi we onuň
  Grigorian senenamasynyň ýanynda durýandygy ýa-da durmaýandygy.

*Mysal* saýlanyňyz ýaly ýazylan sene we wagty görkezýär.

## Redaktor/Görüji

![Sazlamalar penjiresi Redaktor/Görüji sahypasynda: redaktoryň opsiýalary, görüjiniň opsiýalary, gyralar, tab ölçegi, setir soňy we ätiýaç kodirowka](shots/settings-editor-viewer.svg)

Täze redaktor ýa-da görüji penjiresiniň näme bilen başlaýandygy. Redaktoryň köp opsiýasy bir penjire üçin onuň
*Parametrler* menýusyndan çalşylyp bilner.

Redaktoryň opsiýalary:

- *Ätiýaçlyk nusgalar*: `F2` bilen ýazanyňyzda köne faýl `NAME.bak` hökmünde saklanýar.
- *Backspace içerigi aýyrýar*: öňdäki boşluklarda `Backspace` ýokardaky setiriň içerigine çenli yza gaýdýar.
- *Awtoýaýlar*: `(`, `{` ýa-da `[` ýazylanda jübüt ýaýy hem ýazylýar.
- *Awtoiçerik*: `Enter` täze setiri ýokardaky ýaly içerik bilen başladýar.
- *Awtogeçirme* we *Geçirende deňlemek*: sag gyradan geçip ýazylan setir geçirilýär, galan setir bolsa gyra çenli
  giňeldilýär.
- *Dik bloklar*: bloklar sütün hökmünde bellenýär.
- *Optimal doldurma*: tab duralgasyna ýetýän boşluklar tab hökmünde ýazylýar.
- *Setiri bölmek* we *Sütüni bölmek*: kursoryň setiri we sütüni bölünýär.
- *Hemişelik bloklar*: kursor süýşende blok bellenen galýar. *Bloklaryň üstünden ýazmak*, ol öçük bolsa: ýazmak we
  goýmak blogy çalyşýar.
- *Faýly gulplamak*: redaktor öz faýlyna beýleki programmalara görünýän gulp goýýar.
- *Tab düwmesi tab ýazýar*: `Tab` boşluk däl-de, tab nyşanyny ýazýar.
- *Setir belgileri*: setirler çepde belgilenýär.
- *Dil serweri*: täze redaktor öz tekstini `lsp.ini` onuň üçin görkezýän [dil serwerine](editor.md#dil-serwerleri)
  açýar. Programma başladýandygy üçin, deslapdan öçük.
- *Parametr zolagy*: aşaky çarçuwa penjiräniň opsiýalaryny görkezýär, basyş bolsa birini çalyşýar.

Görüjiniň opsiýalary: *Hex tertibi* faýllary hex-de açýar, *Setirleri geçirmek* uzyn setirleri geçirýär, *Parametr
zolagy* bolsa redaktorynky ýalydyr.

- *Çep gyra*, *Sag gyra*, *Abzas*: [abzas formatlamasynyň](editor.md#gyralar) gyralary.
- *Tabyň ölçegi*: tabyň ini.
- *Setir soňy (redaktor)*: täze faýla berilýän setir soňy.
- *Ätiýaç kodirowka*: faýl UTF-8 bolmasa, redaktoryň ony nähili okaýandygy.

## Görüji görnüşleri

![Sazlamalar penjiresi Görüji görnüşleri sahypasynda: F3-iň aýratyn görkezýän her faýl görnüşi, ony açmak üçin gutu we faýl maskalary](shots/settings-viewer-types.svg)

`F3`-iň haýsy faýllary tekstinden başga görnüşde görkezýändigi: Markdown, reStructuredText we HTML sahypa hökmünde,
PDF öz teksti hökmünde, suratlar surat hökmünde, CSV we TSV tablisa hökmünde, gurluşly faýllar (JSON, YAML, TOML,
XML) bolsa agaç hökmünde. Her biriniň açmak üçin gutusy we haýsy faýllara degişlidigini görkezýän [faýl
maskalarynyň](panels.md#faýl-maskalary) setiri bar. *SQLite bazalary* maglumat bazasy hökmünde açyljak faýllaryň maskasydyr.

## Faýl panelleri

![Sazlamalar penjiresi Faýl panelleri sahypasynda: panelleriň özüni alyp barşy we görkezilişi, sag düwme we bukja sazlamalaryny ýatda saklamak](shots/settings-file-manager.svg)

Özüni alyp barşy:

- *Bukjany awtomatik çalyşmak*: panel ýanyndaky agaçda kursoryň yzyna eýerýär.
- *Sütünlerden süýrä-we-taşla*: faýllary syçan bilen panelden süýräp çykarmak bolýar.
- *Göçürilenden soň ses*: göçürme gutarandan soň terminalyň jaňy çalynýar.
- *ENTER arhiwi açýar*: arhiwde `Enter` ony bukja hökmünde içinden açýar.
- *ENTER keşpleri birikdirýär*: `.iso` ýa-da `.img` faýlynda `Enter` ony birikdirýär we açýar.
- *SPACE saýlawy çalyşýar*, *DEL faýllary pozýar*, *BS - ýokarky bukja*: bu düwmeler buýruk setiri boş wagty
  panelde işleýär.
- *←/→ düwmelerini ulanmak*: oklar, `Home` we `End` teksti bar buýruk setirini düzedýär. Öçük bolsa, olar muny
  `Shift` bilen edýär.
- *Panelleri awtomatik täzelemek*: bukja diskde üýtgände panel ony gaýtadan okaýar.
- *F8 sebede süýşürýär*: `F8` faýllary pozmazdan Sebede süýşürýär.
- *Beýlekileri iş stoluna*: programmasy bellenmedik faýlda `Enter` ony iş stolunyň programmasynda açýar.
- *Kursoryň soňky ýerine gaýtmak*: bukja dolanyp gelnende kursor galan ýerine goýulýar.
- *Miller sütüniniň ini*: Miller görnüşinde sütüniň ini.

Görkezilişi:

- *Sütünleriň atlary*: sütünleriň üstünde sözbaşy setiri.
- *Maglumat bölüjisi*: sanawyň aşagyndaky jemleriň üstünde çyzyk.
- *Bellik nyşany* we *Belgi*: bellenen faýl bir nyşan bilen bellenýär, haýsy nyşan bolsa şu ýerde saýlanýar.
- *Baglanyşyk maksady setiri*: paneliň aşagyndaky setir simwoliki baglanyşygyň nirä görkezýändigini görkezýär.
- *Parametr baýdaklary*: aşaky çarçuwa paneliň opsiýalaryny görkezýär, basyş bolsa birini çalyşýar.
- *Git ýagdaýy*: git iş agajynda her faýlyň ýagdaýy we sözbaşyda şahasy.

*Sag düwme* syçanyň sag düwmesiniň panelde näme edýändigini saýlaýar: kontekst menýusyny açmak ýa-da faýllary
bellemek. *Bukja sazlamalaryny ýatda saklamak* haýsy bukjalaryň öz tertibini, görnüşini, sütünlerini we faýl
maskasyny saklaýandygyny saýlaýar.

## Maglumat paneli

![Sazlamalar penjiresi Maglumat paneli sahypasynda: maglumat paneliniň görkezýän setirleri, hemmesi bellenen](shots/settings-drive-info.svg)

Maglumat paneliniň (`Ctrl+L`) haýsy setirleri görkezýändigi: bukjanyň ady, onuň jemleri, kursordaky faýl, media
jikme-jiklikleri, göwrümiň ölçegi, boş ýeri we belligi, maşynyň ýady we bukjanyň maglumat faýly.

## Panel deslapkylary

![Sazlamalar penjiresi Panel deslapkylary sahypasynda: tertip, sanawyň aşagyndaky setirler, çep panel we panel görnüşi](shots/settings-panel-defaults.svg)

Täze faýl dolandyryjysynyň panelleriniň nähili başlaýandygy.

- *Tertiplemek* we *Ters tertip*: faýllaryň sanalyş tertibi.
- *Bukjanyň ölçegi*: her bukjanyň ölçegi sanalýar we görkezilýär.
- *Häzirki faýl*, *Saýlanan faýllar*, *Jemler*, *Boş ýer*: sanawyň aşagyndaky setirler.
- *Faýllary bölmek*: faýllar görnüşine görä reňklenýär.
- *Ýerine ýetirilýänler birinji* we *Arhiwler birinji*: şol faýllar beýlekilerden öň sanalýar.
- *Täze dolandyryjynyň çep paneli*: faýl paneli, maglumat paneli, agaç ýa-da hiç zat.
- *Görnüş*: ýönekeý, jikme-jik ýa-da sanaw görnüşi.

## Sütünler

![Sazlamalar penjiresi Sütünler sahypasynda: disk, faýl gözlegi we arhiw üçin sütünler](shots/settings-column-defaults.svg)

Panelüň jikme-jik görnüşinde haýsy sütünleriň görkezilýändigi, üç görnüşli sanaw üçin aýratyn bellenýär. `Alt+K`
olary bir panel üçin üýtgedýär; [Sütünleri sazlamak](panels.md#sütünleri-sazlamak) bölümine serediň.

- *Disk*: diskdäki ýa-da serwerdäki bukja. Sütünler: *Ölçeg*, *Atributlar*, *Baglanyşyklar* (faýlyň näçe ady bar),
  *Eýesi* we *Sene*.
- *Gözleg*: [Faýl gözlegi](panels.md#faýl-gözlemek) panele dolduran sanaw. Şol bir sütünler.
- *Arhiwler*: arhiwiň içinde. *Asyl ölçeg*, *Gysylan ölçeg*, *Gatnaşyk* (näçe gysylandygy), *Atributlar*, *Eýesi* we
  *Sene*.

## Bölmek

![Sazlamalar penjiresi Bölmek sahypasynda: panelleriň reňkleýän bäş toparynyň faýl maskalary](shots/settings-highlight-groups.svg)

Panelleriň reňkleýän bäş toparynyň [faýl maskalary](panels.md#faýl-maskalary): *Suratlar*, *Audio we wideo*,
*Dokumentler*, *Çeşme kody* we *Wagtlaýyn faýllar*. Toparyň maskasyna gabat gelýän faýl, panel üçin *Faýllary
bölmek* bellenen wagty, şol toparyň reňki bilen sanalýar. Reňkleriň özi temanyňkydyr, olar *Parametrler > Reňkler*
astynda üýtgedilýär ([Reňkler](customizing.md#reňkler)).

Bu topar paneldäki atlary reňkleýär; görüjide we redaktorda faýlyň içindäki tekstiň reňkleri `highlight.ini` bilen
bellenýär ([Sintaksisi bölmek](editor.md#sintaksis-bölmegi)).

## Aragatnaşyk

![Sazlamalar penjiresi Aragatnaşyk sahypasynda: baglanyşyklaryň wagtlary, getirilen faýllar, iş stoly bilen utgaşma, ssh opsiýalary we habarlar](shots/settings-remote.svg)

- *Baglanyşygy saklamak, her*: serwere baglanyşygy açyk saklamak üçin näçe wagtdan bir habar iberilýär.
- *Birikmegi garaşmak*: serweriň jogap bermegine näçe wagt garaşmaly.
- *Boş baglanyşygy ýapmak*: ulanylmadyk baglanyşyk näçe wagt açyk galýar.
- *Üýtgeşmeleri gözlemek, her*: serweriň bukjasynda üýtgeşme näçe wagtdan bir barlanýar.
- *Programmanyň üýtgeden faýly yzyna iberilýär*: şeýle faýl gaýtadan ýüklenýärmi: soragdan soň, hemişe ýa-da hiç
  haçan.
- *Iş stoly*: göwrümler, baglanyşyklar we faýllary açmak üçin haýsy iş stolunyň hyzmatlary ulanylýar.
- *Uzak gabygyň ssh parametrleri*: her uzak gabygyň `ssh` buýrugyna goşulýan sözler.
- *Uzyn iş görülmän gutaranda habar bermek*: terminal arka planda bolanda uzyn iş gutaranda iş stoluna nähili habar
  berilýär.

## Gurallar

![Sazlamalar penjiresi Gurallar sahypasynda: age-iň şahsyýet faýllary we prosesler sanawynyň, hyzmatlaryň we ulgam monitorynyň näçe wagtdan bir okaýandygy](shots/settings-tools.svg)

- *Age şahsyýet faýllary*: `age`-iň şifri açmak üçin ulanýan açar faýllary.
- *Prosesler sanawy okaýar, her*, *Hyzmatlar okaýar, her*, *Ulgam monitory okaýar, her*: şol penjireleriň näçe
  wagtdan bir täzelenýändigi.
- *Hyzmat dolandyryjysy*: Hyzmatlar penjiresiniň haýsy hyzmat dolandyryjysy bilen gürleşýändigi.
- *F3 görkezýän žurnal setirleri*: `F3` hyzmatyň žurnalynyň näçesini açýar.
