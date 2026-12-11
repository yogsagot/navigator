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
