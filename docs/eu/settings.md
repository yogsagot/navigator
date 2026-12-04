# Ezarpenak

*Aukerak > Ezarpenak* sarrerak ezarpen guztiak hamabost orritan biltzen ditu. `Ctrl+PgUp` eta `Ctrl+PgDn` teklek orriz aldatzen dute; *Aukerak > Konfigurazioa* eta *Aukerak > Fitxategi-kudeatzailea* azpiko sarrerek koadroa beren orrian irekitzen dute. Sagua aukera baten gainean utziz gero, aukerak zer egiten duen erakusten da.

*Ados*-ek aldaketak berehala aplikatzen ditu eta `navigator.ini` fitxategian idazten ditu. *Utzi*-k baztertu egiten ditu.

![Ezarpenak koadroa Berrespenak orrian, orrien fitxak goian](shots/settings.svg)

## Sistema

![Ezarpenak koadroa Sistema orrian: aukerak, aldi baterako karpeta, ustekabeko hutsegite batean zer egin, blokeo-txostena eta root sarbidea](shots/settings-system.svg)

- *Barneko editorea* eta *Barneko ikustailea*: `F4` eta `F3` teklek Navigatorren editore eta ikustaile propioak erabiltzen dituzte. Desaktibatuta, `$EDITOR` eta `$PAGER` aldagaiek izendatutako programak exekutatzen dituzte.
- *Sistemako arbela*: mahaigaineko arbelera kopiatu eta hartatik itsatsi. Desaktibatuta, Navigatorrek bere arbela propioa mantentzen du.
- *Erakutsi fitxategi ezkutuak*: panel berri batek fitxategi ezkutuak erakusten ditu. `Ctrl+H`-k panel bakar bat aldatzen du.
- *Sinkronizatu kopiatu ondoren*: kopiatutako fitxategi bakoitza diskoan idazten da amaitutzat jo aurretik.
- *Barneko terminala*: `Ctrl+O`-k kontsola Navigatorren barruan erakusten du. Desaktibatuta, terminal osoa shell-ari ematen dio.
- *Leiho handitu* eta *Leiho modalak*: leiho propio batean exekutatutako komando bat nola irekitzen den.
- *Aldi baterako karpeta*: aldi baterako fitxategiak non gordetzen diren. Hutsik badago, `$TMPDIR`.
- *Ustekabeko hutsegiteak*: ustekabeko errore batek mezu bat erakusten du bere xehetasunekin, edo Navigator itxi eta xehetasunak inprimatzen ditu.
- *Jakinarazi blokeoa*: Navigatorrek zenbat segundoz utzi dezakeen erantzuten arrazoia `errors.log` fitxategian idatzi aurretik.
- *Root sarbidea*: baimena ukatu zaion urrats bat nola egin daitekeen berriro root gisa: `sudo` bidez, `pkexec` bidez, edo inoiz ez.
- *Mantendu root irekita*: root sarbideak zenbat minutuz irekita jarraitzen duen azken erabileraren ondoren. Ikus [Root gisa lan egitea](as-root.md).

## Abiaraztea

![Ezarpenak koadroa Abiaraztea orrian: abiaraztearen eta ixtearen aukerak](shots/settings-startup.svg)

- *Exekutatu erabiltzaile-menua*: erabiltzaile-menua (`F2`) Navigator abiaraztean irekitzen da.
- *Garbitu historia*: finkatuta ez dauden historia-sarrerak abiaraztean kentzen dira.
- *Irten ordubete geldirik*: Navigator ordubetez tekla edo klikik gabe egon ondoren ateratzen da.
- *Gorde mahaigaina automatikoki*: leihoak irtetean gordetzen dira eta hurrengo abiaraztean leheneratzen dira.
- *Mantendu karpeta*: panel aktiboak bere karpeta mantentzen du komando baten ondoren eta leheneratutako mahaigain batean.

## Interfazea

![Ezarpenak koadroa Interfazea orrian: pantailaren aukerak, historiaren tamaina eta aholkuaren atzerapena, eta hizkuntza, koloreak, glifoak, markak, norabidea, fitxak eta leiho-barra](shots/settings-interface.svg)

- *Erlojua*, *Ezkutatu menu-barra*, *Ezkutatu egoera-lerroa*: ordua menu-barran, menu-barra bera `F10` sakatu arte, eta tekla-barra beheko lerroan.
- *ESC erabiltzaile-pantailarako*: komando-lerro huts batean `Esc`-ek kontsola erakusten du hurrengo tekla arte.
- *Ezkutatu komando-lerroa* eta *Ezkutatu komando-lerroa automatikoki*: komando-lerroa beti ezkutatu, edo hutsik dagoen bitartean.
- *Bloke-kurtsorea*: bloke-kurtsorea komando-lerroan.
- *Editorearen kokapena* eta *Ikustailearen kokapena*: fitxategi bat azkenekoz utzi zen leihoan eta lekuan irekitzen da berriro.
- *Edizio-historia*, *Ikuspen-historia*, *Jarraitu karpetei*: `Alt+PgUp`, `Alt+PgDn` eta `Alt+Backspace` teklek erakusten dituzten zerrendak mantentzen dituzte.
- *Historia-luzera*: historia-zerrenda bakoitzak zenbat sarrera mantentzen dituen.
- *Aholkuen atzer. (ms)*: sagua zenbat denboraz geldirik egon behar den aholku bat erakutsi aurretik; 0 aholkurik ez erakusteko.
- *Hizkuntza*: epigrafeen eta mezuen hizkuntza.
- *Koloreak*: terminalari zenbat kolore bidali.
- *Glifoak*: terminalaren letra-tipoak zein karaktere dituela suposatzen den: ASCII soila, Unicode, edo Nerd Font baten ikonoak.
- *Ilundu atzealdea*: elkarrizketa-koadro baten atzean dagoena argitasun gutxiagoz margotzen da.
- *Markak*: kontrol-laukiak eta aukera-botoiak nola marrazten diren.
- *Norabidea*: ezkerretik eskuinera, eskuinetik ezkerrera, edo hizkuntzak irakurtzen duen bezala.
- *Fitxak*: koadro honek bere fitxak non erakusten dituen.
- *Leihoak (Win)*: irekitako leihoak menu-barran zerrendatzen diren ala ez, zenbakiz edo izenburuekin.

## Berrespenak

Koadro bakoitzak Navigatorrek ekintza baino lehen galdetzea eragiten du: fitxategi bat ezabatzea, hainbat ezabatzea, hutsik ez dagoen karpeta bat ezabatzea, irakurtzeko soilik diren fitxategiak ezabatzea, kopia batek izendatzen duen karpeta bat sortzea, arrastatu-eta-jaregitea, ateratzea, editorean gordetzea, laster-marka bat ezabatzea, eta komandoa oraindik exekutatzen ari den komando-leiho bat ixtea.

## Babesleak

![Ezarpenak koadroa Babesleak orrian: hautatutako eta eskuragarri dauden pantaila-babesleak, eta bat hasi aurreko denbora](shots/settings-savers.svg)

Pantaila-babesle batek pantaila hartzen du tekla edo klikik gabeko denbora baten ondoren.

- *Hautatuak* txandaka agertzen dira. *Gehitu*-k bat sartzen du *Eskuragarriak* zerrendatik, eta *Kendu*-k kentzen du.
- *Ordua* da zenbat itxaron behar den, edo *Inoiz ez*.
- *Deitu saguarekin*: erakuslea goiko eskuineko izkinara eramanez gero, babesle bat berehala hasten da; beheko eskuineko izkinan dagoen bitartean, bat ere ez da hasten.

## Herrialdea

![Ezarpenak koadroa Herrialdea orrian: data-formatua, ordua, asteko lehen eguna, egutegia eta adibide bat](shots/settings-country.svg)

- *Data-formatua*: datak idazteko ordena, edo *Pertsonala* formatua *Formatu propioa* lerroan idatzita.
- *Ordua*: 12 orduko edo 24 orduko erlojua.
- *Lehen eguna*: asteko lehen eguna egutegietan.
- *Egutegi-mota* eta *Egutegi-ikuspegia*: Egutegia leihoak zein egutegi erakusten duen, eta egutegi gregorianoaren ondoan dagoen ala ez.

*Adibidea*-k hautatutako moduan idatzitako data eta ordu bat erakusten du.

## Editorea/Ikustailea

![Ezarpenak koadroa Editorea/Ikustailea orrian: editorearen aukerak, ikustailearenak, marjinak, tab-tamaina, lerro-zatitzailea eta ordezko kodeketa](shots/settings-editor-viewer.svg)

Editore- edo ikustaile-leiho berri batek zerekin hasten den. Editorearenetako gehienak leiho bakarrerako alda daitezke bere *Aukerak* menutik.

Editorearen aukerak:

- *Sortu babeskopiak*: `F2`-rekin gordetzean fitxategi zaharra `NAME.bak` gisa mantentzen da.
- *Backspace-k koska kentzen du*: hasierako zuriuneetan `Backspace`-k goiko lerro baten koskara itzultzen du.
- *Parentesi automatikoak*: `(`, `{` edo `[` idazteak bere bikotea ere idazten du.
- *Koska automatikoa*: `Enter`-ek lerro berria goiko lerroak bezala koskatzen du.
- *Egokitze automatikoa* eta *Justifikatu egokitzean*: eskuin-marjinatik haratago idatzitako lerro bat egokitu egiten da, eta atzean geratzen den lerroa marjinara arte zabaltzen da.
- *Bloke bertikalak*: blokeak zutabe gisa markatzen dira.
- *Bete optimoa*: tabulazio-geldialdi batera iristen diren zuriuneak tabulazio gisa idazten dira.
- *Nabarmendu lerroa* eta *Nabarmendu zutabea*: kurtsorearen lerroa eta zutabea nabarmentzen dira.
- *Bloke iraunkorrak*: kurtsorea mugitzean blokea markatuta jarraitzen du. *Gainidatzi blokeak*, hori desaktibatuta dagoenean: idazteak eta itsasteak blokea ordezkatzen dute.
- *Blokeatu fitxategia*: editoreak bere fitxategian beste programek ikus dezaketen blokeo bat mantentzen du.
- *Tab-ek tabulazioak txertatu*: `Tab`-ek tabulazio-karaktere bat txertatzen du, ez zuriuneak.
- *Lerro-zenbakiak*: lerroak ezkerrean zenbakitzen dira.
- *Hizkuntza-zerbitzaria*: editore berri batek bere testua `lsp.ini`-k berarentzat izendatzen duen [hizkuntza-zerbitzarian](editor.md#hizkuntza-zerbitzariak) irekitzen du. Lehenetsiz desaktibatuta dago, programa bat abiarazten baitu.
- *Aukera-barra*: beheko markoak leihoaren aukerak erakusten ditu, eta klik batek bat aldatzen du.

Ikustailearen aukerak: *Hex modua*-k fitxategiak hex-ean irekitzen ditu, *Egokitu lerroak*-k lerro luzeak egokitzen ditu, eta *Aukera-barra* editorearena bezalakoa da.

- *Ezker-marjina*, *Eskuin-marjina*, *Paragrafoa*: [paragrafoen formatuaren](editor.md#marjinak) marjinak.
- *Tab tamaina*: tabulazio baten zabalera.
- *Lerro-zatitzailea*: fitxategi berri bati ematen zaion lerro-amaiera.
- *UTF-8 ez bada*: UTF-8 ez den fitxategi bat editoreak zer gisa irakurtzen duen.

## Ikustaile-motak

![Ezarpenak koadroa Ikustaile-motak orrian: F3-k modu berezian erakusten duen fitxategi mota bakoitza, aktibatzeko koadro batekin eta bere fitxategi-maskarekin](shots/settings-viewer-types.svg)

`F3`-k zein fitxategi erakusten dituen testua ez den beste zerbait gisa: Markdown, reStructuredText eta HTML orri gisa, PDF bere testu gisa, irudiak irudi gisa, CSV eta TSV taula gisa, eta fitxategi egituratuak (JSON, YAML, TOML, XML) zuhaitz gisa. Bakoitzak aktibatzeko koadro bat du eta zeini aplikatzen zaion esaten duten [fitxategi-maskaren](panels.md#fitxategi-maskarak) lerro bat. *SQLite datu-baseak* datu-base gisa irekiko diren fitxategien maskara da.

## Fitxategi-panelak

![Ezarpenak koadroa Fitxategi-panelak orrian: panelen portaera eta pantaila-aukerak, eskuin-botoia, eta karpeta-ezarpenak gogoratzea](shots/settings-file-manager.svg)

Portaera:

- *Karpeta automatikoki aldatu*: panelak ondoko zuhaitzeko kurtsorea jarraitzen du.
- *Arrastatu-eta-jaregin zutabeak*: fitxategiak panel batetik sagua erabiliz arrastatu daitezke.
- *Bip kopiatu ondoren*: terminalaren txirrina jotzen da kopia bat amaitzean.
- *ENTER: artxiboak ireki*: artxibo batean `Enter`-ek barrura sartzen da karpeta bat balitz bezala.
- *ENTER: disko-irudiak muntatu*: `.iso` edo `.img` fitxategi batean `Enter`-ek muntatu eta irekitzen du.
- *SPACE: hautapena aldatu*, *DEL: fitxategiak ezabatu*, *BS - goiko karpeta*: tekla hauek panelean lan egiten dute komando-lerroa hutsik dagoen bitartean.
- *Erabili ←/→ teklak*: gezien, `Home`-ren eta `End`-en bidez testua duen komando-lerro bat editatzen da. Desaktibatuta, `Shift`-ekin egiten da.
- *Freskatu panelak automatikoki*: panel batek bere karpeta berriro irakurtzen du diskoan aldatzen denean.
- *F8-k zakarrontzira*: `F8`-k fitxategiak Zakarrontzira mugitzen ditu ezabatu beharrean.
- *Beste fitxategiak mahaigainera*: programarik ezarrita ez duen fitxategi batean `Enter`-ek mahaigaineko aplikazioan irekitzen du.
- *Itzuli azken kokapenera*: karpeta batera itzultzean kurtsorea utzi zen lekuan jartzen da.
- *Miller zutabe-zabalera*: Miller ikuspegiko zutabe baten zabalera.

Pantaila:

- *Zutabeen izenburuak*: zutabeen gaineko goiburu-lerro bat.
- *Informazio-zatitzailea*: zerrendaren azpiko guztiren gaineko lerro bat.
- *Marka-karakterea* eta *Marka*: markatutako fitxategi bat zeinu batekin markatzen da, eta zein zeinurekin.
- *Estekaren helburu-lerroa*: panelaren azpiko lerro batek esteka sinboliko batek nora seinalatzen duen erakusten du.
- *Aukera-banderak*: beheko markoak panelaren aukerak erakusten ditu, eta klik batek bat aldatzen du.
- *Git egoera*: git lan-zuhaitz batean, fitxategi bakoitzaren egoera, eta adarra izenburuan.

*Eskuin-botoia*-k saguaren eskuineko botoiak panelean zer egiten duen hautatzen du: testuinguru-menua ireki, edo fitxategiak markatu. *Gogoratu karpeta-ezarpenak*-k zein karpetak mantentzen dituzten beren ordena, ikuspegi, zutabe eta fitxategi-maskara hautatzen du.

## Informazio-panela

![Ezarpenak koadroa Informazio-panela orrian: informazio-panelak erakusten dituen lerroak, denak markatuta](shots/settings-drive-info.svg)

Informazio-panelak (`Ctrl+L`) zein lerro erakusten dituen: karpetaren izena, bere guztirakoak, kurtsoreko fitxategia, euskarriaren xehetasunak, bolumenaren tamaina, leku librea eta etiketa, makinaren memoria, eta karpetaren informazio-fitxategia.

## Panel lehenetsiak

![Ezarpenak koadroa Panel lehenetsiak orrian: ordenatzeko modua, zerrendaren azpiko lerroak, ezkerreko panela eta panel-modua](shots/settings-panel-defaults.svg)

Fitxategi-kudeatzaile berri baten panelak nola hasten diren.

- *Ordenatu honen arabera* eta *Alderantzizka*: fitxategiak zein ordenatan zerrendatzen diren.
- *Karpetaren tamaina*: karpeta bakoitzaren tamaina zenbatu eta erakusten da.
- *Uneko fitxategia*, *Hautatutako fitxategiak*, *Guztira*, *Leku librea*: zerrendaren azpiko lerroak.
- *Nabarmentzea*: fitxategiak beren motaren arabera koloreztatzen dira.
- *Exekutagarriak lehen* eta *Artxiboak lehenik*: fitxategi horiek besteen aurretik zerrendatzen dira.
- *Kudeatzaile berriko ezkerreko panela...*: fitxategi-panel bat, informazio-panela, zuhaitz bat, edo ezer ez.
- *Modua*: ikuspegi sinplea, xehatua edo zerrenda.

## Zutabeak

![Ezarpenak koadroa Zutabeak orrian: diskorako, fitxategi-bilaketarako eta artxibo baterako zutabeak](shots/settings-column-defaults.svg)

Panel batek bere ikuspegi xehatuan zein zutabe erakusten dituen, hiru zerrenda motatarako bereizita. `Alt+K`-k panel bakar baterako aldatzen ditu; ikus [Zutabeen ezarpena](panels.md#zutabeen-ezarpenak).

- *Diskoa*: diskoko edo zerbitzariko karpeta bat. Zutabeak hauek dira: *Tamaina*, *Atributuak*, *Estekak* (fitxategiak zenbat izen dituen), *Jabea* eta *Data*.
- *Bilaketa*: [Bilatu fitxategia](panels.md#bilatu-fitxategia) bilaketak panel bat betetzen duen zerrenda. Zutabe berberak.
- *Artxiboak*: artxibo baten barruan. *Jatorrizko tam.*, *Konprim. tam.*, *Ratioa* (zenbat konprimitu den), *Atributuak*, *Jabea* eta *Data*.

## Nabarmentzea

![Ezarpenak koadroa Nabarmentzea orrian: panelek koloreztatzen dituzten bost taldeen fitxategi-maskarak](shots/settings-highlight-groups.svg)

Panelek koloreztatzen dituzten bost taldeen [fitxategi-maskarak](panels.md#fitxategi-maskarak): *Irudiak*, *Audioa eta bideoa*, *Dokumentuak*, *Iturburu-kodea* eta *Behin-behinekoak*. Talde baten maskarara egokitzen den fitxategi bat talde horren koloreaz zerrendatzen da, panelerako *Nabarmentzea* markatuta dagoen bitartean. Koloreak gaiarenak dira, eta *Aukerak > Koloreak* sarreran aldatzen dira ([Koloreak](customizing.md#koloreak)).

Talde hauek panelen izenak koloreztatzen dituzte; ikustailean eta editorean fitxategiaren barruko testuak zein kolore hartzen duen `highlight.ini` fitxategian ezartzen da ([Sintaxiaren nabarmentzea](editor.md#sintaxi-nabarmentzea)).

## Komunikazioak

![Ezarpenak koadroa Komunikazioak orrian: konexioen denborak, eskuratutako fitxategiak, mahaigainaren integrazioa, ssh aukerak eta jakinarazpenak](shots/settings-remote.svg)

- *Keep-alive*: zerbitzari baterako konexioa irekita mantentzeko mezu bat zenbatero bidaltzen den.
- *Konexioak itxaroten du*: zerbitzari batek erantzuteko zenbat itxaron behar den.
- *Itxi inaktiboa*: erabili gabeko konexio bat zenbat denboraz irekita jarraitzen duen.
- *Bilatu aldaketak*: zerbitzariko karpeta batean aldaketak zenbatero egiaztatzen diren.
- *Programa batek aldatutako fitxategia itzultzen da*: fitxategi hori berriro igotzen den ala ez: galdetu ondoren, beti, edo inoiz ez.
- *Mahaigainaren integrazioa*: mahaigainaren zein zerbitzu erabiltzen diren bolumenetarako, estekatarako eta fitxategiak irekitzeko.
- *Urruneko shell-aren ssh aukerak*: urruneko shell bakoitzaren `ssh` komandoari gehitutako hitzak.
- *Jakinarazi eragiketa luze bat amaitzean*: eragiketa luze bat amaitu dela mahaigainari nola jakinarazten zaion terminala atzeko planoan zegoen bitartean.

## Tresnak

![Ezarpenak koadroa Tresnak orrian: age-ren nortasun-fitxategiak, eta prozesu-zerrendak, zerbitzuek eta sistema-monitoreak zenbatero irakurtzen duten](shots/settings-tools.svg)

- *Age nortasun-fitxategiak*: `age`-k deszifratzeko erabiltzen dituen gako-fitxategiak.
- *Prozesu-zerrenda irakurri*, *Zerbitzuak irakurri*, *Sistema-monitorea irakurri*: leiho horiek zenbatero freskatzen diren.
- *Zerbitzu-kudeatzailea*: Zerbitzuak leihoak zein zerbitzu-kudeatzailerekin hitz egiten duen.
- *Egunkari-lerroak F3-n*: `F3`-k zerbitzu baten erregistroaren zenbat lerrorekin irekitzen den hasieran.
