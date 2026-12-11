# Plugin

Un plugin è codice scritto da qualcuno diverso dagli autori di Navigator, che Navigator carica all'avvio. Un plugin
può aggiungere comandi, voci di menu, finestre, impostazioni, colonne dei pannelli, connessioni e formati di archivio,
oppure rifiutare un'operazione (un plugin può, per esempio, impedire che certi file vengano cancellati). I plugin non
fanno parte di DOS Navigator, che non ne aveva.

**Un plugin gira con i tuoi diritti**: può leggere e modificare tutto ciò che puoi tu. Installa i plugin dal
catalogo, i cui plugin qualcuno ha letto, o da persone di cui ti fidi.

Ogni modifica ai plugin ha effetto al prossimo avvio di Navigator. Navigator non carica né scarica mai un plugin mentre
è in esecuzione.

## Dove i plugin si aggiungono ai menu

I plugin non allungano i menu di Navigator. Un gioco si trova in `≡ > Giochi`, che prende il posto di *Gioco* appena
è installato un plugin di gioco, con il gioco di Navigator per primo. Ciò che un plugin aggiunge a un altro menu si
trova nel sottomenu *Plugin* di quel menu (`Utilità > Plugin`, `Disco > Plugin`), così come ciò che aggiunge a un menu
del clic destro si trova nel sottomenu *Plugin* di quel menu. Ognuno compare solo quando qualche plugin ci ha messo
qualcosa.

Una funzione che faceva parte di Navigator prima di diventare uno dei [plugin di Navigator](#i-plugin-di-navigator) mantiene il suo
vecchio posto: *File > Progetti*, *File > Codifica > Cifratura*, *Editor > Opzioni > Anteprima affiancata*, *Editor > Language server*, *Disco > Dimensioni directory*, e le voci di
*Utilità > Collegamento* e *Utilità > Shell remota*.

## I plugin di Navigator

Anche questi plugin li scrivono gli autori di Navigator, ma non fanno parte dei pacchetti di Navigator: installane uno
dal [catalogo](#il-catalogo) o con `nav plugin install ID`. Una volta installato, il suo manuale compare sotto *Plugin*
alla fine dell'indice della Guida.

| Plugin | Cosa aggiunge |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Server FTP e FTPS, condivisioni Windows e Samba, Amazon S3 e storage compatibili, e ogni remote di rclone |
| `containers`, `k8s` | Container Docker e Podman, dispositivi Android tramite adb, pod Kubernetes |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument e altri mostrati come pagina da `F3` |
| `encryption` | *File > Codifica > Cifratura*, con GnuPG o age |
| `dirsizes` | *Disco > Dimensioni directory*: cosa occupa lo spazio sotto una directory |
| `preview` | *Editor > Opzioni > Anteprima affiancata*: Mostra un testo Markdown o HTML reso accanto a sé |
| `lsp` | *Editor > Language server*: Apre il testo sul language server che lsp.ini indica per esso |
| `api` | *Utilità > Plugin > Client API*: richieste HTTP inviate e conservate come fa Bruno, con ambienti e cronologia; importazione da Postman, OpenAPI e cURL |
| `irc` | *Utilità > Plugin > Client IRC*: IRC come lo parla mIRC, una scheda per ogni canale e conversazione privata, con log e trasferimenti di file via DCC |
| `projects` | *File > Progetti*: l'albero di una cartella accanto all'editor, i suoi file in schede |
| `processes`, `services` | L'elenco dei processi e il monitor di sistema; i servizi del sistema |
| `git`, `vcs` | Il log, i commit e i branch di git; le lettere di stato per git, Mercurial, Subversion e Jujutsu |

Il catalogo elenca il resto: backup, snapshot, cassaforti, tag, foto, musica, strumenti PDF, un lettore musicale,
lavori cron, una condivisione web, un assistente e giochi.

## La finestra Plugin

`Opzioni > Plugin` elenca ogni plugin, con la sua versione e il suo stato:

| Stato | Cosa significa |
|---|---|
| In esecuzione | Caricato e funzionante |
| No | Disabilitato; Navigator non lo carica |
| Non riuscito | Ha sollevato un errore durante il caricamento o l'avvio, ed è stato escluso. Le righe sotto l'elenco dicono prima perché; [`Perché`](#quando-un-plugin-non-riesce) mostra il rapporto completo |
| Per un altro Navigator | È stato scritto per un'altra versione di Navigator, o della sua interfaccia per i plugin, e non viene caricato |
| Abilitato al riavvio, Disabilitato al riavvio, Rimosso al riavvio, *versione* al riavvio | Una modifica che aspetta il prossimo avvio di Navigator |

Le righe sotto l'elenco riguardano il plugin sotto il cursore: perché non è riuscito o è escluso, se è così, poi la
sua descrizione, la sua categoria e i tag, poi da dove viene: installato da Navigator, installato con pip, o una
directory in `plugins/` accanto a `navigator.ini`.

| Pulsante | Cosa fa |
|---|---|
| Abilita, Disabilita | Attiva o disattiva il plugin dal prossimo avvio. Viene scritto in `navigator.ini`, sotto `[plugins]` |
| Rimuovi | Rimuove un plugin installato da Navigator, e chiede se rimuovere anche le sue impostazioni, le sue tabelle nel database e i suoi file. Un plugin installato con pip si rimuove con pip; uno in `plugins/` cancellandone la directory |
| Installa | Installa un plugin da un file o da un indirizzo (vedi sotto) |
| Catalogo | Apre [il catalogo](#il-catalogo) |
| Opzioni | Apre la pagina del plugin in `Opzioni > Impostazioni`, per un plugin in esecuzione che ne ha una |
| Perché | Per un plugin non riuscito o escluso: [perché](#quando-un-plugin-non-riesce), per intero |
| Riavvia | Avvia di nuovo Navigator, mantenendo le finestre sul desktop, perché le modifiche abbiano effetto. Chiede dei testi non salvati e del lavoro in background come quando si esce |
| Chiudi | Chiude la finestra. Ciò che hanno fatto i pulsanti resta |

## Quando un plugin non riesce

`Perché` apre una finestra con il motivo per cui il plugin non è riuscito e, sotto, il rapporto che Navigator ha
scritto in `errors.log` (accanto al suo database) quando il plugin ha sollevato un errore mentre veniva importato,
registrato o avviato: l'errore e le righe di codice da cui proviene, l'ultima riga l'errore stesso. `Copia` mette il
motivo e il rapporto negli appunti, da inviare a chi mantiene il plugin. Un plugin escluso prima che girasse qualsiasi
suo codice (il suo `plugin.toml` non si poteva leggere, o è per un altro Navigator) non ha rapporto: il motivo è
tutto ciò che c'è.

Motivi comuni:

| Motivo | Cosa fare |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Il plugin ha bisogno di una libreria non installata. Reinstallalo dal catalogo, che installa ciò che gli serve, o installa la libreria |
| `... is not an installed package` | Un entry point nomina un pacchetto che Python non trova: un plugin rimosso con pip, ma non del tutto. Reinstallalo o rimuovilo con pip |
| `... has the id` | Due plugin hanno lo stesso id; viene caricato il primo trovato e l'altro escluso |

## Il catalogo

`Catalogo` legge l'indice dei plugin, l'elenco dei plugin che i manutentori di Navigator hanno letto, e li mostra in
una griglia grande quanto lo schermo permette. Scrivi in `Trova` (o scrivi direttamente nella griglia) per tenere i
plugin che hanno ogni parola scritta nel nome, nella descrizione o nei tag. `Categoria` tiene quelli di un tipo: file e
unità, visualizzatori e documenti, sviluppo, sistema, multimedia, produttività, IA, giochi, o tutti. Ogni riga mostra:

| Colonna | Cosa mostra |
|---|---|
| Stato | *Installato*, *Aggiornamento* (è uscita una versione più recente della tua), *Non disponibile* (nessuna versione va bene per questo Navigator, Python o computer), o niente: non installato |
| Plugin, Nome | L'id del plugin e il suo nome |
| Categoria | Che tipo di plugin è (su uno schermo abbastanza largo; altrimenti è mostrato sotto la griglia) |
| Ultima | La sua versione più recente che va bene per questo Navigator, Python e computer |
| Installato | La versione che hai, se ce l'hai |
| Descrizione | Cosa fa (su uno schermo abbastanza largo; altrimenti è mostrato sotto la griglia) |

I plugin installati sono disegnati nel colore di evidenziazione dell'elenco, gli aggiornamenti in grassetto e quelli
non disponibili attenuati. Fai clic sul titolo di una colonna per ordinare in base a essa, e di nuovo per invertire.
La riga sopra la griglia conta i plugin elencati, quanti sono installati e quanti hanno un aggiornamento. Sotto la
griglia ci sono la descrizione del plugin sotto il cursore, la sua categoria e i tag, e ciò che ne è installato.

Il pulsante accanto dice cosa farà: `Installa` installa la versione adatta più recente, `Aggiorna` sostituisce con essa
la tua versione, e dice `Installato` (e non fa nulla) quando hai l'ultima. Un doppio clic su una riga, o Invio su di
essa, fa lo stesso. Il catalogo resta aperto, e la sua riga diventa *Installato*, così puoi passare al plugin
successivo. `Aggiorna tutti`, in alto, aggiorna ogni plugin che ha un aggiornamento, uno dopo l'altro sotto una barra
di avanzamento; `Annulla` si ferma appena finisce il plugin in installazione, e un plugin che non riesce viene
segnalato alla fine mentre gli altri si aggiornano comunque. Ciò che è installato gira dal prossimo avvio di
Navigator: chiudere il catalogo riporta alla finestra Plugin, dove lo fa `Riavvia`.

Ogni plugin e ogni libreria di cui ha bisogno viene scaricato e controllato con il checksum indicato dall'indice; un
file diverso viene rifiutato. L'indice è firmato, e Navigator ne controlla la firma quando `gpg` è installato. Quando
la riga in fondo al catalogo dice che l'indice non è verificato, Navigator non ha potuto controllarlo, e si affida alla
connessione sicura e ai checksum.

## Installare da un file

`Installa` chiede la wheel di un plugin (un file `.whl`), uno `.zip` del suo pacchetto, o un indirizzo `https://` di
uno dei due. Nessuno ha esaminato un plugin installato così, perciò Navigator chiede prima di installarlo.

## Dalla riga di comando

Il comando `nav plugin` fa lo stesso senza aprire Navigator:

```
nav plugin list                    ogni plugin e il suo stato
nav plugin search WORDS            i plugin del catalogo con quelle parole (--category ID: di un tipo)
nav plugin install NAME            un plugin dal catalogo (NAME==VERSION per una versione precisa)
nav plugin install FILE.whl        un plugin da un file o da un indirizzo https://, dopo aver chiesto
nav plugin update                  versioni più recenti di ciò che il catalogo ha installato
nav plugin disable NAME            ed enable
nav plugin remove NAME             --purge rimuove anche le sue impostazioni, tabelle e file
nav plugin info NAME               ciò che il plugin dice di sé, e dove si trova
```

`nav --no-plugins` avvia Navigator senza alcun plugin, il che aiuta quando un plugin impedisce a Navigator di
funzionare.

## Dove sono tenuti i plugin

Navigator tiene i plugin che installa in `~/.local/share/navigator/plugins/` (sotto `$XDG_DATA_HOME` quando è
impostata), e i file propri di un plugin in `~/.local/share/navigator/plugin-data/`. Navigator non carica nessun
plugin da una directory che un altro utente può modificare. Le pagine di aiuto di un plugin compaiono nella pagina
dell'indice di questa Guida, sotto *Plugin*.
