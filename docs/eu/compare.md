# Konparaketa

## Konparatu karpetak

*Panela > Konparatu karpetak* aukerak bi panelen fitxategiak konparatzen ditu izenaren arabera.

![Konparatu karpetak koadroa: zer konparatu, eta desberdinak diren fitxategiekin zer egin](shots/compare-directories.svg)

- *Konparatu tamaina*, *Konparatu ordua*, *Konparatu atributuak* eta *Konparatu edukia* aukerek erabakitzen dute zerk
  egiten dituen berdintzat izen bereko bi fitxategi. *Konparatu edukia* aukerak bakarrik irakurtzen ditu
  fitxategiak, eta denbora gehiago behar du.
- *Hautatu* aukerak, panel bakoitzean, beste panelean parekorik ez duten fitxategiak markatzen ditu. Markatutako
  fitxategiak alde batetik bestera kopiatuz, beste karpeta eguneratzen da.
- *Deshautatu* aukerak, aldiz, fitxategi horien markak kentzen ditu.
- *Leihoa, errekurtsiboa* aukerak karpetak barruan dagoen guztiarekin konparatzen ditu, eta Sinkronizatu leihoa
  irekitzen du.

## Sinkronizatu

Sinkronizatu leihoak alde batean soilik dauden edo desberdinak diren fitxategi guztiak zerrendatzen ditu, ezkerreko
panelaren karpeta ezkerrean. Errenkada bakoitzak ekintza bat du: eskuinera kopiatu, ezkerrera kopiatu, ezabatu edo
saltatu. Leihoak bat proposatzen du, eta *Sinkronizatu* menuak kurtsorearen azpiko errenkadarako edo errenkada
guztietarako aldatzen du.

![Sinkronizatu leihoa: desberdinak diren hiru fitxategi, bakoitza kopiatuko litzatekeen norabidearekin, eta bi aldeetako tamainak eta datak](shots/synchronize.svg)

- *Sinkronizatu*, `F5`, aukerak ekintzak gauzatzen ditu, lehenik galdetuta.
- *Konparatu fitxategiak*, `Enter` edo `F3`, aukerak errenkadako bi fitxategiak aldez alde erakusten ditu.
- *Konparatu berriro*, `Ctrl+R`, aukerak bi karpetak berriro irakurtzen ditu.
- *Ezkerrekoak soilik*, *Eskuinekoak soilik*, *Erakutsi desberdinak* eta *Erakutsi berdinak* aukerek zer errenkada
  zerrendatzen diren aukeratzen dute.
- *Zuhaitz-ikuspegia*, `Ctrl+T`, aukerak errenkadak karpeta-zuhaitz gisa zerrendatzen ditu.
- *Aukerak* aukerak fitxategiak nola konparatzen diren ezartzen du, eta zein fitxategi aztertzen diren zehazteko
  [fitxategi-maskara](panels.md#fitxategi-maskarak) bat.

### Aukerak

Sinkronizatu leihoko *Aukerak* aukerak zer konparatzen den eta nola ezartzen du. *OK* botoiak bi karpetak berriro
konparatzen ditu.

- *Maskara* aukerak aztertzen diren fitxategiak aukeratzen ditu; hutsik badago, dena konparatzen da. Ereduak `;`
  bidez bereizten dira. Eredu baten aurreko `-` batek bere fitxategiak kanpoan uzten ditu, eta ondorengo `/` batek
  karpetak izendatzen ditu: `*.py;-.git/`.
- *Orduak berdinak dira* aukerak bi ordu zenbateraino hurbil egon behar duten adierazten du: *Zehatz, segundora
  arte*, *2 segundoren barruan (FAT)* edo *Minutu baten barruan (FTP)*.
- *Edo zehazki ordu bateko aldea* aukerak ordu bateko aldea duten orduak ere berdintzat hartzen ditu, FAT disko
  batean udako/neguko ordu-aldaketak egiten duena bezala.
- *Asimetrikoa: eskuinak ezkerra kopiatzen du* aukerak eskuineko aldean bakarrik dagoena ezabatzea proposatzen du,
  eta desberdina den fitxategi bakoitza eskuinera kopiatzea, edozein dela berriena.

## Konparatu fitxategiak

*Fitxategia > Konparatu fitxategiak* aukerak bi fitxategi aldez alde erakusten ditu, desberdintasunak markatuta.
Panel aktiboko bi fitxategi markatuak hartzen ditu. Bat ere markatu gabe badago, kurtsorearen azpiko fitxategia eta
beste panelean izen bereko fitxategia hartzen ditu, edo, izen horretakorik ez badago, beste panelaren kurtsorearen
azpiko fitxategia.

![Fitxategi baten bi bertsio aldez alde, aldatutako eta gehitutako lerroak markatuta](shots/compare-files.svg)
