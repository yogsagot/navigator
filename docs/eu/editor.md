# Editorea

`F4`-k kurtsorearen azpiko fitxategia irekitzen du editorean. Komando guztiak *Editorea* menuan ere badaude, editore bat
irekita dagoenean menu-barran dagoena.

![Editorea Python fitxategi batean: testua koloreztatua, eta behealdeko markoan lerroa, zutabea, lerro-amaiera eta kodeketa](shots/editor.svg)

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| `F2` | Gorde |
| `Shift+F2` | Beste izen batekin gorde |
| `Ctrl+F4` | Editorea itxi; testua aldatu bada, aurrez galdetzen du |
| `Alt+Backspace` | Desegin |
| `Alt+Shift+Backspace` | Berregin |
| `Ctrl+Y` | Lerroa ezabatu |
| `Ctrl+Backspace` | Ezkerreko hitza ezabatu |
| `Ctrl+N` | Lerro bat txertatu |
| `F7`, `Ctrl+F7` | [Bilatu eta ordeztu](#bilatu-eta-ordeztu) |
| `Alt+G` | [Lerro batera joan](#lerro-batera-joan) |
| `Alt+PgUp` | Lehenago editatutako fitxategiak zerrendatu |

## Fitxategi bat irekitzea

| Tekla edo sarrera | Zer irekitzen duen |
|---|---|
| `F4` | Kurtsorearen azpiko fitxategia |
| `Alt+F4`, `Ctrl+K`, *Fitxategia > Editatu > Beste edizio bat* | Kurtsorearen azpiko fitxategia beste editorean: ikus jarraian |
| `Shift+F4`, *Fitxategia > Editatu > Editatu fitxategi berria* | Izena ematen duzun fitxategi bat [fitxategi-koadro](dialogs.md#fitxategi-bat-aukeratzea) batean. Oraindik ez dagoen izen bat gordetzean sortzen da |
| *Fitxategia > Editatu > Ireki...* | Fitxategi-koadro batean aukeratzen duzun fitxategi bat, fitxategi-kudeatzailerik behar gabe. Oraindik ez dagoen izen bat gordetzean sortzen da |
| `Alt+PgUp` | Lehenago editatutako fitxategien zerrendako fitxategi bat |

`F4`-k Navigator-en editorea erabiltzen du, eta *Beste edizio bat* aukerak beste programa bat: fitxategiarentzat
`editors.ini`-k izendatzen duena ([fitxategi-elkartzeak](user-menu.md#fitxategi-elkarteak)), edo bestela terminalean
instalatutako editoreen zerrenda bat, adibidez `vim` edo `nano`, aukeratzen duzuna bere leihoan exekutatuz.
[Sistema](settings.md#sistema) ezarpen-orrian *Barneko editorea* markatu gabe dagoenean, bi teklek lekuz aldatzen dute:
`F4`-k `editors.ini`-ko programa exekutatzen du, edo bestela `$EDITOR`, eta *Beste edizio bat* aukerak Navigator-en
editorea erabiltzen du. `Ctrl+K` hor dago leiho-kudeatzaile askok terminala ixten dutelako `Alt+F4` sakatzean.

Karpeta baten gaineko `F4`-k bere [fitxategi-atributuak](file-operations.md#fitxategi-atributuak) irekitzen ditu.

Lehenago editatutako fitxategi bat utzi zenuen lekuan irekitzen da.

## Blokeak eta arbela

Bloke bat markatzeko, eutsi `Shift` sakatuta kurtsorea mugitzen duzun bitartean, edo arrastatu sagua.

| Tekla | Zer egiten duen |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Blokea kopiatu |
| `Shift+Del`, `Ctrl+X` | Blokea ebaki |
| `Shift+Ins`, `Ctrl+V` | Itsatsi |
| `Ctrl+Del` | Blokea ezabatu |
| `Alt+Shift+I`, `Alt+Shift+O` | Blokea koskatu eta koska kendu |
| `Alt+Shift+U`, `Alt+Shift+L` | Blokea maiuskulaz, minuskulaz jarri |
| `Alt+T` | Blokearen lerroak ordenatu |
| `Alt+H` | Blokea ezkutatu edo erakutsi |

[Kopiatu eta itsatsi](clipboard.md) orriak azaltzen du kopiatzeko eta itsasteko zein tekla dabiltzan zein terminaletan.

*Aukerak* azpimenuak leiho honen portaera aldatzen du, hala nola koskatze automatikoa, lerro-zenbakiak eta sintaxi-
nabarmentzea. Editore berri batek zerekin hasten den ezarpenen [Editorea/Ikustailea](settings.md#editoreaikustailea)
orrian ezartzen da.

## Bilatu eta ordeztu

`F7`-k testua bilatzen du eta `Ctrl+F7`-k ordezten du. `Shift+F7`-k azken bilaketa errepikatzen du, ordezkapena barne.

Koadroa bilatzen ari zarenaren asmakizun batekin irekitzen da: markatutako testua lerro batean badago, bestela
kurtsorearen azpiko hitza.

![Editorearen Ordeztu koadroa: bilatzeko testua, testu berria, aukerak, norabidea, esparrua eta jatorria](shots/editor-replace.svg)

- *Bilatu testua* bilatu beharreko testua da. Lerroan `Down` sakatzeak lehenagoko bilaketen historia irekitzen du.
- *Ordezkoa*, ordezten ari zarenean, haren lekuan jarri beharrekoa da.

### Aukerak

- *Maiuskulak bereizi* letra larriak eta xeheak bereizten ditu.
- *Hitz osoak soilik* hitz luzeago baten parte den bat-etortzea saltatzen du.
- *Galdetu ordeztean* ordezkapen bakoitzaren aurretik galdetzen du: *Bai*, *Ez*, *Denak* hau eta hurrengo guztiak
  ordezteko, edo *Utzi*.

### Non bilatu

- *Norabidea*: *Aurrera* testuaren amaierarantz, edo *Atzera* haren hasierarantz.
- *Esparrua*: *Globala* testu osoan bilatzen du, *Hautatutako testua* markatutako blokean soilik.
- *Jatorria*: *Esparru osorik* esparruaren hasieratik hasten da, *Kurtsoretik* kurtsorean.

### Ordeztea

*OK*-k lehen bat-etortzea ordezten du. *Aldatu denak*-ek guztiak ordezten ditu, eta zenbat ordezkatu diren esaten du.
Ordezkapen bakoitza bere aldetik desegin daiteke.

### Bilaketa-barra

`Ctrl+F` eta `Ctrl+R`-k koadro bat beharrean editore-leihoaren barruko barra bat irekitzen dute. Idatzi ahala bilatzen
du, pantailako bat-etortze guztiak argitzen ditu, eta adierazpen erregularrez bila dezake.

## Lerro batera joan

![Joan lerrora koadroa 120rekin, azkena idatzitako zenbakia, bere lerroan](shots/go-to-line.svg)

`Alt+G`-k lerro-zenbaki bat eskatzen du eta kurtsorea lerro horretan jartzen du. Lerroak 1etik zenbatzen dira.
Koadroa azkena idatzi duzun zenbakiarekin irekitzen da.

## Marjinak

![Formatu marjinak koadroa: ezker-marjina 0, eskuin-marjina 72 eta paragrafo-koska 4](shots/margins.svg)

*Editorea > Paragrafoa > Marjinak* aukerak paragrafoak formatzeak erabiltzen dituen hiru zenbakiak ezartzen ditu. Editore-
leiho honi soilik aplikatzen zaizkio; hasierako balioak editorearen ezarpenetik datoz.

- *Ezker-marjina* lerro bakoitza hasten den zutabea da.
- *Eskuin-marjina* lerro batek irits dezakeen azken zutabea da.
- *Paragrafoa* paragrafo bateko lehen lerroa hasten den zutabea da.

Paragrafo bat formatzeko, markatu bloke gisa eta sakatu `Alt+J` justifikatzeko, `Alt+L` ezker-marjinaren kontra jartzeko,
`Alt+R` eskuinekoaren kontra, edo `Alt+C` zentratzeko. Bloke osoa paragrafo bakartzat hartzen da.

## Sintaxi-nabarmentzea

Editoreak eta ikustaileak programa, web-orri, konfigurazio-fitxategi eta beste askoren testua koloreztatzen dute, zati
bakoitza zer den arabera. Fitxategi batek zein koloreztatze duen bere izenak erabakitzen du, `highlight.ini` fitxategian,
eta amaiera ezagunik gabeko script batean bere lehen lerroak, adibidez `#!/bin/sh`: *Aukerak > Editatu nabarmentze-
fitxategia* aukerak fitxategi hori irekitzen du editorean.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Atal bakoitza [fitxategi-maskara](panels.md#fitxategi-maskarak) bat da. Fitxategiarekin bat datorren eta `lexer` bat
  izendatzen duen lehen atalak aukeratzen du hizkuntza; atal batek ere hartzen ez duen fitxategi bat asmatzeko Pygments-i
  uzten zaio.
- `lexer`-ek hizkuntza izendatzen du, Pygments-ek izendatzen duen bezala (`python3 -m pygments -L lexers`-ek
  zerrendatzen ditu). `none`-k ez du ezer koloreztatzen; `auto`-k Pygments-i uzten dio izenetik eta edukitik asmatzen.
- Atal batek fitxategi horientzako editorearen aukerak ere ezar ditzake, `navigator.ini`-ren `[editor]` atalean duten
  izenekin: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`, `line_ending` eta
  beste batzuk. Bakoitza ezartzen duen lehen atal bat-datorrenetik dator. Fitxategiaren beraren iruzkinek guztiak
  zerrendatzen dituzte. Lehenago editatutako fitxategi batek utzi zen aukerak mantentzen ditu.

Leiho batean, *Editorea > Fitxategi-mota* (`Ctrl+Shift+H`) aukerak beste hizkuntza bat aukeratzen du, eta *Editorea >
Aukerak > Sintaxi-nabarmentzea* aukerak koloreztatzea desaktibatzen eta aktibatzen du. Koloreak gaiarenak dira.

## Aurrebista zatitua

*Editorea > Aukerak > Aurrebista zatitua* (`Ctrl+Shift+P`, edo `‖` behealdeko markoan) aukerak Markdown edo HTML fitxategi bat
errendatuta erakusten du bere testuaren eskuinean, `F3`-ren [markaketa-ikuspegiak](viewer.md#bereziki-erakusten-dena)
erakusten duen bezala, eta idazten duzunarekin eguneratuta mantentzen du. Errendatutako aldea testuaren ondoren doa:
bere goialdea pantailako testuaren lehen lerroa dagoen zatia da. Arrastatu bien arteko lerroa alde bat zabaltzeko; klik
bikoitz batek berriro berdin banatzen ditu. Sarrera grisez dago beste fitxategientzat. Fitxategi bat banaketa utzi
zenuen bezala irekitzen da berriro.

![Editorea Markdown fitxategi batean: testua ezkerrean, eta ohar berberak errendatuta eskuinean](shots/editor-preview.svg)

## Hizkuntza-zerbitzariak

Hizkuntza-zerbitzari bat hizkuntza bakar bat ulertzen duen programa bat da -- Python, C, Rust, Go, TypeScript eta
beste batzuk -- eta testu bat idazten ari den bitartean zer dagoen gaizki esaten du. *Editorea > Aukerak >
Hizkuntza-zerbitzaria* aktibatuta, editoreak testua irekitzen du bere fitxategi motaren zerbitzarian, idazten duzuna
bidaltzen dio, eta zerbitzariak jakinarazten duena azpimarratzen du. *Lerro-zenbakiak* aktibatuta, zenbakiaren ondoko
marka batek lerroa erakusten du: errore bat, abisu bat, edo ohar bat.

Zerbitzariak testuko izenak ere ezagutzen ditu: non definitzen den bakoitza, non erabiltzen den, eta zer den.

| Tekla | Zer egiten duen |
|---|---|
| `Alt+Down` | Hurrengo arazora joan, itzulia eginez lehenera; bere mezua pasatzean erakusten da |
| `Alt+Up` | Aurrekora joan |
| `F12` | Kurtsorearen azpiko izena definitzen den lekura joan, bere fitxategia irekiz beste bat bada -- proiektu batean, proiektuaren leihoko fitxa batean; leku asko eskaintzen dira koadro batean |
| `Shift+F12` | Kurtsorearen azpiko izena erabiltzen den leku guztiak, koadro batean; aukeratu bat harantz joateko |
| `Ctrl+Alt+Left` | Azken `F12` edo erreferentzia hartu zen lekura itzuli; berriro aurrekora |
| `Ctrl+Shift+I` | Zerbitzariak kurtsorearen azpiko izenaz dioena -- bere mota, bere dokumentazioa -- ondoan, hurrengo tekla arte |
| `Ctrl+Space` | Kurtsorean jar daitezkeen izenak, azpian dagoen koadro batean; idazteak zerrenda murrizten du, `Enter`-ek aukeratutakoa hasitako izenaren lekuan jartzen du. Bakar bat badago, berehala sartzen da |
| `Ctrl+Shift+Space` | Kurtsorea dagoen deia: bere parametroak, idazten ari den hura bereizita |
| `Ctrl+Alt+L` | Testua zerbitzariak egiten duen bezala antolatu: koskak, hutsuneak, lerro-jauziak. Bloke bat markatuta, bere lerroak soilik, zerbitzariak ahal badu |
| `Shift+F6` | Kurtsorearen azpiko izena berrizendatu: izen berria eskatzen du, eta erabiltzen den toki guztietan aldatzen du |
| `Alt+Enter` | Zerbitzariak hemen egitea eskaintzen duena -- kurtsorearen azpiko arazoa konpondu, inportazioak txukundu -- koadro batean; aukeratu bat egiteko |

Hauek aldatzen dutena editorean aldatzen da, inoiz ez zuzenean diskoan: aldaketak ukitzen duen eta irekita ez dagoen
fitxategi bat bere leiho propioan irekitzen da, testua aldatuta eta gorde gabe, begiratu eta gorde dezazun -- edo hantxe
desegin, fitxategi bakoitzeko urrats bat. Inportazio bat behar duen osaketak ere ekartzen du, desegite-urrats berean.

Zati bat berez dator idazten duzun bitartean: `.` baten ondoren izenen koadroa irekitzen da, eta `(` baten ondoren
deiaren parametroak kurtsorearen ondoan agertzen dira eta bat-batetik hurrengora jarraitzen dute komak idazten dituzun
heinean -- zein karakterek egiten duten hau zerbitzariaren aukera da.

Guztiak *Editorea > Hizkuntza-zerbitzaria* aukeran daude eta, testuan eskuineko klik batekin, *Hizkuntza-zerbitzariaren
tresnak* aukeran, *Arazoak...* (`Ctrl+Alt+P`) barne, zeinak arazo guztiak zerrendatzen dituen aukeratzeko koadro batean.
Azpimarratutako hitz baten gainean sagua utziz gero bere mezua ere erakusten da. `Ctrl+Shift+I` eta
`Ctrl+Shift+Space` kitty teklatu-protokoloa hitz egiten duen terminal batean bakarrik iristen dira Navigator-era;
beste toki batean erabili menua.

Aukera desaktibatuta dago editore berri batean; *Aukerak > Konfigurazioa > Editorea/Ikustailea*-ko *Hizkuntza-
zerbitzaria* aukerak guztietan aktibatzen du. Zein zerbitzari exekutatzen den zein fitxategirentzat `lsp.ini` da,
`navigator.ini`-ren ondoan, eta *Aukerak > Editatu hizkuntza-zerbitzarien fitxategia* aukerak irekitzen du:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Atal bakoitza [fitxategi-maskara](panels.md#fitxategi-maskarak) bat da; fitxategiarekin bat datorren lehenak aukeratzen du
  zerbitzaria.
- `command` zerbitzariaren komando-lerroa da. Hutsik, edo `none`, fitxategi horientzat zerbitzaririk ez dagoela esan
  nahi du.
- `language` hizkuntzaren izena da zerbitzariek ezagutzen duten bezala.
- `roots`-ek proiektu baten goiko karpeta markatzen duten fitxategiak edo karpetak izendatzen ditu, fitxategiaren
  karpetatik gora bilatuta. Zerbitzari bat behin abiarazten da proiektu bakoitzeko eta bertako fitxategi guztiek
  partekatzen dute, eta bere azken fitxategia itxi eta minutu bat geroago gelditzen da.

Fitxategiak ohiko zerbitzariak zerrendatzen ditu: `pylsp`, `clangd`, `rust-analyzer`, `gopls`,
`typescript-language-server`, `bash-language-server`, `lua-language-server` eta `jdtls`. Ez dira Navigator-en parte:
instalatu nahi dituzunak. Instalatuta ez dagoen bat behin esaten da, fitxategi batek lehen aldiz eskatzen duenean.
Diskoko fitxategiak soilik irekitzen dira zerbitzari batean; urruneko unitate bateko edo artxibo bateko fitxategi bat
lehen bezala editatzen da.

## Proiektuak

![Proiektu bat: bere karpetaren zuhaitza ezkerrean, bi fitxategi fitxetan, eta bigarrenaren testua](shots/project.svg)

*Fitxategia > Proiektuak > Ireki...* aukerak [zuhaitz](trees.md#aldatu-karpeta) batetik karpeta bat aukeratzen du eta
proiektu gisa irekitzen du: editore-leiho bat, karpetaren fitxategiak ezkerreko zuhaitz batean eta irekitako fitxategi
bakoitzeko fitxa bat testuaren gainean. Karpeta diskoan egon daiteke, edo panel batek heltzen duen edozein tokitan, adibidez
SFTP zerbitzari batean, artxibo batean edo edukiontzi batean; beste unitate bateko fitxategi bat ekarri eta gordetzean
itzultzen da, `F4`-k han egiten duen bezala.

| Tekla edo sagua | Zer egiten duen |
|---|---|
| `Enter` edo klik bikoitza zuhaitzeko fitxategi batean | Fitxa batean ireki, edo bere fitxa aurrera ekarri |
| `Enter` karpeta batean, `+`, `-` | Adarra ireki edo itxi |
| `Alt+F1` | Zuhaitzaren eta testuaren artean mugitu |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Hurrengo fitxa, aurrekoa |
| Klik bat fitxa batean | Bere fitxategia erakutsi |
| Klik bat fitxa baten `×`-an | Itxi; testua aldatu bada, aurrez galdetzen du |
| Fitxa bat arrastatzea | Zerrendan zehar mugitu |
| Eskuineko klik bat fitxa batean | *Itxi*, *Itxi denak*, *Itxi besteak* |
| Zuhaitzaren eta testuaren arteko lerroa arrastatzea | Zuhaitza zabaldu edo estutu; klik bikoitzak lehengoratzen du |
| `Ctrl+R`, `Ctrl+H` zuhaitzean | Zuhaitza berriro irakurri; puntu-fitxategiak erakutsi edo ezkutatu |

Fitxa bakoitzak bere kurtsorea, blokea, markak eta desegitea gordetzen ditu, eta `F2`, bilaketa eta *Editorea* menua
erakusten den fitxan aritzen dira. `Ctrl+F2`-k aldatutako fitxa guztiak gordetzen ditu. Leihoa ixteak aldatutako fitxategi
bakoitzaz galdetzen du txandaka.

*Fitxategia > Proiektuak > Zerrenda...* aukerak lehenago irekitako proiektuak zerrendatzen ditu, berrienak lehenik,
lehenago editatutako fitxategien zerrendak egiten duen bezala (`Space`-k bat finkatzen du, `Delete`-k ahaztu egiten du).
Proiektu bat utzi zenuen bezala irekitzen da berriro: bere fitxak, erakusten zena, fitxategi bakoitzaren lekua,
zuhaitzaren zabalera eta bere adar irekiak. Irekitako azken bost proiektuak *Proiektuak* menuaren beraren amaieran ere
zerrendatzen dira, `1`etik `5`era zenbakituta.
