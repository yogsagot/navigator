# Ikustailea

`F3` teklak kurtsorearen azpiko fitxategia erakusten du, aldatu gabe. Berehala irekitzen da, fitxategia zein handia den kontuan hartu gabe.

![Ikustailea Python fitxategi batean, testua koloreztatuta eta fitxategiko kokalekua beheko markoan](shots/viewer.svg)

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Korritu |
| `F2` | Lerro luzeak doitu, edo doitzeari utzi |
| `F4` | Testu, hex eta dump artean aldatu |
| `F5` | Helbide batera joan |
| `F6` | Karaktere-iragazkia aldatu |
| `F7` | Bilatu; `Shift+F7` teklak berriro bilatzen du, `Ctrl+F7` teklak atzera |
| `Shift+F3` | Markdown, HTML edo antzeko fitxategi bat errendatuta erakutsi, edo bere iturburuan |
| `Shift+F4` | Fitxategia editatu |
| `Shift+F5` | Fitxategia beste izen batekin gorde |
| `Shift+F6` | Testua irakurtzeko kodeketa aukeratu |
| `Ctrl+T` | Hazten ari den fitxategi baten amaiera jarraitu |
| `Ctrl+G` | Testu batekin bat datozen lerroak soilik erakutsi |
| `Alt+PgDn` | Lehenago ikusitako fitxategiak zerrendatu |
| `Esc`, `F3` | Ikustailea itxi |

![Fitxategi bera hex moduan: desplazamendua, byteak eta adierazten dituzten karaktereak](shots/viewer-hex.svg)

Komando berak *Ikusi* menuan daude; menu hori menu-barran agertzen da ikustaile bat irekita dagoen bitartean.

Hex moduan byteak alda ditzakezu: idatzi hex digituak haien gainean, edo sakatu `Tab` eta idatzi karaktereak. `Shift+F2` teklak aldaketak fitxategian idazten ditu.

## Fitxategi bat irekitzea

| Tekla edo sarrera | Zer egiten duen |
|---|---|
| `F3`, *Fitxategia > Ikusi > Dagoen bezala* | Kurtsorearen azpiko fitxategia bere motak hobekien erakusten duen eran ikusten du, jarraian azaldu bezala |
| `Alt+F3`, *Fitxategia > Ikusi > Beste ikuspegi bat* | Navigator-en ikustailean ikusten du, inoiz taula gisa, artxibo gisa edo `viewers.ini` fitxategiko programarekin ez |
| *Fitxategia > Ikusi > Testu gisa*, *Hex gisa* | Ikustailea testu moduan edo hex moduan irekitzen du |
| *Fitxategia > Ikusi > Datu-base gisa* | dBase edo SQLite fitxategi bat [taula](#taulak) gisa irekitzen du, izena zein den kontuan hartu gabe |
| *Fitxategia > Ikusi > Kalkulu-orri gisa* | CSV edo TSV fitxategi bat taula gisa irekitzen du |
| *Fitxategia > Ikusi > Ireki* | Zuk aukeratutako fitxategi bat ikusten du [fitxategi-koadro](dialogs.md#fitxategi-bat-aukeratzea) batean, fitxategi-kudeatzailerik behar izan gabe |
| `Alt+PgDn` | Lehenago ikusitako fitxategien zerrendako fitxategi bat ikusten du |

`F3` teklak dBase, SQLite edo CSV fitxategi bat taula gisa irekitzen du eta artxibo baten barnera sartzen da, `Enter` teklak bezala. Bestela, `viewers.ini` fitxategiak fitxategiarentzat programa bat ematen badu, programa horrek erakusten du ([fitxategi-elkarteak](user-menu.md#fitxategi-elkarteak)); ez bada, Navigator-en ikustailea arduratzen da. Ezarpenen [Sistema](settings.md#sistema) orrian *Barneko ikustailea* markatu gabe dagoenean, `F3` teklak `viewers.ini` fitxategiko programa exekutatzen du, edo, bestela, `$PAGER`.

Karpeta baten gainean `F3` sakatzean, barruko guztiaren tamaina kontatzen da.

## Bereziki erakusten dena

Fitxategi batzuk beren testua ez den beste zerbait gisa erakusten dira. `Shift+F3` teklak, edo *Ikusi > Markaketa-ikuspegia* aukerak, horren eta fitxategiaren testu propioaren artean aldatzen du; beheko markoko marka bat, adibidez `{Markdown}`, marratuta dago testua ikusten duzun bitartean, eta hari klik egiteak ere aldatzen du.

![Markdown fitxategi bat orri gisa erakusten: azpimarratutako izenburu bat, paragrafo bat, buletdun zerrenda bat eta taula bat, eta {Markdown} beheko markoan](shots/markup-view.svg)

- **Markdown eta HTML** orri gisa erakusten dira: izenburuak, zerrendak, taulak, aipuak eta kode-blokeak antolatuta, eta paragrafoak leihoaren zabalerara doituta. Zure terminalak orriko esteka bat ireki dezake. `F7` teklaz bilatzean fitxategiaren beraren testuan bilatzen da, eta lekua orrian erakusten da.
- **ANSI artea** (`.ans`) bere koloreetan margotzen da, DOS pantaila batek edo BBS batek marrazten zuen bezala: 437 kode-orriko blokeak eta lerroak, VGAren hamasei koloreak eta kurtsorearen mugimenduak. `Shift+F3`-k horren ordez ihes-kodeak erakusten ditu.
- *documents* [osagarriarekin](plugins.md), **reStructuredText, EPUB, Word eta OpenDocument fitxategiak** ere orri gisa erakusten dira, eta **PDF bat** bere testu gisa, orriz orri: barruko irudiak kanpoan geratzen dira, eta `F7` teklak ez du PDF baten testua aurkitzen, fitxategiaren barruan paketatuta dagoelako.
- **Irudi bat** irudi gisa marrazten da, marrazteko gai den terminal batean, kitty-ren protokolo grafikoaren edo sixel-en bidez. Irudi mota gehienek Pillow Python paketea behar dute (`pip install navigator-fm[images]`); hori gabe, kitty-ko PNG bat bakarrik marrazten da. Beste lekuetan irudiaren byteak erakusten dira. [Komando-lerroko](command-line.md#koloreak-eta-karaktereak) `--graphics` aukerak terminalak zer egin dezakeen adierazten du, terminala galdetzeak huts egiten duenean.
- **JSON, YAML, TOML, XML eta propietate-zerrendak** testu gisa irekitzen dira, eta `Shift+F3` teklak [datu-zuhaitz](#datu-zuhaitza) gisa erakusten ditu.
- **dBase, SQLite eta CSV fitxategiak** erregistroen [taula](#taulak) gisa irekitzen dira, beren leihoan.

4 MB baino handiagoa den fitxategi bat, edo 64 MB baino handiagoa den irudi bat, bere testu gisa erakusten da. [Ikustaile-motak](settings.md#ikustaile-motak) ezarpenek zehazten dute zein motak erakusten diren bereziki, eta zein fitxategi-maskararekin.

## Ikuspegi azkarra

`Ctrl+Q` teklak kurtsorearen azpiko fitxategia beste panelaren lekuan erakusten du, eta kurtsorea mugitzen den heinean jarraitzen du. `Tab` teklak teklatua ikuspegira eramaten du, non ikustailearen teklek funtzionatzen duten.

![Ikuspegi azkarra eskuineko panelaren lekuan: ezkerreko panelaren kurtsorearen azpiko LICENSE fitxategiaren testua](shots/quick-view.svg)

## Bilaketa

`F7` teklak fitxategian bilatzen du. `Shift+F7` teklak berriro bilatzen du eta `Ctrl+F7` teklak atzera.

![Ikustailearen bilaketa-koadroa: testua, testu bera hex byte gisa, aukerak eta norabidea](shots/viewer-find.svg)

- *Bilatu* bilatu beharreko testua da. *Hex* bilaketa bera da, byte gisa hex digituetan idatzita; idatzi bilatzen duzunari hobekien egokitzen zaion lerroan.
- *Maiuskulak bereizi* aukerak letra larriak eta xeheak bereizten ditu.
- *Hitz osoak* aukerak testua baztertzen du hitz luzeago baten zati denean.
- *Norabidea*: *Aurrera* fitxategiaren amaierarantz, edo *Atzera* haren hasierarantz.

Fitxategi handi baten bilaketak bere aurrerapena erakusten du, eta *Gelditu*, `Esc` edo `Enter` aukerak amaitzen du.

## Helbide batera joan

Hex moduan `F5` teklak *Helbidea* eskatzen du, hex-ean idatzitako fitxategiko kokaleku bat, eta fitxategia handik aurrera erakusten du.

## Lerroak iragazi

`Ctrl+G` teklak, edo *Ikusi > Iragazi lerroak* aukerak, testu bat duten lerroak soilik erakusten ditu.

![Lerroak iragazteko koadroa: error testua, eta Espresio erregularra, Maiuskulak bereizi eta Alderantzikatu aukerak](shots/filter-lines.svg)

- *Espresio erregularra* aukerak testua espresio erregular gisa hartzen du.
- *Maiuskulak bereizi* aukerak letra larriak eta xeheak bereizten ditu.
- *Alderantzikatu (bat ez datozenak)* aukerak testua ez duten lerroak erakusten ditu.

## Datu-zuhaitza

JSON, YAML, TOML, XML edo propietate-zerrenda fitxategi batean `Shift+F3` sakatzean, bere datuak zuhaitz gisa erakusten dira, eta `Shift+F3` berriz sakatzean testura itzultzen da. Beheko errenkada kurtsorearen azpiko nodoaren bidea da.

![JSON fitxategi baten datu-zuhaitza: bere gakoak eta balioak, panels eta servers adarrak irekita, eta .panels, kurtsorearen azpiko nodoaren bidea, behean](shots/data-tree.svg)

| Tekla | Zer egiten duen |
|---|---|
| `F7` | Gakoetan eta balioetan bilatu; `Shift+F7` teklak berriro bilatzen du |
| `Ctrl+S` | Gako bat bilatu idazten duzun heinean |
| `Ctrl+Ins` | Nodoaren bidea arbelera kopiatu |
| `Ctrl+Shift+C` | Nodoaren balioa arbelera kopiatu |
| `Shift+F4` | Fitxategia editatu |
| `Esc` | Leihoa itxi |

*Datuak* menuak komando berak ditu, eta *Zabaldu dena*.

## Taula batean bilatzea

Taulan `F7` teklak erregistroetan testu bat bilatzen du. `Shift+F7` teklak bilaketa errepikatzen du.

- *Bilatu testua* bilatu beharreko testua da.
- *Maiuskulak bereizi* aukerak letra larriak eta xeheak bereizten ditu.
- *Esparrua*: *Kurtsoreko eremuan* kurtsorea dagoen zutabean bakarrik bilatzen du, *Eremu guztietan* zutabe guztietan.
- *Norabidea*: *Aurrera* kurtsoretik azken erregistrorantz, *Atzera* lehen erregistrorantz, edo *Esparru osorik* lehen erregistrotik aurrera.

## Taulak

dBase, SQLite edo CSV fitxategi bat erregistroen taula gisa irekitzen da.

![CSV fitxategi bat taula gisa: bost zutabeko goiburu-errenkada bat eta zortzi erregistro, eta 1/8 beheko markoan](shots/table-view.svg)

- `F2` teklak taularen egitura erakusten du: bere eremuak eta motak.
- Memo-eremu batean `F3` sakatzean, memoaren testua koadro batean erakusten da, non ikustailearen teklek funtzionatzen duten.
- SQLite fitxategi batean `F6` teklak kontsulta bat eskatzen du. Irakurtzen duen kontsulta bat bakarrik exekutatzen da; fitxategia ez da inoiz aldatzen.
- CSV edo TSV fitxategi batean `Shift+F6` teklak zelulatan nola zatitzen den ezartzen du: *Mugatzailea* (*Koma*, *Puntu eta koma*, *Tab*, *Barra bertikala*, edo *Beste batzuk*, ondoan idatzitako karakterearekin), *Lehen errenkada goiburua da* aukera, eta *Kodeketa*.
