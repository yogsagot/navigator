# Web partekatzea

Web partekatzearen osagarriak fitxategiak bidaltzen dizkio sare bereko telefono, tableta edo beste ordenagailu bati, kablerik, hodeirik eta aplikaziorik gabe: Navigator-ek fitxategiak aldi baterako web orri batean eskaintzen ditu, eta beste gailuak QR kode bat eskaneatuz irekitzen du orria.

## Partekatzea

Hautatu fitxategiak (eta karpetak) eta aukeratu `Tresnak > Osagarriak > Web partekatzea...`, edo *Partekatu sarean...* eskuineko klikeko menuan (*Osagarriak* azpian). Leiho bat irekitzen da, honako hauekin:

- QR kode bat: eskaneatu telefonoaren kamerarekin orria irekitzeko;
- helbidea, beste ordenagailu baten nabigatzailean idazteko (*Kopiatu helbidea* botoiak arbelean jartzen du);
- zenbat aldiz deskargatu den zerbait, izenburuan eta helbidearen ondoan.

Orriak partekatzen dena zerrendatzen du: fitxategi bakoitza deskargatzeko, karpeta bakoitza bere edukiaren zip gisa, eta, bat baino gehiago badaude, dena zip bakar batean. Itxi leihoa, edo sakatu *Gelditu* botoia, partekatzea amaitzeko; Navigator ixten denean ere amaitzen da. Navigator-en lanean jarrai dezakezu partekatzen ari den bitartean.

## Segurtasunari buruz jakitea komeni dena

- Helbideak ausazko kode bat darama. Koderik gabeko gailu batek —edo kode okerra duenak— *not found* jasotzen du, eta ez da inoiz beste ezer eskaintzen: zuk hautatutakoa bakarrik, inoiz ez ordenagailuko beste fitxategirik. Partekatutako karpeta baten barruan dagoen eta hartatik kanpora daraman esteka bat karpetaren zipetik kanpo uzten da.
- Partekatzea sare lokalean bakarrik egiten da, eta bere leihoa irekita dagoen bitartean bakarrik irauten du.
- Orria HTTP soila da, ez HTTPS: sare berean helbidea ikusten duen edonork deskarga ditzake fitxategiak. Erabili konfiantzazko sare batean (etxekoan, ez kafetegi bateko Wi-Fian).
- Ordenagailu honetako suebaki batek beste gailuak kanpoan utz ditzake: baimendu helbidean ageri den ataka, edo ezarri ataka finko bat (ikus beherago) eta baimendu hori.

## Fitxategiak jasotzea

`allow_upload` aktibatuta dagoenean, orriak *Send files here* (Bidali fitxategiak hona) ere badu: telefonotik bidalitako fitxategiak panelaren karpetan sartzen dira, beren izenekin (zenbakituta, izena hartuta badago), bakoitza muga baino handiagoa izan gabe. Hasieran desaktibatuta.

## Ezarpenak

`navigator.ini` fitxategian, `[plugin_share]` atalean:

| Ezarpena | Zer egiten du |
|---|---|
| `allow_upload` | Orriak bidaltzen zaizkion fitxategiak onartzen ditu (hasieran desaktibatuta) |
| `max_upload_mib` | Bidal daitekeen fitxategirik handiena, MiB-tan (2048) |
| `address` | Partekatzeko helbidea; hutsik, ordenagailu honen helbidea sare lokalean |
| `port` | Ataka; 0 (hasieran), libre dagoen edozein |

QR kodeak `segno` Python paketea behar du; hura gabe, leihoak helbidea bakarrik erakusten du.
