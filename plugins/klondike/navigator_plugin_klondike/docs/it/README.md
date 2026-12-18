# Solitario Klondike

Il solitario di carte per un giocatore. Scegli `≡ > Giochi > Solitario Klondike`.

## Le regole

Il mazzo viene distribuito in sette colonne, con l'ultima carta di ciascuna scoperta; il resto è il tallone, in alto a
sinistra. Porta tutte le 52 carte sulle quattro basi, in alto a destra: ognuna inizia con un Asso e sale in un solo
seme fino al Re.

- Nelle colonne una carta va su una di valore immediatamente superiore e dell'altro colore (un 7 rosso su un 8 nero).
  Una scala costruita così si sposta tutta insieme.
- Una colonna vuota accetta solo un Re (con tutto ciò che vi è costruito sopra).
- Quando le carte scoperte di una colonna vengono spostate, la carta sotto di esse si scopre.
- Il tallone distribuisce sugli scarti accanto a sé, una carta alla volta o tre (vedi Impostazioni); si può giocare
  solo la carta in cima agli scarti. Quando il tallone è vuoto, riprende gli scarti e distribuisce di nuovo.

## Come si gioca

Con il mouse: fai clic su una carta per prenderla, insieme alle carte che le stanno sopra; fai clic su una pila per
posarle lì. Un clic sul tallone pesca. Un doppio clic manda una carta sulla sua base.

| Tasto | Che cosa fa |
|---|---|
| `Left`, `Right` | Sposta il cursore da una pila all'altra |
| `1`–`7` | Va a quella colonna |
| `Up`, `Down` | In una colonna, la carta da prendere (e con essa quelle sotto) |
| `Enter` | Prende, o posa sulla pila del cursore |
| `Esc` | Rimette a posto ciò che hai preso (se non hai preso niente: chiude la finestra) |
| `Space` | Pesca dal tallone |
| `F`, `Ins` | Manda la carta del cursore sulla sua base |
| `Ctrl+Z`, `Alt+Backspace` | Annulla |
| `F3` | Gioca il resto: quando tutte le carte sono scoperte, tutto ciò che resta sale da solo |
| `F2` | Nuova smazzata |
| `F4` | Il record |
| `F5` | Impostazioni |

Ciò che hai preso è mostrato in giallo. Le carte coperte di una colonna sono raccolte in un'unica carta con sopra il
loro numero. Le mosse e il tempo sono mostrati sopra il tavolo; l'orologio parte con la tua prima mossa e si ferma
mentre sei in un'altra finestra.

## Record

Per ogni modo di pescare: le smazzate giocate e vinte, la vittoria più rapida e quella con meno mosse. Una smazzata
conta come giocata appena vi hai fatto una mossa.

## Impostazioni

Pescare una carta alla volta, o tre (più difficile). OK distribuisce di nuovo. È conservato in `navigator.ini` come
`draw` sotto `[plugin_klondike]`.
