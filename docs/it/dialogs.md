# Finestre di dialogo

Una finestra di dialogo tiene la tastiera finché non la chiudi.

## Tasti in una finestra di dialogo

| Tasto | Che cosa fa |
|---|---|
| `Tab`, `Shift+Tab` | Va al controllo successivo o precedente |
| `Alt` e una lettera evidenziata | Va al controllo con quella lettera |
| `Enter` | Preme il pulsante predefinito, quello segnato con le frecce |
| `Esc` | Chiude la finestra senza fare nulla |
| `Space` | Spunta una casella, o sceglie un pulsante di opzione |
| `Down` su una riga con una `↓` accanto | Apre la cronologia della riga |
| `F1` | Mostra la guida per questa finestra |

In un elenco della cronologia, `Enter` prende una voce e `Del` la dimentica.

## Scegliere un file

Diversi comandi chiedono un file con la stessa finestra di dialogo: il nome su una riga, e sotto di essa i file e
le directory del luogo che si sta guardando.

![La finestra Apri file: una riga per il nome, le directory a sinistra e i file a destra](shots/file-dialog.svg)

- *Nome* è il nome del file. Puoi digitare un percorso completo. Un nome con `*` o `?`, o il nome di una directory,
  elenca quei file invece di sceglierne uno.
- *File* elenca i file corrispondenti. Digitando delle lettere lì si trova un nome che inizia con esse.
- *Directory* elenca le directory; `Enter` su una di esse vi entra.
- Il riquadro in basso mostra il percorso, e la dimensione e la data del file sotto il cursore.
- *OK*, o `Enter` su un file, lo sceglie.

`Left` e `Right` spostano tra gli elenchi e i pulsanti.
