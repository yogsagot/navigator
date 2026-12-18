# Serpente

Guida un serpente per il campo fino al suo cibo. Ogni boccone lo allunga di un pezzo e fa punti; sbattere contro il
muro o contro sé stesso termina la partita. Scegli `≡ > Giochi > Serpente`.

## Come si gioca

Il gioco attende il primo tasto freccia. Poi il serpente continua ad andare nella direzione in cui è stato girato
l'ultima volta:

| Tasto | Che cosa fa |
|---|---|
| Frecce | Girano. Due svolte rapide vengono tenute entrambe, quindi un'inversione a U stretta funziona; girare direttamente all'indietro viene ignorato |
| `Space`, `F3` | Pausa, o riprende (anche una freccia riprende) |
| `F2` | Una nuova partita |
| `F4` | I migliori punteggi |
| `F5` | Impostazioni |
| `Esc` | Chiude la finestra |

Il gioco va in pausa da solo ogni volta che passi a un'altra finestra. I punti, la lunghezza del serpente, la velocità
e il record finora sono mostrati sopra il campo. Riempi tutto il campo e hai vinto.

## Punteggio

Un boccone vale tanti punti quanto la velocità (da 1 a 9), il doppio con i muri attivi: le partite più veloci e più
difficili valgono di più.

## Migliori punteggi

Si conservano le dieci partite migliori, separatamente con i muri e senza. Una partita abbastanza buona per l'elenco ti
chiede il nome.

## Impostazioni

| Scelta | Che cosa fa |
|---|---|
| Velocità | Da 1 (la più lenta) a 9 |
| Muri | Con: il bordo del campo termina la partita. Senza: il serpente esce dal lato opposto (e fa metà punti) |

OK avvia una nuova partita. Entrambe sono conservate in `navigator.ini` sotto `[plugin_snake]` (`speed`, `walls`).
