# Görüji

`F3` kursoryň astyndaky faýly üýtgetmän görkezýär. Faýl näçe uly bolsa-da, ol derrew açylýar.

![Python faýlynda görüji: tekst reňklenen, faýldaky orun aşaky çarçuwada](shots/viewer.svg)

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Aýlamak |
| `F2` | Uzyn setirleri geçirmek ýa-da geçirmegi bes etmek |
| `F4` | Tekst, hex we dump görnüşleriniň arasynda geçmek |
| `F5` | Salga geçmek |
| `F6` | Nyşan süzgüjini üýtgetmek |
| `F7` | Gözlemek; `Shift+F7` ýene gözleýär, `Ctrl+F7` yza tarap gözleýär |
| `Shift+F3` | Markdown, HTML ýa-da şuňa meňzeş faýly şekillendirilen ýa-da çeşme görnüşinde görkezmek |
| `Shift+F4` | Faýly düzetmek |
| `Shift+F5` | Faýly başga at bilen ýazmak |
| `Shift+F6` | Teksti okamak üçin kodirowkany saýlamak |
| `Ctrl+T` | Ösýän faýlyň soňuna eýermek |
| `Ctrl+G` | Diňe tekste gabat gelýän setirleri görkezmek |
| `Alt+PgDn` | Ozal görlen faýllary sanamak |
| `Esc`, `F3` | Görüjini ýapmak |

![Şol bir faýl hex tertibinde: ofset, baýtlar we olaryň nyşanlary](shots/viewer-hex.svg)

Şol buýruklar görüji açyk wagty menýu zolagyndaky *Gör* menýusynda hem bar.

Hex tertibinde baýtlary üýtgetmek bolýar: olaryň üstünden hex sanlary ýazyň ýa-da `Tab` basyp nyşanlary ýazyň.
`Shift+F2` üýtgetmeleri faýla ýazýar.

## Faýly açmak

| Düwme ýa-da element | Näme edýär |
|---|---|
| `F3`, *Faýl > Gör > Bolşy ýaly* | Kursoryň astyndaky faýly görnüşine iň laýyk usulda görkezýär, aşakda seret |
| `Alt+F3`, *Faýl > Gör > Başga görüji bilen* | Ony Navigator-yň görüjisinde görkezýär, hiç wagt tablisa, arhiw ýa-da `viewers.ini`-niň programmasy hökmünde däl |
| *Faýl > Gör > Tekst hökmünde*, *Hex hökmünde* | Görüjini tekst ýa-da hex tertibinde açýar |
| *Faýl > Gör > Maglumat bazasy hökmünde* | dBase ýa-da SQLite faýlyny ady nähili bolsa-da [tablisa](#tablisalar) hökmünde açýar |
| *Faýl > Gör > Elektron tablisa hökmünde* | CSV ýa-da TSV faýlyny tablisa hökmünde açýar |
| *Faýl > Gör > Açmak* | Saýlan faýlyňyzy [faýl dialogynda](dialogs.md#faýl-saýlamak) görkezýär, faýl dolandyryjysy gerek däl |
| `Alt+PgDn` | Ozal görlen faýllaryň sanawyndan faýly görkezýär |

`F3` dBase, SQLite ýa-da CSV faýlyny tablisa hökmünde açýar we arhiwiň içine `Enter` ýaly girýär. Ondan başga ýagdaýda,
`viewers.ini` faýl üçin programma görkezen bolsa, ony şol programma görkezýär ([faýl baglanyşyklary](user-menu.md#faýl-baglanyşyklary));
görkezmedik bolsa, Navigator-yň görüjisi görkezýär. Sazlamalaryň [Ulgam](settings.md#ulgam) sahypasynda *Içki görüji* belgisi aýrylanda,
`F3` `viewers.ini`-niň programmasyny, ol ýok bolsa `$PAGER`-i işledýär.

Bukjada `F3` onuň içindäki hemme zadyň ululygyny hasaplaýar.

## Aýratyn görkezilýän zatlar

Käbir faýllar tekst hökmünde däl, başga görnüşde görkezilýär. `Shift+F3` ýa-da *Gör > Bellik görnüşi* ony faýlyň öz teksti bilen
çalşyrýar; aşaky çarçuwadaky `{Markdown}` ýaly bellik tekst görünýän wagty çyzylýar, onuň üstüne basmak hem çalşyrýar.

![Sahypa hökmünde görkezilen Markdown faýly: aşagyna çyzylan sözbaşy, abzas, nokatly sanaw we tablisa, aşaky çarçuwada {Markdown}](shots/markup-view.svg)

- **Markdown we HTML** sahypa hökmünde görkezilýär: sözbaşylar, sanawlar, tablisalar, sitatalar we kod
  bloklary ýerleşdirilýär, abzaslar penjiräniň giňligine laýyk ýaýradylýar. Terminalyňyz sahypadaky baglanyşygy açyp biler.
  `F7` bilen gözleg faýlyň öz tekstinde geçýär we ýeri sahypada görkezýär.
- *documents* [plagini](plugins.md) bilen **reStructuredText, EPUB, Word we OpenDocument faýllary** hem sahypa hökmünde, **PDF** bolsa
  sahypa-sahypa teksti hökmünde görkezilýär: onuň içindäki suratlar taşlanýar we `F7` PDF-iň tekstini tapmaýar,
  sebäbi ol faýlyň içinde gaplanan.
- **ANSI grafikasy** (`.ans`) DOS ekranynyň ýa-da BBS-iň çekişi ýaly öz reňklerinde çekilýär: 437 kod sahypasynyň
  bloklary we çyzyklary, on alty VGA reňki we kursoryň hereketleri. `Shift+F3` onuň ýerine escape kodlaryny görkezýär.
- **Surat** surat çekip bilýän terminalda surat hökmünde çekilýär, kitty-niň grafika protokoly ýa-da
  sixel arkaly. Suratlaryň köp görnüşi Pillow Python paketini talap edýär (`pip install navigator-fm[images]`);
  ol ýok bolsa, diňe kitty-de PNG çekilýär. Başga ýerde suratyň baýtlary görkezilýär. Terminalyň näme edip bilýänini
  soramak ýalňyşlyk berende, `--graphics` [buýruk setirinde](command-line.md#reňkler-we-nyşanlar) muny görkezýär.
- **JSON, YAML, TOML, XML we property list-ler** tekst hökmünde açylýar, `Shift+F3` bolsa olary [maglumat
  agajy](#maglumat-agajy) hökmünde görkezýär.
- **dBase, SQLite we CSV faýllary** ýazgylaryň [tablisasy](#tablisalar) hökmünde aýratyn penjirede açylýar.

4 MB-dan uly faýl ýa-da 64 MB-dan uly surat tekst hökmünde görkezilýär. Haýsy görnüşleriň aýratyn görkezilýänini we
haýsy faýl maskalary boýunça edilýänini [Görüji görnüşleri](settings.md#görüji-görnüşleri) sazlamalary aýdýar.

## Çalt görmek

`Ctrl+Q` kursoryň astyndaky faýly beýleki paneliň ýerinde görkezýär we kursor süýşende ol hem eýerýär. `Tab` klawiaturany
görnüşiň içine geçirýär, şol ýerde görüjiniň düwmeleri işleýär.

![Sag paneliň ýerinde çalt görmek: çep paneliň kursorynyň astyndaky LICENSE faýlynyň teksti](shots/quick-view.svg)

## Gözlemek

`F7` faýlda gözleýär. `Shift+F7` ýene gözleýär, `Ctrl+F7` bolsa yza tarap gözleýär.

![Görüjiniň Gözleg dialogy: tekst, şol tekst hex baýtlary hökmünde, opsiýalar we ugur](shots/viewer-find.svg)

- *Gözlenýän* gözlenmeli tekst. *Hex* şol gözlegiň hex sanlary bilen ýazylan baýtlary; gözleýän zadyňyza laýyk
  setire ýazyň.
- *Registre duýgur* uly we kiçi harplary tapawutlandyrýar.
- *Doly sözler* uzyn sözüň bölegi bolan tekstden geçýär.
- *Ugur*: *Öňe* faýlyň soňuna, ýa-da *Yza* onuň başyna tarap.

Uly faýlda gözleg öz barşyny görkezýär, *Duruzmak*, `Esc` ýa-da `Enter` ony bes edýär.

## Salga geçmek

Hex tertibinde `F5` *Salgy* soraýar, ýagny faýldaky hex ýazylan orun, we faýly şol ýerden görkezýär.

## Setirleri süzmek

`Ctrl+G` ýa-da *Gör > Setirleri süzmek* diňe tekst bar bolan setirleri görkezýär.

![Setirleri süzmek dialogy: error teksti we Regulýar aňlatma, Registre duýgur we Tersine opsiýalary](shots/filter-lines.svg)

- *Regulýar aňlatma* teksti regulýar aňlatma hökmünde kabul edýär.
- *Registre duýgur* uly we kiçi harplary tapawutlandyrýar.
- *Tersine (gabat gelmeýän setirler)* ony öz içinde saklamaýan setirleri görkezýär.

## Maglumat agajy

JSON, YAML, TOML, XML ýa-da property-list faýlynda `Shift+F3` onuň maglumatyny agaç hökmünde görkezýär, `Shift+F3`
ýene basylsa tekste dolanýar. Aşakdaky setir kursoryň astyndaky düwüniň ýoludyr.

![JSON faýlynyň maglumat agajy: açarlary we bahalary, panels we servers şahalary açyk, aşakda kursoryň astyndaky düwüniň ýoly .panels](shots/data-tree.svg)

| Düwme | Näme edýär |
|---|---|
| `F7` | Açarlarda we bahalarda gözlemek; `Shift+F7` ýene gözleýär |
| `Ctrl+S` | Açary ýazylyşy bilen tapmak |
| `Ctrl+Ins` | Düwüniň ýoluny buferre göçürmek |
| `Ctrl+Shift+C` | Düwüniň bahasyny buferre göçürmek |
| `Shift+F4` | Faýly düzetmek |
| `Esc` | Penjireni ýapmak |

*Maglumatlar* menýusynda şol buýruklar we *Hemmesini açmak* bar.

## Tablisada gözlemek

Tablisada `F7` ýazgylarda tekst gözleýär. `Shift+F7` gözlegi gaýtalaýar.

- *Gözlenýän* gözlenmeli tekst.
- *Registre duýgur* uly we kiçi harplary tapawutlandyrýar.
- *Gerim*: *Kursor meýdanynda* diňe kursoryň ýerleşýän sütüninde, *Ähli meýdanlarda* her sütünde gözleýär.
- *Ugur*: *Öňe* kursordan soňky ýazga tarap, *Yza* birinji ýazga tarap, ýa-da *Başyndan* birinji ýazgydan başlap.

## Tablisalar

dBase, SQLite ýa-da CSV faýly ýazgylaryň tablisasy hökmünde açylýar.

![CSV faýly tablisa hökmünde: bäş sütünli sözbaşy setiri we sekiz ýazga, aşaky çarçuwada 1/8](shots/table-view.svg)

- `F2` tablisanyň gurluşyny görkezýär: onuň meýdanlaryny we görnüşlerini.
- Memo meýdanynda `F3` memonyň teksti dialogda görkezýär, şol ýerde görüjiniň düwmeleri işleýär.
- SQLite faýlynda `F6` sorag soraýar. Diňe okaýan sorag işledilýär; faýl hiç wagt üýtgedilmeýär.
- CSV ýa-da TSV faýlynda `Shift+F6` onuň öýjüklere nähili bölünýänini kesgitleýär: *Bölüji* (*Otur*, *Nokatly otur*,
  *Tab*, *Wertikal çyzyk* ýa-da ýanynda ýazylan nyşan bilen *Başga*), *Ilkinji setir - sözbaşy* bolup-bolmasyny we
  *Kodirowka*-ny.
