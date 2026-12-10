# Prosjekter

![Et prosjekt: mappens tre til venstre, to filer i faner og den andres tekst](shots/project.svg)

*Fil > Prosjekter > Åpne...* velger en mappe fra et [tre](../trees.md#bytt-mappe) og åpner den som et prosjekt: et
redigeringsvindu med mappens filer i et tre til venstre og en fane for hver åpen fil over teksten. Mappen kan være på
disken eller hvor som helst et panel når, som en SFTP-tjener, et arkiv eller en container; en fil fra en annen stasjon
hentes og legges tilbake når du lagrer den, slik `F4` gjør der.

| Tast eller mus | Hva den gjør |
|---|---|
| `Enter` eller et dobbeltklikk på en fil i treet | Åpne den i en fane, eller hent fram fanen |
| `Enter` på en mappe, `+`, `-` | Åpne eller lukk grenen |
| `Alt+F1` | Bytt mellom treet og teksten |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Neste fane, den før |
| Et klikk på en fane | Vis filen |
| Et klikk på en fanes `×` | Lukk den; den spør først hvis teksten er endret |
| Å dra en fane | Flytt den langs stripen |
| Et høyreklikk på en fane | *Lukk*, *Lukk alle*, *Lukk de andre* |
| Å dra linjen mellom treet og teksten | Gjør treet bredere eller smalere; et dobbeltklikk setter det tilbake |
| `Ctrl+R`, `Ctrl+H` i treet | Les treet på nytt; vis eller skjul punktfiler |

Hver fane beholder sin egen markør, blokk, merker og angring, og `F2`, søk og menyen *Redigerer* virker på fanen som
vises. `Ctrl+F2` lagrer hver endret fane. Å lukke vinduet spør om hver endrede fil etter tur.

*Fil > Prosjekter > Liste...* lister prosjektene som er åpnet tidligere, de nyeste først, slik listen over filer som
er redigert tidligere gjør (`Space` fester ett, `Delete` glemmer det). Et prosjekt åpnes igjen slik du forlot det:
fanene, den som vistes, hver fils plass, trebredden og dets åpne grener. De fem sist åpnede prosjektene står også
på slutten av selve menyen *Prosjekter*, nummerert `1` til `5`.
