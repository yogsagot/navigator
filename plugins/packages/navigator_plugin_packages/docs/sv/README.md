# Paket

Insticksprogrammet packages talar om vilket installerat paket en fil kom ifrån och låter dig bläddra i vad varje paket
installerade. Det läser systemets egen paketdatabas: dpkg:s på Debian och Ubuntu, pacmans på Arch, rpm:s på Fedora och
openSUSE.

## Kolumnen Paket

Rutan *Kolumninställningar* (`Alt+K`) har en kolumn *Paket* för den detaljerade vyn, av från början: paketet som
installerade varje fil. Filer som inget paket installerade, och kataloger som flera paket delar, visar ingenting.
`Alt+B` (sorteringsordning) har *efter paket*.

Första gången kolumnen visas läses paketdatabasen i bakgrunden, vilket tar några sekunder på ett system med många
paket; kolumnen fylls i när det är klart. Den läses om först efter att paket har installerats eller tagits bort.

## Paket för den här filen

*Paket för den här filen* i en fils högerklicksmeny (under *Insticksprogram*) talar om vilket paket som installerade
den, med dess version, och erbjuder att lista alla paketets filer som ett sökresultat, för att visa eller kopiera dem;
`..` går tillbaka till katalogen.

På ett system där `/bin` är en länk till `/usr/bin` hittas en fil, vilken av de två sökvägarna dess paket än angav.

## Installerade paket

`Verktyg > Länk > Installerade paket...`, eller adressen `pkg:///`, öppnar en panel med varje installerat paket och
dess installerade storlek. Inuti ett paket finns filerna det installerade, i sina kataloger, så som de ligger på disken
nu: `F3` visar en och `F5` kopierar ut den. Ingenting kan ändras där.

I den panelen tar *Gå till filen på disken* i högerklicksmenyn (under *Insticksprogram*) panelen till filen där den
verkligen ligger.
