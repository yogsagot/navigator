# Reversi

Un gioco da tavolo per due colori, il nero e il bianco. Gioca contro il computer, o contro un'altra persona alla
stessa tastiera. Scegli `≡ > Giochi > Reversi`.

## Le regole

Ogni mossa mette una pedina del tuo colore su una casella vuota in modo che chiuda una linea retta (orizzontale,
verticale o diagonale) di pedine dell'avversario tra essa e un'altra tua pedina. Ogni pedina chiusa si gira e prende
il tuo colore. Il nero muove per primo. Chi non ha mosse passa; quando nessuno dei due può muovere, la partita è
finita e vince chi ha più pedine.

## Come si gioca

Le caselle dove puoi muovere sono segnate con un puntino.

| Tasto | Che cosa fa |
|---|---|
| Frecce | Spostano il cursore |
| `Enter`, `Space` | Gioca sulla casella del cursore |
| `Ctrl+Z`, `Alt+Backspace` | Annulla: contro il computer, fino alla tua ultima mossa |
| `F2` | Una nuova partita |
| `F4` | Il tuo bilancio contro il computer |
| `F5` | Impostazioni |
| `Esc` | Chiude la finestra |

Un clic su una casella gioca lì. Le pedine di ciascun colore sono contate sopra la scacchiera. Sotto, la finestra dice
a chi tocca, in quale casella ha giocato il computer, quando un colore passa e chi ha vinto. L'ultima mossa del
computer è mostrata su un colore diverso.

## Record

Le partite che hai vinto, perso e pareggiato contro il computer sono conservate per ogni livello.

## Impostazioni

| Scelta | Che cosa fa |
|---|---|
| Avversario | Il computer, o un'altra persona (giocate a turno alla tastiera) |
| Livello | Facile (guarda una mossa avanti e non sempre ci azzecca), Normale (tre mosse avanti), Forte (pensa fino a un secondo per mossa, il più avanti che riesce) |
| Giochi con | Nero, che muove per primo, o Bianco |

OK avvia una nuova partita. Sono conservate in `navigator.ini` sotto `[plugin_reversi]`.
