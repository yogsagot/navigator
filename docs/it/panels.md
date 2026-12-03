# Pannelli

Il gestore di file mostra due pannelli affiancati, ognuno con l'elenco dei file di una directory. Uno dei due è
attivo: ha la barra del cursore, i comandi agiscono sui suoi file e di solito propongono la directory dell'altro
pannello come destinazione del risultato.

![Un pannello: prima le directory, poi i file con le loro dimensioni, e tre righe sul file sotto il cursore](shots/panel.svg)

## Spostarsi

| Tasto | Che cosa fa |
|---|---|
| `Tab` | Passa all'altro pannello |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Spostano il cursore |
| `Enter` | Entra in una directory o in un archivio, esegue un programma o apre un file |
| `Backspace`, `Ctrl+PgUp` | Va alla directory superiore |
| `Ctrl+\` | Va alla directory radice |
| `Ctrl+R` | Rilegge la directory |
| `Alt+Backspace` | Elenca le directory in cui sei stato |
| `Alt+=` | Mostra la stessa directory nell'altro pannello |
| `Ctrl+U` | Scambia i due pannelli |

Le lettere digitate vanno sulla riga di comando sotto i pannelli; vedi [la riga di comando](console.md).

Un pannello rilegge da solo la sua directory quando qualcosa vi cambia.

## Viste

`Ctrl+Y` passa tra tre viste di un pannello:

![Un pannello nella vista dettagliata: nome, dimensione, attributi e data di ogni file in colonne](shots/panel-detailed.svg)

- *Semplice*: nomi e dimensioni.
- *Dettagliato*: nomi con dimensione, attributi, proprietario e data in colonne. `Alt+K` sceglie le colonne.
- *Elenco*: solo i nomi, su più colonne.

Nelle viste semplice e dettagliata `Left` e `Right` fanno scorrere i nomi lunghi. Nella vista dettagliata un clic
sul titolo di una colonna ordina per quella colonna, e un secondo clic inverte l'ordine.

`Ctrl+H` mostra o nasconde i file nascosti, e `Alt+I` mostra o nasconde le righe sotto l'elenco.

## Ordinamento

`Alt+B` sceglie l'ordine di un pannello: per nome, estensione, dimensione, ora, attributi, proprietario o tipo, in
un senso o nell'altro, oppure nessun ordinamento. Le directory sono elencate prima dei file.

## Marcare i file

I comandi agiscono sui file marcati, o sul file sotto il cursore quando nessuno è marcato.

| Tasto | Che cosa fa |
|---|---|
| `Ins`, o `Space` con la riga di comando vuota | Marca il file o gli toglie il segno e scende |
| `Gray +` | Marca i file che corrispondono a una maschera |
| `Gray -` | Toglie il segno ai file che corrispondono a una maschera |
| `Gray *` | Inverte i segni |
| `Ctrl+A` | Marca tutto |

Con il mouse, il pulsante centrale marca un file, e trascinando con esso si marcano tutti i file su cui si passa.
`Shift` o `Ctrl` con un clic sinistro marcano dal cursore fino al file cliccato.

Le righe sotto l'elenco dicono quanti file sono marcati e la loro dimensione totale.

## Ricerca rapida

`Ctrl+S` avvia una ricerca per nome: digita le prime lettere e il cursore va al primo nome che inizia con esse.
`Ctrl+S` di nuovo va al successivo. `Esc` termina la ricerca; qualsiasi altro tasto la termina e fa quello che fa
di solito, quindi `Enter` entra direttamente nella directory trovata.

## Copiare tramite gli appunti

`Ctrl+C` copia la selezione e `Ctrl+X` la taglia; `Ctrl+V` in un'altra directory vi incolla i file, chiedendo come
fanno [Copia e sposta](file-operations.md#copia-e-spostamento). `Esc` dimentica i file. Questi tasti agiscono sul
pannello finché la riga di comando è vuota.

## L'altro lato

Il lato non attivo può mostrare altro al posto del pannello:

| Tasto | Che cosa mostra |
|---|---|
| `Ctrl+T` | Un albero di directory |
| `Ctrl+Q` | Una vista rapida del file sotto il cursore |
| `Ctrl+L` | [Informazioni](#il-pannello-informazioni) sulla directory, sul disco e sul file sotto il cursore |

Lo stesso tasto rimette il pannello. `Ctrl+F1` e `Ctrl+F2` nascondono il lato sinistro e quello destro, `Ctrl+P`
nasconde il lato non attivo, e `Alt+Left` e `Alt+Right` spostano il divisorio tra i lati.

`Alt+F12` passa alle colonne di Miller: una fila di colonne strette, una per ogni directory lungo il percorso, con
un'anteprima di ciò che si trova sotto il cursore.

![Colonne di Miller: la directory src, al suo interno la directory navkit con widget.py sotto il cursore, e l'inizio del testo di widget.py](shots/miller.svg)

## Il pannello informazioni

`Ctrl+L` mette informazioni sul pannello attivo al posto dell'altro pannello, e `Ctrl+L` di nuovo rimette il
pannello. Segue il pannello attivo mentre ti sposti:

![Il pannello informazioni: la directory e i suoi totali, il file sotto il cursore con tipo, dimensione, orari, attributi, proprietario e collegamenti, la dimensione del disco, lo spazio libero e l'etichetta, e la memoria](shots/info-panel.svg)

- il nome della directory, quanti file contiene e la loro dimensione;
- il file sotto il cursore: tipo, dimensione, orari, attributi, proprietario, numero di collegamenti e inode.
  Un'immagine, un suono, un video, un PDF e un programma hanno di più: la dimensione in pixel, la durata, i flussi,
  le pagine o le librerie di cui un programma ha bisogno. Quello che si vede per un suono o un video richiede
  `ffprobe` di FFmpeg;
- il file system su cui si trova la directory: la sua dimensione, lo spazio libero e il dispositivo o l'etichetta.
  Su un server, il server e il modo in cui avviene la connessione; in un archivio, l'archivio;
- la memoria del computer, quanta ne possono ancora usare i programmi e quanta ne occupa Navigator stesso;
- il file di informazioni della directory, `DirInfo` o `File_ID.DIZ`, quando c'è.

Quando c'è più di quanto ci stia, `Tab` vi porta la tastiera per scorrerlo con le frecce, `PgUp` e `PgDn`; anche la
rotella del mouse lo fa scorrere. La pagina [Pannello info](settings.md#pannello-info) delle impostazioni sceglie quali
righe mostrare.

## Più di un gestore di file

`Ctrl+F3` apre un'altra finestra del gestore di file. Vedi [Finestre](windows.md) per spostarsi tra le finestre.

## Maschere di file

Diverse finestre di dialogo accettano una maschera di file. Una maschera è uno o più modelli separati da `;`, dove
`*` sta per qualsiasi testo e `?` per un carattere qualsiasi. Un modello che inizia con `-` esclude ciò che
corrisponde, e decide l'ultimo modello che corrisponde a un nome: `*;-*.bak` sono tutti i file tranne i backup.

## Opzioni del pannello

`Alt+S`, o *Pannello > Imposta pannello*, stabilisce come il pannello attivo elenca i suoi file. Le stesse scelte
per ogni nuovo pannello si trovano nella pagina *Pannelli predefiniti* delle
[impostazioni](settings.md#pannelli-predefiniti).

- *Ordina per* sceglie l'ordine: per nome, estensione, dimensione, ora, attributi, proprietario o tipo, oppure
  nessun ordinamento. *Ordine inverso* lo capovolge.
- *Dimensione directory* calcola la dimensione di ogni directory e la mostra.
- *File corrente*, *File selezionati*, *Totali* e *Spazio libero* scelgono le righe mostrate sotto l'elenco.
- *Evidenzia file* colora i file secondo il loro tipo.
- *Eseguibili prima* e *Archivi prima* elencano quei file prima degli altri.
- *Maschera* limita il pannello ai file che corrispondono a una [maschera](#maschere-di-file).

## Filtro

`Alt+Del`, o *Pannello > Selezione > Filtro avanzato*, sceglie quali file mostra il pannello in base alle loro
estensioni. La finestra di dialogo elenca `*` e una maschera per ogni estensione trovata nella directory.

![La finestra Filtro: una maschera per ogni estensione nella directory, due di esse segnate](shots/filter.svg)

- `Space` o `Ins` segna una maschera e passa alla successiva. `+` le segna tutte, `-` nessuna, e `*` inverte i
  segni.
- *Mostra* fa mostrare al pannello le maschere segnate, o quella sotto il cursore quando nessuna è segnata.
- *Nascondi* fa escludere al pannello quei file.
- *Chiudi* chiude la finestra di dialogo. Resta aperta dopo *Mostra* e *Nascondi*, così puoi continuare a scegliere.

Scegliere `*` mostra di nuovo tutto.

## Trova file

`Alt+F7`, o *File > Trova*, cerca i file per nome e per contenuto.

![La finestra Trova file: una maschera di file, il testo da cercare, le opzioni e l'ambito](shots/find-file.svg)

- *Masc. file* indica quali nomi cercare. Una semplice parola senza `*` e senza punto trova tutti i nomi che
  iniziano con essa.
- *Testo cercato* limita la ricerca ai file che contengono il testo. Lascialo vuoto per cercare solo per nome.

### Opzioni

- *Ricerca avanzata* applica anche i limiti impostati con il pulsante *Avanzate*.
- *Maiuscole/minuscole* distingue le lettere maiuscole dalle minuscole nel testo.
- *Ricerca ricorsiva* cerca anche nelle sottodirectory.
- *Parole intere* salta il testo che fa parte di una parola più lunga.
- *Espressione regolare* legge il testo come un'espressione regolare, confrontata anche su più righe.

### Ambito

- *Intero disco* cerca in tutto il disco su cui si trova il pannello.
- *Directory corrente* cerca nella directory del pannello.
- *Tutte le unità* cerca in ogni disco.

### I risultati

I file trovati vengono elencati nel pannello, intitolato *Trova:* e la maschera. Lì puoi visualizzarli,
modificarli, copiarli ed eliminarli come qualsiasi altro file; la riga sotto il pannello dice in quale directory si
trova ognuno. `Enter` su `..` torna alla directory da cui hai cercato.

### Ricerca avanzata

Il pulsante *Avanzate* imposta limiti che valgono mentre *Ricerca avanzata* è spuntata:

- *Data dopo il* e *Data prima del* limitano i file in base a quando sono stati modificati. Le date si scrivono
  anno-mese-giorno, come `2026-01-31`.
- *Dimensione maggiore di* e *Dimensione minore di* li limitano per dimensione.
- *Tipo* li limita agli eseguibili, ai collegamenti simbolici, ai file nascosti, ai file di sola lettura o ai
  collegamenti interrotti.

*Svuota tutto* rimuove ogni limite.

### Sostituire nei file

`Alt+Shift+F7` apre la stessa finestra di dialogo con una riga in più, *Sostituisci con*. Trova i file nello stesso
modo e sostituisce il testo in ognuno di essi.

## Creare un file elenco

`Alt+L`, o *Pannello > Crea file elenco*, scrive i nomi dei file marcati in un file di testo.

![La finestra Crea file elenco: il nome dell'elenco, un'azione per ogni file e due opzioni](shots/make-list.svg)

- *Nome file* è il file da scrivere. Se esiste già, ti viene chiesto se sostituirlo o aggiungere in fondo.
- *Azione*, quando è compilata, trasforma l'elenco in uno script: una riga per file, con il nome del file inserito
  nel testo che fornisci. Più righe per file si separano con `;`.
- *Salva i percorsi nel file elenco* scrive il percorso completo di ogni file, non solo il nome.
- *Decidi automaticamente se servono percorsi* scrive un percorso solo per un file che non si trova nella directory
  del file elenco stesso.

In un'azione, questi simboli stanno per parti del nome di ogni file:

| Scrivi | Diventa |
|---|---|
| `!` | Il nome senza estensione |
| `.!` | L'estensione, con il suo punto |
| `!\` | La directory del file, terminata da `/` |
| `!/` | La directory del file, senza la `/` finale |
| `!!` | Un `!` |

A un'azione senza nessuno di questi simboli viene aggiunto il nome del file in fondo: `cp` diventa `cp nome`.

## Seleziona gruppo

`Gray +` marca i file del pannello che corrispondono a una [maschera di file](#maschere-di-file), e `Gray -` toglie loro
il segno. Sono anche *Seleziona gruppo* e *Deseleziona gruppo* nel menu *Pannello*.

![La finestra Seleziona, con una maschera di file e l'opzione Escludi maschera](shots/select-group.svg)

*Escludi maschera* capovolge la maschera: vengono marcati o smarcati i file che non vi corrispondono.

## Impostazione colonne

`Alt+K`, o *Pannello > Imposta colonne*, sceglie che cosa mostra la vista dettagliata accanto a ogni nome:
*Dimensione*, *Attributi*, *Collegamenti*, *Proprietario* e *Data*.

![La finestra Impostazione colonne, con Dimensione e Data spuntate](shots/columns-setup.svg)

- *OK* mostra le colonne spuntate.
- *Ridotto* mostra solo i nomi.
- *Esteso* mostra tutte le colonne tranne *Collegamenti*.

Le colonne con cui parte un nuovo pannello si trovano nella pagina [Colonne](settings.md#colonne) delle
impostazioni.

## Trova duplicati

*Pannello > Trova duplicati* cerca sotto la directory del pannello i file con lo stesso contenuto e li elenca nel
pannello, come fa una ricerca.

![La finestra Trova duplicati: una maschera di file per le immagini, una dimensione minima e Cerca nelle sottodirectory spuntata](shots/find-duplicates.svg)

- *Masc. file* sceglie quali file confrontare.
- *Dimensione minima* esclude i file più piccoli.
- *Cerca nelle sottodirectory* cerca anche nelle directory sottostanti.

I gruppi che sprecano più spazio vengono per primi, e i file di un gruppo restano insieme qualunque sia
l'ordinamento del pannello. Nulla viene marcato: marca le copie che non vuoi ed eliminale con `F8`. I collegamenti
simbolici vengono saltati, e due nomi collegati fisicamente allo stesso file non contano come duplicati.

## Comando nel pannello

`Alt+Y`, o *Pannello > Comando nel pannello*, esegue un comando della shell nella directory del pannello ed elenca
i file che stampa, un nome di file per riga, come contenuto del pannello. Serve per i comandi che rispondono alla
domanda "quali file?":

![La finestra Nel pannello con git ls-files --modified digitato](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Una riga di comando che inizia con `|` fa lo stesso senza la finestra di dialogo.

## Cronologia delle directory

`Alt+BkSp`, o *Pannello > Cronologia directory*, elenca le directory in cui sono stati i pannelli, l'ultima per
prima. *Vai* apre quella sotto il cursore nel pannello attivo, ed *Elimina voce* la toglie dall'elenco.

![La finestra Cronologia directory: sette directory, l'ultima visitata per prima, e i pulsanti Vai, Elimina voce e Annulla](shots/directory-history.svg)

## Memorizzare una directory

*Pannello > Memorizza per questa directory* conserva l'ordinamento, la vista e la maschera di file che il pannello
mostra ora, e li usa ogni volta che un pannello si trova in quella directory. *Anche per le sottodirectory* mostra
allo stesso modo ogni directory sottostante, a meno che una non sia memorizzata per conto suo.

*Elenco directory memorizzate* mostra le directory memorizzate. `Enter` va a una di esse, e `Del` la dimentica.
