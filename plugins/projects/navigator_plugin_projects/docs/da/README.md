# Projekter

![Et projekt: dets mappes træ til venstre, to filer i faner og den andens tekst](shots/project.svg)

*Fil > Projekter > Åbn* vælger en mappe fra et [træ](../trees.md#skift-mappe) og åbner den som et projekt: et
editorvindue med mappens filer i et træ til venstre og en fane for hver åben fil over teksten. Mappen kan ligge på
disken eller hvor som helst, et panel når, såsom en SFTP-server, et arkiv eller en container; en fil fra et andet drev
hentes og lægges tilbage, når du gemmer den, som `F4` gør der.

| Tast eller mus | Hvad den gør |
|---|---|
| `Enter` eller et dobbeltklik på en fil i træet | Åbn den i en fane, eller bring dens fane frem |
| `Enter` på en mappe, `+`, `-` | Åbn eller luk grenen |
| `Alt+F1` | Skift mellem træet og teksten |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Den næste fane, den før |
| Et klik på en fane | Vis dens fil |
| Et klik på en fanes `×` | Luk den; den spørger først, hvis teksten er ændret |
| Træk i en fane | Flyt den langs rækken |
| Et højreklik på en fane | *Luk*, *Luk alle*, *Luk alle undtagen denne* |
| Træk i linjen mellem træet og teksten | Gør træet bredere eller smallere; et dobbeltklik sætter det tilbage |
| `Ctrl+R`, `Ctrl+H` i træet | Læs træet igen; vis eller skjul punktfiler |

Hver fane har sin egen markør, blok, mærker og fortrydelse, og `F2`, søgning og menuen *Editor* virker på den viste
fane. `Ctrl+F2` gemmer hver ændret fane. Når vinduet lukkes, spørges der om hver ændret fil efter tur.

*Fil > Projekter > Liste* viser de projekter, der er åbnet før, de nyeste først, som listen over filer, der er
redigeret før, gør (`Space` fastholder ét, `Delete` glemmer det). Et projekt åbnes igen, som du efterlod det: dets faner,
den viste, hver fils plads, træets bredde og dets åbne grene. De fem sidst åbnede projekter står også sidst i selve
menuen *Projekter*, nummereret `1` til `5`.
