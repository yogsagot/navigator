# Alberi di directory

Un albero mostra le directory con quelle che contengono rientrate sotto di esse.

| Tasto | Che cosa fa |
|---|---|
| `Up`, `Down` | Spostano il cursore |
| `Right` | Apre la directory ed entra in essa |
| `Left` | Va alla directory che la contiene |
| `+`, `-` o `Space` | Apre o chiude la directory |
| `*` | Apre tutte le directory |
| `Enter` | Sceglie la directory |
| `Ctrl+S` | Cerca: digita l'inizio di un nome; `/` prosegue all'interno della directory trovata |

Un albero mostra le directory nascoste quando le mostra il pannello (`Ctrl+H`).

## L'albero accanto a un pannello

`Ctrl+T` mette un albero al posto del pannello non attivo. Segue il pannello attivo, e il pannello segue l'albero:
fermando il cursore su una directory nell'albero, quella directory viene mostrata nel pannello. Con *Cambio dir.
automatico* non spuntato nella pagina [Pannelli file](settings.md#pannelli-file) delle impostazioni, lo fa solo
`Enter`.

![L'albero delle directory al posto di un pannello, con il percorso della directory e il conteggio dei suoi file sotto](shots/tree-panel.svg)

## Cambiare directory

`Alt+T` apre un albero in una finestra di dialogo da cui scegliere la directory del pannello attivo. *Crea dir* crea
una directory sotto il cursore, e *Rileggi* rilegge l'albero.

![La finestra Scegli directory: l'albero a sinistra con il cursore su src, e i suoi pulsanti a destra](shots/change-directory.svg)

## La finestra dell'albero

![La finestra Albero directory: le directory del progetto, src aperta e sotto il cursore, e in basso il numero dei suoi file e la loro dimensione](shots/tree-window.svg)

*Disco > Albero directory* apre l'albero in una finestra propria sul desktop, che resta aperta mentre lavori
altrove. `Enter` su una directory vi manda il pannello attivo del gestore di file attivo. La finestra ha un proprio
menu *Albero*, con *Rileggi* (`Ctrl+R`), *Ricerca rapida* (`Ctrl+S`) e *Chiudi*; anche `Esc` la chiude.

## Dimensioni delle directory

*Disco > Dimensioni directory* misura la directory del pannello attivo ed elenca il suo contenuto per dimensione,
così puoi vedere che cosa occupa lo spazio.

![La finestra Dimensioni directory: la dimensione di ogni voce, la sua quota come barra, e quante voci contiene, le più grandi per prime](shots/directory-sizes.svg)

| Tasto | Che cosa fa |
|---|---|
| `Enter`, `Right` | Entra in una directory |
| `Backspace`, `Left` | Torna fuori |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Ordinano per nome, dimensione, numero di voci; di nuovo invertono l'ordine |
| `Ctrl+A` | Passa dalla dimensione del contenuto allo spazio occupato sul disco e viceversa |
| `F8`, `Del` | Elimina, come in un pannello |
| `Ctrl+R` | Misura di nuovo |
