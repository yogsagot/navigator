# Assistente

Il plugin assistant chiede a Claude, il modello di IA di Anthropic, di spiegare i file, di scrivere un comando della
shell per ciò che descrivi e di scrivere i messaggi di commit. Invia qualcosa solo quando scegli uno dei suoi comandi,
e prima della prima richiesta di una sessione dice che cosa invia.

Ti serve una chiave API di Anthropic, dalla Claude Console (`console.anthropic.com`). Impostala in
`Opzioni > Impostazioni > Assistente` con *Chiave API...*, oppure nella variabile d'ambiente `ANTHROPIC_API_KEY`. Se
lo strumento a riga di comando di Anthropic ha eseguito l'accesso (`ant auth login`), viene usato quando non è
impostata alcuna chiave. Le richieste sono addebitate all'account della chiave.

## Comandi

| Comando | Dove | Che cosa fa |
|---|---|---|
| *Spiega questo file* | `Utilità > Plugin > Assistente`, il menu del clic destro di un file (sotto *Plugin*) | Invia il file sotto il cursore e apre la spiegazione di Claude nel visore: che cos'è il file, come è costruito, che cosa spicca |
| *Riassumi questo file* | Gli stessi | Il succo del file in poche frasi e i suoi punti principali |
| *Comando da una descrizione...* | `Utilità > Plugin > Assistente` | Chiede che cosa deve fare il comando e mette il comando scritto da Claude sulla riga di comando, con una nota che dice che cosa fa. **Non viene eseguito**: leggilo, modificalo se serve e premi `Enter` tu stesso |
| *Suggerisci messaggio (Assistente)...* | Il menu `Git` della finestra Commit del plugin git | Invia ciò che è in stage (`git diff --cached`) e mette il messaggio scritto da Claude nella riga del messaggio. Modificalo prima di fare il commit |

Le risposte a *Spiega* e *Riassumi* sono pagine Markdown, conservate nella directory della cache di Navigator, quindi
puoi riaprirle da `Cronologia visore`.

## Che cosa viene inviato

- *Spiega* e *Riassumi*: il nome del file e il suo testo. Per un file più grande del limite indicato nelle impostazioni
  (256 KiB all'inizio) viene chiesto: puoi inviarne la prima parte o niente. I file binari non vengono inviati.
- *Comando da una descrizione*: ciò che hai digitato, il percorso della directory del pannello attivo, il nome della tua
  shell e del tuo sistema operativo. Nessun nome di file e nessun contenuto di file.
- *Suggerisci messaggio*: le modifiche in stage, fino allo stesso limite.

La prima richiesta di ogni sessione di Navigator chiede conferma prima di inviare, indicando che cosa viene inviato e il
modello. Non viene inviato nulla quando Navigator si avvia, quando si elenca una directory o quando visualizzi un file.

Quando il modello rifiuta di rispondere, te lo si dice. Con Opus e Sonnet la richiesta include il fallback lato server
di Anthropic: se un modello rifiuta per motivi di sicurezza, risponde al suo posto un altro modello scelto da Anthropic,
all'interno della stessa richiesta.

## Impostazioni

`Opzioni > Impostazioni > Assistente`:

| Impostazione | Che cosa fa |
|---|---|
| *Modello* | Claude Opus 5.5 (il più capace, all'inizio), Sonnet 5.5 (più veloce, a metà prezzo) o Haiku 5.5 (il più veloce ed economico) |
| *Impegno* | Quanto il modello riflette prima di rispondere. *Medio* all'inizio; *Alto* è più lento e costa di più, *Basso* è più rapido |
| *Massima parte di un file inviata* | Il limite oltre il quale viene chiesto per un file, in KiB |
| *Chiedi prima della prima richiesta di una sessione* | Se è disattivato, non viene chiesto nulla, a meno che un file non sia troppo grande |
| *Chiave API...* | Imposta la chiave, conservata nel portachiavi del desktop quando *Salva nel portachiavi* è spuntato, altrimenti in `navigator.ini` in chiaro. Una chiave vuota la rimuove. La riga accanto dice da dove proviene la chiave in uso |
