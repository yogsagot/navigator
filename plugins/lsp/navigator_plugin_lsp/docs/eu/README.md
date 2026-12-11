# Hizkuntza-zerbitzariak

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
| `F12` | Kurtsorearen azpiko izena definitzen den lekura joan, bere fitxategia irekiz beste bat bada -- proiektu batean (*projects* osagarria), proiektuaren leihoko fitxa batean; leku asko eskaintzen dira koadro batean |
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

Aukera desaktibatuta dago editore berri batean; *Aukerak > Ezarpenak > Hizkuntza-zerbitzaria*-ko *Hizkuntza-
zerbitzaria* aukerak guztietan aktibatzen du. Zein zerbitzari exekutatzen den zein fitxategirentzat `lsp.ini` da,
`navigator.ini`-ren ondoan, eta *Aukerak > Editatu hizkuntza-zerbitzarien fitxategia* aukerak irekitzen du:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Atal bakoitza [fitxategi-maskara](../panels.md#fitxategi-maskarak) bat da; fitxategiarekin bat datorren lehenak aukeratzen du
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
