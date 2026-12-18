# Slange

Styr en slange rundt på spillefeltet hen til dens mad. Hver bid gør den ét led længere og giver point; kører den ind i
muren eller ind i sig selv, er spillet slut. Vælg `≡ > Spil > Slange`.

## Sådan spiller du

Spillet venter på den første piletast. Derefter bliver slangen ved i den retning, den sidst blev drejet:

| Tast | Hvad den gør |
|---|---|
| Piletasterne | Drej. To hurtige drejninger huskes begge, så en stram U-vending lykkes; at dreje lige tilbage ignoreres |
| `Space`, `F3` | Pause, eller fortsæt (en pil fortsætter også) |
| `F2` | Et nyt spil |
| `F4` | De bedste resultater |
| `F5` | Opsæt |
| `Esc` | Luk vinduet |

Spillet holder selv pause, når du skifter til et andet vindue. Point, slangens længde, hastigheden og det bedste
resultat indtil nu vises over spillefeltet. Fylder du hele spillefeltet, vinder du.

## Point

En bid giver hastigheden i point (1 til 9), det dobbelte med mure: hurtigere og sværere spil giver flere point.

## Bedste resultater

De ti bedste spil gemmes, med og uden mure hver for sig. Et spil, der er godt nok til listen, beder om dit navn.

## Opsæt

| Valg | Hvad det gør |
|---|---|
| Hastighed | 1 (langsomst) til 9 |
| Mure | Til: spillefeltets kant afslutter spillet. Fra: slangen kommer ud i den modsatte side (og scorer det halve) |

OK starter et nyt spil. Begge gemmes i `navigator.ini` under `[plugin_snake]` (`speed`, `walls`).
