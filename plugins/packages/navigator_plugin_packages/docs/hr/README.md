# Paketi

Dodatak packages kaže iz kojeg je instaliranog paketa došla datoteka i omogućuje pregledavanje onoga što je pojedini paket instalirao. Čita vlastitu bazu paketa sustava: onu programa dpkg na sustavima Debian i Ubuntu, programa pacman na sustavu Arch, programa rpm na sustavima Fedora i openSUSE.

## Stupac Paket

Okvir *Postavljanje stupaca* (`Alt+K`) ima stupac *Paket* za detaljni prikaz, isprva isključen: paket koji je instalirao pojedinu datoteku. Datoteke koje nije instalirao nijedan paket i mape koje dijeli više paketa ne prikazuju ništa. `Alt+B` (redoslijed) ima *po paketu*.

Kad se stupac prvi put prikaže, baza paketa čita se u pozadini, što na sustavu s mnogo paketa traje nekoliko sekundi; stupac se popuni kad to završi. Ponovno se čita tek nakon što se paketi instaliraju ili uklone.

## Paket ove datoteke

*Paket ove datoteke* u izborniku desnog klika na datoteci (pod *Dodaci*) kaže koji ju je paket instalirao, s njegovom inačicom, i nudi da se sve datoteke tog paketa navedu kao popis rezultata pretraživanja, kako biste ih pregledali ili kopirali; `..` vraća u mapu.

Na sustavu gdje je `/bin` veza na `/usr/bin` datoteka se pronalazi bez obzira na to koju je od dviju putanja naveo njezin paket.

## Instalirani paketi

`Alati > Veza > Instalirani paketi...` ili adresa `pkg:///` otvara ploču sa svim instaliranim paketima i njihovom instaliranom veličinom. Unutar paketa nalaze se datoteke koje je instalirao, u svojim mapama, onakve kakve su sada na disku: `F3` prikazuje jednu, a `F5` je kopira van. Ondje se ništa ne može mijenjati.

Na toj ploči *Idi na datoteku na disku* u izborniku desnog klika (pod *Dodaci*) vodi ploču do datoteke, ondje gdje se ona stvarno nalazi.
