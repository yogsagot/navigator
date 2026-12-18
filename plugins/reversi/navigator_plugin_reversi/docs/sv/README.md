# Reversi

Ett brädspel för två sidor, mörk och ljus. Spela mot datorn eller mot en annan person vid samma tangentbord. Välj
`≡ > Spel > Reversi`.

## Reglerna

Varje drag lägger en bricka i din färg på en tom ruta så att den stänger in en rak linje (vågrätt, lodrätt eller
diagonalt) av den andra sidans brickor mellan sig och en annan av dina brickor. Varje instängd bricka vänds till din
färg. Mörk börjar. En sida utan drag passar; när ingen av sidorna kan dra är spelet slut och den sida som har flest
brickor vinner.

## Att spela

Rutorna där du kan dra är markerade med en liten prick.

| Tangent | Vad den gör |
|---|---|
| Piltangenterna | Flyttar markören |
| `Enter`, `Space` | Spelar på markörens ruta |
| `Ctrl+Z`, `Alt+Backspace` | Ångra: mot datorn, tillbaka till ditt senaste drag |
| `F2` | Nytt: ett nytt spel |
| `F4` | Ditt resultat mot datorn |
| `F5` | Spelinställningar |
| `Esc` | Stänger fönstret |

Ett klick på en ruta spelar där. Varje sidas brickor räknas ovanför brädet. Under det säger fönstret vems drag det
är, vilken ruta datorn spelade, när en sida passar och vem som vann. Datorns senaste drag visas i en annan färg.

## Resultat

De partier du har vunnit, förlorat och spelat oavgjort mot datorn sparas för varje styrka.

## Spelinställningar

| Val | Vad det gör |
|---|---|
| Motståndare | Datorn, eller en annan person (ni turas om vid tangentbordet) |
| Styrka | Lätt (ser ett drag framåt och har inte alltid rätt), Normal (tre drag framåt), Stark (tänker upp till en sekund per drag, så långt framåt den hinner) |
| Du spelar | Mörk, som börjar, eller Ljus |

OK startar ett nytt spel. De sparas i `navigator.ini` under `[plugin_reversi]`.
