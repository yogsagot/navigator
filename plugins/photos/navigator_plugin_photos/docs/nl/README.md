# Foto's

De plugin photos toont in de panelen wat de EXIF van een afbeelding zegt, hernoemt afbeeldingen naar wanneer ze
gemaakt zijn en zet veel afbeeldingen tegelijk om. Hij heeft Pillow nodig, de beeldbibliotheek van Python
(`pip install Pillow`); zonder die zijn de opdrachten grijs en zeggen ze dat.

## In de panelen

Het venster *Kolommen instellen* (`Alt+K`) heeft voor de gedetailleerde weergave drie kolommen, aanvankelijk uit:

| Kolom | Wat ze toont |
|---|---|
| *Gemaakt* | Wanneer de afbeelding gemaakt is, zoals de camera het vastlegde |
| *Camera* | Merk en model van de camera |
| *Pixels* | Breedte en hoogte, zoals de afbeelding gezien wordt (een afbeelding die de camera als gedraaid vastlegde, wordt gedraaid getoond) |

`Alt+B` (sorteervolgorde) heeft *op opnamedatum*: de afbeeldingen vanaf de oudste, daarna de bestanden die niet
zeggen wanneer ze gemaakt zijn.

De afbeeldingen worden alleen gelezen zolang een van deze kolommen getoond wordt of het paneel op opnamedatum
gesorteerd is, dus de plugin kost niets in een map waar u ze niet gebruikt. JPEG-, TIFF-, PNG-, WebP- en (met de
plugins van Pillow daarvoor) HEIC- en AVIF-afbeeldingen worden gelezen.

## Hernoemen op opnamedatum

Selecteer de afbeeldingen en kies `Hulpmiddelen > Plugins > Foto's (EXIF) > Hernoemen op opnamedatum...`, of
hetzelfde item in het rechtsklikmenu van een afbeelding (onder *Plugins*). Dat opent het venster Meervoudig hernoemen
(`Alt+A`) met de opnamedatum van elke afbeelding als haar tijd en het naammasker `[Y]-[M]-[D]_[h][m][s]`, zodat
`IMG_4021.jpg` `2026-07-14_183302.jpg` wordt. Alles wat het venster doet, is er: het masker wijzigen
(`[Y][M][D]_[C:3]`, `[N]_[Y]`...), elke nieuwe naam zien voordat er iets hernoemd wordt, en het hernoemen ongedaan
maken met `Ctrl+Z`. Een afbeelding die niet zegt wanneer ze gemaakt is, gebruikt de tijd van haar bestand.

Het masker waarmee u hier begon, wordt niet bewaard als dat van het venster zelf: de volgende `Alt+A` begint met wat u
daar het laatst gebruikte.

## Afbeeldingen omzetten

Selecteer de afbeeldingen en kies `Hulpmiddelen > Plugins > Foto's (EXIF) > Afbeeldingen omzetten...`:

| Keuze | Wat het doet |
|---|---|
| *Rechtop zetten* | Draait elke afbeelding zoals de camera vastlegde dat hij werd vastgehouden, zodat ze overal goed rechtop staat |
| *Verkleinen* | Verkleint een afbeelding waarvan de langste zijde meer is dan het opgegeven aantal pixels; een kleinere blijft zoals ze is |
| *Metadata verwijderen* | Laat de EXIF (camera, instellingen, de plaats waar ze gemaakt is) en het kleurprofiel weg. Doe dit voordat u afbeeldingen deelt |
| *Bestandstijden behouden* | De nieuwe bestanden houden de wijzigingstijden van de originelen |
| *Bestandsformaat* | Slaat op als JPEG, PNG, WebP of TIFF, of elk in zijn eigen formaat |
| *Kwaliteit* | Voor JPEG en WebP: 95 is nauwelijks van het origineel te onderscheiden, lager is kleiner |
| *Schrijven* | Over de originelen, of als nieuwe bestanden met het achtervoegsel aan de naam toegevoegd (`photo_edited.jpg`) |

Een JPEG opnieuw opslaan kost elke keer wat kwaliteit, wat er ook gekozen is. Omzetten naar een ander formaat schrijft
een nieuw bestand (`photo.png`) en laat het origineel staan. Elke afbeelding wordt in haar geheel geschreven of
helemaal niet: een die mislukt, wordt aan het einde vermeld, en de andere worden afgemaakt.
