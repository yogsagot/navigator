# Reversi

Et brettspill for to sider, mørk og lys. Spill mot datamaskinen, eller mot en annen person ved det samme tastaturet. Velg `≡ > Spill > Reversi`.

## Reglene

Hvert trekk setter en brikke i din farge på en tom rute slik at den fanger en rett linje (vannrett, loddrett eller diagonalt) av den andre sidens brikker mellom seg og en annen av dine brikker. Hver brikke som fanges, snus til din farge. Mørk begynner. En side uten mulige trekk står over; når ingen av sidene kan trekke, er spillet slutt, og siden med flest brikker vinner.

## Spille

Rutene der du kan trekke, er merket med en liten prikk.

| Tast | Hva den gjør |
|---|---|
| Piltaster | Flytter markøren |
| `Enter`, `Space` | Spiller på ruten markøren står på |
| `Ctrl+Z`, `Alt+Backspace` | Angre: mot datamaskinen, tilbake til ditt siste trekk |
| `F2` | Et nytt spill |
| `F4` | Resultatene dine mot datamaskinen |
| `F5` | Oppsett |
| `Esc` | Lukker vinduet |

Et klikk på en rute spiller der. Brikkene til hver side telles opp over brettet. Under det forteller vinduet hvem som har trekket, hvilken rute datamaskinen spilte, når en side står over, og hvem som vant. Datamaskinens siste trekk vises på en annen farge.

## Resultater

Spillene du har vunnet, tapt og spilt uavgjort mot datamaskinen, tas vare på for hver styrke.

## Oppsett

| Valg | Hva det gjør |
|---|---|
| Motstander | Datamaskinen, eller En annen person (dere bytter på ved tastaturet) |
| Styrke | Lett (ser ett trekk fram, og har ikke alltid rett), Normal (tre trekk fram), Sterk (tenker opptil et sekund per trekk, så langt fram som den rekker) |
| Du spiller | Mørk, som begynner, eller Lys |

OK starter et nytt spill. De lagres i `navigator.ini` under `[plugin_reversi]`.
