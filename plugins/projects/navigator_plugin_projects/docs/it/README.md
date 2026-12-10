# Progetti

![Un progetto: l'albero della sua cartella a sinistra, due file in schede, e il testo del secondo](shots/project.svg)

*File > Gestione progetti > Apri* sceglie una cartella da un [albero](../trees.md#cambiare-directory) e la apre come
progetto: una finestra dell'editor con i file della cartella in un albero a sinistra e una scheda per ogni file aperto
sopra il testo. La cartella può essere sul disco o in qualunque posto raggiunga un pannello, come un server SFTP, un
archivio o un container; un file di un'altra unità viene prelevato e rimesso al suo posto quando lo salvi, come fa lì
`F4`.

| Tasto o mouse | Cosa fa |
|---|---|
| `Enter` o un doppio clic su un file nell'albero | Lo apre in una scheda, o porta avanti la sua scheda |
| `Enter` su una directory, `+`, `-` | Apre o chiude il ramo |
| `Alt+F1` | Passa tra l'albero e il testo |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | La scheda successiva, quella precedente |
| Un clic su una scheda | Mostra il suo file |
| Un clic sulla `×` di una scheda | La chiude; se il testo è stato modificato, prima chiede |
| Trascinare una scheda | La sposta lungo la striscia |
| Un clic destro su una scheda | *Chiudi*, *Chiudi tutte*, *Chiudi le altre* |
| Trascinare la linea tra l'albero e il testo | Allarga o restringe l'albero; un doppio clic lo riporta com'era |
| `Ctrl+R`, `Ctrl+H` nell'albero | Rilegge l'albero; mostra o nasconde i file che iniziano con un punto |

Ogni scheda tiene il proprio cursore, il proprio blocco, i propri marcatori e il proprio annullamento, e `F2`, la
ricerca e il menu *Editor* agiscono sulla scheda mostrata. `Ctrl+F2` salva ogni scheda modificata. Chiudere la
finestra chiede a turno di ogni file modificato.

*File > Gestione progetti > Elenco* elenca i progetti aperti in precedenza, i più recenti prima, come fa l'elenco dei
file modificati in precedenza (`Space` ne fissa uno, `Delete` lo dimentica). Un progetto si riapre come l'avevi
lasciato: le sue schede, quella mostrata, la posizione in ogni file, la larghezza dell'albero e i suoi rami aperti. Gli ultimi cinque progetti aperti sono elencati anche in fondo al menu *Gestione progetti* stesso, numerati da `1` a `5`.
