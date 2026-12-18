# Sudoku

Fyll rutnätet så att varje rad, varje kolumn och varje 3 × 3-låda innehåller siffrorna 1 till 9 en gång var. Välj
`≡ > Spel > Sudoku`. Varje sudoku skapas på nytt och har exakt en lösning.

## Att spela

| Tangent | Vad den gör |
|---|---|
| Piltangenterna | Flyttar markören (förbi en kant, runt till andra sidan) |
| `1`–`9` | Skriver in siffran; samma siffra igen tar bort den |
| `Del`, `Backspace`, `0` | Tömmer rutan |
| `Ins`, `P` | Blyertsläge på eller av: siffror blir då anteckningar |
| `Alt+1`–`Alt+9` | En anteckning, i vilket läge som helst |
| `F3` | Tips |
| `F6` | Kontrollera |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Ångra / Gör om |
| `F2` | Ny sudoku |
| `F4` | Bästa tider |
| `F5` | Spelinställningar |
| `Esc` | Stänger fönstret |

Ett klick väljer en ruta. Sudokuns egna siffror är feta och kan inte ändras. En siffra som krockar med en annan i sin
rad, kolumn eller låda visas i rött, och varje ruta som har siffran vid markören markeras.

**Anteckningar**: små siffror i en ruta (högst tre visas; raden under rutnätet listar alla anteckningar i markörens
ruta). När du skriver in en siffra tas den bort ur anteckningarna runt omkring.

**Tips** fyller i en ruta och säger varför: den enda siffra som passar där, eller den enda plats som är kvar för en
siffra i dess rad, kolumn eller låda. **Kontrollera** markerar de rutor som fyllts i fel, fram till ditt nästa drag.

## Att återvända till en sudoku

Stäng fönstret, eller avsluta Navigator, med en sudoku oavslutad, så kommer den tillbaka som du lämnade den
(anteckningar, tid och allt) nästa gång du öppnar Sudoku. `F2` startar en ny i stället.

## Bästa tider

De tio bästa tiderna sparas för varje svårighetsgrad. En sudoku som lösts med tips rankas inte.

## Spelinställningar

| Svårighetsgrad | Vad som krävs för att lösa den |
|---|---|
| Lätt | Bara rutor där en enda siffra passar; minst 36 siffror givna |
| Medel | Även siffror med en enda plats kvar i en rad, kolumn eller låda |
| Svår | Mer än så: par, kedjor eller att pröva en siffra |

OK skapar en ny sudoku. Den sparas i `navigator.ini` som `difficulty` under `[plugin_sudoku]`.
