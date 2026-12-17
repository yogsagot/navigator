# Edukiontziak eta Android

Edukiontziak eta Android osagarriak exekutatzen ari den Docker edo Podman edukiontzi baten barruko fitxategiak, edo Android telefono edo tableta batekoak, panel batean irekitzen ditu: arakatu, ikusi eta editatu ditzakezu, eta fitxategiak barrura eta kanpora kopiatu `F5` teklarekin. Shell bat ere irekitzen du han. Urrats bakoitzak komando bat exekutatzen du: `docker exec`, `podman exec` edo `adb shell`; beraz, komandoa instalatuta egon behar da. Komandoa falta zaion sarrera grisez agertzen da, eta haren argibideak zer instalatu behar den esaten du.

## Edukiontzi edo gailu bat irekitzea

`Tresnak > Esteka > Docker edukiontzia...`, *Podman edukiontzia...* edo *Android gailua (adb)...* aukerak (baita `Alt+F1`/`Alt+F2` zerrendako *Esteka* zatian ere) beste protokoloen antzeko esteka-kudeatzaile bat irekitzen du. Gordetako esteken azpian orain han dagoena zerrendatzen du: exekutatzen ari diren edukiontziak beren irudiekin, edo konektatutako gailuak beren modeloekin. Aukeratu bat eta sakatu *Konektatu*. `Ctrl+R` teklak zerrenda berriro irakurtzen du, eta *Berria* aukerak aukeratutakoa gordetako esteka gisa gordetzen du.

| Lerroa | Zer den |
|---|---|
| *Edukiontzia* | Edukiontziaren izena edo IDa |
| *Erabiltzailea* | Edukiontziaren barruan nor bezala exekutatu (`exec -u`). Hutsik, edukiontziaren erabiltzaile propioa |
| *Serie-zenb.* | Gailuaren serie-zenbakia, `adb devices` komandoak zerrendatzen duen bezala. Sareko gailu batek bere ataka ere badu |
| *Karpeta* | Panela non hasten den. Hutsik, edukiontziaren laneko karpeta, edo gailu batean `/sdcard` |

Komando-lerrotik: `nav docker://web/srv`, `nav podman://box/` edo `nav adb://R58M123ABC/sdcard/DCIM`.

Gailuak USB arazketa aktibatuta eta ordenagailu honetarako baimenduta izan behar du. Oraindik baimendu ez duen gailua *unauthorized* gisa zerrendatzen da; baimendu gailuan eta saiatu berriro.

## Zer dabilen

Ikustea, editatzea, barrura eta kanpora kopiatzea, karpetak sortzea, izena aldatzea, ezabatzea, atributuak eta estekak, denek funtzionatzen dute, zerbitzari batean bezala. Edukiontzi batek shell bat (`sh`) eta ohiko tresnak (`ls`, `stat`, `cat`) behar ditu bere fitxategiak irakurtzeko; horiek gabe eraikitako edukiontzia ezin da ireki, eta Navigator-ek hala esaten du. Erakusten ari den bitartean gelditzen den edukiontzi batek konexioa ixten du, eta panela diskora itzultzen da.

## Shell bat han

`Tresnak > Urruneko shell-a > Docker edukiontzia...`, *Podman edukiontzia...* edo *Android gailua (adb)...* aukerak leku bat aukeratzen du esteka-kudeatzaile berean, eta shell bat irekitzen du han leiho batean: `docker exec -it` erabiltzailearen saio-hasierako shellarekin, edo `adb shell`, aukeratutako karpetan. Leihoa shella amaitzen denean ixten da, eta irekita geratzen da komandoak berak huts egin badu, zergatik irakurri ahal izateko.
