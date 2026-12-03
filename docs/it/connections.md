# Connessioni

Come si porta un pannello su un server, e come vengono conservate le connessioni che usi. Che cos'è ogni tipo di
luogo, e gli altri modi per raggiungerlo, sono descritti in [Luoghi diversi dal disco](drives.md).

## Il gestore dei collegamenti

Ogni voce di *Utilità > Collegamento*, come *SSH (SFTP)* (`Alt+F11`), apre a sinistra le connessioni conservate per
quel protocollo e a destra le righe di una connessione.

![Il riquadro Collegamento SSH: tre connessioni salvate a sinistra, il nome, l'host, l'utente, la porta e la directory della prima a destra](shots/link-manager.svg)

- Il riquadro si apre con le righe vuote. Compilale e premi *Connetti* per una connessione che non viene conservata.
- Scegli una connessione sotto *Salvati* per inserirla nelle righe. Un doppio clic vi si connette.
- *Nuovo* crea una connessione conservata, con un nome che puoi sovrascrivere. *Salva* conserva ciò che hai
  cambiato; una connessione modificata è indicata con `*`, e lasciarla chiede se salvarla. *Elimina* rimuove la
  connessione.
- *Connetti* porta lì il pannello attivo. Da *Utilità > Shell remota* apre invece una shell in una finestra.

Le righe sono quelle di [una connessione](#una-connessione). Ognuna ricorda ciò che conteneva prima; `Down` su una
riga apre la sua cronologia.

Il gestore SSH ne ha altre tre:

- *Opzioni ssh* vengono passate a `ssh` quando si apre una shell remota.
- *Inoltri* imposta gli [inoltri di porta](#inoltri-di-porta) della connessione.
- *Copia chiave* mette una delle tue chiavi pubbliche sul server, così che le connessioni successive non
  richiedano password.

*Configura* del gestore rclone esegue `rclone config` per configurare i remoti.

## Una connessione

![Il riquadro Collegamento SSH compilato: host, utente, porta, directory e nome, e Memorizza tra i collegamenti](shots/connect.svg)

| Riga | Che cos'è |
|---|---|
| *Host* | Il nome o l'indirizzo del server. Per SSH funziona un nome `Host` di `~/.ssh/config`, e ciò che dice il file compila un utente e una porta lasciati vuoti |
| *Utente* | L'utente con cui connettersi |
| *Porta* | La porta, quando non è quella abituale del protocollo |
| *Directory* | Dove parte il pannello sul server |
| *Nome* | Il nome con cui la connessione viene conservata |

Le righe differiscono un po' tra i protocolli: una connessione FTP ha *Cifra con TLS*, che la rende FTPS, e un
luogo GVfs/KIO ha solo un *Nome* e un *URI*.

*Memorizza tra i collegamenti* salva la connessione con il suo nome, per riconnettersi in un passo.

## Password e passphrase

La password di un server, o la passphrase di una chiave privata, viene chiesta quando la connessione ne ha
bisogno. *Salva nel portachiavi* la memorizza nel portachiavi del desktop, così non viene chiesta di nuovo.
Compare solo dove c'è un portachiavi in cui conservarla.

## Una chiave host sconosciuta

La prima volta che ti connetti a un server SSH, la sua chiave host non è in `~/.ssh/known_hosts`, e ti viene
chiesto se proseguire, come fa `ssh`.

![La domanda Host SSH sconosciuto: l'host, il tipo e l'impronta della sua chiave, e i pulsanti Accetta, Salva e Annulla](shots/host-key.svg)

- *Accetta* considera affidabile la chiave solo per questa connessione.
- *Salva* la scrive anche in `~/.ssh/known_hosts`, così non ti viene chiesto di nuovo.
- *Annulla* non si connette.

Prima di accettare, confronta l'impronta mostrata con una ottenuta dall'amministratore del server.

## Inoltri di porta

*Inoltri* nel gestore SSH elenca gli inoltri di porta di una connessione. *Aggiungi*, *Modifica* ed *Elimina*
cambiano l'elenco, che viene conservato con la connessione quando la salvi.

![Il riquadro Inoltri di porta: due inoltri locali, uno remoto e uno dinamico SOCKS, con Aggiungi, Modifica ed Elimina](shots/port-forwards.svg)

| Tipo | Che cosa fa |
|---|---|
| *Locale (-L)* | Una porta su questa macchina porta alla destinazione, raggiunta dal server |
| *Remoto (-R)* | Una porta sul server porta alla destinazione, raggiunta da questa macchina |
| *Dinamico, SOCKS (-D)* | Una porta su questa macchina è un proxy SOCKS attraverso il server |

*Indirizzo ascolto* e *Porta di ascolto* sono l'estremità che attende le connessioni, e *Host destinazione* e
*Porta destinazione* dove vengono inviate. Un inoltro dinamico non ha destinazione.

## Collegamenti salvati

*Utilità > Collegamenti salvati* elenca in un unico riquadro le connessioni conservate di tutti i protocolli.
*Connetti* apre quella sotto il cursore, *Modifica* la cambia, *Aggiungi* ne crea una nuova ed *Elimina* la
rimuove. Le modifiche vengono conservate quando esci con *OK*.

![Il riquadro Collegamenti salvati: cinque connessioni su SFTP, FTP, SMB e S3, ciascuna con nome, protocollo e server](shots/saved-links.svg)

*Utilità > Disconnetti*, `Alt+H`, chiude una connessione; un pannello che la mostrava torna al disco.
