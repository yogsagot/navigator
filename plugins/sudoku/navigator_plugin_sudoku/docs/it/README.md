# Sudoku

Riempi la griglia in modo che ogni riga, ogni colonna e ogni riquadro 3 × 3 contenga le cifre da 1 a 9 una volta
ciascuna. Scegli `≡ > Giochi > Sudoku`. Ogni sudoku viene generato da zero e ha esattamente una soluzione.

## Come si gioca

| Tasto | Che cosa fa |
|---|---|
| Frecce | Spostano il cursore (oltre un bordo, ricominciano dal lato opposto) |
| `1`–`9` | Inserisce la cifra; la stessa cifra di nuovo la cancella |
| `Del`, `Backspace`, `0` | Svuota la casella |
| `Ins`, `P` | Attiva o disattiva Matita: le cifre diventano allora note |
| `Alt+1`–`Alt+9` | Una nota, in entrambe le modalità |
| `F3` | Un aiuto |
| `F6` | Verifica |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Annulla / ripeti |
| `F2` | Un nuovo sudoku |
| `F4` | I migliori tempi |
| `F5` | Impostazioni |
| `Esc` | Chiude la finestra |

Un clic sceglie una casella. Le cifre proprie del sudoku sono in grassetto e non si possono cambiare. Una cifra in
conflitto con un'altra nella sua riga, colonna o riquadro appare in rosso, e ogni casella che contiene la cifra sotto
il cursore viene evidenziata.

**Note**: cifre piccole in una casella (se ne vedono fino a tre; la riga sotto la griglia elenca tutte quelle della
casella del cursore). Inserire una cifra la toglie dalle note intorno.

**Suggerimento** riempie una casella e spiega perché: l'unica cifra che ci sta, oppure l'unico posto rimasto per una cifra
nella sua riga, colonna o riquadro. **Verifica** segna le caselle inserite in modo sbagliato, fino alla tua prossima
mossa.

## Tornare a un sudoku

Chiudi la finestra, o esci da Navigator, con un sudoku non finito, e lo ritroverai come l'hai lasciato (note, tempo
e tutto) la prossima volta che apri Sudoku. `F2` invece ne inizia uno nuovo.

## Migliori tempi

Si conservano i dieci tempi migliori per ogni difficoltà. Un sudoku risolto con un aiuto non entra in classifica.

## Impostazioni

| Difficoltà | Che cosa serve per risolverlo |
|---|---|
| Facile | Solo caselle in cui sta una sola cifra; almeno 36 cifre date |
| Medio | Anche cifre con un solo posto rimasto in una riga, colonna o riquadro |
| Difficile | Più di questo: coppie, catene o provare una cifra |

OK crea un nuovo sudoku. È conservata in `navigator.ini` come `difficulty` sotto `[plugin_sudoku]`.
