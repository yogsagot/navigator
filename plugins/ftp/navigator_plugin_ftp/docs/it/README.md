# FTP

Il plugin FTP apre in un pannello i file di un server FTP o FTPS: sfogliali, visualizza e modifica i file, e copiali dentro e fuori con `F5`. Non richiede nulla di installato: FTP fa parte di Python.

## Aprire un server

`Utilità > Collegamento > FTP...` (o *FTP* sotto *Collegamento* nell'elenco di `Alt+F1`/`Alt+F2`) apre un gestore dei collegamenti come quello degli altri protocolli (la pagina *Connessioni* della Guida), con una riga in più:

- *Cifra con TLS (FTPS)*: se spuntata, la sessione e i dati passano su TLS (`ftps://`); se non spuntata, FTP
  semplice (`ftp://`). Un nuovo collegamento parte non spuntato.

Un *Utente* lasciato vuoto accede come anonimo. Una password viene chiesta quando il server ne vuole una, e può essere conservata nel portachiavi del desktop.

Dalla riga di comando: `nav ftp://user@host/dir`, o `nav ftps://host/`.

## Che cosa funziona

Elenco, visualizzazione, modifica, copia dentro e fuori, creazione di directory, rinomina, eliminazione e modifica dei permessi funzionano come sul disco. Un server che elenca i suoi file con `MLSD` ne dà gli orari esatti; il `LIST` di uno più vecchio viene letto come meglio si può. Una connessione che il server fa cadere viene ristabilita.
