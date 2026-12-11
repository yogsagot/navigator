# Client API

![Una richiesta nel client API: il metodo e l'URL, l'ambiente, le pagine della richiesta e il JSON ricevuto in risposta](shots/api-request.svg)

Il client API invia richieste HTTP e mostra ciò che torna indietro, come fanno Postman e Bruno. Conserva le
richieste come fa Bruno: una **collezione** è una cartella che contiene un file `bruno.json`, e ogni richiesta vi è
un file di testo `.bru`; così una collezione si può sfogliare in un pannello, tenere in git e aprire anche in Bruno.

`Enter` su un file `.bru` apre la richiesta nella sua finestra. *Utilità > Plugin > Client API* contiene il resto:

| Voce | Che cosa fa |
|---|---|
| *Nuova richiesta...* | Una richiesta nella directory del pannello, con il nome dato in un riquadro. Una directory che non sta in alcuna collezione ne diventa una |
| *Importa cURL...* | Un comando `curl`, incollato, aperto come nuova richiesta |
| *Importa Postman...* | Una collezione Postman (v2.1) trasformata in collezione in una nuova cartella della directory del pannello |
| *Importa OpenAPI...* | Un documento OpenAPI 3 (JSON o YAML) trasformato in collezione: una richiesta per ogni operazione, una cartella per ogni tag, un ambiente per ogni server |
| *Ambienti...* | Gli ambienti della collezione in cui si trova il pannello |
| *Cronologia...* | Ciò che è stato inviato, il più recente per primo |

## La finestra della richiesta

La riga in alto contiene il metodo, l'URL e *Invia*; quella sotto, l'**ambiente** da cui si riempiono le
`{{variables}}` della richiesta. Sotto di esse ci sono le pagine della richiesta:

- *Parametri*: la query. Segue l'URL, e l'URL segue lei.
- *Intestazioni*: le intestazioni proprie della richiesta. Quelle delle sue cartelle e della collezione
  (`folder.bru`, `collection.bru`) vengono aggiunte all'invio, e prevalgono quelle della richiesta stessa.
- *Corpo*: il suo tipo -- nessuno, JSON, testo, XML, un modulo codificato come URL o un modulo multipart -- e il suo
  testo, nell'editor, oppure i suoi campi. Un campo multipart il cui valore è `@file(path)` invia quel file.
- *Autenticazione*: nessuna, *inherit* (quella della cartella o della collezione), Basic, Bearer, una chiave API in
  un'intestazione o nella query, oppure le client credentials OAuth2, il cui token viene ottenuto una volta e tenuto
  finché non scade.
- *Variabili*: le variabili proprie della richiesta.

In una pagina di righe, `Ins` ne aggiunge una, `Enter` la modifica, `Del` la elimina e `Space` la alterna tra
inviata e tenuta ma non inviata, come fanno i pulsanti accanto all'elenco.

Sotto le pagine c'è ciò che è tornato: lo stato, il tempo impiegato e la dimensione, poi il corpo -- il JSON
rientrato e colorato, Markdown e HTML mostrati come li mostra `F3` -- e le intestazioni. Una variabile che nulla
definisce viene nominata accanto all'ambiente e inviata così com'è scritta.

| Tasto | Che cosa fa |
|---|---|
| `Ctrl+Enter` | Invia la richiesta. *Richiesta > Ferma* la interrompe |
| `F2` | Salva la richiesta nel suo file `.bru`. Una richiesta mai salvata chiede un nome |
| `F3` | Il corpo della risposta in una finestra del visualizzatore |
| `Shift+F3` | Un corpo JSON come albero dei dati di `F3` |
| `Shift+F2` | Salva il corpo della risposta in un file |

*Richiesta > Copia come cURL* mette la richiesta negli appunti come comando `curl`, con le variabili riempite e
l'autenticazione aggiunta. Il salvataggio conserva ciò che la finestra non mostra: una collezione creata in Bruno
mantiene i suoi script e i suoi test, che il client API non esegue.

## Variabili e ambienti

`{{name}}` nell'URL, in un'intestazione, in un campo o nel corpo viene riempito all'invio, dal primo di questi
luoghi che lo definisce: le variabili proprie della richiesta, quelle delle sue cartelle (la più vicina per prima),
l'ambiente scelto, infine quelle della collezione stessa. `{{process.env.NAME}}` legge il file `.env` accanto a
`bruno.json`, poi l'ambiente di Navigator stesso.

*Ambienti...* elenca gli ambienti della collezione (`environments/NAME.bru`) e le variabili di ciascuno. Una
variabile marcata *Segreto* tiene il suo valore nel portachiavi del desktop, mai nel file: il file si limita a
nominarla, così una collezione si può condividere senza le sue password e i suoi token. Senza portachiavi, metti
il valore di un segreto nel file `.env` con lo stesso nome.

## Cronologia

Ogni richiesta inviata viene conservata insieme a ciò che ha ricevuto. *Cronologia...* le elenca; il filtro tiene le
righe che contengono ciò che vi si digita. `Enter` apre una richiesta così com'è stata inviata, non salvata, con la
sua risposta visibile; `F3` mostra la risposta; `Del` elimina la voce. *Cancella cronologia*, nella pagina *Avvio* di
*Opzioni > Impostazioni*, la svuota a ogni avvio, come fa con le cronologie di Navigator stesso.

## Nei pannelli

La colonna *Metodo*, spuntata in *Impostazione colonne*, mostra il metodo di ogni richiesta accanto al suo nome. Un
clic destro su un file `.bru` offre *Apri nel client API* e *Copia come cURL*, la richiesta così com'è scritta.

## Impostazioni

*Opzioni > Impostazioni > Client API* contiene il timeout, se seguire i reindirizzamenti e verificare i certificati,
il corpo di risposta più grande letto, quante richieste tiene la cronologia e se `Enter` su un file `.bru` lo apre
qui. Il plugin richiede `httpx`; senza di esso non si invia nulla, e la finestra della richiesta dice che cosa
installare.
