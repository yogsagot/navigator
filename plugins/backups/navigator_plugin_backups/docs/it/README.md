# Backup

Il plugin backups apre i repository di [restic](https://restic.net) e di [BorgBackup](https://www.borgbackup.org) in
un pannello. Gli snapshot di un repository sono elencati come directory, e dentro ciascuno c'è ciò che ha salvato. `F3`
visualizza un file com'era allora, e `F5` copia file e directory nell'altro pannello: puoi ripristinare solo ciò che ti
serve senza ripristinare l'intero snapshot. Da qui non si può modificare nulla in un repository.

Il plugin esegue direttamente `restic` o `borg`, quindi quello che usi deve essere installato. Se un comando manca, la
sua voce di menu è disattivata e dice che cosa installare.

## Aprire un repository

- `Utilità > Collegamento > Repository restic...` o `Repository borg...`, oppure le stesse voci sotto *Collegamento*
  nell'elenco di `Alt+F1`/`Alt+F2`. Scrivi il repository come lo daresti allo strumento: una directory come
  `/srv/backup`, o uno remoto come `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` o `ssh://ann@nas/./borg`.
- Sulla directory di un repository in un pannello, *Plugin > Apri come repository di backup* nel menu del clic destro.

`Alt+H` (Disconnetti) lo chiude, come fa con qualsiasi connessione.

## Che cosa viene mostrato

| Dove | Che cosa |
|---|---|
| La radice | restic: ogni snapshot, con un nome dato dal momento in cui è stato fatto e dal suo id breve (`2026-12-08_101500_ab12cd34`). borg: ogni archivio con il proprio nome |
| Dentro uno snapshot | I file e le directory che ha salvato, con dimensioni, date e permessi; i collegamenti mostrano dove puntavano |

restic elenca una directory alla volta, quindi anche uno snapshot enorme si apre rapidamente. borg può elencare un
archivio solo per intero, quindi il primo passo dentro un archivio borg ne legge tutti i nomi di file (una volta sola:
l'elenco viene conservato). Un archivio grande può richiedere un po' di tempo.

`F3` scarica prima l'intero file, perché nessuno dei due strumenti sa leggere solo una parte di un file.

## Password

Quando il repository è cifrato, Navigator ne chiede la password (borg la chiama passphrase), e *Salva nel portachiavi*
la conserva nel portachiavi del desktop. Arriva allo strumento attraverso il suo ambiente (`RESTIC_PASSWORD`,
`BORG_PASSPHRASE`), mai su una riga di comando che altri programmi potrebbero vedere.

Se il tuo ambiente fornisce già la password allo strumento (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` e simili), non viene chiesto nulla.

Il plugin legge i repository restic senza bloccarli (`--no-lock`), quindi può sfogliarli mentre è in corso un backup.
Per borg si usa la riga di comando 1.x.
