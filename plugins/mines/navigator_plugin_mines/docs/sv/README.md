# Minröjare

Minfältsspelet: några av fältets rutor döljer minor. Öppna varje ruta som inte är en mina; en ruta du öppnar visar
hur många minor som gränsar till den. Öppnar du en mina är spelet förlorat. Välj `≡ > Spel > Minröjare`.

## Att spela

Din första ruta är aldrig en mina och öppnar ett område att börja från. En ruta utan minor runt sig öppnar även sina
grannar. Markera en ruta du är säker på med en flagga; räknaren ovanför fältet visar de minor som är kvar, minus dina
flaggor.

| Mus | Vad den gör |
|---|---|
| Vänster knapp | Öppnar rutan. På en öppen siffra vars flaggor alla är utsatta öppnar den alla andra rutor runt den |
| Höger knapp | Flaggar en ruta; igen, ett frågetecken (se *Spelinställningar*); igen, ingenting |
| Mittenknappen | Öppnar runt en öppen siffra, som vänster knapp gör på den |

| Tangent | Vad den gör |
|---|---|
| Piltangenterna, `Home`, `End`, `PgUp`, `PgDn` | Flyttar markören |
| `Space`, `Enter` | Öppnar rutan, eller runt en öppen siffra |
| `F`, `Ins` | Flagga, frågetecken, ingenting |
| `F2` | Nytt: ett nytt spel |
| `F4` | Bästa tider |
| `F5` | Spelinställningar |
| `Esc` | Stänger fönstret |

Klockan startar med den första rutan och stannar medan du är i ett annat fönster.

## Bästa tider

De tio bästa tiderna sparas för varje fält. En tid som är tillräckligt bra för listan frågar efter ditt namn.

## Spelinställningar

| Val | Vad det gör |
|---|---|
| Fält | Nybörjare (9 × 9, 10 minor), Medel (16 × 16, 40 minor), Expert (30 × 16, 99 minor) eller Anpassat |
| Bredd, Höjd, Minor | Det anpassade fältet: 5 till 30 brett, 5 till 16 högt, minst en mina och en fri ruta |
| Frågetecken | Ett andra högerklick på en flagga gör den till ett frågetecken; avstängt tar det bort flaggan |

OK startar ett nytt spel. De sparas i `navigator.ini` under `[plugin_mines]`.
