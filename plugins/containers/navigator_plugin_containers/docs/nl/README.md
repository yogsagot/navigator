# Containers en Android

De plugin Containers en Android opent de bestanden in een draaiende Docker- of Podman-container, of op een Android-telefoon of -tablet, in een paneel: blader erdoor, bekijk en bewerk ze, en kopieer bestanden heen en terug met `F5`. Hij opent er ook een shell. Elke stap voert een opdracht uit: `docker exec`, `podman exec` of `adb shell`, dus die opdracht moet geïnstalleerd zijn. Een item waarvan de opdracht ontbreekt, is grijs, en de tooltip ervan zegt wat u moet installeren.

## Een container of apparaat openen

`Hulpmiddelen > Link > Docker-container...`, *Podman-container...* of *Android-apparaat (adb)...* (ook onder *Link* in de lijst van `Alt+F1`/`Alt+F2`) opent een verbindingsbeheerder zoals die van de andere protocollen. Onder uw opgeslagen verbindingen toont hij wat er nu is: de draaiende containers met hun images, of de aangesloten apparaten met hun modellen. Kies er een en *Verbinden*. `Ctrl+R` leest de lijst opnieuw, en *Nieuw* bewaart de gekozen als opgeslagen verbinding.

| Regel | Wat het is |
|---|---|
| *Container* | De naam of ID van de container |
| *Gebruiker* | Als wie er binnen de container wordt uitgevoerd (`exec -u`). Leeg is de eigen gebruiker van de container |
| *Serienummer* | Het serienummer van het apparaat, zoals `adb devices` het toont. Een apparaat op het netwerk heeft ook zijn poort |
| *Map* | Waar het paneel begint. Leeg is de werkmap van de container, of `/sdcard` op een apparaat |

Vanaf de opdrachtregel: `nav docker://web/srv`, `nav podman://box/` of `nav adb://R58M123ABC/sdcard/DCIM`.

Op een apparaat moet USB-foutopsporing aanstaan en voor deze computer toegestaan zijn. Een apparaat dat dat nog niet heeft toegestaan, staat in de lijst als *unauthorized*; sta het op het apparaat toe en probeer het opnieuw.

## Wat werkt

Bekijken, bewerken, heen en terug kopiëren, mappen maken, hernoemen, verwijderen, kenmerken en koppelingen werken allemaal, zoals op een server. Een container heeft een shell (`sh`) en de gebruikelijke programma's (`ls`, `stat`, `cat`) nodig om zijn bestanden te kunnen lezen; een container die zonder is gebouwd, kan niet worden geopend, en Navigator zegt dat. Een container die stopt terwijl hij getoond wordt, sluit de verbinding, en het paneel gaat terug naar de schijf.

## Een shell daar

`Hulpmiddelen > Externe shell > Docker-container...`, *Podman-container...* of *Android-apparaat (adb)...* kiest een plek in dezelfde verbindingsbeheerder en opent daar een shell in een venster: `docker exec -it` met de inlogshell van de gebruiker, of `adb shell`, in de gekozen map. Het venster sluit wanneer de shell eindigt, en blijft staan wanneer de opdracht zelf mislukte, zodat u kunt lezen waarom.
