# Pescamines

El joc del camp de mines: algunes caselles del camp amaguen mines. Obriu totes les caselles que no són mines; una
casella oberta diu quantes mines la toquen. Si obriu una mina, perdeu la partida. Trieu `≡ > Jocs > Pescamines`.

## Com es juga

La primera casella mai no és una mina, i obre una zona des d'on començar. Una casella sense cap mina al voltant obre
també les veïnes. Marqueu amb una bandera una casella de la qual esteu segurs; el comptador damunt del camp mostra les
mines que queden, menys les vostres banderes.

| Ratolí | Què fa |
|---|---|
| Botó esquerre | Obre la casella. Sobre un número obert amb totes les banderes posades, obre totes les altres caselles del voltant |
| Botó dret | Posa una bandera a la casella; un altre cop, un signe d'interrogació (vegeu Configura); un altre cop, res |
| Botó del mig | Obre al voltant d'un número obert, com hi fa el botó esquerre |

| Tecla | Què fa |
|---|---|
| Fletxes, `Home`, `End`, `PgUp`, `PgDn` | Mouen el cursor |
| `Space`, `Enter` | Obre la casella, o al voltant d'un número obert |
| `F`, `Ins` | Bandera, signe d'interrogació, res |
| `F2` | Un joc nou |
| `F4` | Els millors temps |
| `F5` | Configura |
| `Esc` | Tanca la finestra |

El rellotge comença amb la primera casella i s'atura mentre sou en una altra finestra.

## Millors temps

Es conserven els deu millors temps de cada camp. Un temps prou bo per entrar a la llista us demana el nom.

## Configura

| Opció | Què fa |
|---|---|
| Camp | Principiant (9 × 9, 10 mines), Intermedi (16 × 16, 40 mines), Expert (30 × 16, 99 mines) o Personalitzat |
| Amplada, Alçada, Mines | El camp personalitzat: de 5 a 30 d'amplada, de 5 a 16 d'alçada, almenys una mina i una casella lliure |
| Signes d'interrogació | El segon clic dret sobre una bandera hi posa un signe d'interrogació; desactivat, treu la bandera |

D'acord comença un joc nou. Es desen a `navigator.ini` sota `[plugin_mines]`.
