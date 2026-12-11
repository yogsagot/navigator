# Client IRC

![La finestra di una rete IRC: una scheda per il suo stato, una per ogni canale e ogni conversazione privata, le righe di un canale con i membri accanto, e la riga in cui si scrive](shots/irc-channel.svg)

Il client IRC parla IRC come fa mIRC: una finestra per ogni rete, con una scheda per lo stato della rete e una per
ogni canale e ogni conversazione privata (una *query* in IRC). I membri di un canale sono elencati accanto alle sue
righe, e ciò che si scrive nella riga in basso viene detto nella scheda visibile, o eseguito se è un `/command`.
*Utilità > Plugin > Client IRC* contiene:

| Voce | Che cosa fa |
|---|---|
| *Connetti...* | Una rete conservata, o un server digitato (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) con il nick da usare |
| *Reti...* | Le reti conservate: i loro server, nick, password e i canali in cui entrano |
| *Trasferimenti* | I file ricevuti e inviati via DCC, a che punto è ciascuno o come è finito |

Una rete già aperta viene portata in primo piano invece di essere aperta di nuovo. Un server digitato senza porta
viene raggiunto con TLS sulla 6697; `+` davanti a una porta chiede TLS su di essa, e la 6697 e la 7000 lo hanno
sempre.

## La finestra IRC

Le schede sono sulla riga in alto: prima lo stato della rete, poi i canali e le conversazioni private nell'ordine in
cui sono stati aperti. Una scheda con qualcosa di nuovo è segnata; un canale in cui il client non è più viene
mostrato tra parentesi quadre. La riga sotto le schede è l'argomento del canale, oppure, nello stato, il server e il
suo ritardo (lag).

| Tasto | Che cosa fa |
|---|---|
| `Enter` | Dire ciò che è stato scritto, o eseguire il `/command` |
| `Up`, `Down` | Ciò che è stato scritto prima in questa scheda |
| `Tab` | Completare la parola prima del cursore: un nick (prima chi ha parlato per ultimo; a inizio riga seguito da `: `), un `#channel` o un `/command`. Un altro `Tab` propone il successivo |
| `PgUp`, `PgDn` | Scorrere le righe; scorrendo in alto, ciò che arriva viene contato in basso a destra |
| `Ctrl+End` | Tornare alla riga più recente |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | La scheda successiva, quella precedente |
| `Alt+1`...`Alt+9` | La scheda con quel numero |
| `Ctrl+W` | Chiudere la scheda: si esce da un canale, si dimentica una conversazione privata; sullo stato, si chiude la finestra |

Ogni scheda conserva ciò che vi è stato scritto a metà. Il menu *IRC* della finestra contiene *Entra...*,
*Conversazione privata...*, *Nick...*, *Assente*, *Lista canali*, le schede, *Parla in privato* e *Whois del nick* per
il nick sotto il cursore dell'elenco, *Ricollega*, *Disconnetti* e *Chiudi*; `Enter` su un nick dell'elenco apre una
conversazione privata con lui. Chiudere una finestra connessa chiede prima conferma, poi lascia la rete con il
messaggio di uscita.

Una riga che non comincia con `/` viene detta nella scheda. Questi comandi sono quelli del client stesso; ogni altro
viene inviato al server così come è scritto (`/knock #channel` diventa `KNOCK #channel`), e `//text` dice il testo,
barra compresa.

| Comando | Che cosa fa |
|---|---|
| `/join #channel [key]` | Entrare in un canale (il `#` si può omettere); più d'uno separati da virgole |
| `/part [#channel] [reason]` | Uscire dal canale |
| `/msg nick text`, `/query nick [text]` | Dire qualcosa in privato; `/query` apre la sua scheda |
| `/me text` | Un'azione: *\* me saluta* |
| `/notice target text`, `/ctcp nick command` | Una notice, una richiesta CTCP (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Cambiare nick |
| `/topic [text]` | Mostrare o impostare l'argomento del canale |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Espellere, bandire (un nick diventa `nick!*@*`), entrambi |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Dare o togliere `@` e `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | I modi; un invito |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Chi è qualcuno; chi c'è in un canale; i canali del server |
| `/away [text]`, `/back` | Assente con un messaggio, e di ritorno |
| `/dcc send nick [file]`, `/dcc chat nick` | Un file inviato, una chat offerta (vedi *DCC* più avanti) |
| `/clear`, `/close` | Svuotare la scheda (qui, non il suo log); chiuderla |
| `/quit [reason]` | Lasciare la rete; la finestra resta |
| `/raw line` | Inviare una riga al server così com'è |

Il grassetto e i colori inviati dagli altri vengono mostrati come li mostra mIRC (l'impostazione *Colori mIRC* li
spegne). Per inviarli, scrivi `%B` per il grassetto, `%C` e un numero di colore per il colore (`%C4red`), `%I`
corsivo, `%U` sottolineato, `%R` inverso, `%O` per chiuderli tutti, e `%%` per un segno di percentuale: `Ctrl+B` e
`Ctrl+K` sono tasti di Navigator stesso.

Una riga che nomina il nick, o una delle *Parole evidenziate*, è un'evidenziazione: viene dipinta come tale, la sua
scheda viene segnata, suona il campanello del terminale e, finché il terminale non è in primo piano, una notifica del
desktop la segnala. Un messaggio privato conta come una.

## Reti

*Reti...* elenca le reti conservate, in `networks.toml` nella directory dei dati del plugin
(`~/.local/share/navigator/plugin-data/irc/`). *Aggiungi...* e *Modifica...* aprono una rete:

- *Server*: provati a turno, separati da virgole, scritti come li accetta *Connetti...*.
- *Nick* e *Nick alternativi*: il nick usato, e quelli provati quando è già preso (poi il nick con `_` aggiunto).
  Lasciato vuoto, il nick è quello dell'impostazione *Nick*.
- *Nome utente*, *Nome reale*: ciò che mostra `WHOIS`.
- *SASL*: l'accesso ai servizi della rete prima di entrare in qualunque canale -- *PLAIN* con l'*Account* (altrimenti
  il nick) e la sua password, oppure *EXTERNAL* con il *Certificato* del client (un file PEM con la sua chiave, che
  anche TLS presenta).
- Le password di *Server*, *SASL* e *NickServ*: conservate nel portachiavi del desktop, mai nel file. Senza
  portachiavi non si conserva nulla, e le password SASL e NickServ vengono chieste alla connessione alla rete.
- *Entra automaticam.*: i canali in cui si entra una volta connessi, separati da virgole; `#channel key` per uno con
  chiave.
- *Comandi*: scritti una volta connessi, prima di entrare nei canali: `/mode me +x; /msg HostServ ON`, separati da
  `;`.
- *Identificati con NickServ*: `IDENTIFY` inviato a NickServ una volta connessi, per una rete senza SASL.
- *Connetti all'avvio*: la connessione avviene all'avvio di Navigator (con l'impostazione *Connetti all'avvio*
  attiva).

Una connessione che cade viene ristabilita, dopo un'attesa che cresce ogni volta, e si rientra nei canali in cui si
era. A un server muto per due minuti si chiede se è ancora lì; muto per altri due minuti, viene lasciato e ci si
ricollega. Ciò che si invia esce al ritmo del server, così che un lungo incolla non venga preso per flood.

*Opzioni > Salva desktop* conserva la finestra di ogni rete e le sue schede: caricando il desktop ci si ricollega e
si rientra nei canali.

## Log

Le righe di ogni scheda vengono scritte in `logs/NETWORK/TAB/YYYY-MM-DD.log` nella directory dei dati del plugin, come
testo semplice, una per riga -- `12:00:05 <ada> morning all` --, che `F3` mostra. Quando una scheda si riapre, le sue
ultime righe vengono rilette dai suoi log, sopra una riga *Righe dal log*. *Log per ogni scheda* spegne i log.

## DCC

DCC invia file, e chat, direttamente tra due client, senza il server.

- Per un file offerto viene posta una domanda, con il suo nome e la sua dimensione. Se accettato, va nella *Directory
  di download* -- altrimenti nella directory di download del desktop, altrimenti in `downloads` nella directory dei
  dati del plugin --, con un nome suo quando ce n'è già uno con quel nome; quando c'è un file più corto con quel nome,
  se ne chiede il resto.
- `/dcc send nick file`, oppure *Invia via IRC DCC...* su un file nel menu contestuale di un pannello, offre un file;
  `/dcc send nick` da solo chiede quale, proponendo per primo il file sotto il cursore del pannello.
- `/dcc chat nick`, oppure una chat offerta e accettata, apre una scheda chiamata `=nick`, dove ciò che si scrive va
  direttamente all'altro.
- *Trasferimenti* elenca ogni trasferimento: ricevuto (`<-`) o inviato (`->`), quanto ne è passato, a che velocità, o
  come è finito. `Del` annulla quello sotto il cursore.

Dietro un router, l'altro client deve poter raggiungere questo: imposta le *Porte DCC* (`5000-5010`) e inoltrale
a questo computer, e l'*Indirizzo DCC* sull'indirizzo che si vede dall'esterno.

## Impostazioni

*Opzioni > Impostazioni > Client IRC* contiene il *Nick* e il *Nome reale* predefiniti, il *Messaggio di uscita*, le
*Parole evidenziate* (separate da virgole), come viene mostrata l'ora di ogni riga (*Formato ora*, come `%H:%M`;
vuoto per nessuna), quante righe tiene ogni scheda, e gli interruttori: *Colori mIRC*, *Bip all'evidenziazione*,
*Notifica all'evidenz.*, *Log per ogni scheda* e *Connetti all'avvio*; e per DCC la *Directory di download*, le
*Porte DCC* e l'*Indirizzo DCC*.
