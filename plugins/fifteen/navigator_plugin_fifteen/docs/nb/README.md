# Femtenspill

Skyvepuslespillet: nummererte brikker i en firkant med én tom plass, som skal skyves tilbake i rekkefølge, med 1
øverst til venstre og den tomme plassen nederst til høyre. Velg `≡ > Spill > Femtenspill`.

## Spille

- En piltast skyver brikken ved siden av den tomme plassen inn i den: `Left` flytter brikken til høyre for den tomme
  plassen mot venstre.
- Et klikk på en brikke i den tomme plassens rad eller kolonne skyver den og brikkene mellom den og den tomme
  plassen, ett steg hver.
- En brikke som allerede står på plassen sin, tegnes i en annen farge.

Trekkene og tiden vises over brettet. Klokken starter med det første trekket og stopper mens du er i et annet vindu.
Hver stokking kan løses.

| Tast | Hva den gjør |
|---|---|
| `F2` | Et nytt spill |
| `F4` | De beste resultatene |
| `F5` | Oppsett |
| `Esc` | Lukker vinduet |

De samme finnes i vinduets *Spill*-meny og i høyreklikkmenyen.

## Beste resultater

De ti beste spillene for hver brettstørrelse tas vare på: færrest trekk først, med tiden ved siden av. Et spill som er
godt nok for listen, spør etter navnet ditt.

## Oppsett

Brettets størrelse: 3 × 3 (åtte brikker), 4 × 4 (det klassiske femtenspillet), 5 × 5 eller 6 × 6. OK starter et nytt
spill på det. Den lagres i `navigator.ini` som `size` under `[plugin_fifteen]`.
