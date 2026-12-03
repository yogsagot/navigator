# Operazioni sui file

Copia, spostamento, collegamenti, divisione e codifica agiscono sulla selezione: i file marcati del pannello attivo,
oppure il file sotto il cursore quando nessun file è marcato. La maggior parte propone come destinazione del
risultato la directory dell'altro pannello.

## Copia e spostamento

`F5` copia la selezione e `F6` la rinomina o la sposta. Entrambi aprono lo stesso riquadro: una riga che dice dove,
i modi di copia e quattro opzioni.

![Il riquadro Copia: dove copiare, cosa fare dei file già presenti e quattro opzioni](shots/copy.svg)

### Dove

Ciò che scrivi nella riga decide cosa accade:

| Scrivi | Che cosa significa |
|---|---|
| Una directory esistente, o un nome che termina con `/` | I file vanno in quella directory |
| Un nome con `*` o `?` | Ogni file viene rinominato secondo quella maschera, nel luogo dove va |
| Qualsiasi altro nome, con un solo file selezionato | Il nuovo nome del file |
| Qualsiasi altro nome, con più file selezionati | Una directory da creare in cui copiare |

Una maschera si applica separatamente al nome e all'estensione: `*.bak` dà a ogni file l'estensione `bak`. Una
maschera senza punto copre il nome intero, quindi `*` lascia ogni nome com'è.

`F10`, o il pulsante *Albero*, sceglie la directory da un albero. `Down` sulla riga apre la cronologia dei luoghi
in cui hai copiato prima.

### Cosa fare dei file già presenti

| Modo | Che cosa fa |
|---|---|
| *Sovrascrivi tutti i file esistenti* | Li sostituisce senza chiedere |
| *Accoda a tutti i file esistenti* | Aggiunge ogni file in fondo a quello già presente |
| *Chiedi prima di sovrascrivere* | Chiede per ciascuno. La risposta può valere anche per tutti i restanti |
| *Ignora tutti i file esistenti* | Li lascia stare e copia gli altri |
| *Aggiorna i file vecchi* | Sostituisce un file solo quando quello copiato è più recente |

Quando chiede, *Rinomina* ti permette invece di dare un altro nome alla copia.

### Opzioni

- *Controlla spazio libero* si ferma prima di copiare quando la destinazione ha troppo poco spazio.
- *Conserva attributi* mantiene permessi, proprietario e date sulle copie. Ciò che non è stato possibile mantenere
  viene segnalato; la copia in sé riesce comunque.
- *Segui collegamenti* copia ciò a cui punta un collegamento, non il collegamento stesso.
- *Elimina originali* cancella gli originali dopo averli copiati, il che trasforma la copia in uno spostamento.

Il modo e le opzioni vengono ricordati finché non esci da Navigator.

### Durante l'esecuzione

Il riquadro di avanzamento mostra la velocità e il tempo rimanente. *In background* manda via la copia, così puoi
continuare a lavorare: sulla barra dei menu compare una percentuale, e un clic su di essa riporta il riquadro. Se
la copia ha una domanda mentre è in background, la percentuale mostra un `?` e ti aspetta. *Ferma* chiede conferma
prima di abbandonare la copia.

I file copiati perdono il segno; quelli ignorati lo mantengono.

`Ctrl+Z` annulla la copia; vedi [Annulla](#annulla).

## Creare una directory

`F7` crea una directory nel pannello attivo. Scrivi un percorso come `a/b/c` per creare tutte le directory lungo il
cammino, oppure più nomi separati da `;` per crearne diverse.

![Il riquadro Crea directory, con una riga per il nome](shots/make-directory.svg)

## Rinomina rapida

`Shift+F6`, o *File > Strumenti rinomina > Rinomina rapida*, chiede in un piccolo riquadro il nuovo nome del file
sotto il cursore. Rinomina un solo file dove si trova; per spostare un file, o per rinominarne diversi con una
maschera, usa `F6`.

## Rinomina multipla

`Alt+A`, o *File > Strumenti rinomina > Rinomina multipla*, rinomina i file marcati secondo un unico modello.
L'elenco nella metà inferiore mostra ogni nuovo nome prima che venga fatto qualsiasi cosa, e la riga sotto di esso
dice cosa non va quando un nome non può essere usato: un nome vuoto, un nome che contiene `/`, due file con lo
stesso nome, o un nome già occupato.

![Il riquadro Rinomina multipla: le maschere, cerca e sostituisci, le opzioni, il contatore e l'elenco dei nomi vecchi e nuovi](shots/multi-rename.svg)

Un nuovo nome si costruisce in tre passi.

**Le maschere.** *Maschera nome* costruisce il nome e *Maschera estensione* l'estensione. Il testo viene preso così
com'è, e un segnaposto tra parentesi quadre viene sostituito:

| Segnaposto | Sta per |
|---|---|
| `[N]` | Il vecchio nome senza estensione |
| `[N3]` | Il suo terzo carattere |
| `[N2-5]` | Dal secondo al quinto carattere |
| `[N2-]` | Dal secondo carattere in poi |
| `[N2,4]` | Quattro caratteri a partire dal secondo |
| `[N-3-]` | Gli ultimi tre caratteri |
| `[E]` | La vecchia estensione, tagliata negli stessi modi |
| `[P]` | Il nome della directory in cui si trova il file, tagliato negli stessi modi |
| `[C]` | Un contatore, secondo *Contatore*, *Passo* e *Cifre* |
| `[C10+5:3]` | Un contatore che parte da 10, avanza di 5 e ha tre cifre: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | La data e l'ora di modifica del file |
| `[[]` `[]]` | Una `[` e una `]` |

Una maschera di estensione vuota lascia il nome senza punto.

**Cerca e sostituisci.** *Cerca* e *Cambia con* agiscono sull'intero nome prodotto dalle maschere.

- *Espressione regolare* interpreta la ricerca come espressione regolare; la sostituzione può allora usare `\1` per
  un gruppo.
- *Maiuscole/minuscole* distingue le maiuscole dalle minuscole.
- *Solo la prima occorrenza* sostituisce una sola corrispondenza in ogni nome, non tutte.

**Maiuscole e minuscole.** *Invariato*, *minuscole*, *MAIUSCOLE*, *Ogni Parola* o *Solo la prima*.

*Ripulisci nomi* sistema i nomi prima dei tre passi: i byte che non sono UTF-8 vengono letti nella *Codifica* che
scegli, i caratteri di controllo diventano `_`, e i nomi di una stessa directory che differiscono solo per
maiuscole e minuscole vengono numerati.

Un file il cui nome risulta uguale viene lasciato stare. I nomi che si scambiano tra i file, `a` in `b` e `b` in
`a`, vengono rinominati correttamente.

### Nomi da ripulire

*File > Strumenti rinomina > Seleziona nomi errati* marca ogni file del pannello il cui nome *Ripulisci nomi*
cambierebbe: un nome che non è UTF-8 valido, uno scritto in una forma Unicode decomposta, uno che contiene un
carattere di controllo, e i nomi che differiscono da un altro solo per le maiuscole. `Alt+A` con *Ripulisci nomi*
spuntato li rinomina poi.

## Eliminazione

`F8`, o `Del` con la riga di comando vuota, elimina la selezione dopo aver chiesto conferma. `Shift+F8`,
`Shift+Del` o *File > Elimina file singolo* elimina il file sotto il cursore, qualunque cosa sia marcata.

![Il riquadro Elimina che chiede se eliminare un file, con l'opzione Elimina ricorsivo](shots/erase.svg)

- *Elimina ricorsivo* elimina le directory con tutto il loro contenuto senza chiedere per ciascuna.
- *Sposta nel Cestino* compare quando il [Cestino](drives.md#il-cestino) è in uso. Se non è spuntato, i file vengono
  eliminati definitivamente.

Senza *Elimina ricorsivo* ti viene chiesto per una directory non vuota e per i file su cui non puoi scrivere; a
ogni domanda si può rispondere per tutti i restanti. Quali domande vengano poste è impostato nella pagina
[Conferme](settings.md#conferme) delle impostazioni.

Un'eliminazione lunga può essere mandata in background, come una copia.

## Annulla

`Ctrl+Z`, o *File > Annulla operazione*, annulla l'ultima operazione sui file, e premendolo di nuovo quella
precedente, fino a cinquanta. Dice cosa sta per fare e chiede prima.

| Operazione | Che cosa fa Annulla |
|---|---|
| Una copia, `F5` o un incolla | Rimuove ciò che la copia ha creato, ma solo i file che nulla ha modificato da allora: nel Cestino sul disco, definitivamente altrove |
| Uno spostamento, `F6` o un taglia e incolla | Riporta indietro i file |
| Una rinomina, `F6`, `Alt+F6`, `Shift+F6` o `Alt+A` | Ripristina i vecchi nomi |
| Un'eliminazione nel [Cestino](drives.md#il-cestino) | Ripristina i file dal Cestino |
| La nuova directory di `F7` | La rimuove, se è ancora vuota |

Un file sostituito da una copia o da uno spostamento è perso per sempre, e la domanda dice quanti erano.
L'eliminazione definitiva, gli attributi e i collegamenti non si possono annullare, e nemmeno una copia o uno
spostamento verso un archivio o da un archivio. L'elenco delle operazioni dura finché Navigator non termina ed è
condiviso da tutte le finestre del gestore di file. Finché la riga di comando contiene del testo, `Ctrl+Z` è
lasciato alla riga di comando.

## Attributi dei file

`Alt+E` cambia gli attributi della selezione. Viene applicato solo ciò che cambi, quindi i file che differiscono
per altri aspetti mantengono le loro differenze. *Ricorsivo* applica la modifica anche a tutto ciò che si trova
dentro le directory.

![Il riquadro Attributi file alla pagina Modo: i bit dei permessi, il modo ottale, l'utente, il gruppo e la data](shots/file-attributes.svg)

- *Modo* contiene i permessi: una griglia di lettura, scrittura ed esecuzione per il proprietario, il gruppo e gli
  altri, lo stesso come numero ottale, il proprietario e il gruppo, e la data e l'ora. Nella griglia `R`, `W` e `X`
  spuntano un'intera riga.
- *ACL* elenca le voci di controllo d'accesso oltre al modo, e le aggiunge, modifica e rimuove.
- *Xattr* elenca gli attributi estesi.
- *Flag* contiene i flag del file system, come immutabile e solo aggiunta.

Una casella che mostra `?` significa che i file differiscono su quel punto; lasciala stare per mantenere ogni file
com'è.

### Voci ACL

*Aggiungi* e *Modifica* nella pagina *ACL* aprono una voce. *Tipo* dice se nomina un utente o un gruppo, *Nome*
sceglie quale, e i *Permessi* sono *Lettura*, *Scrittura* ed *Esec.*. *Predefinita, ereditata dai nuovi file* ne fa
una voce predefinita di una directory: ciò che viene creato nella directory la eredita.

### Attributi estesi

*Aggiungi* e *Modifica* nella pagina *Xattr* aprono un attributo, il suo *Nome* e il suo *Valore*. Un valore è
testo, oppure `0x` seguito da cifre esadecimali, oppure `0s` seguito da base64. Le virgolette attorno a un valore
lo mantengono testo.

## Collegamenti

`Shift+F5` crea collegamenti alla selezione nella directory che indichi.

![Il riquadro Crea collegamento: dove va il collegamento, simbolico o fisico, e l'opzione Collegamento relativo](shots/links.svg)

- *Link simbolico* crea un piccolo file che contiene il percorso dell'originale. Può puntare a una directory e a un
  altro disco.
- *Link fisico* dà a un file un secondo nome. Funziona solo per i file, e solo sullo stesso file system.
- *Collegamento relativo* scrive il percorso relativo al collegamento, così il collegamento e l'originale possono
  essere spostati insieme. Vale solo per i collegamenti simbolici.

*File > Collegamenti* offre di più: modificare dove punta un collegamento, rendere i collegamenti relativi o
assoluti, marcare i collegamenti interrotti, e mostrare tutti i nomi di un file con collegamenti fisici.

### Cambiare dove puntano i collegamenti

*File > Collegamenti > Modifica destinazione collegamento* cambia i collegamenti simbolici selezionati.

- Con un solo collegamento selezionato, una riga contiene la sua destinazione da modificare. *Collegamento
  relativo* scrive la nuova destinazione relativa al collegamento.
- Con più collegamenti, *Cerca* e *Cambia con* cambiano la stessa parte di ogni destinazione, che è ciò che serve
  quando un albero è stato spostato.

*Rendi relativo* e *Rendi assoluto* riscrivono la destinazione di ogni collegamento selezionato nell'altro modo,
raggiungendo lo stesso file. *Seleziona interrotti* marca ogni collegamento del pannello che non punta a nulla:
quelli indicati con `!` nell'elenco quando non mostra icone.

### Tutti i nomi di un file

Un file con collegamenti fisici ha più nomi, magari in directory diverse. *File > Collegamenti > Mostra
collegamenti fisici* trova tutti i nomi che il file sotto il cursore ha nel suo file system e li elenca nel
pannello, come [Trova file](panels.md#trova-file) elenca ciò che ha trovato; `Enter` su `..` torna indietro. Le
directory che non puoi leggere vengono saltate, quindi potrebbero essere trovati meno nomi di quanti il file ne
abbia. La colonna *Coll.* della vista dettagliata mostra quanti nomi ha un file.

## Dividere e unire

*File > Spezza/unisci* agisce sul file sotto il cursore, e il nome del file decide quale delle due operazioni
compie.

### Divisione

Qualsiasi file normale viene diviso in parti chiamate `NAME.001`, `NAME.002` e così via, nella directory che
indichi.

![Il riquadro Dividi file: dove vanno le parti, la dimensione di una parte e l'opzione del file di checksum](shots/split.svg)

- *Dim. parte* è la dimensione di ogni parte: un numero di byte, oppure un numero seguito da `K`, `M` o `G`, come
  `100M` o `1.44M`.
- *Scrivi file checksum (.crc)* scrive anche `NAME.crc`, che contiene il nome, la dimensione e il checksum del file.
  Con esso, il file riunito può essere verificato.

Un file non più grande di una parte non viene diviso. Total Commander, Double Commander e 7-Zip possono unire
queste parti.

### Unione

Su una parte (`NAME.001`) o sul `NAME.crc` di una serie, il comando ricompone il file nella directory che indichi.
Legge le parti in ordine finché non ne manca una. Con un file `.crc` verifica anche il risultato; se il checksum
non corrisponde, il file viene mantenuto e ti viene detto.

## Codifica e decodifica UU

La codifica UU trasforma qualsiasi file in testo semplice che può essere inviato dove è ammesso solo testo.

### Codifica

`Ctrl+F7` codifica il file sotto il cursore in `NAME.uue`. Un file grande viene scritto in sezioni, un file
ciascuna.

![Il riquadro Codifica UU: il file da scrivere, i prefissi, il livello di checksum, le righe per sezione e i fine riga](shots/uu-encode.svg)

- *Prefissi* aggiunge righe prima dei dati: la data e l'ora del file, la tabella caratteri usata e delle
  statistiche.
- *Livello checksum* aggiunge checksum così che i danni possano essere individuati in decodifica: nessuno, dell'intero
  file, di ogni sezione, di ogni riga, oppure quello a 64 bit.
- *Righe per sezione* è quante righe di dati vanno in una sezione.
- *Formato destinazione* sceglie come terminano le righe: come su DOS o come su UNIX.

### Decodifica

`Ctrl+F8` decodifica il file sotto il cursore nella directory che indichi. Un file può contenere più file
codificati e le loro sezioni in qualsiasi ordine.

- *Controlla file esistenti* chiede prima di sostituire un file già presente.
- *Mostra messaggi di errore* mostra ogni errore trovato nei dati.
- *Salva file danneggiati* scrive un file anche quando i suoi dati erano danneggiati.

## Checksum

Un elenco di checksum contiene un digest di ogni file, così che i file possano essere verificati in seguito per
danni o modifiche.

![Il riquadro Calcola checksum: cinque algoritmi, un elenco unico o un elenco per file, e il nome dell'elenco](shots/checksums.svg)

*File > Codifica > Checksum > Calcola* calcola l'hash dei file marcati, e di tutto ciò che si trova in una directory
marcata.

- *Algoritmo* è *MD5*, *SHA-1*, *SHA-256*, *SHA-512* o *BLAKE2b*.
- *Un elenco per tutti i file* scrive un solo elenco, con il nome indicato nella riga *File elenco*. *Un elenco per
  ogni file* scrive un elenco accanto a ciascun file.

*Verifica* legge gli elenchi marcati, o l'elenco sotto il cursore, ricalcola l'hash dei file che nominano e riferisce
quanti corrispondono. I file che non corrispondono, o che mancano, sono elencati sotto *Problemi*.

Gli elenchi sono quelli che scrivono e verificano `md5sum`, `sha256sum` e i loro parenti, quindi ciascuna parte può
verificare quelli dell'altra. L'algoritmo di un elenco si riconosce dal suo nome, come `.sha256sum`, `.sha256` o
`SHA256SUMS`, e altrimenti dalla lunghezza dei suoi digest.

## Cifratura

*File > Codifica > Cifratura* cifra e decifra i file con GnuPG (`gpg`) o `age`. Un programma non installato è
disattivato.

![Il riquadro Cifra file: il programma, una passphrase o le chiavi dei destinatari, e due opzioni](shots/encryption.svg)

*Cifra* agisce sui file marcati, e su tutto ciò che si trova in una directory marcata. Ogni file viene scritto
accanto a sé come `NAME.gpg` o `NAME.age`.

- *Programma* è *GnuPG (gpg)* o *age*.
- *Cifra con* una *Passphrase*, digitata due volte, o con le *Chiavi dei destinatari*. I destinatari sono separati
  da spazi: ID o impronte delle chiavi per gpg, chiavi o file di chiavi per age. *Chiavi* sceglie tra le chiavi di
  gpg.
- *ASCII armor* scrive i file cifrati come testo; gpg li chiama `NAME.asc`.
- *Elimina originali* rimuove ogni file una volta scritta la sua copia cifrata.

*Decifra* agisce sui file cifrati marcati, o su quello sotto il cursore, e riscrive ciascuno accanto a sé con il
suo nome senza la terminazione. Una passphrase viene chiesta solo quando un file ne ha bisogno, e una volta sola
per tutti.

## Convertire testo

*File > Codifica > Converti testo* riscrive i file di testo marcati, o quello sotto il cursore, in un'altra
codifica o con altri fine riga. Ogni file viene modificato sul posto.

![Il riquadro Converti file di testo: la codifica da scrivere, come leggere gli altri file e i fine riga](shots/convert-text.svg)

- *Codifica* è la codifica in cui vengono scritti i file.
- *Leggi non UTF-8 come* è la codifica presunta per un file che non è UTF-8 e non ha un byte order mark. Se non ne
  è scelta nessuna, un file del genere viene lasciato stare.
- *Fine riga*: *Mantieni originale*, *LF (Unix)*, *CRLF (DOS, Windows)* o *CR (Mac classico)*.
- *Mantieni date dei file* dà a ogni file riscritto la data che aveva.

Un file che sembra binario, uno il cui testo non può essere scritto nella codifica scelta, e un file molto grande
vengono lasciati stare, e ti viene detto perché. Un file che risulterebbe invariato non viene scritto.

## Apri con

*File > Apri con* apre il file sotto il cursore in una delle applicazioni del desktop, scelta da un elenco di
quelle che gestiscono il suo tipo, con quella abituale per prima.

- *Altre applicazioni* elenca tutte le altre applicazioni installate.
- *Imposta predefinita* sceglie l'applicazione con cui il tipo verrà aperto d'ora in poi, e non apre nulla.
- *Comando* chiede una riga di comando tua. `!.!` in essa sta per il file; senza di esso il nome del file va in
  fondo. Il comando viene eseguito nella console, e ogni estensione mantiene una cronologia dei comandi usati.

Richiede `gio` del desktop o gli strumenti di KDE; vedi *Integrazione desktop* nella pagina
[Comunicazioni](settings.md#comunicazioni) delle impostazioni. Un file su un server viene prima scaricato. Ciò
che un'applicazione modifica non viene rimandato indietro; ciò che modifica un *Comando* sì, al termine del
comando.

`Enter` su un file che nessuna voce di `extensions.ini` gestisce lo apre anch'esso nell'applicazione del desktop,
finché *Altri file al desktop* è spuntato nella pagina [Pannelli file](settings.md#pannelli-file).

## Stampa

`Ctrl+F9`, o *File > Stampa*, stampa i file selezionati dopo aver chiesto conferma. Vanno alla stampante del
sistema tramite `lp`, o `lpr` dove non c'è `lp`, che stampano su `$PRINTER` o sulla stampante predefinita. Le
directory vengono saltate, e ogni file perde il segno una volta inviato alla stampante. L'editor stampa il suo
testo con `F8`.
