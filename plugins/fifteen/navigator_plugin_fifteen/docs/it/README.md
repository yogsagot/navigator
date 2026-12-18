# Gioco del quindici

Il rompicapo delle tessere scorrevoli: tessere numerate in un quadrato con un solo spazio vuoto, da far scorrere fino a
rimetterle in ordine, con l'1 in alto a sinistra e lo spazio vuoto in basso a destra. Scegli `≡ > Giochi > Quindici`.

## Come si gioca

- Un tasto freccia fa scorrere nello spazio vuoto la tessera che gli sta accanto: `Left` sposta a sinistra la tessera
  a destra dello spazio vuoto.
- Un clic su una tessera qualsiasi nella riga o nella colonna dello spazio vuoto fa scorrere lei e le tessere tra lei
  e lo spazio vuoto, ciascuna di un posto.
- Una tessera già al suo posto è disegnata in un altro colore.

Le mosse e il tempo sono mostrati sopra la tavola. L'orologio parte con la prima mossa e si ferma mentre sei in
un'altra finestra. Ogni mescolata si può risolvere.

| Tasto | Che cosa fa |
|---|---|
| `F2` | Una nuova partita |
| `F4` | I migliori punteggi |
| `F5` | Impostazioni |
| `Esc` | Chiude la finestra |

Gli stessi comandi sono nel menu *Gioco* della finestra e nel suo menu del clic destro.

## Migliori punteggi

Per ogni dimensione della tavola si conservano le dieci partite migliori: prima quelle con meno mosse, con il tempo
accanto. Una partita abbastanza buona per l'elenco ti chiede il nome.

## Impostazioni

La dimensione della tavola: 3 × 3 (otto tessere), 4 × 4 (il classico quindici), 5 × 5 o 6 × 6. OK avvia una nuova
partita con quella dimensione. È conservata in `navigator.ini` come `size` sotto `[plugin_fifteen]`.
