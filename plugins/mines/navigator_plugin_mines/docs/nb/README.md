# Minesveiper

Minefeltspillet: noen av feltets ruter skjuler miner. Åpne hver rute som ikke er en mine; en rute du åpner, viser hvor mange miner som grenser til den. Åpner du en mine, er spillet tapt. Velg `≡ > Spill > Minesveiper`.

## Spille

Den første ruten din er aldri en mine, og den åpner et område å begynne fra. En rute uten miner rundt seg åpner også naborutene sine. Merk en rute du er sikker på, med et flagg; telleren over feltet viser minene som er igjen, minus flaggene dine.

| Mus | Hva den gjør |
|---|---|
| Venstre knapp | Åpner ruten. På et åpent tall der alle flaggene er satt, åpner den alle de andre rutene rundt det |
| Høyre knapp | Setter flagg på en rute; en gang til, et spørsmålstegn (se Oppsett); en gang til, ingenting |
| Midtknapp | Åpner rundt et åpent tall, slik venstre knapp gjør på det |

| Tast | Hva den gjør |
|---|---|
| Piltaster, `Home`, `End`, `PgUp`, `PgDn` | Flytter markøren |
| `Space`, `Enter` | Åpner ruten, eller rundt et åpent tall |
| `F`, `Ins` | Flagg, spørsmålstegn, ingenting |
| `F2` | Et nytt spill |
| `F4` | De beste tidene |
| `F5` | Oppsett |
| `Esc` | Lukker vinduet |

Klokken starter med den første ruten og stopper mens du er i et annet vindu.

## Beste tider

De ti beste tidene tas vare på for hvert felt. En tid som er god nok for listen, spør etter navnet ditt.

## Oppsett

| Valg | Hva det gjør |
|---|---|
| Felt | Nybegynner (9 × 9, 10 miner), Viderekommen (16 × 16, 40 miner), Ekspert (30 × 16, 99 miner) eller Tilpasset |
| Bredde, Høyde, Miner | Det tilpassede feltet: 5 til 30 bredt, 5 til 16 høyt, minst én mine og én ledig rute |
| Spørsmålstegn | Det andre høyreklikket på et flagg gjør det til et spørsmålstegn; av, fjerner det flagget |

OK starter et nytt spill. De lagres i `navigator.ini` under `[plugin_mines]`.
