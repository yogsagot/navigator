# Etiketak

Etiketen osagarriari esker, fitxategiak eta karpetak zure hitzekin etiketatu ditzakezu («lana», «fakturak», «irakurtzeko») eta etiketaren arabera berriro aurkitu. Etiketak KDEren Dolphin-ek erabiltzen dituenak dira: fitxategi bakoitzarekin gordetzen dira, haren `user.xdg.tags` atributu hedatuan, beraz Navigator-en jarritako etiketa bat Dolphin-en ikusten da eta alderantziz, eta fitxategiarekin batera doaz mota bereko disko batean kopiatu edo lekuz aldatzen denean.

## Etiketak ikustea

- Etiketatutako izen batek `•` bat du atzean paneletan.
- *Zutabeen ezarpenak* koadroak (`Alt+K`) *Etiketak* zutabe bat du ikuspegi xehaturako, hasieran desaktibatuta, fitxategi bakoitzaren etiketak zerrendatzen dituena.
- `Alt+B` teklak (ordena) *etiketen arabera* du: lehenik etiketatutako fitxategiak, beren etiketen arabera taldekatuta, eta etiketarik gabekoak azkenik.

## Fitxategiak etiketatzea

Markatu fitxategiak (edo jarri kurtsorea batean) eta aukeratu `Tresnak > Osagarriak > Etiketak > Etiketatu...`, edo *Etiketak...* panelaren eskuineko klikeko menuan (*Osagarriak* azpian). Koadroak fitxategi guztiek partekatzen dituzten etiketak erakusten ditu, komaz bereizita. Aldatu itzazu eta sakatu `Enter`:

- gehitzen duzun etiketa markatutako fitxategi guztiei gehitzen zaie;
- kentzen duzun etiketa markatutako fitxategi guztiei kentzen zaie;
- fitxategi bakoitzaren beste etiketak bere horretan geratzen dira.

Lerroa hustuz gero, partekatutako etiketak kentzen dira. Etiketa batek ezin du komarik izan.

Etiketak fitxategien atributuak bezala idazten dira (`Alt+E`), beraz zure fitxategiak babesten dituen osagarri batek uka dezake, eta baimenik ez duzun lekuan *Root gisa* eskaintzen da. `Fitxategia > Desegin` aukerak (`Ctrl+Z`) etiketak lehen zeuden bezala uzten ditu.

## Etiketaren arabera bilatzea

`Tresnak > Osagarriak > Etiketak > Bilatu etiketaren arabera...` aukerak etiketa bat eskatzen du eta panelaren karpetaren azpian etiketa hori duten fitxategi eta karpeta guztiak zerrendatzen ditu, maiuskulak eta minuskulak bereizi gabe (`Red`-ek `red` aurkitzen du). Zerrenda bilaketa-zerrenda bat da: lan egin fitxategiekin edozein paneletan bezala, eta `..` atzera itzultzen zaitu.

## Non dabiltzan etiketak

Ordenagailu honen diskoko fitxategietan bakarrik, eta fitxategi-sistemak atributu hedatuak gordetzen dituen lekuan bakarrik. Linuxen ohiko fitxategi-sistemek gordetzen dituzte (ext4, Btrfs, XFS, eta tmpfs nukleo berrietan); FAT eta exFAT unitateek ez, ezta sareko partekatze batzuek ere. Han dagoen fitxategi batek ez du etiketarik, besterik gabe. Artxiboek eta urruneko panelek ere ez dute.
