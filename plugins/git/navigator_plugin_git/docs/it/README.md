# Git

Il plugin git porta git in Navigator: lo stato di ogni file e il ramo nei pannelli, e gli strumenti git di PyCharm --
la cronologia di un repository con i suoi rami, una finestra per mettere in stage le modifiche e farne il commit, e il
riquadro dei rami. Lavora sul repository in cui si trova il pannello attivo ed esegue da sé il comando `git`, quindi
gli serve solo git installato.

| Comando | Tasto | Che cosa apre |
|---|---|---|
| `Utilità > Plugin > Git > Log` | `Ctrl+Shift+G` | [Il Log](#il-log) |
| `Utilità > Plugin > Git > Commit...` | `Alt+Shift+G` | [La finestra Commit](#la-finestra-commit) |
| `Utilità > Plugin > Git > Rami...` | `Ctrl+Shift+B` | [Rami](#rami) |

Un tasto già usato da un altro plugin o dalle vostre assegnazioni tasti resta libero;
`Opzioni > Configurazione > Assegnazione tasti` elenca i tasti delle finestre sotto *Log Git* e *Commit Git*. Fuori da
un repository i comandi sono disattivati e il menu dice perché. Il menu contestuale di un file in un pannello ha (sotto
*Plugin*) *Git: cronologia di questo file*, che apre il Log di quel solo file.

## Il Log

I rami sono a sinistra: *Tutti i rami*, quello su cui si è fatto il checkout (*HEAD*), quelli locali, quelli remoti
raggruppati per remoto, e i tag. `Enter` su uno di essi ne mostra la cronologia.

I commit sono a destra, dal più recente, ciascuno con il grafo dei commit, i rami e i tag che puntano a esso, il suo
oggetto, l'autore, la data e l'hash breve. Ciò che si digita va nella riga *Filtro* sopra di essi, che tiene i commit il
cui oggetto, autore o hash contiene ogni parola digitata. Il Log legge tanti commit quanti ne indica
`Opzioni > Impostazioni > Git` (1000 all'inizio).

Sotto i commit ci sono quello sotto il cursore (il suo hash, l'autore, la data e l'intero messaggio) e i file che ha
modificato. `Enter` o `F3` su un file lo mostra affiancato alla sua versione precedente al commit.

| Tasto | Che cosa fa |
|---|---|
| `Tab`, `Shift+Tab` | Spostarsi tra i rami, i commit e i file |
| `Enter` | Su un ramo, mostrarne la cronologia; su un commit, passare ai suoi file; su un file, mostrarne le modifiche |
| `F3` | Il file sotto il cursore accanto alla sua versione precedente al commit |
| `Ctrl+A` | La cronologia di tutti i rami |
| `Ctrl+R` | Rileggere il repository |
| `Esc` | Chiudere la finestra |

## La finestra Commit

Le modifiche dell'albero di lavoro, sotto *Conflitti*, *In stage*, *Modifiche* e *Non tracciati*, ogni file con la
lettera che gli danno i pannelli: `M` modificato, `A` aggiunto, `D` eliminato, `R` rinominato, `?` non tracciato, `U`
in conflitto. Un file modificato sia in ciò che è in stage sia dopo compare due volte.

| Tasto | Che cosa fa |
|---|---|
| `Space`, `Ins` | Mettere in stage il file sotto il cursore, o toglierlo dallo stage se c'è già; sull'intestazione di un gruppo, tutto il gruppo. Mettere in stage un file in conflitto lo segna come risolto |
| `Gray +`, `Gray -` | Mettere in stage tutte le modifiche, togliere tutto dallo stage |
| `Enter`, `F3` | Il file accanto alla sua altra versione: un file in stage accanto a quella di HEAD, gli altri accanto a quella in stage |
| `F4` | Modificare il file |
| `Ctrl+Enter` | Fare il commit |
| `Ctrl+R` | Rileggere l'albero di lavoro |

Scrivete il messaggio nella riga *Messaggio*, oppure tutto nell'editor di Navigator con *Messaggio...*: salvatelo lì e
la finestra lo riprende. Spuntate *Emendamento* per cambiare l'ultimo commit invece di farne uno nuovo; un messaggio
vuoto viene allora riempito con quello dell'ultimo commit. *Commit* resta disattivato finché qualcosa non è in stage e
non c'è un messaggio. *Ripristina...* annulla, dopo aver chiesto, le modifiche al file sotto il cursore (o a un intero
gruppo, sulla sua intestazione); i file che git non traccia non vengono toccati.

La finestra rilegge l'albero di lavoro ogni volta che Navigator salva un file o finisce di copiare, spostare o
eliminare.

Altri plugin possono aggiungere al menu *Git* della finestra altri modi di scrivere il messaggio: *Suggerisci messaggio
(Assistente)...* del plugin assistente ne scrive uno da ciò che è in stage.

## Rami

Un riquadro dei rami: quello su cui si è fatto il checkout è il titolo, poi vengono *Nuovo ramo...*, *Checkout di tag o
revisione...*, i rami locali e quelli remoti. Scegliere un ramo apre ciò che si può fare con esso:

- *Checkout* passa a quel ramo. Un ramo remoto viene preso come un nuovo ramo locale che lo segue.
- *Nuovo ramo da...* crea un ramo che parte da lì e ne fa il checkout.
- *Unisci nel corrente* lo unisce al ramo corrente. Quando l'unione si ferma per dei conflitti, un riquadro lo dice:
  risolveteli, mettete in stage i file nella finestra Commit e fate il commit.
- *Rinomina...* rinomina un ramo locale.
- *Elimina* elimina un ramo locale dopo aver chiesto. Un ramo i cui commit non sono su nessun altro ramo viene eliminato
  solo dopo una seconda domanda.

Quando git rifiuta (per esempio per modifiche nell'albero di lavoro che un checkout sovrascriverebbe), viene mostrato il
suo stesso messaggio. Dopo ogni modifica, i pannelli e le finestre aperte del plugin rileggono il repository.

## Stato nei pannelli

In un albero di lavoro git, ogni file e directory elencato da un pannello termina con una lettera, nei colori delle voci
*VCS* di `Opzioni > Colori`:

| Lettera | Significato |
|---|---|
| `M` | Modificato |
| `A` | Aggiunto (in stage) |
| `D` | Eliminato |
| `R` | Rinominato o copiato |
| `?` | Non tracciato |
| `!` | Ignorato |
| `U` | Non unito: un conflitto da risolvere |

Una directory prende la lettera più forte fra ciò che è cambiato al suo interno (`U`, poi `M`, `D`, `R`, `A`, `?`); un
file ignorato non dice nulla della sua directory. Il titolo del pannello nomina il ramo, con quanto è avanti e indietro
rispetto al suo upstream (`main ↑2↓1`; un HEAD staccato mostra il suo commit), e il suggerimento del titolo dice lo
stesso a parole. Il ramo si ritira prima che il percorso venga accorciato troppo per essere letto.

Git viene letto dopo ogni elenco, nel thread proprio del plugin, così un `git status` lento non blocca mai un pannello.
Con *Aggiorna pannelli auto* attivo (`Opzioni > File manager > Impostazioni`), un `git add` o `git commit` fatto fuori da
Navigator si vede subito. Viene letto solo il disco locale, mai un archivio né un elenco di *Trova:*.

## Impostazioni

`Opzioni > Impostazioni > Git`:

| Impostazione | Che cosa fa |
|---|---|
| *Commit letti alla volta* | Quanti commit legge il Log |
| *Disegna il grafo dei commit* | Il grafo accanto agli oggetti |
| *Apri il log su tutti i rami* | Il Log parte dalla cronologia di tutti i rami, altrimenti dal ramo corrente |
| *Stato Git* | La lettera di ogni file e il ramo nei pannelli ([Stato nei pannelli](#stato-nei-pannelli)) |
