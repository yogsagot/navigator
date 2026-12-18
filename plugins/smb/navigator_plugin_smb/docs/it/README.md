# SMB (condivisione Windows)

Il plugin SMB apre in un pannello i file di una condivisione Windows o Samba: sfogliali, visualizza e modifica i file, e copiali dentro e fuori con `F5`. Richiede il pacchetto Python `smbprotocol`, che l'installazione del plugin porta con sé.

## Aprire una condivisione

`Utilità > Collegamento > SMB (condivisione Windows)...` (o *SMB* sotto *Collegamento* nell'elenco di `Alt+F1`/`Alt+F2`) apre un gestore dei collegamenti come quello degli altri protocolli (la pagina *Connessioni* della Guida). Il primo nome della riga *Condivisione/cartella* è la condivisione, e ciò che segue è una directory al suo interno: `public/docs`. Se la riga resta vuota, il pannello elenca le condivisioni del server.

Una password viene chiesta quando il server ne vuole una, e può essere conservata nel portachiavi del desktop. Senza *Utente*, Navigator si connette come ospite, o con un ticket Kerberos che hai già.

Dalla riga di comando: `nav smb://user@server/share/dir`.

## Che cosa funziona

Elenco, visualizzazione, modifica, copia dentro e fuori, creazione di directory, rinomina ed eliminazione funzionano come sul disco. I permessi di Windows non vengono mostrati né modificati.
