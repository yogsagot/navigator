# Reversi

Un joc de tauler per a dos bàndols, les negres i les blanques. Jugueu contra l'ordinador, o contra una altra persona
al mateix teclat. Trieu `≡ > Jocs > Reversi`.

## Les regles

Cada jugada posa una fitxa del vostre color en una casella buida de manera que tanqui una línia recta (horitzontal,
vertical o diagonal) de fitxes de l'altre bàndol entre ella i una altra fitxa vostra. Cada fitxa tancada es gira al
vostre color. Comencen les negres. Un bàndol sense cap jugada passa; quan cap dels dos bàndols no pot jugar, la
partida s'acaba i guanya el bàndol amb més fitxes.

## Com es juga

Les caselles on podeu jugar estan marcades amb un punt petit.

| Tecla | Què fa |
|---|---|
| Fletxes | Mouen el cursor |
| `Enter`, `Space` | Juga a la casella del cursor |
| `Ctrl+Z`, `Alt+Backspace` | Desfés: contra l'ordinador, fins a la vostra última jugada |
| `F2` | Un joc nou |
| `F4` | El vostre balanç contra l'ordinador |
| `F5` | Configura |
| `Esc` | Tanca la finestra |

Un clic en una casella hi juga. Les fitxes de cada bàndol es compten damunt del tauler. A sota, la finestra diu a qui
toca, quina casella ha jugat l'ordinador, quan un bàndol passa i qui ha guanyat. L'última jugada de l'ordinador es
mostra sobre un color diferent.

## Rècord

Les partides que heu guanyat, perdut i empatat contra l'ordinador es conserven per a cada nivell.

## Configura

| Opció | Què fa |
|---|---|
| Rival | L'ordinador, o una altra persona (jugueu per torns al teclat) |
| Nivell | Fàcil (mira una jugada endavant, i no sempre l'encerta), Normal (tres jugades endavant), Fort (pensa fins a un segon per jugada, tan endavant com arriba) |
| Jugueu amb | Negres, que comencen, o Blanques |

D'acord comença un joc nou. Es desen a `navigator.ini` sota `[plugin_reversi]`.
