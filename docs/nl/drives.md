# Andere plaatsen dan de schijf

Een paneel kan meer tonen dan de mappen van uw schijf. Waar het ook is, bestanden worden op dezelfde manier
bekeken, bewerkt, gekopieerd en verwijderd.

## Archieven

`Enter` op een archief, zoals een zip- of tar-bestand, gaat erin alsof het een map is. Kopieer bestanden eruit, of
erin, met `F5`. [Archieven](archives.md) beschrijft het maken en uitpakken.

## Servers, containers en apparaten

*Hulpmiddelen > Link* opent een paneel op een andere machine of dienst. Elk item houdt een lijst bij van de
verbindingen die u hebt gemaakt, om opnieuw te verbinden; [Verbindingen](connections.md) beschrijft het venster.

| Item | Wat het bereikt |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Een server via SSH |
| *FTP* | Een FTP- of FTPS-server |
| *SMB* | Een Windows-share |
| *S3* | Een bucket in S3 of een compatibele dienst |
| *Docker-container*, *Podman-container* | De bestanden in een draaiende container |
| *Android-apparaat* | Een telefoon of tablet, via `adb` |
| *rclone-remote* | Elke remote die in `rclone` is ingesteld, zoals Google Drive of Dropbox |
| *GVfs/KIO-link* | Alles wat het bureaublad kan bereiken, zoals een telefoon via MTP of een WebDAV-server |

Een item is grijs als het programma dat het nodig heeft niet is geïnstalleerd; de tooltip noemt het programma.

U kunt ook een adres typen waar om een map wordt gevraagd, zoals `sftp://user@host/dir` of `smb://host/share`.

*Hulpmiddelen > Externe shell* opent een shell op de server, in de container of op het apparaat. *Hulpmiddelen >
Verbinding verbreken*, `Alt+H`, sluit een verbinding; een paneel dat die toonde, gaat terug naar de schijf.

## Volumes

*Schijf > Volumes* toont de schijven en verwisselbare media, en koppelt, ontkoppelt en werpt ze uit.

![Het venster Volumes: drie volumes met hun type, hoe vol ze zijn, en hun vrije ruimte en grootte](shots/volumes.svg)

### Schijfimages

`Enter` op een schijfimage, een `.iso`- of `.img`-bestand, of *Schijf > Image koppelen* met de cursor erop, koppelt
het alleen-lezen en opent het in het paneel. *Schijf > Image ontkoppelen*, in het image of erop, ontkoppelt het weer
en brengt de panelen die erin stonden terug naar het imagebestand. Dit vereist udisks2, dat op de meeste
bureaubladen draait; *ENTER koppelt schijfkopieën* op de pagina [Bestandspanelen](settings.md#bestandspanelen) van de
instellingen zet de rol van `Enter` hierin uit.

## De Prullenbak

![De Prullenbak in een paneel: een map en vier bestanden die zijn gewist, en waar het bestand onder de cursor vandaan kwam en wanneer het werd verwijderd](shots/trash.svg)

`F8` verplaatst bestanden op de schijf naar de Prullenbak in plaats van ze te wissen wanneer *F8 verplaatst naar
prullenbak* is aangevinkt op de pagina [Bestandspanelen](settings.md#bestandspanelen) van de instellingen. In het
venster [Wissen](file-operations.md#wissen) is dan *Naar prullenbak* aangevinkt; vink het uit om de bestanden
definitief te wissen. [Ongedaan maken](file-operations.md#ongedaan-maken), `Ctrl+Z`, draait de laatste verplaatsing naar de
Prullenbak terug.

*Schijf > Prullenbak*, of dubbelklikken op de prullenbak, toont de bestanden in de Prullenbak in het actieve paneel.
De regel onder het paneel vermeldt waar het bestand onder de cursor vandaan kwam en wanneer het werd gewist.

- *Bestand > Herstellen uit prullenbak* zet de geselecteerde bestanden terug waar ze vandaan kwamen.
- `F8` wist ze daar definitief.
- `F5` kopieert ze eruit, zoals uit elke map.

*Schijf > Prullenbak legen* wist alles in de Prullenbak definitief, na een vraag om bevestiging.

## Bladwijzers

`Alt+F1` en `Alt+F2` openen een lijst van mappen met een bladwijzer voor het linker- en het rechterpaneel, en
`Alt+C` voor het actieve. [Bladwijzers](bookmarks.md) beschrijft de toetsen van de lijst.
