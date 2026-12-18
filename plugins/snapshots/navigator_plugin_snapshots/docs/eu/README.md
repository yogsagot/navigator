# Une-argazkiak

Une-argazkien osagarriak karpeta baten edo fitxategi baten aurreko bertsioak erakusten ditu, zure fitxategi-sistemak dagoeneko gordetzen dituen une-argazkietatik:

| Mota | Nondik datozen |
|---|---|
| snapper | snapper-ek egindako Btrfs une-argazkiak (openSUSE, Fedora eta beste batzuk), beren data eta deskribapenekin |
| Timeshift | Timeshift-en une-argazkiak, Btrfs moduan eta rsync moduan (beste disko batean ere bai) |
| ZFS | ZFS datu-multzo (dataset) baten une-argazkiak |
| `.snapshot` | NetApp batek edo beste fitxategi-zerbitzari batek NFS edo SMB bidez eskaintzen dituen une-argazkiak |

Ez da ezer aldatzen: une-argazkiak irakurri besterik ez dira egiten, eta zerbait berreskuratzea kopia arrunt bat da.

## Aurreko bertsioak

`Diskoa > Osagarriak > Aurreko bertsioak...` aukerak panel aktiboaren karpeta duten une-argazkiak zerrendatzen ditu, berrienak lehenengo, data, mota, izena eta deskribapenarekin. Karpeta existitu aurretik ateratako une-argazki batek *(orduan ez zegoen)* dio. Aukeratu bat: panel aktiboa karpetara doa une-argazki horretan zegoen bezala, eta beste panela karpetara orain dagoen bezala. Fitxategi bat leheneratzeko, kopiatu beste aldera `F5` sakatuta.

Panela dagoeneko une-argazki baten barruan dagoenean, zerrenda *Uneko bertsioa* sarrerarekin hasten da, eta horrek orain dagoen bezalako karpetara itzultzen du panela.

## Konparatu une-argazkiarekin

`Diskoa > Osagarriak > Konparatu une-argazkiarekin...` aukerak une-argazki bat eskatzen du modu berean, panelak elkarren ondoan jartzen ditu eta *Sinkronizatu* leihoa irekitzen du: une-argazkiaren eta oraingoaren artean desberdinak diren fitxategi guztiak, bi zuhaitzetan behera. Leiho horretako `F5` teklak aukeratutako aldea beste aldera kopiatzen du, `Konparatu karpetak` aukeran bezala.

## Fitxategi baten bertsioak

*Fitxategi honen bertsioak* aukerak, fitxategi baten eskuineko klikeko menuan (*Osagarriak* azpian), fitxategi horren kopia zerrendatzen du hura duen une-argazki bakoitzean, berrienak lehenengo. Haien tamainek eta datek erakusten dute zein diren desberdinak. `F3` teklak bat ikusten du, `F5` teklak atzera kopiatzen du, eta `..` sarrerak karpetara itzultzen da.

## Ezer aurkitzen ez denean

- Karpeta une-argazkirik gabeko fitxategi-sistema batean dago (ext4, XFS LVM une-argazkirik gabe): ez dago ezer erakusteko.
- Une-argazkiak root-enak dira. openSUSE-n, root-ek bakarrik irakur dezake `/.snapshots`, eta osagarriak hala dio ezer ez aurkitu beharrean. Une-argazkiak ikusteko, exekutatu Navigator root gisa, edo utzi zure erabiltzaileari haiek irakurtzen.
- ZFS une-argazkiak izenaren arabera zerrendatzen dira barrura begiratu gabe; beraz, karpeta existitu aurretik ateratako une-argazki bat irekitzen duzunean bakarrik jakiten da.
