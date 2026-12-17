# Assistent

De assistant-plugin vraagt Claude, het AI-model van Anthropic, om bestanden uit te leggen, een shell-opdracht te
schrijven voor wat u beschrijft, en commitberichten te schrijven. Hij verstuurt alleen iets wanneer u een van zijn
commando's kiest, en hij zegt vóór het eerste verzoek van een sessie wat hij verstuurt.

U hebt een API-sleutel van Anthropic nodig, uit de Claude Console (`console.anthropic.com`). Stel hem in via
`Opties > Instellingen > Assistent` met *API-sleutel...*, of in de omgevingsvariabele `ANTHROPIC_API_KEY`. Is het
opdrachtregelprogramma van Anthropic aangemeld (`ant auth login`), dan wordt dat gebruikt wanneer er geen sleutel is
ingesteld. Verzoeken worden in rekening gebracht bij het account van de sleutel.

## Commando's

| Commando | Waar | Wat het doet |
|---|---|---|
| *Dit bestand uitleggen* | `Hulpmiddelen > Plugins > Assistent`, het rechtsklikmenu van een bestand (onder *Plugins*) | Verstuurt het bestand onder de cursor en opent de uitleg van Claude in de viewer: wat het bestand is, hoe het in elkaar zit, wat opvalt |
| *Dit bestand samenvatten* | Hetzelfde | De kern van het bestand in een paar zinnen en de belangrijkste punten |
| *Opdracht uit beschrijving...* | `Hulpmiddelen > Plugins > Assistent` | Vraagt wat de opdracht moet doen, en zet de opdracht die Claude schrijft op de opdrachtregel, met een notitie die zegt wat ze doet. **Ze wordt niet uitgevoerd**: lees haar, pas haar zo nodig aan en druk zelf op `Enter` |
| *Bericht voorstellen (Assistent)...* | Het Commit-venster van de git-plugin, menu `Git` | Verstuurt wat gestaged is (`git diff --cached`) en zet het bericht dat Claude schrijft in de berichtregel. Bewerk het voordat u commit |

De antwoorden van *Uitleggen* en *Samenvatten* zijn Markdown-pagina's, bewaard in de cachemap van Navigator, zodat u
ze opnieuw kunt openen vanuit `Bekijkgeschiedenis`.

## Wat wordt verstuurd

- *Uitleggen* en *Samenvatten*: de naam van het bestand en de tekst ervan. Bij een bestand groter dan de limiet in de
  instellingen (aanvankelijk 256 KiB) wordt gevraagd: u kunt het eerste deel ervan versturen of niets. Binaire
  bestanden worden niet verstuurd.
- *Opdracht uit beschrijving*: wat u typte, het pad van de map van het actieve paneel, de naam van uw shell en van uw
  besturingssysteem. Geen bestandsnamen en geen bestandsinhoud.
- *Bericht voorstellen*: de gestagede wijzigingen, tot dezelfde limiet.

Het eerste verzoek van elke Navigator-sessie vraagt vóór het versturen, met wat er wordt verstuurd en het model.
Niets wordt verstuurd wanneer Navigator start, wanneer een map wordt getoond of wanneer u een bestand bekijkt.

Weigert het model te antwoorden, dan wordt u dat gemeld. Met Opus en Sonnet draagt het verzoek de fallback aan de
serverkant van Anthropic: weigert een model om veiligheidsredenen, dan antwoordt in plaats daarvan een ander model
dat Anthropic kiest, binnen hetzelfde verzoek.

## Instellingen

`Opties > Instellingen > Assistent`:

| Instelling | Wat hij doet |
|---|---|
| *Model* | Claude Opus 5.5 (het krachtigste, aanvankelijk), Sonnet 5.5 (sneller, de helft van de prijs) of Haiku 5.5 (het snelste en goedkoopste) |
| *Inspanning* | Hoeveel het model nadenkt voordat het antwoordt. Aanvankelijk *Gemiddeld*; *Hoog* is trager en kost meer, *Laag* is sneller |
| *Maximaal verzonden van een bestand* | De limiet in KiB waarboven over een bestand wordt gevraagd |
| *Vóór het eerste verzoek van een sessie vragen* | Uit: er wordt niets gevraagd, tenzij een bestand te groot is |
| *API-sleutel...* | Stelt de sleutel in, bewaard in de sleutelbos van het bureaublad wanneer *Opslaan in sleutelbos* is aangevinkt, anders als platte tekst in `navigator.ini`. Een lege sleutel verwijdert hem. De regel ernaast zegt waar de gebruikte sleutel vandaan komt |
