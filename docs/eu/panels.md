# Panelak

Fitxategi-kudeatzaileak bi panel erakusten ditu aldamenean, bakoitzak karpeta bateko fitxategiak zerrendatuta. Bata
aktiboa da: kurtsore-barra du, eta komandoek haren fitxategiekin lan egiten dute; normalean, emaitza jartzeko leku
gisa beste panelaren karpeta proposatzen dute.

![Panel bat: lehenengo karpetak, gero fitxategiak beren tamainarekin, eta kurtsorearen azpiko fitxategiari buruzko hiru lerro](shots/panel.svg)

## Mugitzea

| Tekla | Zer egiten duen |
|---|---|
| `Tab` | Beste panelera aldatzen da |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Kurtsorea mugitzen dute |
| `Enter` | Karpeta batean edo artxibo batean sartzen da, programa bat exekutatzen du edo fitxategi bat irekitzen du |
| `Backspace`, `Ctrl+PgUp` | Karpeta gurasora joaten da |
| `Ctrl+\` | Erro-karpetara joaten da |
| `Ctrl+R` | Karpeta berriro irakurtzen du |
| `Alt+Backspace` | Egondako karpetak zerrendatzen ditu |
| `Alt+=` | Karpeta bera erakusten du beste panelean |
| `Ctrl+U` | Bi panelak trukatzen ditu |

Letrak idazteak panelen azpiko komando-lerroan idazten du; ikus [komando-lerroa](console.md).

Panelak berak irakurtzen du berriro bere karpeta, hor zerbait aldatzen denean.

## Ikuspegiak

`Ctrl+Y` teklak panel baten hiru ikuspegiak zeharkatzen ditu:

![Ikuspegi xehatuko panel bat: fitxategi bakoitzaren izena, tamaina, atributuak eta data zutabeetan](shots/panel-detailed.svg)

- *Sinplea*: izenak eta tamainak.
- *Xehatua*: izenak, tamaina, atributuak, jabea eta data zutabeetan. `Alt+K` teklak zutabeak aukeratzen ditu.
- *Zerrenda*: izenak soilik, zutabe askotan.

Ikuspegi sinplean eta xehatuan `Left` eta `Right` teklek izen luzeak lerratzen dituzte. Ikuspegi xehatuan, zutabe
baten izenburuan klik eginez zutabe horren arabera ordenatzen da, eta bigarren klikak ordena alderantzikatzen du.

`Ctrl+H` teklak fitxategi ezkutuak erakusten edo ezkutatzen ditu, eta `Alt+I` teklak zerrendaren azpiko lerroak
erakusten edo ezkutatzen ditu.

## Ordenatzea

`Alt+B` teklak panelaren ordena aukeratzen du: izenaren, luzapenaren, tamainaren, orduaren, atributuen, jabearen edo
motaren arabera, norantza bietan, edo ordenatu gabe. Karpetak fitxategien aurretik zerrendatzen dira.

## Fitxategiak markatzea

Komandoek markatutako fitxategiekin egiten dute lan, edo markatuta ezer ez badago, kurtsorearen azpiko fitxategiarekin.

| Tekla | Zer egiten duen |
|---|---|
| `Ins`, edo `Space` komando-lerroa hutsik dagoenean | Fitxategia markatzen edo desmarkatzen du eta behera mugitzen da |
| `Gray +` | Maskara batekin bat datozen fitxategiak markatzen ditu |
| `Gray -` | Maskara batekin bat datozen fitxategiak desmarkatzen ditu |
| `Gray *` | Markak alderantzikatzen ditu |
| `Ctrl+A` | Dena markatzen du |

Saguarekin, erdiko botoiak fitxategi bat markatzen du, eta botoiarekin arrastatuz igarotzen den fitxategi guztia
markatzen da. `Shift` edo `Ctrl` teklarekin ezkerreko klik batek kurtsoretik klikatutako fitxategira arte markatzen du.

Zerrendaren azpiko lerroek zenbat fitxategi dauden markatuta eta zenbateko tamaina duten esaten dute.

## Bilaketa azkarra

`Ctrl+S` teklak izenaren araberako bilaketa hasten du: idatzi lehen letrak eta kurtsorea haiekin hasten den lehen
izenera joango da. `Ctrl+S` berriro sakatuz hurrengora joaten da. `Esc` teklak bilaketa amaitzen du; beste edozein
teklak ere amaitzen du eta bere ohiko lana egiten du, beraz `Enter` sakatuz aurkitutako karpetan zuzenean sartzen da.

## Arbelaren bidez kopiatzea

`Ctrl+C` teklak hautapena kopiatzen du eta `Ctrl+X` teklak mozten du; beste karpeta batean `Ctrl+V` sakatuz fitxategiak
hara itsasten dira, [Kopiatu eta mugitu](file-operations.md#kopiatu-eta-mugitu) eragiketek bezala galdetuz. `Esc` teklak
fitxategiak ahazten ditu. Tekla hauek panelean funtzionatzen dute komando-lerroa hutsik dagoenean.

## Beste aldea

Aktibo ez dagoen aldeak beste zerbait erakuts dezake panelaren lekuan:

| Tekla | Zer erakusten duen |
|---|---|
| `Ctrl+T` | Karpeten zuhaitz bat |
| `Ctrl+Q` | Kurtsorearen azpiko fitxategiaren ikuspegi azkar bat |
| `Ctrl+L` | Karpetari, diskoari eta kurtsorearen azpiko fitxategiari buruzko [informazioa](#informazio-panela) |

Tekla berak panela leku berean jartzen du berriro. `Ctrl+F1` eta `Ctrl+F2` teklek ezkerreko eta eskuineko aldea
ezkutatzen dute, `Ctrl+P` teklak aktibo ez dagoen aldea ezkutatzen du, eta `Alt+Left` eta `Alt+Right` teklek aldeen
arteko banatzailea mugitzen dute.

`Alt+F12` teklak Miller zutabeetara aldatzen du: zutabe estuen errenkada bat, bidean dagoen karpeta bakoitzeko bana,
kurtsorearen azpikoaren aurrebista batekin.

![Miller zutabeak: src karpeta, haren barruko navkit karpeta widget.py kurtsorearen azpian duela, eta widget.py-ren testuaren hasiera](shots/miller.svg)

## Informazio-panela

`Ctrl+L` teklak panel aktiboari buruzko informazioa jartzen du beste panelaren lekuan, eta `Ctrl+L` berriro sakatuz
panela itzultzen da. Panel aktiboa jarraitzen du zu mugitzen zaren heinean:

![Informazio-panela: karpeta eta bere guztirakoak, kurtsorearen azpiko fitxategia bere mota, tamaina, ordu, atributu, jabe eta esteka-kopuruarekin, diskoaren tamaina, leku librea eta etiketa, eta memoria](shots/info-panel.svg)

- karpetaren izena, eta zenbat fitxategi dituen eta zer tamaina duten;
- kurtsorearen azpiko fitxategia: mota, tamaina, orduak, atributuak, jabea, esteka-kopurua eta inode-a. Irudi,
  soinu, bideo, PDF eta programa batek gehiago ematen du: pixeletan duen tamaina, iraupena, korronteak, orriak edo
  programak behar dituen liburutegiak. Soinu eta bideoek ematen dutena FFmpeg-en `ffprobe` behar du;
- karpeta dagoen fitxategi-sistema: tamaina, leku librea, eta bere gailua edo etiketa. Zerbitzari batean,
  zerbitzaria eta konexioa nola egiten den; artxibo batean, artxiboa;
- ordenagailuaren memoria, programek oraindik erabil dezaketena, eta Navigatorrek berak hartzen duena;
- karpetaren informazio-fitxategia, `DirInfo` edo `File_ID.DIZ`, baldin badago.

Kabitzen dena baino gehiago dagoenean, `Tab` teklak teklatua barrura eramaten du, geziekin, `PgUp` eta `PgDn`
teklekin korritzeko; sagu-gurpilak ere korritzen du. [Informazio-panela](settings.md#informazio-panela) ezarpenen orriak
zein lerro erakutsi aukeratzen du.

## Fitxategi-kudeatzaile bat baino gehiago

`Ctrl+F3` teklak beste fitxategi-kudeatzaile leiho bat irekitzen du. Leihoen artean mugitzeko, ikus [Leihoak](windows.md).

## Fitxategi-maskarak

Hainbat koadrok fitxategi-maskara hartzen dute. Maskara `;` karakterez banatutako eredu bat edo gehiago da, non `*`
edozein testu den eta `?` edozein karaktere bakar. `-` karakterez hasten den ereduak bat datorrena baztertzen du,
eta izen bati dagokion azken ereduak erabakitzen du: `*;-*.bak` babeskopiak izan ezik fitxategi guztiak dira.

## Panelaren aukerak

`Alt+S` teklak, edo *Panela > Panelaren ezarpenak* aukerak, panel aktiboak bere fitxategiak nola zerrendatzen dituen
ezartzen du. Panel berri guztientzako aukera berak [ezarpenen](settings.md#panel-lehenetsiak) *Panel lehenetsiak* orrian
daude.

- *Ordenatu* aukerak ordena hautatzen du: izenaren, luzapenaren, tamainaren, orduaren, atributuen, jabearen edo
  motaren arabera, edo ordenatu gabe. *Alderantzizka* aukerak buelta ematen dio.
- *Karpetaren tamaina* aukerak karpeta bakoitzaren tamaina kalkulatzen eta erakusten du.
- *Uneko fitxategia*, *Hautatutako fitxategiak*, *Guztira* eta *Leku librea* aukerek zerrendaren azpian zein lerro
  erakutsi aukeratzen dute.
- *Nabarmentzea* aukerak fitxategiak beren motaren arabera koloreztatzen ditu.
- *Exekutagarriak lehen* eta *Artxiboak lehenik* aukerek fitxategi horiek besteen aurretik zerrendatzen dituzte.
- *Maskara* aukerak panela [maskararekin](#fitxategi-maskarak) bat datozen fitxategietara mugatzen du.

## Iragazkia

`Alt+Del` teklak, edo *Panela > Hautapena > Iragazki aurreratua* aukerak, panelak zein fitxategi erakusten dituen
aukeratzen du, luzapenen arabera. Koadroak `*` zerrendatzen du, eta karpetan aurkitutako luzapen bakoitzeko maskara
bana.

![Iragazkia koadroa: karpetako luzapen bakoitzeko maskara bat, bi markatuta](shots/filter.svg)

- `Space` edo `Ins` teklek maskara bat markatzen dute eta hurrengora mugitzen dira. `+` teklak guztiak markatzen ditu,
  `-` teklak bat ere ez, eta `*` teklak markak alderantzikatzen ditu.
- *Erakutsi* aukerak panelak markatutako maskarak erakustea lortzen du, edo kurtsorearen azpikoa, bat ere markatuta ez
  badago.
- *Ezkutatu* aukerak panelak haiek kanpoan uztea lortzen du.
- *Itxi* aukerak koadroa ixten du. *Erakutsi* eta *Ezkutatu* ondoren irekita jarraitzen du, aukeratzen jarraitzeko.

`*` aukeratuz gero, dena berriro erakusten da.

## Bilatu fitxategia

`Alt+F7` teklak, edo *Fitxategia > Bilatu* aukerak, fitxategiak bilatzen ditu izenaren eta edukiaren arabera.

![Bilatu fitxategia koadroa: fitxategi-maskara bat, bilatu beharreko testua, aukerak eta eremua](shots/find-file.svg)

- *Maskara* da zein izen bilatu. `*` eta punturik gabeko hitz soil batek hartaz hasten diren izen guztiak aurkitzen
  ditu.
- *Bilatu testua* aukerak bilaketa testua daukaten fitxategietara mugatzen du. Utzi hutsik izenaren arabera soilik
  bilatzeko.

### Aukerak

- *Bilaketa aurreratua* aukerak *Aurreratua* botoiarekin ezarritako mugak ere aplikatzen ditu.
- *Maiuskulak bereizi* aukerak testuan maiuskulak eta minuskulak bereizten ditu.
- *Bilaketa errekurtsiboa* aukerak azpikarpetetan ere bilatzen du.
- *Hitz osoak* aukerak hitz luzeago baten zati diren testuak saltatzen ditu.
- *Espresio erregularra* aukerak testua espresio erregular gisa irakurtzen du, lerroen artean bilatuz.

### Eremua

- *Disko osorik* aukerak panela dagoen disko osoan bilatzen du.
- *Uneko karpeta* aukerak panelaren karpetan bilatzen du.
- *Unitate guztiak* aukerak disko guztietan bilatzen du.

### Emaitzak

Aurkitutako fitxategiak panelean zerrendatzen dira, *Bilatu:* eta maskara izenburutzat dutela. Han ikusi, editatu,
kopiatu eta ezaba ditzakezu beste edozein fitxategi bezala; panelaren azpiko lerroak esaten du bakoitza zein
karpetan dagoen. `..` gainean `Enter` sakatuz, bilaketa hasi zenuen karpetara itzultzen da.

### Bilaketa aurreratua

*Aurreratua* botoiak *Bilaketa aurreratua* markatuta dagoen bitartean aplikatzen diren mugak ezartzen ditu:

- *Data ondoren* eta *Data aurretik* aukerek fitxategiak aldatu ziren unearen arabera mugatzen dituzte. Datak
  urte-hilabete-egun eran idazten dira, adibidez `2026-01-31`.
- *Tamaina handiagoa* eta *Tamaina txikiagoa* aukerek tamainaren arabera mugatzen dituzte.
- *Mota* aukerak exekutagarrietara, esteka sinbolikoetara, fitxategi ezkutuetara, irakurtzeko soilik diren
  fitxategietara edo esteka hautsietara mugatzen du.

*Garbitu dena* aukerak muga guztiak kentzen ditu.

### Ordezkatu fitxategietan

`Alt+Shift+F7` teklak koadro bera irekitzen du lerro bat gehiagorekin, *Ordezkoa*. Fitxategiak modu berean aurkitzen
ditu eta bakoitzean testua ordezkatzen du.

## Sortu zerrenda-fitxategia

`Alt+L` teklak, edo *Panela > Sortu zerrenda-fitxategia* aukerak, markatutako fitxategien izenak testu-fitxategi batean
idazten ditu.

![Sortu zerrenda-fitxategia koadroa: zerrendaren izena, fitxategi bakoitzeko ekintza bat eta bi aukera](shots/make-list.svg)

- *Fitxategi-izena* idatzi beharreko fitxategia da. Dagoeneko existitzen bada, ordezkatu edo amaieran gehitu nahi
  duzun galdetzen da.
- *Ekintza* aukerak, betetzen bada, zerrenda script bihurtzen du: fitxategi bakoitzeko lerro bat, fitxategiaren izena
  eman duzun testuan sartuta. Fitxategi bakoitzeko hainbat lerro `;` karakterez banatzen dira.
- *Gorde bide-izenak zerrendan* aukerak fitxategi bakoitzaren bide-izen osoa idazten du, ez izena soilik.
- *Erabaki bide-izenak automatikoki* aukerak bide-izena zerrenda-fitxategiaren karpetan ez dagoen fitxategiarentzat
  soilik idazten du.

Ekintza batean, hauek fitxategi bakoitzaren izenaren zatiak adierazten dituzte:

| Idazten duzu | Bihurtzen da |
|---|---|
| `!` | Luzapenik gabeko izena |
| `.!` | Luzapena, puntuarekin |
| `!\` | Fitxategiaren karpeta, `/` karakterez amaituta |
| `!/` | Fitxategiaren karpeta, azken `/` gabe |
| `!!` | `!` bat |

Hauetako bat ere ez duen ekintza bati fitxategiaren izena gehitzen zaio amaieran: `cp` hau `cp izena` bihurtzen da.

## Hautatu taldea

`Gray +` teklak panelaren [fitxategi-maskara](#fitxategi-maskarak) batekin bat datozen fitxategiak markatzen ditu, eta
`Gray -` teklak desmarkatzen ditu. *Panela* menuan ere daude, *Hautatu taldea* eta *Deshautatu taldea* gisa.

![Hautatu koadroa, fitxategi-maskara eta Maskara izan ezik aukerarekin](shots/select-group.svg)

*Maskara izan ezik* aukerak maskara buelta ematen dio: ez datozen fitxategiak markatzen edo desmarkatzen dira.

## Zutabeen ezarpenak

`Alt+K` teklak, edo *Panela > Zutabeen ezarpenak* aukerak, ikuspegi xehatuak izen bakoitzaren ondoan zer erakusten
duen aukeratzen du: *Tamaina*, *Atributuak*, *Estekak*, *Jabea* eta *Data*.

![Zutabeen ezarpenak koadroa, Tamaina eta Data markatuta](shots/columns-setup.svg)

- *OK* aukerak markatutako zutabeak erakusten ditu.
- *Laburra* aukerak izenak soilik erakusten ditu.
- *Osorik* aukerak zutabe guztiak erakusten ditu, *Estekak* izan ezik.

Panel berri batek zein zutabekin hasten den [ezarpenen](settings.md#zutabeak) *Zutabeak* orrian dago.

## Bilatu bikoiztuak

*Panela > Bilatu bikoiztuak* aukerak panelaren karpetaren azpian eduki bera duten fitxategiak bilatzen ditu eta
panelean zerrendatzen ditu, bilaketa batek bezala.

![Bilatu bikoiztuak koadroa: irudientzako fitxategi-maskara bat, gutxieneko tamaina bat eta Bilatu azpikarpetetan markatuta](shots/find-duplicates.svg)

- *Maskara* aukerak zein fitxategi alderatzen diren aukeratzen du.
- *Tamaina minimoa* aukerak fitxategi txikiagoak kanpoan uzten ditu.
- *Bilatu azpikarpetetan* aukerak azpiko karpetetan ere bilatzen du.

Leku gehien alferrik galtzen duten taldeak lehenengo ageri dira, eta talde bateko fitxategiak elkarrekin geratzen
dira panela edozein arabera ordenatuta egon arren. Ez da ezer markatzen: markatu nahi ez dituzun kopiak eta ezabatu
`F8` teklarekin. Esteka sinbolikoak saltatu egiten dira, eta fitxategi bateko bi izen gogorki estekatuak ez dira
bikoiztutzat hartzen.

## Komandoa panelera

`Alt+Y` teklak, edo *Panela > Komandoa panelera* aukerak, shell komando bat exekutatzen du panelaren karpetan eta
inprimatzen dituen fitxategiak, fitxategi-izen bat lerroko, panelaren zerrenda gisa zerrendatzen ditu. «Zein
fitxategi?» galderari erantzuten dioten komandoetarako da:

![Komandoa panelera koadroa, git ls-files --modified idatzita](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

`|` karakterez hasten den komando-lerro batek gauza bera egiten du koadrorik gabe.

## Karpeten historia

`Alt+BkSp` teklak, edo *Panela > Karpeten historia* aukerak, panelak egon diren karpetak zerrendatzen ditu, azkenak
lehen. *Joan* aukerak kurtsorearen azpikoa irekitzen du panel aktiboan, eta *Ezabatu sarrera* aukerak zerrendatik
kentzen du.

![Karpeten historia koadroa: zazpi karpeta, azkena bisitatua lehenik, eta Joan, Ezabatu sarrera eta Utzi botoiak](shots/directory-history.svg)

## Karpeta bat gogoratzea

*Panela > Gogoratu karpeta honentzat* aukerak panelak orain erakusten dituen ordena, ikuspegia eta fitxategi-maskara
gordetzen ditu, eta panel bat karpeta horretan dagoen bakoitzean erabiltzen ditu. *Baita azpikarpetentzat* aukerak
azpiko karpeta guztiak modu berean erakusten ditu, bat bere kabuz gogoratuta ez badago behintzat.

*Gogoratutako karpeten zerrenda* aukerak gogoratutako karpetak erakusten ditu. `Enter` teklak batera joaten da,
eta `Del` teklak ahazten du.
