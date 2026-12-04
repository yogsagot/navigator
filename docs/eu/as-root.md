# Root gisa lan egitea

Zure diskoko urrats bat baimenik ez duzulako ukatzen denean, Navigatorrek root gisa egin dezake berriro. Zure
pasahitza `sudo` bidez eskatzen du, edo `pkexec`-ek eskatzen du. Pasahitza ez da gordetzen, baina root sarbidea
irekita dago azken urratsaren ondoren minutu batzuetan, eta Navigator ixtean ixten da.

## Root gisa galdera

Kopiatzean, mugitzean, ezabatzean, berrizendatzean, karpeta edo esteka bat sortzean, atributuak aldatzean,
editorean gordetzean edo fitxategi bat irakurtzean ukatzen denean, *Root gisa* eskaintzen da: *Saltatu* eta
*Utzi* botoien ondoan jarraitzeko fitxategi gehiago daudenean (kopiatzean edo ezabatzean bezala), eta *Utzi*
botoiaren ondoan bakarrik bestela. Aukeratu, eman pasahitza, eta urratsa root gisa egiten da berriro -- eta eragiketa
bereko ondorengo urrats guztiak ere, berriz galdetu gabe.

Irakurtzeko baimenik ez duzun karpeta batean sartzeak galdera bera egiten du. Erantzunda, panelak karpeta root
gisa zerrendatzen du: bere bidea `root:///path` gisa ikusten da, eta kopiatzea, ezabatzea, ikustea, editatzea eta
gainerakoak beste edonon bezala funtzionatzen dute han. Root gisa ez baina zu gisa exekutatuko liratekeen
komandoak, hala nola *Panelera* eta *Erakutsi esteka gogorrak*, grisez agertzen dira hor. Irakurri dezakezun
karpeta batera igotzean panela diskora itzultzen da.

## Root sarbidea

*Tresnak > Ireki root sarbidea* aukerak pasahitza behin eskatzen du eta root sarbidea irekita mantentzen du: itxi
arte, irakurri ezin duzun karpeta bat root gisa irekitzen da galdetu gabe, eta [kontsolak](console.md) panelari
jarraitzen dion root shell bat exekutatzen du. Irekita dagoen bitartean, *ROOT* ikusten da menu-barran erlojuaren
ondoan, eta tekla-barran menu-barra ezkutuan dagoenean edo kontsola ikusten ari denean.

*Tresnak > Itxi root sarbidea* -- sarrera bera, root sarbidea irekita dagoenean izena aldatuta -- edo *ROOT*
gainean klik egiteak ixten du: root gisa arakatzen ari ziren panelak diskora itzultzen dira, eta kontsola zure
shell propiora itzultzen da.

Root sarbidea berez ere ixten da ez denean erabili denbora batez, eta beti Navigator ixtean.

## Ezarpenak

Ezarpenen [Sistema](settings.md#sistema) orrian:

- *Root sarbidea* aukerak root nola izan erabakitzen du: *Automatikoa* `sudo` erabiltzen du, bestela `pkexec`;
  *sudo* eta *pkexec* aukerek bakarra erabiltzen dute; *Inoiz ez eskaini* aukerak itzali egiten du. *Inoiz ez
  eskaini* aukerarekin, edo bi programetatik bat ere instalatuta ez badago, ezerk ez du *Root gisa* eskaintzen.
- *Mantendu root irekita* da root sarbideak azken urratsaren ondoren zenbat minutuz irekita jarraitzen duen.
  `0` bada, eragiketa bakoitza amaitu bezain laster ixten da.

Navigator dagoeneko root gisa exekutatzen bada, ez da ezer eskaintzen: urrats guztiak rootenak dira.
