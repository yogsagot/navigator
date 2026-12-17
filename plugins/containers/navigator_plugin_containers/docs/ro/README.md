# Containere și Android

Pluginul Containere și Android deschide într-un panou fișierele dintr-un container Docker sau Podman care rulează ori de pe un telefon sau o tabletă Android: le puteți răsfoi, vizualiza și edita și puteți copia fișiere înăuntru și în afară cu `F5`. De asemenea, deschide acolo un shell. Fiecare pas rulează o comandă: `docker exec`, `podman exec` sau `adb shell`, deci comanda trebuie să fie instalată. O intrare a cărei comandă lipsește este estompată, iar sfatul ei spune ce trebuie instalat.

## Deschiderea unui container sau a unui dispozitiv

`Utilitare > Legătură > Container Docker...`, *Container Podman...* sau *Dispozitiv Android (adb)...* (și sub *Legătură* în lista `Alt+F1`/`Alt+F2`) deschide un manager de legături ca al celorlalte protocoale. Sub legăturile dumneavoastră salvate, afișează ce există acum: containerele care rulează, cu imaginile lor, sau dispozitivele atașate, cu modelele lor. Alegeți unul și *Conectare*. `Ctrl+R` citește lista din nou, iar *Nou* îl păstrează pe cel ales ca legătură salvată.

| Linie | Ce este |
|---|---|
| *Container* | Numele sau ID-ul containerului |
| *Utilizator* | Ca cine se rulează în container (`exec -u`). Gol înseamnă utilizatorul propriu al containerului |
| *Serie* | Seria dispozitivului, așa cum o listează `adb devices`. Un dispozitiv din rețea are și portul |
| *Director* | Unde pornește panoul. Gol înseamnă directorul de lucru al containerului sau `/sdcard` pe un dispozitiv |

Din linia de comandă: `nav docker://web/srv`, `nav podman://box/` sau `nav adb://R58M123ABC/sdcard/DCIM`.

Dispozitivul trebuie să aibă depanarea USB pornită și permisă pentru acest computer. Un dispozitiv care nu a permis-o încă apare în listă ca *unauthorized*; permiteți-o pe dispozitiv, apoi încercați din nou.

## Ce funcționează

Vizualizarea, editarea, copierea înăuntru și în afară, crearea de directoare, redenumirea, ștergerea, atributele și legăturile funcționează toate, ca pe un server. Un container are nevoie de un shell (`sh`) și de uneltele obișnuite (`ls`, `stat`, `cat`) pentru ca fișierele lui să poată fi citite; un container construit fără ele nu poate fi deschis, iar Navigator spune asta. Un container care se oprește cât timp este afișat închide conexiunea, iar panoul revine la disc.

## Un shell acolo

`Utilitare > Shell la distanță > Container Docker...`, *Container Podman...* sau *Dispozitiv Android (adb)...* alege un loc în același manager de legături și deschide acolo un shell într-o fereastră: `docker exec -it` cu shell-ul de autentificare al utilizatorului sau `adb shell`, în directorul ales. Fereastra se închide când shell-ul se termină și rămâne când comanda însăși a eșuat, ca să puteți citi de ce.
