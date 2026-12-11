# Language server

Un language server è un programma che capisce un linguaggio -- Python, C, Rust, Go, TypeScript e altri -- e dice che
cosa non va in un testo mentre lo si scrive. Con *Editor > Opzioni > Language server* attivato, l'editor apre il testo
sul server per il suo tipo di file, gli invia ciò che digiti, e sottolinea ciò che il server segnala. Con *Numeri di
riga* attivato, un segno accanto al numero indica la riga: un errore, un avviso o una nota.

Il server conosce anche i nomi nel testo: dove ciascuno è definito, dove è usato, e che cos'è.

| Tasto | Cosa fa |
|---|---|
| `Alt+Down` | Va al problema successivo, ripartendo dal primo; il suo messaggio appare di passaggio |
| `Alt+Up` | Va a quello precedente |
| `F12` | Va dove è definito il nome sotto il cursore, aprendone il file se è un altro -- in un progetto (plugin *projects*), in una scheda della finestra del progetto; più punti vengono proposti in un riquadro |
| `Shift+F12` | Ogni punto in cui è usato il nome sotto il cursore, in un riquadro; scegline uno per andarci |
| `Ctrl+Alt+Left` | Torna al punto da cui si è partiti con l'ultimo `F12` o riferimento; di nuovo per quello prima |
| `Ctrl+Shift+I` | Ciò che il server dice del nome sotto il cursore -- il suo tipo, la sua documentazione -- accanto a esso, fino al tasto successivo |
| `Ctrl+Space` | I nomi che possono andare al cursore, in un riquadro sotto di esso; digitando si restringe l'elenco, `Enter` mette quello scelto al posto del nome iniziato. Se ce n'è uno solo, entra subito |
| `Ctrl+Shift+Space` | La chiamata in cui si trova il cursore: i suoi parametri, con quello che si sta digitando messo in risalto |
| `Ctrl+Alt+L` | Impagina il testo come fa il server: rientri, spazi, a capo. Con un blocco marcato, solo le sue righe, se il server lo sa fare |
| `Shift+F6` | Rinomina il nome sotto il cursore: chiede il nuovo nome, poi lo cambia ovunque sia usato |
| `Alt+Enter` | Ciò che il server propone di fare qui -- correggere il problema sotto il cursore, mettere in ordine gli import -- in un riquadro; scegline uno per farlo |

Ciò che questi comandi cambiano viene cambiato nell'editor, mai direttamente sul disco: un file raggiunto dalla
modifica che non è aperto viene aperto in una finestra tutta sua, con il testo cambiato e non salvato, così puoi
guardarlo e salvarlo -- o annullare lì, un passo per ogni file. Un completamento che richiede un import lo porta con
sé, nello stesso passo di annullamento.

Una parte arriva da sola mentre digiti: dopo un `.` si apre il riquadro dei nomi, e dopo una `(` i parametri della
chiamata compaiono accanto al cursore e ti seguono dall'uno all'altro mentre digiti le virgole -- quali caratteri lo
facciano è una scelta del server.

Sono tutti in *Editor > Language server* e, con un clic destro nel testo, in *Strumenti del language server*, insieme a
*Problemi* (`Ctrl+Alt+P`), che elenca ogni problema in un riquadro da cui sceglierne uno. Anche fermare il mouse su una parola sottolineata ne mostra il messaggio. `Ctrl+Shift+I` e
`Ctrl+Shift+Space` arrivano a Navigator solo in un terminale che parla il protocollo di tastiera di kitty; altrove usa
il menu.

L'opzione è disattivata per un nuovo editor; *Language server* in *Opzioni > Impostazioni > Language server* la attiva
per tutti. Quale server gira per quale file è scritto in `lsp.ini`, accanto a `navigator.ini`, che *Opzioni > Language
server* apre:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Ogni sezione è una [maschera di file](../panels.md#maschere-di-file); la prima che corrisponde al file sceglie il server.
- `command` è la riga di comando del server. Vuota, o `none`, significa nessun server per quei file.
- `language` è il nome del linguaggio come lo conoscono i server.
- `roots` indica i file o le cartelle che segnano la cartella principale di un progetto, cercati a partire dalla
  cartella del file verso l'alto. Un server viene avviato una volta per ogni progetto e condiviso da tutti i suoi file,
  e fermato un minuto dopo la chiusura del suo ultimo file.

Il file elenca i server più comuni: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` e `jdtls`. Non fanno parte di Navigator: installa quelli che vuoi. Se
uno non è installato, lo si dice una volta sola, quando un file lo chiede per la prima volta. Solo i file sul disco
vengono aperti su un server; un file su un'unità remota o in un archivio si modifica come prima.
