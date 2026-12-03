# Luoghi diversi dal disco

Un pannello può mostrare più delle directory del tuo disco. Ovunque si trovi, i file si visualizzano, si
modificano, si copiano e si eliminano nello stesso modo.

## Archivi

`Enter` su un archivio, come un file zip o tar, entra al suo interno come se fosse una directory. Copia i file
fuori da esso, o al suo interno, con `F5`. [Archivi](archives.md) spiega come crearli ed estrarli.

## Server, container e dispositivi

*Utilità > Collegamento* apre un pannello su un'altra macchina o un altro servizio. Ogni voce conserva un elenco
delle connessioni che hai fatto, per connetterti di nuovo; [Connessioni](connections.md) descrive la sua finestra
di dialogo.

| Voce | Che cosa raggiunge |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Un server tramite SSH |
| *FTP* | Un server FTP o FTPS |
| *SMB* | Una condivisione Windows |
| *S3* | Un bucket in S3 o in un servizio compatibile |
| *Container Docker*, *Container Podman* | I file all'interno di un container in esecuzione |
| *Dispositivo Android* | Un telefono o un tablet, tramite `adb` |
| *Remoto rclone* | Qualsiasi remoto configurato in `rclone`, come Google Drive o Dropbox |
| *Collegamento GVfs/KIO* | Tutto ciò che il desktop può raggiungere, come un telefono tramite MTP o un server WebDAV |

Una voce è in grigio quando il programma di cui ha bisogno non è installato; il suo suggerimento indica il
programma.

Puoi anche digitare un indirizzo dove viene chiesta una directory, come `sftp://user@host/dir` o
`smb://host/share`.

*Utilità > Shell remota* apre una shell sul server, nel container o sul dispositivo. *Utilità > Disconnetti*,
`Alt+H`, chiude una connessione; un pannello che la stava mostrando torna al disco.

## Volumi

*Disco > Volumi* elenca i dischi e i supporti rimovibili, e li monta, li smonta e li espelle.

![La finestra Volumi: tre volumi con il loro tipo, quanto sono pieni, lo spazio libero e la dimensione](shots/volumes.svg)

### Immagini disco

`Enter` su un'immagine disco, un file `.iso` o `.img`, oppure *Disco > Monta immagine* con il cursore su di essa,
la monta in sola lettura e la apre nel pannello. *Disco > Smonta immagine*, dentro l'immagine o su di essa, la
smonta di nuovo e riporta al file immagine i pannelli che si trovavano al suo interno. Serve udisks2, che è attivo
nella maggior parte dei desktop; *ENTER monta immagini disco* nella pagina [Pannelli file](settings.md#pannelli-file)
delle impostazioni disattiva la parte di `Enter`.

## Il Cestino

![Il Cestino in un pannello: una directory e quattro file eliminati, e da dove proviene quello sotto il cursore e quando è stato eliminato](shots/trash.svg)

`F8` sposta i file del disco nel Cestino invece di eliminarli quando *F8 sposta nel Cestino* è spuntata nella
pagina [Pannelli file](settings.md#pannelli-file) delle impostazioni. La finestra
[Eliminazione](file-operations.md#eliminazione) ha allora *Sposta nel Cestino* spuntata; toglila per eliminare i file
definitivamente. [Annulla](file-operations.md#annulla), `Ctrl+Z`, annulla l'ultimo spostamento nel Cestino.

*Disco > Cestino*, o un doppio clic sull'icona del cestino, mostra i file del Cestino nel pannello attivo. La riga
sotto il pannello dice da dove proviene il file sotto il cursore e quando è stato eliminato.

- *File > Ripristina dal Cestino* rimette i file selezionati dove si trovavano.
- `F8` lì li elimina definitivamente.
- `F5` li copia fuori, come da qualsiasi directory.

*Disco > Svuota Cestino* elimina definitivamente tutto ciò che è nel Cestino, dopo aver chiesto conferma.

## Segnalibri

`Alt+F1` e `Alt+F2` aprono un elenco di directory tra i segnalibri per il pannello sinistro e per quello destro, e
`Alt+C` per quello attivo. [Segnalibri](bookmarks.md) riporta i tasti dell'elenco.
