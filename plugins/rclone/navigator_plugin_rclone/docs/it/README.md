# rclone

Il plugin rclone apre in un pannello qualsiasi remoto che `rclone` conosca: Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, un server WebDAV e una settantina di altri. Sfogliali, visualizza e modifica i file, e copiali dentro e fuori con `F5`. Richiede il comando `rclone`; senza di esso la sua voce è in grigio.

## Aprire un remoto

`Utilità > Collegamento > Remoto rclone...` (o *Remoto rclone* sotto *Collegamento* nell'elenco di `Alt+F1`/`Alt+F2`) apre un gestore dei collegamenti come quello degli altri protocolli (la pagina *Connessioni* della Guida). Sotto i tuoi collegamenti salvati elenca ogni remoto che `rclone config` ha configurato, con il suo tipo; scegline uno e premi *Connetti*. `Ctrl+R` rilegge l'elenco.

- *Remoto* è il nome del remoto, esattamente come l'ha chiamato `rclone config`.
- *Directory* è dove parte il pannello; vuota è la radice del remoto.
- *Configura...* esegue `rclone config` in una finestra, per configurare i remoti, modificarli o rimuoverli.

Una configurazione di rclone conservata cifrata chiede la sua password una volta, e la password può essere conservata nel portachiavi del desktop.

Dalla riga di comando: `nav rclone://REMOTE/dir`.

## Che cosa funziona

Elenco, visualizzazione, modifica, copia dentro e fuori, creazione di directory, rinomina ed eliminazione funzionano come sul disco, per quanto il servizio lo permette: su un remoto che non può rinominare una directory, questa viene copiata e l'originale eliminato.
