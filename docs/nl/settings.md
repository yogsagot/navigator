# Instellingen

*Opties > Instellingen* bevat alle instellingen, verdeeld over vijftien pagina's. `Ctrl+PgUp` en `Ctrl+PgDn`
wisselen van pagina; de items onder *Opties > Configuratie* en *Opties > Bestandsbeheer* openen het venster op hun
eigen pagina. Als de muis op een optie rust, wordt getoond wat die doet.

*OK* past de wijzigingen meteen toe en schrijft ze naar `navigator.ini`. *Annuleren* verwerpt ze.

![Het venster Instellingen op de pagina Bevestigingen, met de tabbladen van de pagina's bovenaan](shots/settings.svg)

## Systeem

![Het venster Instellingen op de pagina Systeem: de opties, de tijdelijke map, wat er bij een onverwachte fout gebeurt, de melding bij haperen en de roottoegang](shots/settings-system.svg)

- *Interne editor* en *Interne viewer*: `F4` en `F3` gebruiken de eigen editor en viewer van Navigator. Uit
  starten ze het programma dat in `$EDITOR` en `$PAGER` staat.
- *Systeemklembord gebruiken*: kopiëren naar en plakken van het klembord van het bureaublad. Uit houdt Navigator
  een eigen klembord bij.
- *Verborgen bestanden tonen*: een nieuw paneel toont verborgen bestanden. `Ctrl+H` schakelt dit voor één paneel.
- *Sync na kopiëren*: elk gekopieerd bestand wordt helemaal naar de schijf geschreven voordat het als klaar telt.
- *Interne terminal gebruiken*: `Ctrl+O` toont de console binnen Navigator. Uit geeft het de hele terminal aan de
  shell.
- *Opdrachtvensters gezoomd* en *Opdrachtvensters modaal*: hoe een opdracht opent die in een eigen venster
  draait.
- *Tijdelijke map*: waar tijdelijke bestanden komen. Leeg betekent `$TMPDIR`.
- *Onverwachte fouten*: een onverwachte fout toont ofwel een melding met de details, ofwel sluit Navigator af en
  drukt die details af.
- *Haperen melden na*: hoeveel seconden Navigator mag stoppen met reageren voordat de oorzaak naar `errors.log`
  wordt geschreven.
- *Roottoegang*: hoe een stap waarvoor geen toestemming werd gegeven opnieuw als root kan worden uitgevoerd: via
  `sudo`, via `pkexec`, of nooit.
- *Root open houden*: hoeveel minuten de roottoegang open blijft na het laatste gebruik. Zie
  [Werken als root](as-root.md).

## Opstarten

![Het venster Instellingen op de pagina Opstarten: de opties voor starten en afsluiten](shots/settings-startup.svg)

- *Gebruikersmenu auto starten*: het gebruikersmenu (`F2`) opent wanneer Navigator start.
- *Geschiedenis wissen*: geschiedenisitems die niet vastgezet zijn, worden bij elke start verwijderd.
- *Afsluiten na inactief uur*: Navigator sluit af na een uur zonder toetsaanslag of klik.
- *Bureaublad auto opslaan*: de vensters worden bij het afsluiten opgeslagen en bij de volgende start teruggezet.
- *Map behouden*: het actieve paneel houdt zijn map na een opdracht, en in een teruggezet bureaublad.

## Interface

![Het venster Instellingen op de pagina Interface: de schermopties, de grootte van de geschiedenis en de vertraging van tooltips, en de taal, kleuren, glyphs, vinkjes, richting, tabbladen en vensterstrook](shots/settings-interface.svg)

- *Klok*, *Menubalk verbergen*, *Statusregel verbergen*: de klok op de menubalk, de menubalk zelf tot `F10`, en
  de toetsenbalk op de onderste regel.
- *ESC voor gebruikersscherm*: `Esc` op een lege opdrachtregel toont de console tot de volgende toets.
- *Opdrachtregel verbergen* en *Opdrachtregel auto verbergen*: de opdrachtregel altijd verbergen, of zolang die
  leeg is.
- *Blokcursor bij invoegen*: een blokcursor op de opdrachtregel.
- *Editorpositie bewaren* en *Viewerpositie bewaren*: een bestand opent weer in het venster en op de plaats
  waar het werd achtergelaten.
- *Bewerkgeschiedenis bijhouden*, *Bekijkgeschiedenis bijhouden*, *Mappen bijhouden*: de lijsten bijhouden die
  `Alt+PgUp`, `Alt+PgDn` en `Alt+Backspace` tonen.
- *Geschiedenis*: hoeveel items elke geschiedenislijst bewaart.
- *Tooltip (ms)*: hoe lang de muis moet rusten voordat een tooltip verschijnt; 0 voor geen.
- *Taal*: de taal van opschriften en meldingen.
- *Kleuren*: hoeveel kleuren naar de terminal worden gestuurd.
- *Glyphs*: welke tekens het lettertype van de terminal verondersteld wordt te hebben: gewone ASCII, Unicode, of
  de pictogrammen van een Nerd Font.
- *Dimmen achter dialogen*: wat achter een dialoogvenster ligt, wordt flets getekend.
- *Vinkjes*: hoe selectievakjes en keuzerondjes worden getekend.
- *Tekstrichting*: van links naar rechts, van rechts naar links, of zoals de taal leest.
- *Tabbladen*: waar dit venster zijn tabbladen toont.
- *Vensterstrook*: of de open vensters op de menubalk worden vermeld, met hun nummer of met hun titel.

## Bevestigingen

Elk vakje laat Navigator vragen voordat de actie plaatsvindt: één bestand wissen, meerdere wissen, een map wissen
die niet leeg is, alleen-lezen bestanden wissen, een map aanmaken die een kopie noemt, slepen en neerzetten,
afsluiten, opslaan in de editor, een bladwijzer verwijderen, en een opdrachtvenster sluiten waarvan de opdracht
nog loopt.

## Beveiligers

![Het venster Instellingen op de pagina Beveiligers: de gekozen en beschikbare schermbeveiligers, en de tijd voordat er een start](shots/settings-savers.svg)

Een schermbeveiliger neemt het scherm over na een tijd zonder toetsaanslag of klik.

- *Gekozen* beveiligers wisselen elkaar af. *Toevoeg.* haalt er een uit *Beschikbaar* naar binnen, en *Weghalen*
  haalt hem er weer uit.
- *Tijd* is hoe lang er gewacht wordt, of *Nooit*.
- *Beveiliger met muis oproepen*: de aanwijzer naar de rechterbovenhoek bewegen start meteen een beveiliger;
  zolang hij in de rechterbenedenhoek staat, start er geen.

## Land

![Het venster Instellingen op de pagina Land: de datumnotatie, de tijd, de eerste dag van de week, de kalender en een voorbeeld](shots/settings-country.svg)

- *Datumnotatie*: de volgorde waarin datums worden geschreven, of *Aangepast* met de notatie uitgeschreven op de
  regel *Aangepaste notatie*.
- *Tijd*: een 12-uurs- of een 24-uursklok.
- *Week begint*: de eerste dag van de week in kalenders.
- *Kalendersysteem* en *Kalenderweergave*: welke kalender het venster Kalender toont, en of die naast de
  Gregoriaanse staat.

*Voorbeeld* toont een datum en tijd zoals gekozen geschreven.

## Editor/viewer

![Het venster Instellingen op de pagina Editor/viewer: de opties van de editor, die van de viewer, de marges, de tabgrootte, de regelscheiding en de reservecodering](shots/settings-editor-viewer.svg)

Waarmee een nieuw editor- of viewervenster begint. De meeste opties van de editor kunnen voor één venster worden
omgeschakeld in zijn menu *Opties*.

Opties van de editor:

- *Back-upbestanden maken*: opslaan met `F2` bewaart het oude bestand als `NAME.bak`.
- *Backspace wist inspringing*: `Backspace` in de witruimte aan het begin gaat terug naar de inspringing van een
  regel erboven.
- *Autohaakjes*: het typen van `(`, `{` of `[` typt ook de bijbehorende sluiter.
- *Auto-inspringen*: `Enter` laat de nieuwe regel inspringen zoals de regel erboven.
- *Automatische terugloop* en *Uitvullen bij terugloop*: een regel die voorbij de rechtermarge wordt getypt, loopt
  door naar de volgende regel, en de achtergebleven regel wordt tot de marge uitgevuld.
- *Verticale blokken*: blokken worden als kolommen gemarkeerd.
- *Optimaal vullen*: witruimte die een tabstop bereikt, wordt als tab geschreven.
- *Regel markeren* en *Kolom markeren*: de regel en kolom van de cursor worden gemarkeerd.
- *Persistente blokken*: het blok blijft gemarkeerd als de cursor beweegt. *Blokken overschrijven*, als dat uit
  staat: typen en plakken vervangen het blok.
- *Bestand vergrendelen*: de editor houdt een vergrendeling op zijn bestand die andere programma's kunnen zien.
- *Tab-toets zet tabs*: `Tab` voegt een tabteken in, geen spaties.
- *Regelnummers*: de regels worden aan de linkerkant genummerd.
- *Taalserver*: een nieuwe editor opent zijn tekst bij de [taalserver](editor.md#taalservers) die `lsp.ini`
  ervoor noemt. Standaard uit, omdat het een programma start.
- *Optiebalk*: het onderste kader toont de opties van het venster, en een klik schakelt er een om.

Opties van de viewer: *Hexmodus* opent bestanden in hex, *Regels afbreken* breekt lange regels af, en *Optiebalk*
is als die van de editor.

- *Linkermarge*, *Rechtermarge*, *Alinea*: de marges voor het [opmaken van alinea's](editor.md#marges).
- *Tabgrootte*: de breedte van een tab.
- *Regelscheiding (editor)*: het regeleinde dat een nieuw bestand krijgt.
- *Reservecodering*: hoe de editor een bestand leest dat geen UTF-8 is.

## Viewertypen

![Het venster Instellingen op de pagina Viewertypen: elk soort bestand dat F3 op een bijzondere manier toont, met een vakje om het aan te zetten en de bestandsmaskers ervan](shots/settings-viewer-types.svg)

Welke bestanden `F3` anders toont dan als hun tekst: Markdown, reStructuredText en HTML als pagina, PDF als zijn
tekst, afbeeldingen als afbeeldingen, CSV en TSV als tabel, en gestructureerde bestanden (JSON, YAML, TOML, XML)
als boom. Elk heeft een vakje om het aan te zetten en een regel met [bestandsmaskers](panels.md#bestandsmaskers) die
zegt op welke bestanden het van toepassing is. *SQLite-databases* is het masker voor bestanden die als database
moeten openen.

## Bestandspanelen

![Het venster Instellingen op de pagina Bestandspanelen: het gedrag en de weergaveopties van de panelen, de rechterknop, en het onthouden van mapinstellingen](shots/settings-file-manager.svg)

Gedrag:

- *Automatisch map wisselen*: het paneel volgt de cursor in de boom ernaast.
- *Slepen-en-neerzetten*: bestanden kunnen met de muis uit een paneel worden gesleept.
- *Piep na kopiëren*: de bel van de terminal klinkt als een kopie klaar is.
- *ENTER opent archief*: `Enter` op een archief gaat erin als in een map.
- *ENTER koppelt schijfkopieën*: `Enter` op een `.iso`- of `.img`-bestand koppelt het aan en opent het.
- *SPATIE wisselt selectie*, *DEL wist bestand(en)*, *BS - naar bovenliggende map*: deze toetsen werken op het
  paneel zolang de opdrachtregel leeg is.
- *←/→-toetsen gebruiken*: de pijltoetsen, `Home` en `End` bewerken een opdrachtregel waar tekst op staat. Uit
  doen ze dat met `Shift`.
- *Panelen automatisch vernieuwen*: een paneel leest zijn map opnieuw als die op de schijf verandert.
- *F8 verplaatst naar prullenbak*: `F8` verplaatst bestanden naar de Prullenbak in plaats van ze te wissen.
- *Andere bestanden aan bureaublad*: `Enter` op een bestand waarvoor geen programma is ingesteld, opent het in de
  toepassing van het bureaublad.
- *Terug naar laatste cursorpos.*: wie naar een map terugkeert, vindt de cursor waar die werd achtergelaten.
- *Millerkolombreedte*: de breedte van een kolom in de Miller-weergave.

Weergave:

- *Kolomtitels*: een kopregel boven de kolommen.
- *Info-scheiding*: een lijn boven de totalen onder de lijst.
- *Markeerteken* en *Teken*: een gemarkeerd bestand krijgt een teken, en welk teken.
- *Linkdoelregel*: een regel onder het paneel toont waarheen een symbolische koppeling wijst.
- *Optievlaggen*: het onderste kader toont de opties van het paneel, en een klik schakelt er een om.
- *Git-status*: in een git-werkmap de status van elk bestand, en de branch in de titel.

*Rechterknop* kiest wat de rechtermuisknop in een paneel doet: het contextmenu openen, of bestanden markeren.
*Mapinstellingen onthouden* kiest welke mappen hun eigen sorteervolgorde, weergave, kolommen en bestandsmasker
houden.

## Infopaneel

![Het venster Instellingen op de pagina Infopaneel: de regels die het informatiepaneel toont, allemaal aangevinkt](shots/settings-drive-info.svg)

Welke regels het informatiepaneel (`Ctrl+L`) toont: de naam van de map, haar totalen, het bestand onder de
cursor, mediagegevens, de grootte, vrije ruimte en het label van het volume, het geheugen van de machine, en het
informatiebestand van de map.

## Paneelstandaard

![Het venster Instellingen op de pagina Paneelstandaard: de sorteervolgorde, de regels onder de lijst, het linkerpaneel en de paneelmodus](shots/settings-panel-defaults.svg)

Hoe de panelen van een nieuwe bestandsbeheerder beginnen.

- *Sorteren op* en *Omgekeerd*: de volgorde waarin bestanden worden vermeld.
- *Mapgrootte*: de grootte van elke map wordt geteld en getoond.
- *Huidig bestand*, *Geselecteerde bestanden*, *Totalen*, *Vrije ruimte*: de regels onder de lijst.
- *Bestanden kleuren*: bestanden worden gekleurd naar hun type.
- *Uitvoerbare eerst* en *Archieven eerst*: die bestanden worden vóór de andere vermeld.
- *Linkerpaneel in nieuwe Manager wordt*: een bestandspaneel, het informatiepaneel, een boom, of niets.
- *Paneelmodus*: de eenvoudige, gedetailleerde of lijstweergave.

## Kolommen

![Het venster Instellingen op de pagina Kolommen: de kolommen voor de schijf, voor een zoekopdracht naar bestanden en voor een archief](shots/settings-column-defaults.svg)

Welke kolommen een paneel in zijn gedetailleerde weergave toont, apart ingesteld voor drie soorten lijsten.
`Alt+K` wijzigt ze voor één paneel; zie [Kolommen instellen](panels.md#kolommen-instellen).

- *Schijf*: een map op de schijf of op een server. De kolommen zijn *Grootte*, *Kenmerken*, *Links* (hoeveel
  namen het bestand heeft), *Eigenaar* en *Datum*.
- *Zoeken*: de lijst waarmee [Bestand zoeken](panels.md#bestand-zoeken) een paneel vult. Dezelfde kolommen.
- *Archieven*: binnen een archief. *Oorspronkelijke grootte*, *Ingepakte grootte*, *Ratio* (hoe sterk het is
  ingepakt), *Kenmerken*, *Eigenaar* en *Datum*.

## Markering

![Het venster Instellingen op de pagina Markering: de bestandsmaskers van de vijf groepen die de panelen kleuren](shots/settings-highlight-groups.svg)

De [bestandsmaskers](panels.md#bestandsmaskers) van de vijf groepen die de panelen kleuren: *Afbeeldingen*, *Audio en
video*, *Documenten*, *Broncode* en *Tijdelijk*. Een bestand dat overeenkomt met het masker van een groep, wordt
in de kleur van die groep vermeld zolang *Bestanden kleuren* voor het paneel is aangevinkt. De kleuren zelf horen
bij het thema en worden gewijzigd onder *Opties > Kleuren* ([Kleuren](customizing.md#kleuren)).

Deze groepen kleuren namen in de panelen; welke kleuren de tekst binnen een bestand in de viewer en de editor
krijgt, wordt ingesteld in `highlight.ini` ([Syntaxmarkering](editor.md#syntaxmarkering)).

## Communicatie

![Het venster Instellingen op de pagina Communicatie: de tijden van de verbindingen, opgehaalde bestanden, bureaubladintegratie, ssh-opties en meldingen](shots/settings-remote.svg)

- *Keep-alive elke*: hoe vaak een bericht wordt verstuurd om een verbinding met een server open te houden.
- *Verbinden wacht*: hoe lang er op antwoord van een server wordt gewacht.
- *Inactief sluiten na*: hoe lang een ongebruikte verbinding open blijft.
- *Controleren elke*: hoe vaak de map van een server op wijzigingen wordt gecontroleerd.
- *Een gewijzigd opgehaald bestand gaat terug*: of zo'n bestand opnieuw wordt geüpload: na een vraag, altijd, of
  nooit.
- *Bureaubladintegratie*: van welk bureaublad de diensten worden gebruikt voor volumes, koppelingen en het
  openen van bestanden.
- *ssh-opties van de externe shell*: woorden die aan de `ssh`-opdracht van elke externe shell worden toegevoegd.
- *Melden als een lange bewerking onbekeken eindigt*: hoe het bureaublad te horen krijgt dat een lange bewerking
  is afgelopen terwijl de terminal op de achtergrond stond.

## Hulpmiddelen

![Het venster Instellingen op de pagina Hulpmiddelen: de identiteitsbestanden van age, en hoe vaak de proceslijst, services en systeemmonitor lezen](shots/settings-tools.svg)

- *Age-identiteitsbestanden*: de sleutelbestanden waarmee `age` ontsleutelt.
- *Proceslijst leest elke*, *Services leest elke*, *Systeemmonitor leest elke*: hoe vaak die vensters worden
  vernieuwd.
- *Servicebeheerder*: met welke servicebeheerder het venster Services praat.
- *Journaalregels voor F3*: hoeveel van het logboek van een service `F3` als eerste opent.
