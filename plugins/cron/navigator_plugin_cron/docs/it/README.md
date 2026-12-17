# Cron

Il plugin cron mostra in un'unica finestra tutto ciò che su questo computer viene eseguito secondo una pianificazione: il tuo crontab, i crontab di sistema (`/etc/crontab` e `/etc/cron.d`) e i timer di systemd, sia quelli di sistema sia i tuoi.

## La finestra

`Utilità > Plugin > Job cron e timer...` la apre. Ogni riga è un job o un timer, a partire da quello che verrà eseguito per primo:

| Colonna | Cosa mostra |
|---|---|
| *Prossima* | Quando verrà eseguito la prossima volta, calcolato dalla pianificazione (per un timer, come dice systemd); `@reboot` per un job eseguito all'avvio |
| *Pianificazione* | La pianificazione di cron (`*/15 * * * *`, `@daily`), oppure *timer* |
| *Utente* | Con quale utente viene eseguito |
| *Origine* | `crontab` per i tuoi, il nome del file di sistema, o l'unità del timer (*(tuo)* per i tuoi) |
| *Comando* | Cosa viene eseguito, o il servizio che un timer avvia |

Il suggerimento di una riga dice quando un timer è stato eseguito l'ultima volta, e in quale riga di quale file si trova un job. Un job che non verrà più eseguito secondo la sua pianificazione appare attenuato. `Ctrl+R` rilegge tutto.

## Tasti

| Tasto | Cosa fa |
|---|---|
| `F4`, `Enter` | *Modifica*: il tuo crontab, o il file di sistema in cui si trova il job, nell'editor di Navigator |
| `Ins` | *Nuovo*: il tuo crontab nell'editor, con una riga che spiega come si scrive un job |
| `F3` | *Log*: il journal del servizio di un timer, seguito nel visore (cron scrive l'output dei suoi job nel log di sistema, oppure lo invia per posta) |
| `F5` | *Esegui ora*: il servizio di un timer viene avviato subito; il comando di un job cron viene messo sulla riga di comando perché tu lo legga e lo esegua |

## Modificare il tuo crontab

`F4` su uno dei tuoi job (o `Ins`) apre il tuo crontab nell'editor. Quando lo salvi (`F2`), viene installato con `crontab` e la finestra lo rilegge. Se cron lo rifiuta -- un errore in una pianificazione --, viene mostrato ciò che cron ha detto e non cambia nulla: correggi la riga e salva di nuovo.

I crontab di sistema si aprono così come sono; per salvarli serve root, che l'editor offre (*Come root*). Un timer è un'unità di systemd: modificalo in `Utilità > Plugin > Servizi` (`F4`).
