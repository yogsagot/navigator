# Indstillinger

*Valg > Indstillinger* rummer alle indstillinger på femten sider. `Ctrl+PgUp` og `Ctrl+PgDn` skifter side. Punkterne under *Valg > Konfiguration* og *Valg > Filhåndtering* åbner dialogboksen på deres egen side. Hvis du lader musen hvile på en indstilling, vises, hvad den gør.

*OK* tager ændringerne i brug med det samme og skriver dem til `navigator.ini`. *Annuller* kasserer dem.

![Dialogboksen Indstillinger på siden Bekræftelser, sidernes faner langs toppen](shots/settings.svg)

## System

![Dialogboksen Indstillinger på siden System: indstillingerne, den midlertidige mappe, hvad der sker ved en uventet fejl, frysningsrapporten og root-adgang](shots/settings-system.svg)

- *Intern editor* og *Intern fremviser*: `F4` og `F3` bruger Navigators egen editor og fremviser. Slået fra kører de det program, der er angivet i `$EDITOR` og `$PAGER`.
- *Brug systemets udklipsholder*: kopiér til og indsæt fra skrivebordets udklipsholder. Slået fra har Navigator en udklipsholder for sig selv.
- *Vis skjulte filer*: et nyt panel viser skjulte filer. `Ctrl+H` skifter for ét panel.
- *Synkronisér efter kopiering*: hver kopieret fil skrives igennem til disken, før den tæller som færdig.
- *Brug intern terminal*: `Ctrl+O` viser konsollen inde i Navigator. Slået fra afleveres hele terminalen til skallen.
- *Kommandovinduer zoomet* og *Kommandovinduer modale*: hvordan en kommando, der køres i et vindue for sig, åbner.
- *Midlertidig mappe*: hvor midlertidige filer lægges. Tom betyder `$TMPDIR`.
- *Uventede fejl*: en uventet fejl viser enten en besked med detaljerne eller afslutter Navigator og udskriver dem.
- *Rapportér frysning efter*: hvor mange sekunder Navigator må stoppe med at svare, før årsagen skrives til `errors.log`.
- *Root-adgang*: hvordan et trin, der blev nægtet adgang, kan gøres igen som root: gennem `sudo`, gennem `pkexec` eller aldrig.
- *Hold root åben*: hvor mange minutter root-adgangen forbliver åben efter sidste brug. Se [Arbejde som root](as-root.md).

## Opstart

![Dialogboksen Indstillinger på siden Opstart: indstillingerne for opstart og afslutning](shots/settings-startup.svg)

- *Kør brugermenuen automatisk*: brugermenuen (`F2`) åbner, når Navigator starter.
- *Ryd historik*: historikposter, der ikke er fastgjort, fjernes ved hver start.
- *Afslut efter en inaktiv time*: Navigator afslutter efter en time uden tastetryk eller klik.
- *Gem skrivebordet automatisk*: vinduerne gemmes, når du afslutter, og sættes tilbage ved næste start.
- *Behold mappe*: det aktive panel beholder sin mappe efter en kommando og i et gendannet skrivebord.

## Brugerflade

![Dialogboksen Indstillinger på siden Brugerflade: skærmens indstillinger, historikkens størrelse og tipforsinkelsen samt sprog, farver, glyffer, mærker, retning, faner og vinduesliste](shots/settings-interface.svg)

- *Ur*, *Skjul menulinje*, *Skjul statuslinje*: uret på menulinjen, selve menulinjen indtil `F10` og tastelinjen på nederste linje.
- *ESC for brugerskærm*: `Esc` på en tom kommandolinje viser konsollen indtil næste tastetryk.
- *Skjul kommandolinje* og *Skjul kommandolinje automatisk*: skjul kommandolinjen altid eller kun, mens den er tom.
- *Blokmarkør ved indsætning*: en blokmarkør på kommandolinjen.
- *Gem editorens position* og *Gem fremviserens position*: en fil genåbnes i det vindue og på det sted, den blev forladt.
- *Gem redigeringshistorik*, *Gem visningshistorik*, *Gem mapper*: bevar de lister, som `Alt+PgUp`, `Alt+PgDn` og `Alt+Backspace` viser.
- *Historik*: hvor mange poster hver historikliste beholder.
- *Tipforsinkelse (ms)*: hvor længe musen skal hvile, før et tip vises; 0 for ingen.
- *Sprog*: sproget for tekster og beskeder.
- *Farver*: hvor mange farver der sendes til terminalen.
- *Glyffer*: hvilke tegn terminalens skrifttype antages at have: almindelig ASCII, Unicode eller en Nerd Fonts ikoner.
- *Dæmp bag dialoger*: det, der ligger bag en dialogboks, males svagt.
- *Mærker*: hvordan afkrydsningsfelter og radioknapper tegnes.
- *Tekstretning*: venstre mod højre, højre mod venstre eller som sproget læses.
- *Faner*: hvor denne dialogboks viser sine faner.
- *Vinduesliste*: om de åbne vinduer vises på menulinjen, med nummer eller med deres titler.

## Bekræftelser

Hvert afkrydsningsfelt får Navigator til at spørge før handlingen: sletning af én fil, sletning af flere, sletning af en mappe, der ikke er tom, sletning af skrivebeskyttede filer, oprettelse af en mappe, som en kopiering nævner, træk og slip, afslutning, gemning i editoren, sletning af et bogmærke og lukning af et kommandovindue, hvis kommando stadig kører.

## Pauseskærme

![Dialogboksen Indstillinger på siden Pauseskærme: de valgte og tilgængelige pauseskærme og tiden, før en starter](shots/settings-savers.svg)

En pauseskærm overtager skærmen efter et stykke tid uden tastetryk eller klik.

- *Valgte* pauseskærme afløser hinanden. *Tilføj* flytter en ind fra *Tilgængelige*, og *Fjern* tager en ud.
- *Tid* er, hvor længe der ventes, eller *Aldrig*.
- *Brug musen til pauseskærm*: når pegeren flyttes ind i øverste højre hjørne, starter en pauseskærm med det samme. Så længe den er i nederste højre hjørne, starter ingen.

## Land

![Dialogboksen Indstillinger på siden Land: datoformatet, tiden, ugens første dag, kalenderen og et eksempel](shots/settings-country.svg)

- *Datoformat*: den rækkefølge, datoer skrives i, eller *Tilpasset* med formatet skrevet ud på linjen *Tilpasset format*.
- *Tid*: et 12-timers eller et 24-timers ur.
- *Ugen starter*: ugens første dag i kalendere.
- *Kalendersystem* og *Kalendervisning*: hvilken kalender vinduet Kalender viser, og om den står ved siden af den gregorianske.

*Eksempel* viser en dato og et klokkeslæt skrevet som valgt.

## Editor/fremviser

![Dialogboksen Indstillinger på siden Editor/fremviser: editorens indstillinger, fremviserens, margenerne, tabulatorstørrelsen, linjedeleren og reservekodningen](shots/settings-editor-viewer.svg)

Hvad et nyt editor- eller fremviservindue starter med. De fleste af editorens kan skiftes for ét vindue fra dets menu *Valg*.

Editorens indstillinger:

- *Opret sikkerhedskopier*: ved gemning med `F2` beholdes den gamle fil som `NAVN.bak`.
- *Backsp. udrykker*: `Backspace` i de indledende blanktegn går tilbage til indrykningen på en linje ovenover.
- *Autoparenteser*: når du skriver `(`, `{` eller `[`, skrives også dens partner.
- *Autoindryk*: `Enter` indrykker den nye linje som linjen ovenover.
- *Autoombrydning* og *Ligestil ved ombrydning*: en linje, der skrives ud over den højre margen, ombrydes, og den linje, der er tilbage, udvides til margenen.
- *Lodrette blokke*: blokke markeres som kolonner.
- *Optimal udfyldning*: blanktegn, der når et tabulatorstop, skrives som en tabulator.
- *Fremhæv linje* og *Fremhæv kolonne*: markørens linje og kolonne fremhæves.
- *Vedvarende blokke*: blokken forbliver markeret, når markøren flyttes. *Overskriv blokke*, når dette er slået fra: indtastning og indsætning erstatter blokken.
- *Lås fil*: editoren holder en lås på sin fil, som andre programmer kan se.
- *Tab-tast indsætter tab*: `Tab` indsætter et tabulatortegn, ikke mellemrum.
- *Linjenumre*: linjerne nummereres nedad i venstre side.
- *Sprogserver*: en ny editor åbner sin tekst på den [sprogserver](editor.md#sprogservere), som `lsp.ini` angiver for den. Slået fra som standard, da det starter et program.
- *Indstillingslinje*: den nederste ramme viser vinduets indstillinger, og et klik skifter en.

Fremviserens indstillinger: *Hextilstand* åbner filer som hex, *Ombryd linjer* ombryder lange linjer, og *Indstillingslinje* er som editorens.

- *Venstre margen*, *Højre margen*, *Afsnit*: margenerne til [afsnitsformatering](editor.md#margener).
- *Tabulatorstørrelse*: tabulatorens bredde.
- *Linjedeler (editor)*: den linjeafslutning, en ny fil får.
- *Reservekodning*: hvad editoren læser en fil som, når den ikke er UTF-8.

## Fremvisertyper

![Dialogboksen Indstillinger på siden Fremvisertyper: hver slags fil, som F3 viser særligt, med et felt til at slå den til og dens filmasker](shots/settings-viewer-types.svg)

Hvilke filer `F3` viser som noget andet end deres tekst: Markdown, reStructuredText og HTML som en side, PDF som sin tekst, billeder som billeder, CSV og TSV som en tabel og strukturerede filer (JSON, YAML, TOML, XML) som et træ. Hver har et felt til at slå den til og en linje med [filmasker](panels.md#filmasker), der siger, hvilke filer den gælder for. *SQLite-databaser* er masken for filer, der skal åbnes som en database.

## Filpaneler

![Dialogboksen Indstillinger på siden Filpaneler: panelernes adfærd og visning, højre knap og hukommelse for mappeindstillinger](shots/settings-file-manager.svg)

Adfærd:

- *Skift mappe automatisk*: panelet følger markøren i træet ved siden af.
- *Træk-og-slip fra kolonner*: filer kan trækkes ud af et panel med musen.
- *Bip efter kopiering*: terminalens klokke ringer, når en kopiering slutter.
- *ENTER åbner arkiv*: `Enter` på et arkiv går ind i det som en mappe.
- *ENTER monterer diskaftryk*: `Enter` på en `.iso`- eller `.img`-fil monterer den og åbner den.
- *MELLEMRUM skifter markering*, *DEL sletter fil(er)*, *BS - til overordnet mappe*: disse taster virker på panelet, mens kommandolinjen er tom.
- *Brug ←/→-taster*: piletasterne, `Home` og `End` redigerer en kommandolinje med tekst. Slået fra gør de det med `Shift`.
- *Opdatér paneler automatisk*: et panel læser sin mappe igen, når den ændres på disken.
- *F8 flytter til papirkurven*: `F8` flytter filer til papirkurven i stedet for at slette dem.
- *Andre filer til skrivebordet*: `Enter` på en fil uden angivet program åbner den i skrivebordets program.
- *Til sidste markørposition*: når du vender tilbage til en mappe, står markøren, hvor den blev forladt.
- *Millerkolonnebredde*: bredden af en kolonne i Miller-visningen.

Visning:

- *Kolonnetitler*: en overskriftsrække over kolonnerne.
- *Info-skillelinje*: en linje over summerne under oversigten.
- *Markeringstegn* og *Tegn*: en markeret fil mærkes med et tegn, og hvilket tegn.
- *Linje med linkmål*: en linje under panelet viser, hvad et symbolsk link peger på.
- *Indstillingsflag*: den nederste ramme viser panelets indstillinger, og et klik skifter en.
- *Git-status*: i et git-arbejdstræ vises hver fils status og grenen i titlen.

*Højre knap* vælger, hvad den højre museknap gør i et panel: åbne genvejsmenuen eller markere filer. *Husk mappeindstillinger* vælger, hvilke mapper der beholder deres egen sorteringsrækkefølge, visning, kolonner og filmaske.

## Infopanel

![Dialogboksen Indstillinger på siden Infopanel: de linjer, informationspanelet viser, alle afkrydsede](shots/settings-drive-info.svg)

Hvilke linjer informationspanelet (`Ctrl+L`) viser: mappens navn, dens summer, filen under markøren, mediedetaljer, drevets størrelse, ledige plads og navn, maskinens hukommelse og mappens informationsfil.

## Panelstandard

![Dialogboksen Indstillinger på siden Panelstandard: sorteringsrækkefølgen, linjerne under oversigten, det venstre panel og paneltypen](shots/settings-panel-defaults.svg)

Hvordan panelerne i en ny filhåndtering starter.

- *Sortering* og *Omvendt rækkefølge*: den rækkefølge, filerne vises i.
- *Mappestørrelse*: hver mappes størrelse tælles og vises.
- *Aktuel fil*, *Markerede filer*, *Summer*, *Ledig plads*: linjerne under oversigten.
- *Farv filer*: filer farves efter deres type.
- *Kørbare først* og *Arkiver først*: disse filer vises før de andre.
- *Venstre panel i ny Manager bliver*: et filpanel, informationspanelet, et træ eller intet.
- *Paneltype*: den enkle, den detaljerede eller listevisningen.

## Kolonner

![Dialogboksen Indstillinger på siden Kolonner: kolonnerne for disken, for en filsøgning og for et arkiv](shots/settings-column-defaults.svg)

Hvilke kolonner et panel viser i sin detaljerede visning, fastsat særskilt for tre slags oversigter. `Alt+K` ændrer dem for ét panel; se [Kolonneopsætning](panels.md#opsætning-af-kolonner).

- *Disk*: en mappe på disken eller en server. Kolonnerne er *Størrelse*, *Attributter*, *Links* (hvor mange navne filen har), *Ejer* og *Dato*.
- *Filsøgning*: den oversigt, [Find fil](panels.md#søg-efter-filer) fylder et panel med. De samme kolonner.
- *Arkiver*: inde i et arkiv. *Original størr.*, *Pakket*, *Forhold* (hvor meget den blev pakket), *Attributter*, *Ejer* og *Dato*.

## Farvning

![Dialogboksen Indstillinger på siden Farvning: filmaskerne for de fem grupper, panelerne farver](shots/settings-highlight-groups.svg)

[Filmaskerne](panels.md#filmasker) for de fem grupper, som panelerne farver: *Billeder*, *Lyd og video*, *Dokumenter*, *Kildekode* og *Midlertidige filer*. En fil, der passer til en gruppes maske, vises i gruppens farve, så længe *Farv filer* er afkrydset for panelet. Selve farverne hører til temaet og ændres under *Valg > Farver* ([Farver](customizing.md#farver)).

Disse grupper farver navne i panelerne. Hvilke farver teksten inde i en fil får i fremviseren og editoren, angives i `highlight.ini` ([Syntaksfremhævning](editor.md#syntaksfremhævning)).

## Kommunikation

![Dialogboksen Indstillinger på siden Kommunikation: forbindelsernes tider, hentede filer, skrivebordsintegration, ssh-indstillinger og beskeder](shots/settings-remote.svg)

- *Keep-alive hvert*: hvor ofte der sendes en besked for at holde en forbindelse til en server åben.
- *Forbindelse venter*: hvor længe der ventes på, at en server svarer.
- *Luk en inaktiv forbindelse*: hvor længe en ubrugt forbindelse forbliver åben.
- *Søg efter ændringer hvert*: hvor ofte en servers mappe tjekkes for ændringer.
- *En hentet fil et program ændrede går tilbage*: om en sådan fil sendes op igen: efter spørgsmål, altid eller aldrig.
- *Skrivebordsintegration*: hvilket skrivebords tjenester bruges til drev, links og åbning af filer.
- *Fjernskallens ssh-indstillinger*: ord, der føjes til `ssh`-kommandoen i hver fjernskal.
- *Giv besked når en lang handling slutter uovervåget*: hvordan skrivebordet får besked om, at en lang handling er slut, mens terminalen var i baggrunden.

## Værktøjer

![Dialogboksen Indstillinger på siden Værktøjer: ages identitetsfiler og hvor ofte proceslisten, tjenester og systemmonitoren læser](shots/settings-tools.svg)

- *Age-identitetsfiler*: de nøglefiler, `age` dekrypterer med.
- *Proceslisten læser hvert*, *Tjenester læser hvert*, *Systemmonitoren læser hvert*: hvor ofte disse vinduer opdateres.
- *Tjenestehåndtering*: hvilken tjenestehåndtering vinduet Tjenester taler med.
- *Journallinjer F3 viser først*: hvor meget af en tjenestes log `F3` åbner på.
