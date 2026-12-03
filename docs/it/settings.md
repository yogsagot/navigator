# Impostazioni

*Opzioni > Impostazioni* raccoglie tutte le impostazioni in quindici pagine. `Ctrl+PgUp` e `Ctrl+PgDn` cambiano
pagina; le voci sotto *Opzioni > Configurazione* e *Opzioni > File manager* aprono il riquadro alla propria pagina.
Se fermi il mouse su un'opzione, viene mostrato che cosa fa.

*OK* applica subito le modifiche e le scrive in `navigator.ini`. *Annulla* le scarta.

![Il riquadro Impostazioni alla pagina Conferme, con le schede delle pagine in alto](shots/settings.svg)

## Sistema

![Il riquadro Impostazioni alla pagina Sistema: le opzioni, la directory temporanea, che cosa fare in caso di errore imprevisto, la segnalazione dei blocchi e l'accesso root](shots/settings-system.svg)

- *Editor interno* e *Visore interno*: `F4` e `F3` usano l'editor e il visore di Navigator. Se disattivate,
  eseguono il programma indicato in `$EDITOR` e `$PAGER`.
- *Usa appunti di sistema*: copia negli appunti del desktop e incolla da essi. Se disattivata, Navigator tiene
  appunti propri.
- *Mostra file nascosti*: un nuovo pannello mostra i file nascosti. `Ctrl+H` li attiva o disattiva per un pannello.
- *Sync dopo la copia*: ogni file copiato viene scritto fino al disco prima di essere considerato completato.
- *Usa terminale interno*: `Ctrl+O` mostra la console dentro Navigator. Se disattivata, cede l'intero terminale
  alla shell.
- *Finestre comando ingrandite* e *Finestre comando modali*: come si apre un comando eseguito in una finestra
  propria.
- *Directory temporanea*: dove vanno i file temporanei. Vuota significa `$TMPDIR`.
- *Errori imprevisti*: un errore imprevisto mostra un messaggio con i dettagli, oppure chiude Navigator e li
  stampa.
- *Segnala blocco dopo*: per quanti secondi Navigator può smettere di rispondere prima che il motivo venga scritto
  in `errors.log`.
- *Accesso root*: come un'operazione a cui è stato negato il permesso può essere ripetuta come root: tramite
  `sudo`, tramite `pkexec`, oppure mai.
- *Root aperto se inattivo*: per quanti minuti l'accesso root resta aperto dopo l'ultimo uso. Vedi
  [Lavorare come root](as-root.md).

## Avvio

![Il riquadro Impostazioni alla pagina Avvio: le opzioni di avvio e di chiusura](shots/settings-startup.svg)

- *Esegui menu utente*: il menu utente (`F2`) si apre all'avvio di Navigator.
- *Cancella cronologia*: a ogni avvio vengono rimosse le voci della cronologia non fissate.
- *Esci dopo un'ora di inattività*: Navigator si chiude dopo un'ora senza tasti né clic.
- *Salva desktop automaticamente*: le finestre vengono salvate quando esci e ripristinate all'avvio successivo.
- *Conserva directory*: il pannello attivo mantiene la sua directory dopo un comando e in un desktop ripristinato.

## Interfaccia

![Il riquadro Impostazioni alla pagina Interfaccia: le opzioni dello schermo, la dimensione della cronologia e il ritardo dei tooltip, e la lingua, i colori, i glifi, le caselle, la direzione, le schede e l'elenco delle finestre](shots/settings-interface.svg)

- *Orologio*, *Nascondi barra menu*, *Nascondi riga di stato*: l'orologio sulla barra dei menu, la barra dei menu
  stessa fino a `F10`, e la barra dei tasti sull'ultima riga.
- *ESC per schermo utente*: `Esc` su una riga di comando vuota mostra la console fino al tasto successivo.
- *Nascondi riga di comando* e *Autonascondi riga comando*: nascondono la riga di comando sempre, oppure mentre è
  vuota.
- *Cursore a blocco*: un cursore a blocco sulla riga di comando.
- *Ricorda posizione editor* e *Ricorda posizione visore*: un file si riapre nella finestra, e nel punto, in cui
  era stato lasciato.
- *Cronologia file modificati*, *Cronologia file visti*, *Cronologia directory*: mantengono gli elenchi mostrati
  da `Alt+PgUp`, `Alt+PgDn` e `Alt+Backspace`.
- *Cronologia max*: quante voci conserva ciascun elenco della cronologia.
- *Ritardo tooltip (ms)*: quanto a lungo il mouse deve restare fermo prima che compaia un tooltip; 0 per nessuno.
- *Lingua*: la lingua delle didascalie e dei messaggi.
- *Colori*: quanti colori inviare al terminale.
- *Glifi*: quali caratteri si presume abbia il font del terminale: semplice ASCII, Unicode, oppure le icone di un
  Nerd Font.
- *Attenua sotto i dialoghi*: ciò che sta dietro una finestra di dialogo viene disegnato sbiadito.
- *Stile checkbox*: come vengono disegnate le caselle di controllo e i pulsanti di opzione.
- *Direzione testo*: da sinistra a destra, da destra a sinistra, oppure come si legge la lingua.
- *Schede opzioni*: dove questo riquadro mostra le sue schede.
- *Finestre Win+N*: se le finestre aperte sono elencate sulla barra dei menu, per numero o con i loro titoli.

## Conferme

Ogni casella fa sì che Navigator chieda conferma prima dell'azione: eliminare un file, eliminarne diversi,
eliminare una directory non vuota, eliminare file di sola lettura, creare una directory indicata da una copia, un
trascinamento, uscire, salvare nell'editor, eliminare un segnalibro e chiudere una finestra comando il cui comando
è ancora in esecuzione.

## Salvaschermi

![Il riquadro Impostazioni alla pagina Salvaschermi: i salvaschermi scelti e quelli disponibili, e il tempo prima che uno si avvii](shots/settings-savers.svg)

Un salvaschermo prende il controllo dello schermo dopo un certo tempo senza tasti né clic.

- I salvaschermi *Scelti* si alternano. *Aggiungi* ne sposta uno da *Disponibili*, e *Rimuovi* lo toglie.
- *Ora* è quanto attendere, oppure *Mai*.
- *Avvio col mouse*: portare il puntatore nell'angolo in alto a destra avvia subito un salvaschermo; finché è
  nell'angolo in basso a destra non se ne avvia nessuno.

## Paese

![Il riquadro Impostazioni alla pagina Paese: il formato della data, l'ora, il primo giorno della settimana, il calendario e un esempio](shots/settings-country.svg)

- *Formato data*: l'ordine in cui si scrivono le date, oppure *Personalizzato* con il formato scritto per esteso
  sulla riga *Formato personale*.
- *Ora*: un orologio a 12 o a 24 ore.
- *Settimana da*: il primo giorno della settimana nei calendari.
- *Sistema di calendario* e *Vista calendario*: quale calendario mostra la finestra Calendario, e se compare accanto
  a quello gregoriano.

*Esempio* mostra una data e un'ora scritte come scelto.

## Editor/Visore

![Il riquadro Impostazioni alla pagina Editor/Visore: le opzioni dell'editor, quelle del visore, i margini, l'ampiezza della tabulazione, il fine riga e la codifica di riserva](shots/settings-editor-viewer.svg)

Le impostazioni con cui parte una nuova finestra dell'editor o del visore. La maggior parte di quelle dell'editor
può essere cambiata per una sola finestra dal suo menu *Opzioni*.

Opzioni dell'editor:

- *Crea file di backup*: salvare con `F2` conserva il vecchio file come `NAME.bak`.
- *Backspace riduce rientro*: `Backspace` negli spazi iniziali riporta al rientro di una riga precedente.
- *Parentesi auto*: digitare `(`, `{` o `[` digita anche la parentesi corrispondente.
- *Rientro automatico*: `Enter` fa rientrare la nuova riga come quella sopra.
- *A capo automatico* e *Giustifica a capo*: una riga digitata oltre il margine destro va a capo, e la riga rimasta
  indietro viene allargata fino al margine.
- *Blocchi verticali*: i blocchi vengono marcati come colonne.
- *Riempimento ottimale*: gli spazi che raggiungono una posizione di tabulazione vengono scritti come tabulazione.
- *Evidenzia riga* ed *Evidenzia colonna*: la riga e la colonna del cursore vengono evidenziate.
- *Blocchi persistenti*: il blocco resta marcato quando il cursore si sposta. *Sovrascrivi blocchi*, con
  quest'ultima disattivata: digitare e incollare sostituiscono il blocco.
- *Blocca file*: l'editor tiene sul suo file un blocco visibile agli altri programmi.
- *Tasto Tab inserisce tab*: `Tab` inserisce un carattere di tabulazione, non spazi.
- *Numeri di riga*: le righe sono numerate lungo il lato sinistro.
- *Language server*: un nuovo editor apre il suo testo nel [language server](editor.md#language-server) che
  `lsp.ini` indica per esso. Disattivata per impostazione predefinita, perché avvia un programma.
- *Barra delle opzioni*: la cornice inferiore mostra le opzioni della finestra, e un clic ne cambia una.

Opzioni del visore: *Modo hex* apre i file in esadecimale, *A capo* manda a capo le righe lunghe, e *Barra delle
opzioni* è come quella dell'editor.

- *Marg. sinistro*, *Margine destro*, *Rientro 1ª riga*: i margini per la
  [formattazione dei paragrafi](editor.md#margini).
- *Ampiezza tab*: la larghezza di una tabulazione.
- *Fine riga (editor)*: il fine riga assegnato a un nuovo file.
- *Charset di riserva*: come l'editor legge un file che non è UTF-8.

## Tipi di visore

![Il riquadro Impostazioni alla pagina Tipi di visore: ogni tipo di file che F3 mostra in modo speciale, con una casella per attivarlo e le sue maschere di file](shots/settings-viewer-types.svg)

Quali file `F3` mostra come qualcosa di diverso dal loro testo: Markdown, reStructuredText e HTML come pagina, PDF
come il suo testo, le immagini come immagini, CSV e TSV come tabella, e i file strutturati (JSON, YAML, TOML, XML)
come albero. Ciascuno ha una casella per attivarlo e una riga di [maschere di file](panels.md#maschere-di-file) che dice a
quali file si applica. *Database SQLite* è la maschera dei file da aprire come database.

## Pannelli file

![Il riquadro Impostazioni alla pagina Pannelli file: il comportamento e le opzioni di visualizzazione dei pannelli, il tasto destro e la memorizzazione delle impostazioni delle directory](shots/settings-file-manager.svg)

Comportamento:

- *Cambio dir. automatico*: il pannello segue il cursore nell'albero accanto a sé.
- *Trascina-e-rilascia da colonne*: i file possono essere trascinati fuori da un pannello con il mouse.
- *Bip dopo la copia*: il campanello del terminale suona quando una copia finisce.
- *ENTER apre gli archivi*: `Enter` su un archivio vi entra come in una directory.
- *ENTER monta immagini disco*: `Enter` su un file `.iso` o `.img` lo monta e lo apre.
- *SPAZIO alterna selezione*, *DEL elimina file*, *BS - vai a dir. padre*: questi tasti agiscono sul pannello
  mentre la riga di comando è vuota.
- *Usa tasti ←/→*: le frecce, `Home` e `End` modificano una riga di comando che contiene testo. Se disattivata, lo
  fanno con `Shift`.
- *Aggiorna pannelli auto*: un pannello rilegge la sua directory quando questa cambia sul disco.
- *F8 sposta nel Cestino*: `F8` sposta i file nel Cestino invece di eliminarli.
- *Altri file al desktop*: `Enter` su un file per cui non è impostato alcun programma lo apre nell'applicazione del
  desktop.
- *Torna all'ultima posizione*: tornando in una directory, il cursore viene messo dove era stato lasciato.
- *Larghezza colonna Miller*: la larghezza di una colonna nella vista Miller.

Visualizzazione:

- *Titoli colonne*: una riga di intestazione sopra le colonne.
- *Divisore info*: una linea sopra i totali sotto l'elenco.
- *Carattere marcatura* e *Segno*: un file marcato viene indicato con un segno, e quale segno.
- *Riga destinazione link*: una riga sotto il pannello mostra dove punta un collegamento simbolico.
- *Flag opzioni*: la cornice inferiore mostra le opzioni del pannello, e un clic ne cambia una.
- *Stato Git*: in un albero di lavoro git, lo stato di ogni file, e il ramo nel titolo.

*Tasto destro* sceglie che cosa fa il tasto destro del mouse in un pannello: aprire il menu contestuale oppure
marcare file. *Memorizza impostazioni directory* sceglie quali directory conservano il proprio ordinamento, la
propria vista, le proprie colonne e la propria maschera di file.

## Pannello info

![Il riquadro Impostazioni alla pagina Pannello info: le righe che mostra il pannello informazioni, tutte spuntate](shots/settings-drive-info.svg)

Quali righe mostra il pannello informazioni (`Ctrl+L`): il nome della directory, i suoi totali, il file sotto il
cursore, i dettagli multimediali, la dimensione del volume, lo spazio libero e l'etichetta, la memoria della
macchina e il file informativo della directory.

## Pannelli predefiniti

![Il riquadro Impostazioni alla pagina Pannelli predef.: l'ordinamento, le righe sotto l'elenco, il pannello sinistro e la modalità del pannello](shots/settings-panel-defaults.svg)

Come partono i pannelli di un nuovo gestore di file.

- *Ordina per* e *Ordine inverso*: l'ordine in cui vengono elencati i file.
- *Dimensione directory*: la dimensione di ogni directory viene calcolata e mostrata.
- *File corrente*, *File selezionati*, *Totali*, *Spazio libero*: le righe sotto l'elenco.
- *Evidenzia file*: i file sono colorati secondo il loro tipo.
- *Eseguibili prima* e *Archivi prima*: questi file vengono elencati prima degli altri.
- *Pannello sinistro nel nuovo Manager*: un pannello di file, il pannello informazioni, un albero, oppure niente.
- *Modo vista*: la vista semplice, dettagliata o a elenco.

## Colonne

![Il riquadro Impostazioni alla pagina Colonne: le colonne per il disco, per una ricerca di file e per un archivio](shots/settings-column-defaults.svg)

Quali colonne mostra un pannello nella vista dettagliata, impostate separatamente per tre tipi di elenco. `Alt+K`
le cambia per un solo pannello; vedi [Impostazione delle colonne](panels.md#impostazione-colonne).

- *Disco*: una directory sul disco o su un server. Le colonne sono *Dimens*, *Attributi*, *Coll.* (quanti nomi ha
  il file), *Proprietario* e *Data*.
- *Ricerca*: l'elenco con cui [Trova file](panels.md#trova-file) riempie un pannello. Le stesse colonne.
- *Archivi*: dentro un archivio. *Dim. originale*, *Dim. compressa*, *Rapporto* (quanto è stato compresso),
  *Attributi*, *Proprietario* e *Data*.

## Evidenziazione

![Il riquadro Impostazioni alla pagina Evidenziazione: le maschere di file dei cinque gruppi che i pannelli colorano](shots/settings-highlight-groups.svg)

Le [maschere di file](panels.md#maschere-di-file) dei cinque gruppi che i pannelli colorano: *Immagini*, *Audio e
video*, *Documenti*, *Codice sorgente* e *File temporanei*. Un file che corrisponde alla maschera di un gruppo viene
elencato nel colore di quel gruppo finché *Evidenzia file* è spuntata per il pannello. I colori stessi sono quelli
del tema, e si cambiano in *Opzioni > Colori* ([Colori](customizing.md#colori)).

Questi gruppi colorano i nomi nei pannelli; quali colori riceve il testo dentro un file nel visore e nell'editor si
imposta in `highlight.ini` ([Evidenziazione della sintassi](editor.md#evidenziazione-della-sintassi)).

## Comunicazioni

![Il riquadro Impostazioni alla pagina Comunicazioni: i tempi delle connessioni, i file scaricati, l'integrazione con il desktop, le opzioni di ssh e le notifiche](shots/settings-remote.svg)

- *Keep-alive ogni*: ogni quanto viene inviato un messaggio per mantenere aperta una connessione a un server.
- *Attesa connessione*: quanto attendere la risposta di un server.
- *Chiudi connessione inattiva*: quanto a lungo resta aperta una connessione non usata.
- *Controlla modifiche ogni*: ogni quanto si controlla se la directory di un server è cambiata.
- *Un file cambiato da un programma torna indietro*: se un tale file viene caricato di nuovo: dopo averlo chiesto,
  sempre, oppure mai.
- *Integrazione desktop*: quali servizi del desktop vengono usati per i volumi, i collegamenti e l'apertura dei
  file.
- *Opzioni ssh della shell remota*: parole aggiunte al comando `ssh` di ogni shell remota.
- *Notifica quando un'operazione lunga finisce inosservata*: come viene avvisato il desktop che un'operazione lunga
  è terminata mentre il terminale era in secondo piano.

## Strumenti

![Il riquadro Impostazioni alla pagina Strumenti: i file di identità di age, e ogni quanto leggono l'elenco dei processi, i servizi e il monitor di sistema](shots/settings-tools.svg)

- *File di identità age*: i file di chiave con cui `age` decifra.
- *Elenco processi legge ogni*, *Servizi: legge ogni*, *Monitor di sistema legge ogni*: ogni quanto si aggiornano
  quelle finestre.
- *Gestore servizi*: con quale gestore dei servizi dialoga la finestra Servizi.
- *Righe di journal in F3*: quanta parte del log di un servizio apre `F3`.
