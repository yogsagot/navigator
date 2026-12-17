# Git

Git-utvidelsen bringer git til Navigator: hver fils status og grenen i panelene, og PyCharms git-verktøy --
historikken til et repository med grenene, et vindu for å klargjøre og committe endringer, og boksen med grener. Den
arbeider på repositoryet det aktive panelet står i, og kjører selv kommandoen `git`, så den trenger bare at git er
installert.

| Kommando | Tast | Hva den åpner |
|---|---|---|
| `Verktøy > Utvidelser > Git > Logg` | `Ctrl+Shift+G` | [Loggen](#loggen) |
| `Verktøy > Utvidelser > Git > Commit...` | `Alt+Shift+G` | [Commit-vinduet](#commit-vinduet) |
| `Verktøy > Utvidelser > Git > Grener...` | `Ctrl+Shift+B` | [Grener](#grener) |

En tast som en annen utvidelse eller dine egne tastebindinger allerede bruker, blir stående fri;
`Alternativer > Konfigurasjon > Tastebindinger` viser vinduenes taster under *Git-logg* og *Git-commit*. Utenfor et
repository er kommandoene grå, og menyen sier hvorfor. Høyreklikkmenyen til en fil i et panel (under *Utvidelser*) har
*Git: historikk for denne filen*, som åpner loggen for bare den filen.

## Loggen

Grenene står til venstre: *Alle grener*, den som er sjekket ut (*HEAD*), de lokale, de eksterne gruppert etter remote,
og taggene. `Enter` på en av dem viser historikken dens.

Committene står til høyre, nyeste først, hver med commit-grafen, grenene og taggene som peker på den, emnet, forfatteren,
datoen og den korte hashen. Det du skriver, havner i linjen *Filter* over dem, som beholder de committene der emnet,
forfatteren eller hashen inneholder hvert ord som er skrevet. Loggen leser så mange commits som
`Alternativer > Innstillinger > Git` sier (1000 i starten).

Under committene vises den under markøren (hash, forfatter, dato og hele meldingen) og filene den endret. `Enter` eller
`F3` på en fil viser den side om side med versjonen før committen.

| Tast | Hva den gjør |
|---|---|
| `Tab`, `Shift+Tab` | Flytt mellom grenene, committene og filene |
| `Enter` | På en gren: vis historikken; på en commit: gå til filene; på en fil: vis endringene |
| `F3` | Filen under markøren ved siden av versjonen før committen |
| `Ctrl+A` | Historikken til alle grener |
| `Ctrl+R` | Les repositoryet på nytt |
| `Esc` | Lukk vinduet |

## Commit-vinduet

Endringene i arbeidstreet under *Konflikter*, *Klargjort*, *Endringer* og *Ikke sporet*, hver fil med bokstaven
panelene gir den: `M` endret, `A` lagt til, `D` slettet, `R` omdøpt, `?` ikke sporet, `U` i konflikt. En fil som er
endret både i det klargjorte og etter det, står oppført to ganger.

| Tast | Hva den gjør |
|---|---|
| `Space`, `Ins` | Klargjør filen under markøren, eller fjern den fra klargjøringen hvis den er klargjort; på en gruppes overskrift hele gruppen. Å klargjøre en fil i konflikt markerer den som løst |
| `Gray +`, `Gray -` | Klargjør alle endringer, fjern alt fra klargjøringen |
| `Enter`, `F3` | Filen ved siden av den andre versjonen: en klargjort fil ved siden av HEADs, de andre ved siden av det klargjorte |
| `F4` | Rediger filen |
| `Ctrl+Enter` | Commit |
| `Ctrl+R` | Les arbeidstreet på nytt |

Skriv meldingen i linjen *Melding*, eller hele meldingen i Navigators redigerer med *Melding*: lagre den der, så
tar vinduet den tilbake. Kryss av for *Endre forrige* for å endre den siste committen i stedet for å lage en ny; en tom
melding fylles da med den siste committens. *Commit* er grå til noe er klargjort og det finnes en melding. *Angre* tar
etter å ha spurt tilbake endringene i filen under markøren (eller i en hel gruppe, på overskriften dens); filer git ikke
sporer, blir latt i fred.

Vinduet leser arbeidstreet på nytt hver gang Navigator lagrer en fil eller blir ferdig med å kopiere, flytte eller slette.

Andre utvidelser kan legge til måter å skrive meldingen på i vinduets *Git*-meny: assistent-utvidelsens *Foreslå melding
(Assistent)* skriver en ut fra det som er klargjort.

## Grener

En boks med grenene: den som er sjekket ut, er tittelen, deretter *Ny gren*, *Sjekk ut tagg eller revisjon*, de lokale
grenene og de eksterne. Når du velger en gren, åpnes det som kan gjøres med den:

- *Sjekk ut* bytter til den. En ekstern gren sjekkes ut som en ny lokal gren som følger den.
- *Ny gren herfra* lager en gren som starter der, og sjekker den ut.
- *Flett inn i gjeldende* fletter den inn i grenen som er sjekket ut. Når flettingen stopper på konflikter, sier en boks
  fra: løs dem, klargjør filene i Commit-vinduet og commit.
- *Gi nytt navn* gir en lokal gren nytt navn.
- *Slett* sletter en lokal gren etter å ha spurt. En gren med commits som ikke finnes på noen annen gren, slettes først
  etter et nytt spørsmål.

Når git nekter (for eksempel endringer i arbeidstreet som en utsjekking ville overskrive), vises gits egen melding.
Etter hver endring leser panelene og utvidelsens åpne vinduer repositoryet på nytt.

## Status i panelene

I et git-arbeidstre ender hver fil og mappe et panel viser, med en bokstav, i fargene til *VCS*-oppføringene i
`Alternativer > Farger`:

| Bokstav | Betydning |
|---|---|
| `M` | Endret |
| `A` | Lagt til (klargjort) |
| `D` | Slettet |
| `R` | Omdøpt eller kopiert |
| `?` | Ikke sporet |
| `!` | Ignorert |
| `U` | Ikke flettet: en konflikt som må løses |

En mappe får den sterkeste bokstaven blant det som er endret under den (`U`, så `M`, `D`, `R`, `A`, `?`); en ignorert
fil sier ingenting om mappen sin. Panelets tittel nevner grenen og hvor langt den ligger foran og bak sin upstream
(`main ↑2↓1`; et frakoblet HEAD viser sin commit), og tittelens verktøytips sier det samme med ord. Grenen viker før
stien ville bli kuttet for kort til å kunne leses.

Git leses etter hver opplisting, på utvidelsens egen tråd, så en treg `git status` aldri holder et panel igjen. Med
*Oppdater paneler automatisk* slått på (`Alternativer > Filbehandler > Oppsett`) ses en `git add` eller `git commit` gjort
utenfor Navigator med en gang. Bare den lokale disken leses, aldri et arkiv eller en *Søk:*-liste.

## Innstillinger

`Alternativer > Innstillinger > Git`:

| Innstilling | Hva den gjør |
|---|---|
| *Commits lest om gangen* | Hvor mange commits loggen leser |
| *Tegn commit-grafen* | Grafen ved siden av emnene |
| *Åpne loggen med alle grener* | Loggen starter med historikken til alle grener, ellers med grenen som er sjekket ut |
| *Git-status* | Hver fils bokstav og grenen i panelene ([Status i panelene](#status-i-panelene)) |
