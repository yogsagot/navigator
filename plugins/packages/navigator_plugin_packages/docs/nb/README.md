# Pakker

Utvidelsen packages forteller deg hvilken installert pakke en fil kom fra, og lar deg bla gjennom det hver pakke
installerte. Den leser systemets egen pakkedatabase: dpkg sin på Debian og Ubuntu, pacman sin på Arch, rpm sin på
Fedora og openSUSE.

## Kolonnen Pakke

Boksen *Kolonneoppsett* (`Alt+K`) har kolonnen *Pakke* for den detaljerte visningen, av i begynnelsen: pakken som
installerte hver fil. Filer som ingen pakke installerte, og mapper som flere pakker deler, viser ingenting. `Alt+B`
(sorteringsrekkefølge) har *etter pakke*.

Første gang kolonnen vises, leses pakkedatabasen i bakgrunnen, noe som tar noen sekunder på et system med mange
pakker; kolonnen fylles ut når det er gjort. Den leses på nytt bare etter at pakker er installert eller fjernet.

## Pakke for denne filen

*Pakke for denne filen* i en fils høyreklikkmeny (under *Utvidelser*) sier hvilken pakke som installerte den, med
versjonen, og tilbyr å liste alle filene i den pakken som en søkeliste, for å vise eller kopiere dem; `..` går tilbake
til mappen.

På et system der `/bin` er en lenke til `/usr/bin`, blir en fil funnet uansett hvilken av de to stiene pakken oppga.

## Installerte pakker

`Verktøy > Kobling > Installerte pakker...`, eller adressen `pkg:///`, åpner et panel med alle installerte pakker, med
installert størrelse. Inne i en pakke ligger filene den installerte, i sine mapper, slik de er på disken nå: `F3` viser
én og `F5` kopierer den ut. Ingenting kan endres der.

I det panelet tar *Gå til filen på disken* i høyreklikkmenyen (under *Utvidelser*) panelet til filen der den egentlig
ligger.
