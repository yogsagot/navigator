# API-client

![Een verzoek in de API-client: de methode en de URL, de omgeving, de pagina's van het verzoek en de JSON die terugkwam](shots/api-request.svg)

De API-client verstuurt HTTP-verzoeken en toont wat er terugkomt, zoals Postman en Bruno dat doen. Hij bewaart
verzoeken zoals Bruno dat doet: een **collectie** is een map met een bestand `bruno.json`, en elk verzoek is daarin
een tekstbestand `.bru`, zodat een collectie in een paneel kan worden doorgebladerd, in git kan worden bewaard en ook
in Bruno kan worden geopend.

`Enter` op een `.bru`-bestand opent het verzoek in zijn venster. *Hulpmiddelen > Plugins > API-client* bevat de
rest:

| Item | Wat het doet |
|---|---|
| *Nieuw verzoek...* | Een verzoek in de map van het paneel, met een naam die in een venster wordt gevraagd. Een map die in geen collectie zit, wordt er een |
| *cURL importeren...* | Een geplakte `curl`-opdracht, geopend als nieuw verzoek |
| *Postman importeren...* | Een Postman-collectie (v2.1), omgezet in een collectie in een nieuwe map in de map van het paneel |
| *OpenAPI importeren...* | Een OpenAPI 3-document (JSON of YAML), omgezet in een collectie: een verzoek per operatie, een map per tag, een omgeving per server |
| *Omgevingen...* | De omgevingen van de collectie waarin het paneel staat |
| *Geschiedenis...* | Wat er is verstuurd, het nieuwste eerst |

## Het verzoekvenster

De bovenste regel bevat de methode, de URL en *Verzenden*; de regel eronder de **omgeving** waaruit de
`{{variables}}` van het verzoek worden ingevuld. Daaronder staan de pagina's van het verzoek:

- *Parameters*: de query. Die volgt de URL, en de URL volgt hem.
- *Headers*: de eigen headers van het verzoek. Die van zijn mappen en van de collectie (`folder.bru`,
  `collection.bru`) worden bij het versturen toegevoegd, waarbij die van het verzoek zelf winnen.
- *Body*: het soort -- geen, JSON, tekst, XML, een URL-gecodeerd formulier of een multipart-formulier -- en de
  tekst, in de editor, of de velden. Een multipart-veld met de waarde `@file(path)` verstuurt dat bestand.
- *Authenticatie*: geen, *inherit* (die van de map of de collectie), Basic, Bearer, een API-sleutel in een header of
  in de query, of OAuth2-client credentials, waarvan het token één keer wordt opgehaald en bewaard tot het verloopt.
- *Variabelen*: de eigen variabelen van het verzoek.

Op een pagina met regels voegt `Ins` er een toe, bewerkt `Enter` hem, verwijdert `Del` hem en schakelt `Space` hem
tussen verstuurd en bewaard maar niet verstuurd, zoals de knoppen naast de lijst dat doen.

Onder de pagina's staat wat er terugkwam: de status, de tijd die het kostte en de grootte, dan de body -- JSON
ingesprongen en gekleurd, Markdown en HTML getoond zoals `F3` ze toont -- en de headers. Een variabele die nergens
wordt ingesteld, wordt naast de omgeving genoemd en verstuurd zoals ze geschreven is.

| Toets | Wat deze doet |
|---|---|
| `Ctrl+Enter` | Het verzoek versturen. *Verzoek > Stoppen* stopt het |
| `F2` | Het verzoek opslaan in zijn `.bru`-bestand. Een verzoek dat nooit is opgeslagen, vraagt om een naam |
| `F3` | De body van het antwoord in een viewervenster |
| `Shift+F3` | Een JSON-body als de gegevensboom van `F3` |
| `Shift+F2` | De body van het antwoord in een bestand opslaan |

*Verzoek > Kopiëren als cURL* zet het verzoek als `curl`-opdracht op het klembord, met de variabelen ingevuld en de
authenticatie toegevoegd. Bij het opslaan blijft bewaard wat het venster niet toont: een collectie die in Bruno is
gemaakt, houdt haar scripts en tests, die de API-client niet uitvoert.

## Variabelen en omgevingen

`{{name}}` in de URL, een header, een veld of de body wordt bij het versturen ingevuld uit de eerste van deze
plaatsen die hem instelt: de eigen variabelen van het verzoek, die van zijn mappen (de dichtstbijzijnde eerst), de
gekozen omgeving en ten slotte die van de collectie zelf. `{{process.env.NAME}}` leest het bestand `.env` naast
`bruno.json`, en daarna de eigen omgeving van Navigator.

*Omgevingen...* toont de omgevingen van de collectie (`environments/NAME.bru`) en de variabelen van elk ervan. Een
variabele die als *Geheim* is gemarkeerd, bewaart haar waarde in de sleutelbos van het bureaublad, nooit in het
bestand: het bestand noemt alleen haar naam, zodat een collectie kan worden gedeeld zonder haar wachtwoorden en
tokens. Zonder sleutelbos zet u de waarde van een geheim onder dezelfde naam in het bestand `.env`.

## Geschiedenis

Elk verstuurd verzoek wordt bewaard samen met wat het terugkreeg. *Geschiedenis...* toont ze; het filter houdt de
regels over die bevatten wat erin wordt getypt. `Enter` opent een verzoek zoals het is verstuurd, niet opgeslagen,
met zijn antwoord erbij; `F3` toont het antwoord; `Del` verwijdert het item. *Geschiedenis wissen*, op de pagina
*Opstarten* van *Opties > Instellingen*, maakt haar bij elke start leeg, zoals de eigen geschiedenissen van Navigator.

## In de panelen

De kolom *Methode*, aangevinkt in *Kolommen instellen*, toont de methode van elk verzoek naast de naam. Een
rechterklik op een `.bru`-bestand biedt *Openen in API-client* en *Kopiëren als cURL* aan, het verzoek zoals het
geschreven is.

## Instellingen

*Opties > Instellingen > API-client* bevat de time-out, of omleidingen worden gevolgd en certificaten gecontroleerd,
de grootste antwoordbody die wordt gelezen, hoeveel verzoeken de geschiedenis bewaart en of `Enter` op een
`.bru`-bestand het hier opent. De plug-in heeft `httpx` nodig; zonder wordt er niets verstuurd, en het
verzoekvenster zegt wat er moet worden geïnstalleerd.
