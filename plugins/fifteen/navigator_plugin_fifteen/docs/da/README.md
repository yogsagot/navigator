# Femtenspil

Skydepuslespillet: nummererede brikker i et kvadrat med ét tomt felt, som skal skubbes tilbage i rækkefølge, 1 øverst
til venstre og det tomme felt nederst til højre. Vælg `≡ > Spil > Femtenspil`.

## Sådan spiller du

- En piletast skubber brikken ved siden af det tomme felt ind i det: `Left` flytter brikken til højre for det tomme
  felt til venstre.
- Et klik på en vilkårlig brik i det tomme felts række eller kolonne skubber den og brikkerne mellem den og det tomme
  felt én plads hver.
- En brik, der allerede står på sin plads, tegnes i en anden farve.

Træk og tid vises over brættet. Uret starter ved første træk og står stille, mens du er i et andet vindue. Hver
blanding kan løses.

| Tast | Hvad den gør |
|---|---|
| `F2` | Et nyt spil |
| `F4` | De bedste resultater |
| `F5` | Opsæt spillet |
| `Esc` | Luk vinduet |

Det samme findes i vinduets menu *Spil* og i dets højrekliksmenu.

## Bedste resultater

De ti bedste spil for hver brætstørrelse gemmes: færrest træk først, tiden ved siden af. Et spil, der er godt nok til
listen, beder om dit navn.

## Opsæt

Brættets størrelse: 3 × 3 (otte brikker), 4 × 4 (det klassiske femtenspil), 5 × 5 eller 6 × 6. OK starter et nyt spil
på det. Den gemmes i `navigator.ini` som `size` under `[plugin_fifteen]`.
