# Innstillinger

*Alternativer > Innstillinger* samler alle innstillinger på femten sider. `Ctrl+PgUp` og `Ctrl+PgDn` bytter side;
valgene under *Alternativer > Konfigurasjon* og *Alternativer > Filbehandler* åpner dialogboksen på sin egen side.
Hvis du lar musen hvile på et valg, vises hva det gjør.

*OK* tar endringene i bruk med en gang og skriver dem til `navigator.ini`. *Avbryt* forkaster dem.

![Innstillinger-boksen på siden Bekreftelser, med sidenes faner langs toppen](shots/settings.svg)

## System

![Innstillinger-boksen på siden System: valgene, den midlertidige mappen, hva som skjer ved en uventet feil, frysingsrapporten og root-tilgang](shots/settings-system.svg)

- *Intern redigerer* og *Intern visning*: `F4` og `F3` bruker Navigators egen redigerer og visning. Slått av kjører
  de programmet som er oppgitt i `$EDITOR` og `$PAGER`.
- *Bruk systemets utklippstavle*: kopier til og lim inn fra skrivebordets utklippstavle. Slått av har Navigator en
  egen utklippstavle.
- *Vis skjulte filer*: et nytt panel viser skjulte filer. `Ctrl+H` bytter for ett panel.
- *Synkroniser etter kopiering*: hver kopierte fil skrives ut til disken før den regnes som ferdig.
- *Bruk intern terminal*: `Ctrl+O` viser konsollen inne i Navigator. Slått av overlates hele terminalen til
  skallet.
- *Kommandovinduer zoomet* og *Kommandovinduer modale*: hvordan et vindu for en kommando som kjøres, åpnes.
- *Midlertidig mappe*: hvor midlertidige filer havner. Tom betyr `$TMPDIR`.
- *Uventede feil*: en uventet feil viser enten en melding med detaljene, eller avslutter Navigator og skriver dem
  ut.
- *Rapporter frysing etter*: hvor mange sekunder Navigator kan slutte å svare før årsaken skrives til
  `errors.log`.
- *Root-tilgang*: hvordan et trinn som ble nektet tilgang, kan gjøres om igjen som root: gjennom `sudo`, gjennom
  `pkexec`, eller aldri.
- *Hold root åpen*: hvor mange minutter root-tilgangen forblir åpen etter siste bruk. Se
  [Arbeid som root](as-root.md).

## Oppstart

![Innstillinger-boksen på siden Oppstart: valgene for oppstart og avslutning](shots/settings-startup.svg)

- *Kjør brukermenyen automatisk*: brukermenyen (`F2`) åpnes når Navigator starter.
- *Tøm historikk*: historikkoppføringer som ikke er festet, fjernes ved hver start.
- *Avslutt etter en inaktiv time*: Navigator avsluttes etter en time uten tastetrykk eller klikk.
- *Lagre skrivebordet automatisk*: vinduene lagres når du avslutter og settes tilbake ved neste start.
- *Behold mappe*: det aktive panelet beholder mappen sin etter en kommando, og i et gjenopprettet skrivebord.

## Grensesnitt

![Innstillinger-boksen på siden Grensesnitt: skjermens valg, historikkstørrelse og tipsforsinkelse, og språk, farger, glyfer, merker, retning, faner og vinduslinje](shots/settings-interface.svg)

- *Klokke*, *Skjul menylinje*, *Skjul statuslinje*: klokken på menylinjen, selve menylinjen til du trykker `F10`,
  og tastelinjen på nederste linje.
- *ESC for brukerskjerm*: `Esc` på en tom kommandolinje viser konsollen til neste tastetrykk.
- *Skjul kommandolinje* og *Skjul kommandolinje automatisk*: skjul kommandolinjen alltid, eller mens den er tom.
- *Blokkmarkør ved innsetting*: en blokkmarkør på kommandolinjen.
- *Lagre redigeringsposisjon* og *Lagre visningsposisjon*: en fil åpnes på nytt i det vinduet, og på det stedet,
  den ble forlatt.
- *Lagre redigeringshistorikk*, *Lagre visningshistorikk*, *Lagre mapper*: ta vare på listene som `Alt+PgUp`,
  `Alt+PgDn` og `Alt+Backspace` viser.
- *Historikk*: hvor mange oppføringer hver historikkliste beholder.
- *Tipsforsinkelse (ms)*: hvor lenge musen må hvile før et tips vises; 0 for ingen.
- *Språk*: språket for tekster og meldinger.
- *Farger*: hvor mange farger som sendes til terminalen.
- *Glyfer*: hvilke tegn terminalens skrift antas å ha: vanlig ASCII, Unicode, eller en Nerd Fonts ikoner.
- *Demp bak dialoger*: det som ligger bak en dialogboks, males svakt.
- *Merker*: hvordan avmerkingsbokser og alternativknapper tegnes.
- *Tekstretning*: fra venstre til høyre, fra høyre til venstre, eller slik språket leses.
- *Faner*: hvor denne boksen viser fanene sine.
- *Vinduslinje*: om de åpne vinduene listes på menylinjen, med nummer eller med titler.

## Bekreftelser

Hver avmerkingsboks gjør at Navigator spør før handlingen: sletting av én fil, sletting av flere, sletting av en
mappe som ikke er tom, sletting av skrivebeskyttede filer, opprettelse av en mappe som en kopiering oppgir,
dra-og-slipp, avslutning, lagring i redigereren, sletting av et bokmerke, og lukking av et kommandovindu der
kommandoen fortsatt kjører.

## Skjermsparere

![Innstillinger-boksen på siden Skjermsparere: de valgte og tilgjengelige skjermsparerne, og tiden før en starter](shots/settings-savers.svg)

En skjermsparer tar over skjermen etter en tid uten tastetrykk eller klikk.

- *Valgte* skjermsparere avløser hverandre. *Legg til* flytter en inn fra *Tilgjengelige*, og *Fjern* tar den ut.
- *Tid* er hvor lenge det ventes, eller *Aldri*.
- *Bruk musen til skjermsparer*: hvis du flytter pekeren til øvre høyre hjørne, starter en skjermsparer med en
  gang; mens den står i nedre høyre hjørne, starter ingen.

## Land

![Innstillinger-boksen på siden Land: datoformat, tid, ukens første dag, kalenderen og et eksempel](shots/settings-country.svg)

- *Datoformat*: rekkefølgen datoer skrives i, eller *Tilpasset* med formatet skrevet ut på linjen *Tilpasset
  format*.
- *Tid*: en 12-timers eller en 24-timers klokke.
- *Uken begynner*: ukens første dag i kalendere.
- *Kalendersystem* og *Kalendervisning*: hvilken kalender Kalender-vinduet viser, og om den står ved siden av den
  gregorianske.

*Eksempel* viser en dato og et klokkeslett skrevet slik du har valgt.

## Redigering/visning

![Innstillinger-boksen på siden Redigering/visning: redigererens valg, visningens, margene, tabulatorstørrelse, linjedeler og reservekoding](shots/settings-editor-viewer.svg)

Hva et nytt redigerings- eller visningsvindu starter med. Det meste av redigererens valg kan byttes for ett vindu
fra menyen *Alternativer*.

Valg for redigereren:

- *Lag sikkerhetskopier*: lagring med `F2` beholder den gamle filen som `NAME.bak`.
- *Backsp. rykker ut*: `Backspace` i innledende blanke går tilbake til innrykket til en linje ovenfor.
- *Autoparenteser*: når du skriver `(`, `{` eller `[`, skrives også parentesen som hører til.
- *Autoinnrykk*: `Enter` rykker inn den nye linjen som linjen ovenfor.
- *Autolinjebryting* og *Juster ved linjebryting*: en linje som skrives forbi høyre marg, brytes, og linjen som
  blir igjen, utvides til margen.
- *Loddrette blokker*: blokker merkes som kolonner.
- *Optimal utfylling*: blanke som når et tabulatorstopp, skrives som en tabulator.
- *Fremhev linje* og *Fremhev kolonne*: markørens linje og kolonne fremheves.
- *Varige blokker*: blokken forblir merket når markøren flyttes. *Overskriv blokker*, med det slått av: å skrive
  og lime inn erstatter blokken.
- *Lås fil*: redigereren holder en lås på filen sin som andre programmer kan se.
- *Tab-tast setter inn tab*: `Tab` setter inn et tabulatortegn, ikke mellomrom.
- *Linjenumre*: linjene nummereres nedover til venstre.
- *Språkserver*: en ny redigerer åpner teksten sin hos [språkserveren](editor.md#språkservere) som `lsp.ini`
  oppgir for den. Av som standard, siden det starter et program.
- *Valglinjer*: den nederste rammen viser vinduets valg, og et klikk bytter ett av dem.

Valg for visningen: *Hexmodus* åpner filer i hex, *Bryt linjer* bryter lange linjer, og *Valglinjer* er som
redigererens.

- *Venstre marg*, *Høyre marg*, *Avsnitt*: margene for [avsnittsformatering](editor.md#marger).
- *Tabulatorstørrelse*: bredden på en tabulator.
- *Linjedeler (redigering)*: linjeavslutningen en ny fil får.
- *Reservekoding*: hva redigereren leser en fil som når den ikke er UTF-8.

## Visningstyper

![Innstillinger-boksen på siden Visningstyper: hver filtype F3 viser spesielt, med en boks for å slå den på og filmaskene sine](shots/settings-viewer-types.svg)

Hvilke filer `F3` viser som noe annet enn teksten sin: Markdown, reStructuredText og HTML som en side, PDF som
teksten sin, bilder som bilder, CSV og TSV som en tabell, og strukturerte filer (JSON, YAML, TOML, XML) som et
tre. Hver har en boks for å slå den på og en linje med [filmasker](panels.md#filmasker) som sier hvilke filer den
gjelder for. *SQLite-databaser* er masken for filer som skal åpnes som en database.

## Filpaneler

![Innstillinger-boksen på siden Filpaneler: panelenes oppførsel og visningsvalg, høyre knapp og husking av mappeinnstillinger](shots/settings-file-manager.svg)

Oppførsel:

- *Bytt mappe automatisk*: panelet følger markøren i treet ved siden av.
- *Dra-og-slipp fra kolonner*: filer kan dras ut av et panel med musen.
- *Pip etter kopiering*: terminalens bjelle ringer når en kopiering er ferdig.
- *ENTER åpner arkiv*: `Enter` på et arkiv går inn i det som i en mappe.
- *ENTER monterer diskavbilder*: `Enter` på en `.iso`- eller `.img`-fil monterer den og åpner den.
- *MELLOMROM veksler merking*, *DEL sletter fil(er)*, *BS - til overordnet mappe*: disse tastene virker på
  panelet mens kommandolinjen er tom.
- *Bruk ←/→-taster*: piltastene, `Home` og `End` redigerer en kommandolinje som har tekst. Slått av gjør de det
  med `Shift`.
- *Oppdater paneler automatisk*: et panel leser mappen sin på nytt når den endres på disken.
- *F8 flytter til papirkurven*: `F8` flytter filer til Papirkurven i stedet for å slette dem.
- *Andre filer til skrivebordet*: `Enter` på en fil uten program satt for den åpner den i skrivebordets program.
- *Til siste markørposisjon*: når du kommer tilbake til en mappe, står markøren der den ble forlatt.
- *Millerkolonnebredde*: bredden på en kolonne i Miller-visningen.

Visning:

- *Kolonnetitler*: en overskriftsrad over kolonnene.
- *Info-skillelinje*: en linje over summene under listen.
- *Merketegn* og *Tegn*: en merket fil markeres med et tegn, og hvilket tegn.
- *Linje med lenkemål*: en linje under panelet viser hvor en symbolsk lenke peker.
- *Valgflagg*: den nederste rammen viser panelets valg, og et klikk bytter ett av dem.
- *Git-status*: i et git-arbeidstre, hver fils status, og grenen i tittelen.

*Høyre knapp* velger hva høyre museknapp gjør i et panel: åpne hurtigmenyen, eller merke filer.
*Husk mappeinnstillinger* velger hvilke mapper som beholder sin egen sorteringsrekkefølge, visning, kolonner og
filmaske.

## Infopanel

![Innstillinger-boksen på siden Infopanel: linjene informasjonspanelet viser, alle avmerket](shots/settings-drive-info.svg)

Hvilke linjer informasjonspanelet (`Ctrl+L`) viser: mappens navn, summene for den, filen under markøren,
mediedetaljer, volumets størrelse, ledige plass og navn, maskinens minne og mappens informasjonsfil.

## Panelstandard

![Innstillinger-boksen på siden Panelstandard: sorteringsrekkefølgen, linjene under listen, venstre panel og paneltypen](shots/settings-panel-defaults.svg)

Hvordan panelene i en ny filbehandler starter.

- *Sorter etter...* og *Omvendt rekkefølge*: rekkefølgen filene listes i.
- *Mappestørrelse*: hver mappes størrelse telles og vises.
- *Gjeldende fil*, *Merkede filer*, *Summer*, *Ledig plass*: linjene under listen.
- *Farg filer*: filer farges etter type.
- *Kjørbare først* og *Arkiver først*: disse filene listes før de andre.
- *Venstre panel i ny Manager blir*: et filpanel, infopanelet, et tre, eller ingenting.
- *Paneltype*: enkel, detaljert eller listevisning.

## Kolonner

![Innstillinger-boksen på siden Kolonner: kolonnene for disken, for et filsøk og for et arkiv](shots/settings-column-defaults.svg)

Hvilke kolonner et panel viser i den detaljerte visningen, satt opp for tre slags lister. `Alt+K` endrer dem for
ett panel; se [Kolonneoppsett](panels.md#kolonneoppsett).

- *Disk*: en mappe på disken eller en tjener. Kolonnene er *Størrelse*, *Attributter*, *Lenker* (hvor mange navn
  filen har), *Eier* og *Dato*.
- *Filsøk*: listen som [Finn fil](panels.md#finn-fil) fyller et panel med. De samme kolonnene.
- *Arkiver*: inne i et arkiv. *Original størr.*, *Pakket*, *Forhold* (hvor mye den ble pakket), *Attributter*,
  *Eier* og *Dato*.

## Farging

![Innstillinger-boksen på siden Farging: filmaskene til de fem gruppene panelene farger](shots/settings-highlight-groups.svg)

[Filmaskene](panels.md#filmasker) til de fem gruppene som panelene farger: *Bilder*, *Lyd og video*,
*Dokumenter*, *Kildekode* og *Midlertidige filer*. En fil som passer til en gruppes maske, listes i den gruppens
farge så lenge *Farg filer* er avmerket for panelet. Selve fargene hører til temaet, og endres under
*Alternativer > Farger* ([Farger](customizing.md#farger)).

Disse gruppene farger navn i panelene; hvilke farger teksten inne i en fil får i visningen og redigereren, er satt
i `highlight.ini` ([Syntaksfarging](editor.md#syntaksfremheving)).

## Kommunikasjon

![Innstillinger-boksen på siden Kommunikasjon: tidsinnstillingene for koblinger, hentede filer, skrivebordsintegrasjon, ssh-valg og varsler](shots/settings-remote.svg)

- *Keep-alive hvert*: hvor ofte en melding sendes for å holde en kobling til en tjener åpen.
- *Tilkobling venter*: hvor lenge det ventes på at en tjener svarer.
- *Lukk en inaktiv tilkobling*: hvor lenge en ubrukt tilkobling forblir åpen.
- *Se etter endringer hvert*: hvor ofte en tjeners mappe sjekkes for endringer.
- *En hentet fil et program endret går tilbake*: om en slik fil lastes opp igjen: etter spørsmål, alltid, eller
  aldri.
- *Skrivebordsintegrasjon*: hvilket skrivebords tjenester som brukes for volumer, koblinger og åpning av filer.
- *ssh-valg for eksternt skall*: ord som legges til `ssh`-kommandoen i hvert eksterne skall.
- *Varsle når en lang handling slutter uovervåket*: hvordan skrivebordet får beskjed om at en lang handling er
  ferdig mens terminalen lå i bakgrunnen.

## Verktøy

![Innstillinger-boksen på siden Verktøy: ages identitetsfiler, og hvor ofte prosesslisten, tjenestene og systemmonitoren leser](shots/settings-tools.svg)

- *Age-identitetsfiler*: nøkkelfilene `age` dekrypterer med.
- *Prosesslisten leser hvert*, *Tjenester leser hvert*, *Systemmonitoren leser hvert*: hvor ofte disse vinduene
  oppdateres.
- *Tjenestebehandler*: hvilken tjenestebehandler Tjenester-vinduet snakker med.
- *Journallinjer F3 viser først*: hvor mye av en tjenestes logg `F3` åpner på.
