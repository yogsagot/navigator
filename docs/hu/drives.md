# Helyek a lemezen kívül

Egy panel többet is mutathat a lemez könyvtárainál. Bárhol legyen is, a fájlokat ugyanúgy lehet megtekinteni,
szerkeszteni, másolni és törölni.

## Archívumok

Az `Enter` egy archívumon, például egy zip- vagy tar-fájlon, úgy lép be, mintha könyvtár volna. Fájlokat az `F5`
billentyűvel másolhat ki belőle vagy bele. Az [Archívumok](archives.md) oldal írja le a létrehozást és a
kibontást.

## Kiszolgálók, konténerek és eszközök

Az *Eszközök > Kapcsolat* egy másik gépen vagy szolgáltatáson nyit panelt. Minden bejegyzés listát vezet a létrehozott
kapcsolatokról, hogy újra csatlakozhasson; a párbeszédablakát a [Kapcsolatok](connections.md) oldal írja le.

| Bejegyzés | Mit ér el |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Egy kiszolgálót SSH-n át |
| *FTP* | Egy FTP- vagy FTPS-kiszolgálót |
| *SMB* | Egy Windows-megosztást |
| *S3* | Egy tárolót (bucket) az S3-ban vagy egy kompatibilis szolgáltatásban |
| *Docker-konténer*, *Podman-konténer* | Egy futó konténer fájljait |
| *Android-eszköz (adb)* | Egy telefont vagy táblagépet `adb`-n át |
| *rclone távoli* | Bármely `rclone`-ban beállított távoli tárolót, például a Google Drive-ot vagy a Dropboxot |
| *GVfs/KIO-kapcsolat* | Bármit, amit az asztali környezet elér, például egy telefont MTP-n át vagy egy WebDAV-kiszolgálót |

Egy bejegyzés szürke, ha a szükséges program nincs telepítve; az elemleírása megnevezi a programot.

Címet is begépelhet ott, ahol könyvtárat kér a program, például `sftp://user@host/dir` vagy
`smb://host/share`.

Az *Eszközök > Távoli héj* héjat nyit a kiszolgálón, a konténerben vagy az eszközön. Az *Eszközök > Bontás*
(`Alt+H`) bezár egy kapcsolatot; az a panel, amely azt mutatta, visszatér a lemezre.

## Kötetek

A *Lemez > Kötetek* felsorolja a lemezeket és a cserélhető adathordozókat, és csatolja, leválasztja vagy kiadja
őket.

![A Kötetek ablak: három kötet a típusával, a telítettségével, a szabad helyével és a méretével](shots/volumes.svg)

### Lemezképek

Az `Enter` egy lemezképen (`.iso` vagy `.img` fájlon), vagy a *Lemez > Lemezkép csatolása*, ha a kurzor egy ilyen
fájlon áll, csak olvashatóan csatolja a lemezképet, és megnyitja a panelen. A *Lemez > Lemezkép leválasztása* a
lemezképen belül vagy rajta állva ismét leválasztja, és a benne lévő paneleket visszaviszi a lemezkép fájljához.
Ehhez udisks2 kell, amelyet a legtöbb asztali környezet futtat; a beállítások [Fájlpanelek](settings.md#fájlpanelek)
oldalán az *ENTER csatolja a lemezképeket* kikapcsolja az `Enter` szerepét ebben.

## A Kuka

![A Kuka egy panelen: egy könyvtár és négy törölt fájl, alul pedig az, hogy a kurzor alatti honnan származik és mikor törölték](shots/trash.svg)

Az `F8` törlés helyett a Kukába helyezi a lemezen lévő fájlokat, ha a beállítások
[Fájlpanelek](settings.md#fájlpanelek) oldalán *Az F8 a kukába helyez* be van jelölve. A
[Törlés](file-operations.md#törlés) párbeszédablakban ekkor az *Áthelyezés a kukába* be van jelölve; ha
kiveszi belőle a jelölést, a fájlok végleg törlődnek. A [Visszavonás](file-operations.md#visszavonás) (`Ctrl+Z`)
visszavonja a Kukába való utolsó áthelyezést.

A *Lemez > Kuka*, vagy dupla kattintás a kuka ikonjára, az aktív panelen mutatja a Kukában lévő fájlokat. A panel
alatti sor megmondja, honnan származik a kurzor alatti fájl, és mikor törölték.

- A *Fájl > Visszaállítás a kukából* a kijelölt fájlokat visszateszi oda, ahonnan származnak.
- Ott az `F8` végleg törli őket.
- Az `F5` kimásolja őket, mint bármely könyvtárból.

A *Lemez > Kuka ürítése* rákérdezés után végleg töröl mindent a Kukában.

## Könyvjelzők

Az `Alt+F1` és az `Alt+F2` a könyvjelzővel ellátott könyvtárak listáját nyitja meg a bal és a jobb panelhez, az
`Alt+C` pedig az aktívhoz. A [Könyvjelzők](bookmarks.md) oldal sorolja fel a lista billentyűit.
