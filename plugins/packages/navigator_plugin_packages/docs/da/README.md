# Pakker

Pluginet packages fortæller dig, hvilken installeret pakke en fil kom fra, og lader dig gennemse, hvad hver pakke har
installeret. Det læser systemets egen pakkedatabase: dpkg's på Debian og Ubuntu, pacman's på Arch, rpm's på Fedora og
openSUSE.

## Kolonnen Pakke

Boksen *Kolonneopsætning* (`Alt+K`) har en kolonne *Pakke* til den detaljerede visning, slået fra fra start: den pakke,
der installerede hver fil. Filer, som ingen pakke har installeret, og mapper, som flere pakker deler, viser intet.
`Alt+B` (sorteringsrækkefølge) har *efter pakke*.

Første gang kolonnen vises, læses pakkedatabasen i baggrunden, hvilket tager nogle sekunder på et system med mange
pakker; kolonnen udfyldes, når det er gjort. Den læses først igen, efter at pakker er installeret eller fjernet.

## Pakke for denne fil

*Pakke for denne fil* i en fils højrekliksmenu (under *Plugins*) siger, hvilken pakke der installerede den, med dens
version, og tilbyder at vise alle pakkens filer som en søgeoversigt, ligesom filsøgningens, så du kan se eller kopiere
dem; `..` vender tilbage til mappen.

På et system, hvor `/bin` er et link til `/usr/bin`, findes en fil, uanset hvilken af de to stier dens pakke angav.

## Installerede pakker

`Værktøjer > Link > Installerede pakker...` eller adressen `pkg:///` åbner et panel med alle installerede pakker og
deres installerede størrelse. Inde i en pakke ligger de filer, den installerede, i deres mapper, sådan som de er på
disken nu: `F3` viser en, og `F5` kopierer den ud. Intet kan ændres der.

I det panel fører *Gå til filen på disken* i højrekliksmenuen (under *Plugins*) panelet hen til filen, der hvor den
faktisk ligger.
