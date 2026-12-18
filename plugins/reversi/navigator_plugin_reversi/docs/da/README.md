# Reversi

Et brætspil for to sider, mørk og lys. Spil mod computeren eller mod en anden person ved det samme tastatur. Vælg
`≡ > Spil > Reversi`.

## Reglerne

Hvert træk lægger en brik i din farve på et tomt felt, så den indeslutter en lige linje (vandret, lodret eller
diagonal) af den anden sides brikker mellem sig og en anden af dine brikker. Hver indesluttet brik vendes om til din
farve. Mørk trækker først. En side uden noget træk melder pas; når ingen af siderne kan trække, er spillet slut, og
siden med flest brikker vinder.

## Sådan spiller du

De felter, du kan trække til, er markeret med en lille prik.

| Tast | Hvad den gør |
|---|---|
| Piletasterne | Flyt markøren |
| `Enter`, `Space` | Spil på markørens felt |
| `Ctrl+Z`, `Alt+Backspace` | Fortryd: mod computeren tilbage til dit seneste træk |
| `F2` | Et nyt spil |
| `F4` | Dine resultater mod computeren |
| `F5` | Opsæt |
| `Esc` | Luk vinduet |

Et klik på et felt spiller der. Hver sides brikker tælles op over brættet. Under det fortæller vinduet, hvis tur det
er, hvilket felt computeren spillede, når en side melder pas, og hvem der vandt. Computerens seneste træk vises på en
anden farve.

## Resultater

De spil, du har vundet, tabt og spillet uafgjort mod computeren, gemmes for hver styrke.

## Opsæt

| Valg | Hvad det gør |
|---|---|
| Modstander | Computeren eller en anden person (I skiftes ved tastaturet) |
| Styrke | Let (ser ét træk frem og har ikke altid ret), Normal (tre træk frem), Stærk (tænker op til et sekund pr. træk, så langt frem, som den når) |
| Du spiller | Mørk, som starter, eller Lys |

OK starter et nyt spil. De gemmes i `navigator.ini` under `[plugin_reversi]`.
