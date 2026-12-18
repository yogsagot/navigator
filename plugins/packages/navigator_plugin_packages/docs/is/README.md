# Pakkar

Viðbótin packages segir þér úr hvaða uppsettum pakka skrá kom og leyfir þér að skoða hvað hver pakki setti upp. Hún les pakkagagnagrunn kerfisins sjálfs: gagnagrunn dpkg á Debian og Ubuntu, pacman á Arch og rpm á Fedora og openSUSE.

## Dálkurinn Pakki

Glugginn *Dálkastillingar* (`Alt+K`) býður dálkinn *Pakki* fyrir nákvæmu sýnina, óvirkan í fyrstu: pakkann sem setti upp hverja skrá. Skrár sem enginn pakki setti upp, og möppur sem margir pakkar deila, sýna ekkert. `Alt+B` (röð) býður *eftir pakka*.

Í fyrsta skipti sem dálkurinn er sýndur er pakkagagnagrunnurinn lesinn í bakgrunni, sem tekur nokkrar sekúndur á kerfi með marga pakka; dálkurinn fyllist þegar því er lokið. Hann er aðeins lesinn aftur eftir að pakkar eru settir upp eða fjarlægðir.

## Pakki þessarar skrár

*Pakki þessarar skrár* í hægrismellivalmynd skrár (undir *Viðbætur*) segir hvaða pakki setti hana upp, ásamt útgáfu hans, og býðst til að telja upp allar skrár þess pakka sem leitarniðurstöður, til að skoða þær eða afrita; `..` fer aftur í möppuna.

Á kerfi þar sem `/bin` er tengill á `/usr/bin` finnst skrá, hvora leiðina sem pakkinn hennar skráði.

## Uppsettir pakkar

`Tól > Tenging > Uppsettir pakkar...`, eða vistfangið `pkg:///`, opnar spjald með öllum uppsettum pökkum, ásamt uppsettri stærð þeirra. Inni í pakka eru skrárnar sem hann setti upp, í möppum sínum, eins og þær eru á diskinum núna: `F3` skoðar eina og `F5` afritar hana út. Þar er engu hægt að breyta.

Í því spjaldi fer *Fara í skrána á diski* í hægrismellivalmyndinni (undir *Viðbætur*) með spjaldið þangað sem skráin er í raun.
