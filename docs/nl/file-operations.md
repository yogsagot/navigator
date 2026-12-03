# Bestandsbewerkingen

Kopiëren, verplaatsen, koppelen, splitsen en coderen werken op de selectie: de gemarkeerde bestanden van het actieve
paneel, of het bestand onder de cursor als er niets gemarkeerd is. De meeste openen met de map van het andere paneel
als plaats voor het resultaat.

## Kopiëren en verplaatsen

`F5` kopieert de selectie en `F6` hernoemt of verplaatst haar. Beide openen hetzelfde venster: een regel die zegt
waarheen, de kopieermodi en vier opties.

![Het venster Kopiëren: waarheen te kopiëren, wat te doen met bestanden die er al zijn, en vier opties](shots/copy.svg)

### Waarheen

Wat u op de regel typt, bepaalt wat er gebeurt:

| U typt | Wat het betekent |
|---|---|
| Een map die bestaat, of een naam die op `/` eindigt | De bestanden gaan naar die map |
| Een naam met `*` of `?` | Elk bestand wordt volgens dat masker hernoemd, daar waar het heen gaat |
| Een andere naam, met één bestand geselecteerd | De nieuwe naam van het bestand |
| Een andere naam, met meerdere bestanden geselecteerd | Een map die wordt gemaakt en waarin wordt gekopieerd |

Een masker wordt apart op de naam en op de extensie toegepast: `*.bak` geeft elk bestand de extensie `bak`. Een
masker zonder punt geldt voor de hele naam, dus `*` laat elke naam zoals hij is.

`F10`, of de knop *Boom*, kiest de map uit een boom. `Down` op de regel opent de geschiedenis van de plaatsen
waarnaar u eerder hebt gekopieerd.

### Wat te doen met bestanden die er al zijn

| Modus | Wat hij doet |
|---|---|
| *Alle bestaande bestanden overschrijven* | Vervangt ze zonder te vragen |
| *Aan alle bestaande bestanden toevoegen* | Voegt elk bestand toe aan het einde van het bestand dat er al is |
| *Vragen bij overschrijven* | Vraagt het voor elk bestand. Het antwoord kan voor alle overige gelden |
| *Alle bestaande bestanden skippen* | Laat ze met rust en kopieert de andere |
| *Oude bestanden bijwerken* | Vervangt een bestand alleen als het bestand dat wordt gekopieerd nieuwer is |

Als er wordt gevraagd, laat *Hernoemen* u de kopie in plaats daarvan een andere naam geven.

### Opties

- *Vrije schijfruimte controleren* stopt voor het kopiëren als het doel te weinig ruimte heeft.
- *Kenmerken behouden* behoudt rechten, eigenaar en tijden op de kopieën. Wat niet kon worden behouden, wordt
  gemeld; het kopiëren zelf slaagt toch.
- *Symlinks volgen* kopieert waar een koppeling naar wijst, niet de koppeling zelf.
- *Bron wissen* verwijdert de originelen zodra ze gekopieerd zijn, wat van het kopiëren een verplaatsing maakt.

De modus en de opties worden onthouden tot u Navigator verlaat.

### Tijdens het kopiëren

Het voortgangsvenster toont de snelheid en de resterende tijd. *Achtergrond* stuurt het kopiëren weg zodat u kunt
doorwerken: er verschijnt een percentage op de menubalk, en een klik erop haalt het venster terug. Heeft het
kopiëren een vraag terwijl het weg is, dan toont het percentage een `?` en wacht het op u. *Stoppen* vraagt het
eerst voordat het kopiëren wordt afgebroken.

Bestanden die zijn gekopieerd, verliezen hun markering; bestanden die zijn overgeslagen, houden haar.

`Ctrl+Z` draait het kopiëren terug; zie [Ongedaan maken](#ongedaan-maken).

## Een map maken

`F7` maakt een map in het actieve paneel. Typ een pad zoals `a/b/c` om elke map onderweg te maken, of meerdere namen
gescheiden door `;` om er meerdere te maken.

![Het venster Map maken, met een regel voor de naam](shots/make-directory.svg)

## Snel hernoemen

`Shift+F6`, of *Bestand > Hernoemhulpmiddelen > Snel hernoemen*, vraagt in een klein venster om de nieuwe naam van
het bestand onder de cursor. Het hernoemt één bestand op zijn plaats; om een bestand te verplaatsen, of meerdere
volgens een masker te hernoemen, gebruikt u `F6`.

## Meervoudig hernoemen

`Alt+A`, of *Bestand > Hernoemhulpmiddelen > Meervoudig hernoemen*, hernoemt de gemarkeerde bestanden volgens één
patroon. De lijst in de onderste helft toont elke nieuwe naam voordat er iets gebeurt, en de regel eronder zegt wat
er mis is als een naam niet kan worden gebruikt: een lege naam, een naam met `/` erin, twee bestanden die één naam
krijgen, of een naam die al bezet is.

![Het venster Meervoudig hernoemen: de maskers, zoeken en vervangen, opties, de teller en de lijst met oude en nieuwe namen](shots/multi-rename.svg)

Een nieuwe naam wordt in drie stappen gemaakt.

**De maskers.** *Naammasker* bouwt de naam en *Extensiemasker* de extensie. Tekst wordt genomen zoals hij is, en
een plaatshouder tussen vierkante haken wordt vervangen:

| Plaatshouder | Staat voor |
|---|---|
| `[N]` | De oude naam zonder extensie |
| `[N3]` | Het derde teken ervan |
| `[N2-5]` | Het tweede tot en met vijfde teken ervan |
| `[N2-]` | Vanaf het tweede teken |
| `[N2,4]` | Vier tekens vanaf het tweede |
| `[N-3-]` | De laatste drie tekens |
| `[E]` | De oude extensie, op dezelfde manieren ingekort |
| `[P]` | De naam van de map waarin het bestand staat, op dezelfde manieren ingekort |
| `[C]` | Een teller, volgens *Teller*, *Stap* en *Cijfers* |
| `[C10+5:3]` | Een teller die bij 10 begint, met stappen van 5 en drie cijfers: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | De wijzigingsdatum en -tijd van het bestand |
| `[[]` `[]]` | Een `[` en een `]` |

Een leeg extensiemasker laat de naam zonder punt.

**Zoeken en vervangen.** *Zoeken naar* en *Vervangen door* werken op de hele naam die de maskers hebben gemaakt.

- *Reguliere expressie* neemt de zoektekst als reguliere expressie; de vervanging kan dan `\1` voor een groep
  gebruiken.
- *Hoofdlettergevoelig* maakt onderscheid tussen hoofdletters en kleine letters.
- *Alleen eerste treffer* vervangt in elke naam één treffer, niet alle.

**Letters.** *Ongewijzigd*, *klein*, *GROOT*, *Woorden Groot* of *Alleen eerste*.

*Namen opschonen* herstelt namen vóór de drie stappen: bytes die geen UTF-8 zijn, worden gelezen in de *Codetabel*
die u kiest, stuurtekens worden `_`, en namen in één map die alleen in hoofdletters verschillen, worden genummerd.

Een bestand waarvan de naam hetzelfde uitkomt, blijft met rust. Namen die tussen de bestanden wisselen, `a` naar `b`
en `b` naar `a`, worden correct hernoemd.

### Namen die opgeschoond moeten worden

*Bestand > Hernoemhulpmiddelen > Slechte namen selecteren* markeert elk bestand in het paneel waarvan *Namen
opschonen* de naam zou wijzigen: een naam die geen geldige UTF-8 is, een naam in een ontlede Unicode-vorm, een naam
met een stuurteken erin, en namen die van een andere alleen in hoofdletters verschillen. `Alt+A` met *Namen
opschonen* aangevinkt hernoemt ze daarna.

## Wissen

`F8`, of `Del` met een lege opdrachtregel, wist de selectie na het te vragen. `Shift+F8`, `Shift+Del` of
*Bestand > Eén bestand verwijderen* wist het bestand onder de cursor, wat er ook gemarkeerd is.

![Het venster Verwijderen dat vraagt of een bestand moet worden verwijderd, met de optie Recursief wissen](shots/erase.svg)

- *Recursief wissen* wist mappen met alles erin zonder over elke map te vragen.
- *Naar prullenbak* wordt getoond als de [Prullenbak](drives.md#de-prullenbak) in gebruik is. Niet aangevinkt worden de
  bestanden voorgoed gewist.

Zonder *Recursief wissen* wordt u gevraagd naar een map die niet leeg is, en naar bestanden waarin u niet mag
schrijven; elke vraag kan voor alle overige worden beantwoord. Welke vragen er überhaupt worden gesteld, stelt u in
op de pagina [Bevestigingen](settings.md#bevestigingen) van de instellingen.

Een lang wisproces kan naar de achtergrond worden gestuurd, net als kopiëren.

## Ongedaan maken

`Ctrl+Z`, of *Bestand > Bestandsbewerking ongedaan maken*, draait de laatste bestandsbewerking terug, en nog eens
drukken de bewerking daarvoor, tot vijftig. Het zegt wat het gaat doen en vraagt het eerst.

| Bewerking | Wat Ongedaan maken doet |
|---|---|
| Een kopie, `F5` of plakken | Verwijdert wat het kopiëren heeft gemaakt, maar alleen de bestanden die sindsdien niet zijn gewijzigd: naar de Prullenbak op de schijf, elders voorgoed |
| Een verplaatsing, `F6` of knippen en plakken | Verplaatst de bestanden terug |
| Een hernoeming, `F6`, `Alt+F6`, `Shift+F6` of `Alt+A` | Geeft de oude namen terug |
| Wissen naar de [Prullenbak](drives.md#de-prullenbak) | Zet de bestanden terug uit de Prullenbak |
| De nieuwe map van `F7` | Verwijdert haar, als ze nog leeg is |

Een bestand dat door kopiëren of verplaatsen is vervangen, is voorgoed weg, en de vraag zegt hoeveel het er waren.
Voorgoed wissen, kenmerken en koppelingen kunnen niet worden teruggedraaid, en ook niet kopiëren of verplaatsen naar
of uit een archief. De lijst met bewerkingen blijft bestaan tot Navigator stopt en wordt gedeeld door elk venster van
de bestandsbeheerder. Zolang de opdrachtregel tekst bevat, wordt `Ctrl+Z` aan de opdrachtregel overgelaten.

## Bestandskenmerken

`Alt+E` wijzigt de kenmerken van de selectie. Alleen wat u wijzigt wordt toegepast, zodat bestanden die op andere
punten verschillen, hun verschillen houden. *Recursief* past de wijziging ook toe op alles in de mappen.

![Het venster Bestandskenmerken op de pagina Modus: de rechtenbits, de octale modus, de gebruiker, de groep en de datum](shots/file-attributes.svg)

- *Modus* bevat de rechten: een raster van lezen, schrijven en uitvoeren voor de eigenaar, de groep en anderen,
  hetzelfde als octaal getal, de eigenaar en groep, en de datum en tijd. In het raster vinken `R`, `W` en `X` een
  hele rij aan.
- *ACL* toont de toegangsregels naast de modus, en voegt ze toe, bewerkt en verwijdert ze.
- *Xattrs* toont de uitgebreide kenmerken.
- *Flags* bevat de vlaggen van het bestandssysteem, zoals onveranderlijk en alleen-toevoegen.

Een vakje met `?` betekent dat de bestanden daar verschillen; laat het met rust om elk bestand te houden zoals het
is.

### ACL-regels

*Toevoegen* en *Bewerken* op de pagina *ACL* openen één regel. *Type* zegt of de regel een gebruiker of een groep
noemt, *Naam* kiest welke, en *Rechten* zijn *Lezen*, *Schrijven* en *Uitv.*. *Standaard, geërfd door nieuwe
bestanden* maakt er een standaardregel van een map van: wat in de map wordt gemaakt, erft hem.

### Uitgebreide kenmerken

*Toevoegen* en *Bewerken* op de pagina *Xattrs* openen één kenmerk, met zijn *Naam* en zijn *Waarde*. Een waarde is
tekst, of `0x` gevolgd door hexadecimale cijfers, of `0s` gevolgd door base64. Aanhalingstekens om een waarde houden
haar tekst.

## Koppelingen

`Shift+F5` maakt koppelingen naar de selectie in de map die u opgeeft.

![Het venster Link maken: waar de koppeling komt, symbolisch of hard, en de optie Relatieve link](shots/links.svg)

- *Symbolische link* maakt een klein bestand dat het pad van het origineel bevat. Hij kan naar een map wijzen, en
  naar een andere schijf.
- *Harde link* geeft een bestand een tweede naam. Dat werkt alleen voor bestanden, en alleen op hetzelfde
  bestandssysteem.
- *Relatieve link* schrijft het pad relatief aan de koppeling, zodat de koppeling en het origineel samen kunnen worden
  verplaatst. Het geldt alleen voor symbolische koppelingen.

*Bestand > Links* biedt meer: bewerken waar een koppeling naar wijst, koppelingen relatief of absoluut maken, kapotte
koppelingen markeren, en elke naam tonen die een hard gekoppeld bestand heeft.

### Wijzigen waar koppelingen naar wijzen

*Bestand > Links > Linkdoel bewerken* wijzigt de geselecteerde symbolische koppelingen.

- Met één koppeling geselecteerd bevat een regel haar doel, dat u kunt bewerken. *Relatieve link* schrijft het nieuwe
  doel relatief aan de koppeling.
- Met meerdere wijzigen *Zoeken naar* en *Vervangen door* hetzelfde deel van elk doel, wat een verplaatste boom nodig
  heeft.

*Relatief maken* en *Absoluut maken* herschrijven het doel van elke geselecteerde koppeling op de andere manier,
naar hetzelfde bestand. *Kapotte links selecteren* markeert elke koppeling in het paneel die nergens heen wijst:
die gemarkeerd met `!` in de lijst als die geen pictogrammen toont.

### Elke naam van een bestand

Een bestand met harde koppelingen heeft meerdere namen, misschien in verschillende mappen. *Bestand > Links > Harde
links tonen* vindt elke naam die het bestand onder de cursor op zijn bestandssysteem heeft en toont ze in het
paneel, zoals [Bestand zoeken](panels.md#bestand-zoeken) toont wat het vond; `Enter` op `..` gaat terug. Mappen die u
niet mag lezen, worden overgeslagen, dus er kunnen minder namen worden gevonden dan het bestand heeft. De kolom
*Links* van de gedetailleerde weergave toont hoeveel namen een bestand heeft.

## Splitsen en samenvoegen

*Bestand > Splitsen/samenvoegen* werkt op het bestand onder de cursor, en de naam van het bestand bepaalt welke van
de twee het doet.

### Splitsen

Elk gewoon bestand wordt gesplitst in delen met de namen `NAME.001`, `NAME.002` enzovoort, in de map die u opgeeft.

![Het venster Bestand splitsen: waar de delen heen gaan, de grootte van een deel en de optie voor het controlebestand](shots/split.svg)

- *Deelgrootte* is de grootte van elk deel: een aantal bytes, of een getal gevolgd door `K`, `M` of `G`, zoals
  `100M` of `1.44M`.
- *Controlebestand schrijven (.crc)* schrijft ook `NAME.crc`, dat de naam, grootte en controlesom van het bestand
  bevat. Daarmee kan het samengevoegde bestand worden gecontroleerd.

Een bestand dat niet groter is dan één deel, wordt niet gesplitst. Total Commander, Double Commander en 7-Zip kunnen
deze delen samenvoegen.

### Samenvoegen

Op een deel (`NAME.001`) of op het `NAME.crc` van een reeks zet de opdracht het bestand weer in elkaar in de map die
u opgeeft. Het leest de delen op volgorde tot er een ontbreekt. Met een `.crc`-bestand controleert het ook het
resultaat; als de controlesom niet klopt, wordt het bestand bewaard en krijgt u dat te horen.

## UU-coderen en -decoderen

UU-codering zet elk bestand om in platte tekst die kan worden verstuurd waar alleen tekst is toegestaan.

### Coderen

`Ctrl+F7` codeert het bestand onder de cursor naar `NAME.uue`. Een groot bestand wordt in secties geschreven, elk in
een eigen bestand.

![Het venster UU-coderen: het te schrijven bestand, de voorvoegsels, het controleniveau, de regels per sectie en de regeleinden](shots/uu-encode.svg)

- *Voorvoegsels* voegen regels toe vóór de gegevens: de datum en tijd van het bestand, de gebruikte tekentabel, en
  statistiek.
- *Controleniveau* voegt controlesommen toe zodat beschadiging bij het decoderen kan worden gevonden: geen, van het
  hele bestand, van elke sectie, van elke regel, of de 64-bits.
- *Regels per sectie* is hoeveel regels gegevens in één sectie gaan.
- *Doelbestandsformaat* kiest hoe regels eindigen: zoals op DOS, of zoals op UNIX.

### Decoderen

`Ctrl+F8` decodeert het bestand onder de cursor naar de map die u opgeeft. Eén bestand kan meerdere gecodeerde
bestanden en hun secties in willekeurige volgorde bevatten.

- *Bestaande bestanden controleren* vraagt het voordat een bestand dat er al is, wordt vervangen.
- *Foutmeldingen tonen* toont elke fout die in de gegevens wordt gevonden.
- *Beschadigde bestanden bewaren* schrijft een bestand ook als zijn gegevens beschadigd waren.

## Controlesommen

Een controlelijst bevat een hash van elk bestand, zodat de bestanden later op beschadiging of wijziging kunnen worden
gecontroleerd.

![Het venster Controlesommen berekenen: vijf algoritmen, één lijst of een lijst per bestand, en de naam van de lijst](shots/checksums.svg)

*Bestand > Codering > Controlesommen > Berekenen* berekent de hash van de gemarkeerde bestanden, en van alles in een
gemarkeerde map.

- *Algoritme* is *MD5*, *SHA-1*, *SHA-256*, *SHA-512* of *BLAKE2b*.
- *Eén lijst voor alle bestanden* schrijft één lijst, met de naam op de regel *Lijstbestand*. *Elk bestand een eigen
  lijst* schrijft een lijst naast elk bestand.

*Verifiëren* leest de gemarkeerde lijsten, of de lijst onder de cursor, berekent opnieuw de hash van de bestanden die
ze noemen en meldt hoeveel er overeenkwamen. Bestanden die niet overeenkwamen of ontbreken, worden onder *Problemen*
vermeld.

De lijsten zijn die welke `md5sum`, `sha256sum` en verwanten schrijven en controleren, dus elke kant kan die van de
ander verifiëren. Het algoritme van een lijst blijkt uit zijn naam, zoals `.sha256sum`, `.sha256` of `SHA256SUMS`, en
anders uit de lengte van zijn hashes.

## Versleuteling

*Bestand > Codering > Versleuteling* versleutelt en ontsleutelt bestanden met GnuPG (`gpg`) of `age`. Een programma
dat niet is geïnstalleerd, is grijs.

![Het venster Bestanden versleutelen: het programma, een wachtzin of de sleutels van ontvangers, en twee opties](shots/encryption.svg)

*Versleutelen* werkt op de gemarkeerde bestanden, en op alles in een gemarkeerde map. Elk bestand wordt naast
zichzelf geschreven als `NAME.gpg` of `NAME.age`.

- *Programma* is *GnuPG (gpg)* of *age*.
- *Voor* een *Wachtzin*, twee keer getypt, of voor *Sleutels van ontvangers*. Ontvangers worden gescheiden door
  spaties: sleutel-ID's of vingerafdrukken voor gpg, sleutels of sleutelbestanden voor age. *Sleutels* kiest uit de
  sleutels van gpg.
- *ASCII-armor* schrijft de versleutelde bestanden als tekst; gpg noemt ze `NAME.asc`.
- *Originelen wissen* verwijdert elk bestand zodra zijn versleutelde kopie is geschreven.

*Ontsleutelen* werkt op de gemarkeerde versleutelde bestanden, of op het bestand onder de cursor, en schrijft elk
terug naast zichzelf onder zijn naam zonder de uitgang. Om een wachtzin wordt alleen gevraagd als een bestand er een
nodig heeft, en één keer voor allemaal.

## Tekst converteren

*Bestand > Codering > Tekst converteren* herschrijft de gemarkeerde tekstbestanden, of het bestand onder de cursor,
in een andere codering of met andere regeleinden. Elk bestand wordt ter plaatse gewijzigd.

![Het venster Tekstbestanden converteren: de codering om te schrijven, hoe andere bestanden te lezen, en de regeleinden](shots/convert-text.svg)

- *Codering* is de codering waarin de bestanden worden geschreven.
- *Niet-UTF-8 lezen als* is de codering die wordt aangenomen voor een bestand dat geen UTF-8 is en geen
  byte-order-mark heeft. Is er geen gekozen, dan blijft zo'n bestand met rust.
- *Regeleinden*: *Per regel behouden*, *LF (Unix)*, *CRLF (DOS, Windows)* of *CR (klassieke Mac)*.
- *Bestandstijden behouden* geeft elk herschreven bestand de tijd die het had.

Een bestand dat binair lijkt, een bestand waarvan de gekozen codering de tekst niet kan schrijven, en een zeer groot
bestand blijven met rust, en u krijgt te horen waarom. Een bestand dat ongewijzigd zou uitkomen, wordt niet
geschreven.

## Openen met

*Bestand > Openen met* opent het bestand onder de cursor in een van de toepassingen van het bureaublad, gekozen uit
een lijst van die welke het type aankunnen, de gebruikelijke eerst.

- *Andere toepassingen* toont elke andere geïnstalleerde toepassing.
- *Als standaard instellen* kiest de toepassing waarin het type voortaan opent, en opent niets.
- *Opdracht* vraagt om een eigen opdrachtregel. `!.!` daarin staat voor het bestand; zonder komt de naam van het
  bestand aan het einde. De opdracht draait in de console, en elke extensie houdt een geschiedenis bij van de
  gebruikte opdrachten.

Het heeft de `gio` van het bureaublad of de hulpmiddelen van KDE nodig; zie *Bureaubladintegratie* op de pagina
[Communicatie](settings.md#communicatie) van de instellingen. Een bestand op een server wordt eerst opgehaald. Wat
een toepassing wijzigt, wordt niet teruggestuurd; wat een *Opdracht* wijzigt wel, zodra de opdracht eindigt.

`Enter` op een bestand dat door geen enkele regel in `extensions.ini` wordt opgepakt, opent het ook in de toepassing
van het bureaublad, zolang *Andere bestanden aan bureaublad* is aangevinkt op de pagina
[Bestandspanelen](settings.md#bestandspanelen).

## Afdrukken

`Ctrl+F9`, of *Bestand > Afdrukken*, drukt de geselecteerde bestanden af na het te vragen. Ze gaan naar de printer
van het systeem via `lp`, of `lpr` waar er geen `lp` is, die afdrukken op `$PRINTER` of de standaardprinter. Mappen
worden overgeslagen, en de markering van elk bestand wordt opgeheven zodra het naar de printer is gegaan. De editor
drukt zijn tekst af met `F8`.
