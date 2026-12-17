# Git

Git-pluginnet bringer git til Navigator: hver fils status og grenen i panelerne samt PyCharms git-værktøjer --
historikken for et repository med dets grene, et vindue til at klargøre og committe ændringer og boksen med grene. Det
arbejder på det repository, det aktive panel står i, og kører selv kommandoen `git`, så det kræver kun, at git er
installeret.

| Kommando | Tast | Hvad den åbner |
|---|---|---|
| `Værktøjer > Plugins > Git > Log` | `Ctrl+Shift+G` | [Loggen](#loggen) |
| `Værktøjer > Plugins > Git > Commit...` | `Alt+Shift+G` | [Commit-vinduet](#commit-vinduet) |
| `Værktøjer > Plugins > Git > Grene...` | `Ctrl+Shift+B` | [Grene](#grene) |

En tast, som et andet plugin eller dine egne tastebindinger allerede bruger, forbliver fri; `Valg > Konfiguration >
Tastebindinger` viser vinduernes taster under *Git-log* og *Git-commit*. Uden for et repository er kommandoerne grå, og
menuen fortæller hvorfor. En fils højrekliksmenu i et panel (under *Plugins*) har *Git: historik for denne fil*, som
åbner loggen for netop den fil.

## Loggen

Grenene står til venstre: *Alle grene*, den der er tjekket ud (*HEAD*), de lokale, de fjerne opdelt efter remote, og
tags. `Enter` på en af dem viser dens historik.

Commits står til højre, nyeste først, hver med commit-grafen, de grene og tags der peger på den, dens emne, forfatter,
dato og korte hash. Det du skriver, havner i linjen *Filter* over dem, som beholder de commits, hvis emne, forfatter
eller hash indeholder hvert skrevet ord. Loggen læser så mange commits, som `Valg > Indstillinger > Git` angiver (1000
fra start).

Under commits vises den under markøren (dens hash, forfatter, dato og hele besked) og de filer, den ændrede. `Enter`
eller `F3` på en fil viser den side om side med dens version før committet.

| Tast | Hvad den gør |
|---|---|
| `Tab`, `Shift+Tab` | Skift mellem grenene, commits og filerne |
| `Enter` | På en gren: vis dens historik; på et commit: gå til dets filer; på en fil: vis dens ændringer |
| `F3` | Filen under markøren ved siden af dens version før committet |
| `Ctrl+A` | Alle grenes historik |
| `Ctrl+R` | Læs repositoriet igen |
| `Esc` | Luk vinduet |

## Commit-vinduet

Ændringerne i arbejdstræet under *Konflikter*, *Klargjort*, *Ændringer* og *Ikke sporet*, hver fil med det bogstav,
panelerne giver den: `M` ændret, `A` tilføjet, `D` slettet, `R` omdøbt, `?` ikke sporet, `U` i konflikt. En fil, der
er ændret både i det klargjorte og efter det, står der to gange.

| Tast | Hvad den gør |
|---|---|
| `Space`, `Ins` | Klargør filen under markøren, eller fjern den fra klargøringen, hvis den er klargjort; på en gruppes overskrift hele gruppen. At klargøre en fil i konflikt markerer den som løst |
| `Gray +`, `Gray -` | Klargør alle ændringer, fjern alt fra klargøringen |
| `Enter`, `F3` | Filen ved siden af dens anden version: en klargjort fil ved siden af HEADs, de andre ved siden af det klargjorte |
| `F4` | Redigér filen |
| `Ctrl+Enter` | Commit |
| `Ctrl+R` | Læs arbejdstræet igen |

Skriv beskeden i linjen *Besked*, eller hele beskeden i Navigators editor med *Besked*: gem den der, og vinduet tager
den tilbage. Sæt hak i *Ret forrige* for at ændre det seneste commit i stedet for at lave et nyt; en tom besked udfyldes
så med det seneste commits. *Commit* er grå, indtil noget er klargjort, og der er en besked. *Fortryd* tager efter en
bekræftelse ændringerne i filen under markøren tilbage (eller i en hel gruppe, på dens overskrift); filer, som git ikke
sporer, lades i fred.

Vinduet læser arbejdstræet igen, hver gang Navigator gemmer en fil eller er færdig med at kopiere, flytte eller slette.

Andre plugins kan tilføje måder at skrive beskeden på i vinduets menu *Git-værktøjer*: assistent-pluginnets *Foreslå
besked (Assistent)* skriver en ud fra det klargjorte.

## Grene

En boks med grenene: den, der er tjekket ud, er dens titel, derefter *Ny gren*, *Tjek tag eller revision ud*, de lokale
grene og de fjerne. Når du vælger en gren, åbnes det, der kan gøres med den:

- *Tjek ud* skifter til den. En fjern gren tjekkes ud som en ny lokal gren, der følger den.
- *Ny gren herfra* laver en gren, der starter der, og tjekker den ud.
- *Flet ind i nuværende* fletter den ind i den gren, der er tjekket ud. Når fletningen stopper ved konflikter, siger en
  boks det: løs dem, klargør filerne i Commit-vinduet, og commit.
- *Omdøb* omdøber en lokal gren.
- *Slet* sletter en lokal gren efter en bekræftelse. En gren, hvis commits ikke findes på nogen anden gren, slettes
  først efter et ekstra spørgsmål.

Når git nægter (fx ændringer i arbejdstræet, som en checkout ville overskrive), vises dens egen besked. Efter hver
ændring læser panelerne og pluginnets åbne vinduer repositoriet igen.

## Status i panelerne

I et git-arbejdstræ ender hver fil og mappe, et panel viser, med et bogstav i farverne fra *VCS*-punkterne i
`Valg > Farver`:

| Bogstav | Betydning |
|---|---|
| `M` | Ændret |
| `A` | Tilføjet (klargjort) |
| `D` | Slettet |
| `R` | Omdøbt eller kopieret |
| `?` | Ikke sporet |
| `!` | Ignoreret |
| `U` | Ikke flettet: en konflikt, der skal løses |

En mappe får det stærkeste bogstav blandt det, der er ændret under den (`U`, så `M`, `D`, `R`, `A`, `?`); en ignoreret
fil siger intet om sin mappe. Panelets titel nævner grenen og hvor langt den er foran og bagud i forhold til sin
upstream (`main ↑2↓1`; et frakoblet HEAD viser sit commit), og titlens værktøjstip siger det samme med ord. Grenen viger,
før stien ville blive skåret for kort til at kunne læses.

Git læses efter hver visning af en mappe, på pluginnets egen tråd, så en langsom `git status` aldrig holder et panel
tilbage. Med *Opdatér paneler automatisk* slået til (`Valg > Filhåndtering > Opsætning`) ses en `git add` eller
`git commit` foretaget uden for Navigator med det samme. Kun den lokale disk læses, aldrig et arkiv eller en
*Søg:*-liste.

## Indstillinger

`Valg > Indstillinger > Git`:

| Indstilling | Hvad den gør |
|---|---|
| *Commits læst ad gangen* | Hvor mange commits loggen læser |
| *Tegn commit-grafen* | Grafen ved siden af emnerne |
| *Åbn loggen med alle grene* | Loggen starter med alle grenes historik, ellers med den gren, der er tjekket ud |
| *Git-status* | Hver fils bogstav og grenen i panelerne ([Status i panelerne](#status-i-panelerne)) |
