# Gámar og Android

Viðbótin Gámar og Android opnar í spjaldi skrárnar inni í keyrandi Docker- eða Podman-gámi, eða á Android-síma eða -spjaldtölvu: flettu í þeim, skoðaðu þær og breyttu þeim, og afritaðu skrár inn og út með `F5`. Hún opnar líka skel þar. Hvert skref keyrir skipun: `docker exec`, `podman exec` eða `adb shell`, svo skipunin verður að vera uppsett. Færsla sem vantar skipunina fyrir er grá, og ábendingin hennar segir hvað þarf að setja upp.

## Gámur eða tæki opnað

`Tól > Tenging > Docker-gámur...`, *Podman-gámur...* eða *Android-tæki (adb)...* (líka undir *Tenging* í lista `Alt+F1`/`Alt+F2`) opnar tengingastjóra eins og hjá hinum samskiptareglunum. Fyrir neðan vistaðar tengingar þínar sýnir hann það sem er þar núna: keyrandi gámana með myndum þeirra, eða tengdu tækin með gerðum þeirra. Veldu eitt og ýttu á *Tengjast*. `Ctrl+R` les listann aftur, og *Ný* geymir það sem er valið sem vistaða tengingu.

| Lína | Hvað hún er |
|---|---|
| *Gámur* | Nafn eða auðkenni (ID) gámsins |
| *Notandi* | Sem hver á að keyra inni í gámnum (`exec -u`). Autt þýðir eigin notandi gámsins |
| *Raðnúmer* | Raðnúmer tækisins, eins og `adb devices` birtir það. Tæki á netinu hefur líka gáttina sína |
| *Mappa* | Hvar spjaldið byrjar. Autt þýðir vinnumappa gámsins, eða `/sdcard` á tæki |

Frá skipanalínunni: `nav docker://web/srv`, `nav podman://box/` eða `nav adb://R58M123ABC/sdcard/DCIM`.

Á tækinu þarf USB-villuleit að vera kveikt og leyfð fyrir þessa tölvu. Tæki sem hefur ekki leyft það enn er sýnt sem *unauthorized*; leyfðu það á tækinu og reyndu svo aftur.

## Hvað virkar

Skoðun, breytingar, afritun inn og út, gerð mappa, endurnefning, eyðing, eigindi og tenglar virka öll, eins og á netþjóni. Gámur þarf skel (`sh`) og venjulegu tólin (`ls`, `stat`, `cat`) til að hægt sé að lesa skrárnar hans; gám sem er byggður án þeirra er ekki hægt að opna, og Navigator segir frá því. Gámur sem stöðvast meðan hann er sýndur lokar tengingunni, og spjaldið fer aftur á diskinn.

## Skel þar

`Tól > Fjarskel > Docker-gámur...`, *Podman-gámur...* eða *Android-tæki (adb)...* velur stað í sama tengingastjóra og opnar skel þar í glugga: `docker exec -it` með innskráningarskel notandans, eða `adb shell`, í möppunni sem var valin. Glugginn lokast þegar skelin hættir, og helst opinn þegar skipunin sjálf mistókst, svo að þú getir lesið hvers vegna.
