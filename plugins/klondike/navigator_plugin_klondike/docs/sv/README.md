# Klondike-patiens

Patiensen för en spelare. Välj `≡ > Spel > Klondike-patiens`.

## Reglerna

Kortleken läggs ut i sju kolumner, där det sista kortet i varje ligger med framsidan upp; resten är talongen, uppe
till vänster. Flytta upp alla 52 korten till de fyra grundhögarna, uppe till höger: var och en börjar med ett ess och
byggs uppåt i en och samma färg till kungen.

- I kolumnerna läggs ett kort på ett kort som är ett steg högre och av den andra färgen (en röd 7 på en svart 8). En
  följd som byggts så flyttas tillsammans.
- En tom kolumn tar bara emot en kung (med det som byggts på den).
- När en kolumns uppvända kort flyttas bort vänds kortet under dem upp.
- Talongen lägger ut kort på slänghögen bredvid sig, ett kort i taget eller tre (se *Spelinställningar*); bara
  slänghögens översta kort kan spelas. När talongen är tom tar den tillbaka slänghögen och lägger ut igen.

## Att spela

Med musen: klicka på ett kort för att ta upp det tillsammans med korten som ligger på det; klicka på en hög för att
lägga dem där. Ett klick på talongen drar. Ett dubbelklick skickar ett kort till dess grundhög.

| Tangent | Vad den gör |
|---|---|
| `Left`, `Right` | Flyttar markören från hög till hög |
| `1`–`7` | Går till den kolumnen |
| `Up`, `Down` | I en kolumn: kortet som ska tas upp (och med det korten under det) |
| `Enter` | Tar upp, eller lägger ned på markörens hög |
| `Esc` | Lägger tillbaka det du tagit upp (om inget är upptaget: stänger fönstret) |
| `Space` | Drar från talongen |
| `F`, `Ins` | Skickar markörens kort till dess grundhög |
| `Ctrl+Z`, `Alt+Backspace` | Ångra |
| `F3` | Lägg upp resten: när alla kort ligger med framsidan upp går allt som är kvar upp av sig självt |
| `F2` | Ny giv |
| `F4` | Resultat |
| `F5` | Spelinställningar |

Det du tagit upp visas i gult. En kolumns nedvända kort är hopvikta till ett kort med deras antal på. Dragen och
tiden visas ovanför bordet; klockan startar med ditt första drag och stannar medan du är i ett annat fönster.

## Resultat

För varje sätt att dra: spelade och vunna givar, den snabbaste vinsten och vinsten på minst antal drag. En giv räknas
som spelad så snart du har gjort ett drag i den.

## Spelinställningar

*Dra*: *Ett kort i taget* eller *Tre kort i taget (svårare)*. OK ger om. Det sparas i `navigator.ini` som `draw` under
`[plugin_klondike]`.
