# Confronto

## Confrontare directory

*Pannello > Confronta directory* confronta per nome i file dei due pannelli.

![Il riquadro Confronta directory: cosa confrontare e cosa fare dei file che differiscono](shots/compare-directories.svg)

- *Confronta dimensione*, *Confronta ora*, *Confronta attributi* e *Confronta contenuto* scelgono ciò che fa
  considerare uguali due file con lo stesso nome. Solo *Confronta contenuto* legge i file, e richiede più tempo.
- *Seleziona* marca, in ogni pannello, i file senza corrispondenza nell'altro. Copiare i file marcati dall'altra
  parte aggiorna l'altra directory.
- *Deseleziona* toglie invece il segno da quei file.
- *Finestra, ricorsivo* confronta le directory con tutto il loro contenuto e apre la finestra Sincronizza.

## Sincronizzare

La finestra Sincronizza elenca ogni file che si trova da un solo lato o che differisce, con la directory del
pannello sinistro a sinistra. Ogni riga ha un'azione: copia a destra, copia a sinistra, elimina o salta. La
finestra ne propone una, e il menu *Sincronizza* la cambia per la riga sotto il cursore o per tutte le righe
insieme.

![La finestra Sincronizza: tre file che differiscono, ciascuno con la direzione in cui verrebbe copiato, e le dimensioni e le date dei due lati](shots/synchronize.svg)

- *Sincronizza*, `F5`, esegue le azioni, chiedendo prima.
- *Confronta file*, `Enter` o `F3`, mostra affiancati i due file della riga.
- *Confronta di nuovo*, `Ctrl+R`, rilegge entrambe le directory.
- *Mostra solo a sinistra*, *Mostra solo a destra*, *Mostra diversi* e *Mostra identici* scelgono quali righe
  vengono elencate.
- *Vista albero*, `Ctrl+T`, elenca le righe come un albero di directory.
- *Opzioni* imposta come vengono confrontati i file, e una [maschera di file](panels.md#maschere-di-file) per quali file
  considerare.

### Opzioni

*Opzioni* nella finestra Sincronizza imposta cosa viene confrontato e come. *OK* confronta di nuovo entrambe le
directory.

- *Masc. file* sceglie i file da considerare; vuota confronta tutto. I modelli sono separati da `;`. Un `-` davanti a
  un modello esclude i suoi file, e un `/` dopo un modello indica directory: `*.py;-.git/`.
- *Orari uguali* dice quanto devono essere vicini due orari: *Esattamente, al secondo*, *Entro 2 secondi (FAT)* o
  *Entro un minuto (FTP)*.
- *O a distanza di un'ora esatta* considera uguali anche orari distanti un'ora, cosa che un cambio dell'ora legale
  fa a un disco FAT.
- *Asimmetrico: la destra copia la sinistra* propone di eliminare ciò che ha solo il lato destro, e di copiare a
  destra ogni file che differisce, qualunque sia il più recente.

## Confrontare file

*File > Confronta file* mostra due file affiancati con le differenze evidenziate. Prende i due file marcati del
pannello attivo. Se nessuno è marcato prende il file sotto il cursore e il file con lo stesso nome nell'altro
pannello, oppure, quando non ce n'è uno con quel nome, il file sotto il cursore dell'altro pannello.

![Due versioni di un file affiancate, con le righe modificate e aggiunte evidenziate](shots/compare-files.svg)
