# Joc del quinze

El trencaclosques de peces lliscants: peces numerades en un quadrat amb un forat, que cal tornar a fer lliscar fins a
posar-les en ordre, l'1 a dalt a l'esquerra i el forat a baix a la dreta. Trieu `≡ > Jocs > Quinze`.

## Com es juga

- Una tecla de fletxa fa lliscar cap al forat la peça que hi ha al costat: `Left` mou cap a l'esquerra la peça que és
  a la dreta del forat.
- Un clic sobre qualsevol peça de la fila o la columna del forat la fa lliscar, juntament amb les peces que hi ha entre
  ella i el forat, una posició cadascuna.
- Una peça que ja és al seu lloc es dibuixa d'un altre color.

Els moviments i el temps es mostren damunt del tauler. El rellotge comença amb el primer moviment i s'atura mentre sou
en una altra finestra. Totes les barreges tenen solució.

| Tecla | Què fa |
|---|---|
| `F2` | Un joc nou |
| `F4` | Les millors puntuacions |
| `F5` | Configura el joc |
| `Esc` | Tanca la finestra |

El mateix és al menú *Joc* de la finestra i al seu menú del botó dret.

## Millors puntuacions

Es conserven les deu millors partides de cada mida de tauler: primer les de menys moviments, amb el temps al costat.
Una partida prou bona per entrar a la llista us demana el nom.

## Configura

La mida del tauler: 3 × 3 (vuit peces), 4 × 4 (el quinze clàssic), 5 × 5 o 6 × 6. D'acord hi comença un joc nou. Es
desa a `navigator.ini` com a `size` sota `[plugin_fifteen]`.
