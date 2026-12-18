# Serp

Guieu una serp pel camp fins al seu menjar. Cada mossegada l'allarga una peça i puntua; si xoca amb la paret o amb ella
mateixa, la partida s'acaba. Trieu `≡ > Jocs > Serp`.

## Com es juga

El joc espera la primera tecla de fletxa. Aleshores la serp continua en la direcció cap a on se l'ha girat per última
vegada:

| Tecla | Què fa |
|---|---|
| Fletxes | Giren. Dos girs ràpids es conserven tots dos, de manera que un gir en U ajustat funciona; girar directament enrere s'ignora |
| `Space`, `F3` | Pausa, o continua (una fletxa també continua) |
| `F2` | Un joc nou |
| `F4` | Les millors puntuacions |
| `F5` | Configura |
| `Esc` | Tanca la finestra |

El joc es posa en pausa tot sol sempre que canvieu a una altra finestra. Els punts, la llargada de la serp, la velocitat
i el rècord fins ara es mostren damunt del camp. Si ompliu tot el camp, guanyeu.

## Puntuació

Una mossegada puntua la velocitat (d'1 a 9), el doble amb parets: les partides més ràpides i més difícils puntuen més.

## Millors puntuacions

Es conserven les deu millors partides, amb parets i sense per separat. Una partida prou bona per entrar a la llista us
demana el nom.

## Configura

| Opció | Què fa |
|---|---|
| Velocitat | D'1 (la més lenta) a 9 |
| Parets | Amb parets: la vora del camp acaba la partida. Sense: la serp surt per l'altre costat (i puntua la meitat) |

D'acord comença un joc nou. Totes dues es desen a `navigator.ini` sota `[plugin_snake]` (`speed`, `walls`).
