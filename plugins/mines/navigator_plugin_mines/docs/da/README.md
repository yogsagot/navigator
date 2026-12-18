# Miner

Minestrygerspillet: nogle af spillefeltets felter skjuler miner. Åbn alle felter, der ikke er miner; et felt, du
åbner, fortæller, hvor mange miner der rører det. Åbner du en mine, er spillet tabt. Vælg `≡ > Spil > Miner`.

## Sådan spiller du

Dit første felt er aldrig en mine og åbner et område at begynde fra. Et felt uden miner omkring sig åbner også sine
naboer. Marker et felt, du er sikker på, med et flag; tælleren over spillefeltet viser de resterende miner minus dine
flag.

| Mus | Hvad den gør |
|---|---|
| Venstre knap | Åbner feltet. På et åbent tal, hvis flag alle er sat, åbnes alle andre felter omkring det |
| Højre knap | Sætter et flag på et felt; igen, et spørgsmålstegn (se Opsæt); igen, ingenting |
| Midterste knap | Åbner omkring et åbent tal, som venstre knap gør på det |

| Tast | Hvad den gør |
|---|---|
| Piletasterne, `Home`, `End`, `PgUp`, `PgDn` | Flyt markøren |
| `Space`, `Enter` | Åbn feltet, eller omkring et åbent tal |
| `F`, `Ins` | Flag, spørgsmålstegn, ingenting |
| `F2` | Et nyt spil |
| `F4` | De bedste tider |
| `F5` | Opsæt |
| `Esc` | Luk vinduet |

Uret starter ved det første felt og står stille, mens du er i et andet vindue.

## Bedste tider

De ti bedste tider gemmes for hvert spillefelt. En tid, der er god nok til listen, beder om dit navn.

## Opsæt

| Valg | Hvad det gør |
|---|---|
| Felt | Begynder (9 × 9, 10 miner), Øvet (16 × 16, 40 miner), Ekspert (30 × 16, 99 miner) eller Tilpasset |
| Bredde, Højde, Miner | Det tilpassede spillefelt: 5 til 30 bredt, 5 til 16 højt, mindst én mine og ét frit felt |
| Spørgsmålstegn | Et flags andet højreklik gør det til et spørgsmålstegn; slået fra fjerner det flaget |

OK starter et nyt spil. De gemmes i `navigator.ini` under `[plugin_mines]`.
