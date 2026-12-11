# Plug-ins

Een plug-in is code die iemand anders dan de auteurs van Navigator heeft geschreven en die Navigator bij het starten
laadt. Een plug-in kan opdrachten, menu-items, vensters, instellingen, paneelkolommen, verbindingen en archiefformaten
toevoegen, of een bewerking weigeren (een plug-in kan bijvoorbeeld voorkomen dat bepaalde bestanden worden gewist).
Plug-ins maken geen deel uit van DOS Navigator, dat er geen had.

**Een plug-in draait met uw rechten**: hij kan alles lezen en wijzigen wat u kunt. Installeer plug-ins uit de
catalogus, waarvan iemand de plug-ins heeft gelezen, of van mensen die u vertrouwt.

Elke wijziging aan de plug-ins gaat in wanneer Navigator de volgende keer start. Navigator laadt of verwijdert nooit
een plug-in terwijl hij draait.

## Waar plug-ins iets aan de menu's toevoegen

Plug-ins maken de menu's van Navigator niet langer. Een spel staat in `≡ > Spellen`, dat de plaats inneemt van *Spel*
zodra er een spel-plug-in is geïnstalleerd, met het eigen spel van Navigator bovenaan. Wat een plug-in aan een ander
menu toevoegt, staat in het submenu *Plugins* van dat menu (`Hulpmiddelen > Plugins`, `Schijf > Plugins`), zoals wat
hij aan een rechtsklikmenu toevoegt in het submenu *Plugins* van dat menu staat. Elk ervan verschijnt alleen als een
plug-in er iets in heeft gezet.

Een functie die bij Navigator hoorde voordat ze een van [de eigen plug-ins van Navigator](#de-eigen-plug-ins-van-navigator) werd, houdt haar oude
plaats: *Bestand > Projecten*, *Bestand > Codering > Versleuteling*, *Editor > Opties > Gesplitst voorbeeld*, *Editor > Taalserver*, *Schijf > Mapgroottes*, en de items van
*Hulpmiddelen > Link* en *Hulpmiddelen > Externe shell*.

## De eigen plug-ins van Navigator

De auteurs van Navigator schrijven ook deze plug-ins, maar ze horen niet bij de pakketten van Navigator: installeer er
een uit [de catalogus](#de-catalogus) of met `nav plugin install ID`. Na installatie staat de handleiding ervan onder
*Plugins* aan het eind van de inhoudsopgave van Help.

| Plug-in | Wat hij toevoegt |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP- en FTPS-servers, Windows- en Samba-shares, Amazon S3 en compatibele opslag, en elke remote die rclone heeft |
| `containers`, `k8s` | Docker- en Podman-containers, Android-apparaten via adb, Kubernetes-pods |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument en andere, door `F3` als pagina getoond |
| `encryption` | *Bestand > Codering > Versleuteling*, met GnuPG of age |
| `dirsizes` | *Schijf > Mapgroottes*: wat de ruimte onder een map inneemt |
| `preview` | *Editor > Opties > Gesplitst voorbeeld*: Een Markdown- of HTML-tekst opgemaakt naast zichzelf tonen |
| `lsp` | *Editor > Taalserver*: De tekst openen op de taalserver die lsp.ini ervoor noemt |
| `api` | *Hulpmiddelen > Plugins > API-client*: HTTP-verzoeken verstuurd en bewaard zoals Bruno ze bewaart, met omgevingen en geschiedenis; Postman, OpenAPI en cURL geïmporteerd |
| `irc` | *Hulpmiddelen > Plugins > IRC-client*: IRC zoals mIRC het spreekt, een tabblad voor elk kanaal en privégesprek, met logs en bestandsoverdrachten via DCC |
| `projects` | *Bestand > Projecten*: de boom van een map naast de editor, de bestanden ervan in tabbladen |
| `processes`, `services` | De proceslijst en de systeemmonitor; de services van het systeem |
| `git`, `vcs` | Het log, de commits en de branches van git; statusletters voor git, Mercurial, Subversion en Jujutsu |

De catalogus noemt de rest: back-ups, snapshots, kluizen, tags, foto's, muziek, PDF-hulpmiddelen, een muziekspeler,
cron-taken, een webshare, een assistent en spellen.

## Het venster Plugins

`Opties > Plugins` toont elke plug-in, met zijn versie en zijn status:

| Status | Wat het betekent |
|---|---|
| Actief | Geladen en aan het werk |
| Uit | Uitgeschakeld; Navigator laadt hem niet |
| Mislukt | Hij gaf een fout bij het laden of starten en is weggelaten. De regels onder de lijst zeggen eerst waarom; [`Waarom`](#als-een-plug-in-mislukt) toont het hele rapport |
| Voor andere Navigator | Hij is geschreven voor een andere versie van Navigator, of van zijn plug-in-interface, en wordt niet geladen |
| Aan na herstart, Uit na herstart, Verwijderd na herstart, *versie* na herstart | Een wijziging die wacht tot Navigator opnieuw start |

De regels onder de lijst gaan over de plug-in onder de cursor: waarom hij mislukte of is weggelaten, als dat zo is,
dan zijn beschrijving, zijn categorie en tags, en dan waar hij vandaan komt: geïnstalleerd door Navigator,
geïnstalleerd met pip, of een map in `plugins/` naast `navigator.ini`.

| Knop | Wat hij doet |
|---|---|
| Inschakelen, Uitschakelen | Zet de plug-in aan of uit vanaf de volgende start. Dat wordt in `navigator.ini` geschreven, onder `[plugins]` |
| Wissen | Verwijdert een plug-in die Navigator heeft geïnstalleerd, en vraagt of ook zijn instellingen, zijn tabellen in de database en zijn bestanden moeten worden verwijderd. Een met pip geïnstalleerde plug-in wordt met pip verwijderd; een in `plugins/` door zijn map te wissen |
| Toevoegen | Installeert een plug-in uit een bestand of van een adres (zie hieronder) |
| Catalogus | Opent [de catalogus](#de-catalogus) |
| Opties | Opent de pagina van de plug-in in `Opties > Instellingen`, voor een actieve plug-in die er een heeft |
| Waarom | Voor een plug-in die mislukte of is weggelaten: [waarom](#als-een-plug-in-mislukt), volledig |
| Herstarten | Start Navigator opnieuw en houdt de vensters op het bureaublad, zodat de wijzigingen ingaan. Het vraagt naar niet-opgeslagen teksten en werk op de achtergrond zoals bij afsluiten |
| Sluiten | Sluit het venster. Wat de knoppen deden, blijft behouden |

## Als een plug-in mislukt

`Waarom` opent een venster met de reden waarom de plug-in mislukte en daaronder het rapport dat Navigator in
`errors.log` (naast zijn database) schreef toen de plug-in een fout gaf bij het importeren, registreren of starten: de
fout en de coderegels waar hij vandaan kwam, met als laatste regel de fout zelf. `Kopiëren` zet de reden en het rapport
op het klembord, om te sturen naar wie de plug-in onderhoudt. Een plug-in die werd weggelaten voordat er code van hem
draaide (zijn `plugin.toml` kon niet worden gelezen, of hij is voor een andere Navigator) heeft geen rapport: de reden
is alles wat er is.

Veelvoorkomende redenen:

| Reden | Wat te doen |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | De plug-in heeft een bibliotheek nodig die niet is geïnstalleerd. Installeer hem opnieuw uit de catalogus, die installeert wat hij nodig heeft, of installeer de bibliotheek |
| `... is not an installed package` | Een entry point noemt een pakket dat Python niet kan vinden: een plug-in die met pip is verwijderd, maar niet helemaal. Installeer hem opnieuw of verwijder hem met pip |
| `... has the id` | Twee plug-ins hebben dezelfde id; de eerst gevonden wordt geladen en de andere weggelaten |

## De catalogus

`Catalogus` leest de plug-in-index, de lijst van plug-ins die de onderhouders van Navigator hebben gelezen, en toont
ze in een raster zo groot als het scherm toelaat. Typ in `Zoeken` (of typ gewoon in het raster) om de plug-ins te
houden die elk getypt woord in hun naam, beschrijving of tags hebben. `Categorie` houdt die van één soort: bestanden
en stations, viewers en documenten, ontwikkeling, systeem, multimedia, productiviteit, AI, spellen, of allemaal. Elke
rij toont:

| Kolom | Wat hij toont |
|---|---|
| Status | *Geïnstalleerd*, *Update* (er is een nieuwere versie dan de uwe uit), *Niet beschikbaar* (geen versie past bij deze Navigator, Python of computer), of niets: niet geïnstalleerd |
| Plug-in, Naam | De id van de plug-in en zijn naam |
| Categorie | Wat voor plug-in het is (op een scherm dat breed genoeg is; anders wordt het onder het raster getoond) |
| Nieuwste | Zijn nieuwste versie die past bij deze Navigator, Python en computer |
| Geïnstalleerd | De versie die u hebt, als u er een hebt |
| Beschrijving | Wat hij doet (op een scherm dat breed genoeg is; anders wordt het onder het raster getoond) |

Geïnstalleerde plug-ins worden in de markeerkleur van de lijst getekend, updates vet en niet-beschikbare vaag. Klik
op de titel van een kolom om erop te sorteren, en nog eens om de volgorde om te keren. De regel boven het raster telt
de getoonde plug-ins, hoeveel er geïnstalleerd zijn en hoeveel een update hebben. Onder het raster staan de
beschrijving van de plug-in onder de cursor, zijn categorie en tags, en wat ervan geïnstalleerd is.

De knop ernaast zegt wat hij zal doen: `Installeren` installeert de nieuwste geschikte versie, `Bijwerken` vervangt
uw versie erdoor, en hij toont `Geïnstalleerd` (en doet niets) als u de nieuwste hebt. Dubbelklikken op een rij, of
Enter erop, doet hetzelfde. De catalogus blijft open en de rij wordt *Geïnstalleerd*, zodat u door kunt naar de
volgende plug-in. `Alles bijwerken`, bovenaan, werkt elke plug-in met een update bij, de een na de ander onder een
voortgangsbalk; `Annuleren` stopt zodra de plug-in die wordt geïnstalleerd klaar is, en een plug-in die mislukt wordt
aan het eind genoemd terwijl de rest toch wordt bijgewerkt. Wat geïnstalleerd is, draait vanaf de volgende start van
Navigator: het sluiten van de catalogus brengt u terug naar het venster Plugins, waar `Herstarten` dat doet.

Elke plug-in en elke bibliotheek die hij nodig heeft, wordt gedownload en gecontroleerd tegen de controlesom die de
index geeft; een bestand dat afwijkt, wordt geweigerd. De index is ondertekend, en Navigator controleert de
handtekening als `gpg` is geïnstalleerd. Als de regel onder in de catalogus zegt dat de index niet is geverifieerd,
kon Navigator hem niet controleren, en vertrouwt hij op de beveiligde verbinding en de controlesommen.

## Installeren uit een bestand

`Toevoegen` vraagt om de wheel van een plug-in (een `.whl`-bestand), een `.zip` van zijn pakket, of een
`https://`-adres van een van beide. Niemand heeft een op deze manier geïnstalleerde plug-in nagekeken, dus Navigator
vraagt het voordat hij hem installeert.

## Vanaf de opdrachtregel

De opdracht `nav plugin` doet hetzelfde zonder Navigator te openen:

```
nav plugin list                    elke plug-in en zijn status
nav plugin search WORDS            de plug-ins in de catalogus met die woorden (--category ID: van één soort)
nav plugin install NAME            een plug-in uit de catalogus (NAME==VERSION voor één versie)
nav plugin install FILE.whl        een plug-in uit een bestand of van een https://-adres, na een vraag
nav plugin update                  nieuwere versies van wat de catalogus installeerde
nav plugin disable NAME            en enable
nav plugin remove NAME             --purge verwijdert ook zijn instellingen, tabellen en bestanden
nav plugin info NAME               wat de plug-in over zichzelf zegt, en waar hij staat
```

`nav --no-plugins` start Navigator zonder enige plug-in, wat helpt als een plug-in Navigator verhindert te werken.

## Waar plug-ins worden bewaard

Navigator bewaart de plug-ins die hij installeert in `~/.local/share/navigator/plugins/` (onder `$XDG_DATA_HOME` als
die is ingesteld), en de eigen bestanden van een plug-in in `~/.local/share/navigator/plugin-data/`. Navigator laadt
geen plug-in uit een map die een andere gebruiker kan wijzigen. De helppagina's van een plug-in staan op de
inhoudspagina van deze help, onder *Plugins*.
