# Utilità

## Elenco dei processi

*Utilità > Elenco processi* mostra i processi in esecuzione.

![La finestra Elenco processi: otto processi con il loro utente, stato, quota di CPU, memoria e comando](shots/process-list.svg)

| Tasto | Cosa fa |
|---|---|
| Digitare, `F4` | Filtra l'elenco ai processi il cui comando, nome, utente o numero contiene il testo; `Esc` lo svuota |
| `Ctrl+T` | Mostra i processi come albero di genitori e figli |
| `Ctrl+H` | Mostra solo i tuoi processi |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Ordinano per numero, utente, stato, carico di CPU, memoria, comando |
| `Left`, `Right` | Scorrono i comandi lunghi |
| `F3` | Mostra i dettagli di un processo |
| `F7` | Invia un segnale a tua scelta |
| `F8`, `Del` | Terminano il processo, dopo averlo chiesto |
| `Ctrl+R` | Rilegge l'elenco |

Un clic sul titolo di una colonna ordina in base a essa. Quando un segnale viene rifiutato per mancanza di permessi
ti viene offerto di inviarlo come root.

## Servizi

*Utilità > Servizi* elenca i servizi del sistema e li controlla, tramite systemd, OpenRC, runit o SysVinit.

![La finestra Servizi: sette unità con il loro stato e se partono all'avvio](shots/services.svg)

| Tasto | Cosa fa |
|---|---|
| `Enter` | Mostra i dettagli di un servizio |
| `F3` | Mostra il suo log, e lo segue |
| `F4` | Modifica la sua configurazione |
| `F5`, `F6`, `F7` | Avviano, riavviano, ricaricano |
| `F8`, `Del` | Arrestano, dopo averlo chiesto |
| `Ctrl+E`, `Ctrl+D` | Abilitano e disabilitano l'avvio al boot |
| `Ctrl+U` | Mostra i tuoi servizi |
| `Ctrl+A` | Mostra le unità di ogni tipo |
| `Ctrl+S` | Filtra l'elenco |
| `Ctrl+R` | Rilegge l'elenco |

Modificare un servizio di sistema di solito richiede root, che ti viene offerto.

## Monitor di sistema

*Utilità > Monitor di sistema* mostra il carico su ciascun processore, la memoria e lo swap in uso, e le
temperature e le velocità delle ventole che la macchina riporta.

![La finestra Monitor di sistema: una barra per ogni processore, memoria e swap, e due temperature](shots/system-monitor.svg)

## Modificare l'ambiente

*Utilità > Modifica ambiente* mostra le variabili d'ambiente che ricevono i programmi avviati da Navigator, e ti
permette di modificarle.

![L'Editor variabili d'ambiente: le variabili in un elenco e il valore di quella sotto il cursore](shots/environment.svg)

- *Variabili* elenca i nomi. Il valore di quella sotto il cursore è sulla riga *Valore*, dove puoi modificarlo.
- *Rinomina* dà alla variabile un altro nome.
- *Aggiungi* aggiunge una nuova variabile.
- *Elimina* rimuove la variabile sotto il cursore.
- *OK* conserva le modifiche; *Annulla* le scarta tutte.

Le modifiche raggiungono i programmi che Navigator avvia da quel momento in poi: il visore e l'editor esterni, i
comandi del menu utente e la shell nella console. Durano finché non esci da Navigator.

## Informazioni di sistema

*Utilità > Informazioni di sistema* mostra com'è fatta la macchina: la *Scheda madre* e il processore, le *Unità
disco*, la *Memoria*, e sotto *Altro* il sistema, il suo kernel, il nome dell'host e da quanto tempo è acceso.

![Il riquadro Informazioni di sistema: la scheda madre, i dischi, la memoria e il sistema](shots/system-information.svg)

## Calendario

*Utilità > Calendario* mostra un mese, con il giorno di oggi segnato. Sotto le settimane, il giorno sotto il
cursore è scritto per esteso nel formato di data delle impostazioni [Paese](settings.md#paese).

![La finestra Calendario che mostra gennaio 2026](shots/calendar.svg)

| Tasto | Cosa fa |
|---|---|
| Frecce | Si spostano da un giorno all'altro |
| `PgUp`, `PgDn` | Il mese precedente e il successivo |
| `Ctrl+PgUp`, `Ctrl+PgDn` | L'anno precedente e il successivo |
| `M`, `Y` | Scelgono un mese, o un anno, da un elenco |
| `T` | Va a oggi; lo fa anche il pulsante *Vai a oggi* |
| `C` | Alterna tra l'altro calendario e quello gregoriano |
| `Esc` | Chiude il calendario |

Il menu *Calendario* ha gli stessi comandi e altri due. *Sistema calendario* mostra il mese in un altro calendario,
come quello ebraico, islamico o persiano. *Vista calendario* dice cosa se ne mostra accanto al mese gregoriano: il
solo suo mese, il giorno scritto per esteso in esso sotto il mese gregoriano, il suo mese con sotto il giorno
gregoriano scritto per esteso, oppure i due mesi affiancati.

## Tabella dei caratteri

`Ctrl+B`, o *Utilità > Tabella caratteri*, trova un carattere e lo digita dove si trova il cursore.

![Il riquadro Tabella caratteri: i blocchi a sinistra, i caratteri del Latino di base, e il nome e i codici di quello scelto](shots/character-table.svg)

- *Trova* cerca i caratteri per nome, come `arrow` o `euro`.
- L'elenco a sinistra sceglie un gruppo di caratteri, e la riga sotto di esso restringe i gruppi per nome.
- La griglia a destra mostra il gruppo. Il carattere sotto il cursore è descritto in basso.
- *Inserisci* digita il carattere, e *Copia* lo mette negli appunti.

Su un terminale impostato sui soli caratteri ASCII, la tabella è la *Tabella ASCII* di DOS Navigator: 256
caratteri, con il codice di quello sotto il cursore in decimale e in esadecimale.

## SmartPad

`Alt+Q`, o *SmartPad* nel menu `≡`, apre un blocco note che viene conservato da una sessione all'altra. Ogni volta
che si apre, aggiunge in fondo una riga con la data e l'ora e mette il cursore sotto di essa, così che il blocco si
legga come un registro. È una finestra dell'[editor](editor.md), e si salva da sola quando la chiudi.

## Il menu di sistema

Il menu `≡`, all'estremità sinistra della barra dei menu, contiene ciò che riguarda Navigator nel suo insieme.

| Voce | Cosa fa |
|---|---|
| *Informazioni* | Mostra la versione, la licenza e l'autore |
| *Tavolozza comandi* | Trova qualsiasi [comando](windows.md#tavolozza-dei-comandi) da alcune delle sue lettere |
| *Ridisegna schermo* | Ridisegna l'intero schermo, sopra ciò che un altro programma vi ha lasciato |
| *Salvaschermo* | Avvia subito il salvaschermo |
| *Cattura schermo*, `Shift+Alt+Ins` | Copia negli appunti un rettangolo dello schermo |
| *Schermo utente*, `Alt+F5` | Mostra la [console](console.md#la-console) finché non si preme un tasto |
| *Finestra di output*, `Ctrl+O` | Mette da parte le finestre per digitare nella console, e le riporta |
| *SmartPad*, `Alt+Q` | Apre il [blocco note](#smartpad) |
| *Cestino on/off* | Mostra o nasconde il cestino su cui si trascinano i file per eliminarli |
| *Giochi > Tetris e Pentix*, `Alt+F9` | Apre [il gioco](game.md) |

`Alt+X` esce da Navigator. Prima chiede conferma; *Non chiedere più* nella domanda, o *Conferma uscita* nella pagina
[Conferme](settings.md#conferme), disattiva la domanda.
