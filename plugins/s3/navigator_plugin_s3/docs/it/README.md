# Amazon S3

Il plugin S3 apre i bucket in un pannello: su Amazon S3, o su qualsiasi servizio che parli il suo protocollo, come MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi o DigitalOcean Spaces. Sfogliali, visualizza e modifica i file, e copiali dentro e fuori con `F5`. Richiede il pacchetto Python `boto3`, che l'installazione del plugin porta con sé.

## Aprire un bucket

`Utilità > Collegamento > S3 (Amazon S3)...` (o *S3* sotto *Collegamento* nell'elenco di `Alt+F1`/`Alt+F2`) apre un gestore dei collegamenti come quello degli altri protocolli (la pagina *Connessioni* della Guida), con queste righe:

| Riga | Che cos'è |
|---|---|
| *Endpoint* | L'indirizzo del servizio. Un nuovo collegamento parte con quello di Amazon, `s3.amazonaws.com`; funziona anche uno regionale come `s3.eu-west-1.amazonaws.com`. Qualsiasi altro indirizzo, come `minio.lan:9000`, è un servizio a sé |
| *Chiave di accesso* | Chi sei. Vuota usa le credenziali AWS già configurate (l'ambiente, `~/.aws`, il ruolo di un'istanza); il nome di un profilo di `~/.aws` usa quel profilo; qualsiasi altra cosa è un ID di chiave di accesso, e la sua chiave segreta viene chiesta come una password |
| *Bucket/cartella* | Il bucket, e una directory al suo interno, dove parte il pannello. Vuoto elenca i bucket |
| *Cifra con TLS (HTTPS)* | Se spuntata, il servizio viene raggiunto via HTTPS (`s3://`); se non spuntata, via HTTP semplice (`s3+http://`), come spesso accade con un MinIO sulla macchina accanto |

La chiave segreta può essere conservata nel portachiavi del desktop quando viene chiesta; non viene mai scritta altrove.

Dalla riga di comando: `nav s3://s3.amazonaws.com/bucket/dir`, o `nav s3+http://KEY@minio.lan:9000/bucket`.

## Che cosa viene mostrato

La radice elenca i bucket dell'account. Una chiave che non può elencarli può comunque aprire un bucket per nome. Dentro un bucket, le directory sono i prefissi degli oggetti fino a una `/`.

- Un file viene caricato intero quando viene copiato dentro: uno grande sale a parti man mano che viene letto.
- Rinominare un file lo copia sul server ed elimina l'originale. Una directory viene copiata e poi eliminata.
- Gli oggetti non hanno permessi, proprietari o collegamenti da impostare, e il loro orario è quello in cui sono stati caricati.

## Quando non riesce

Un endpoint che non si riesce a raggiungere chiude la connessione, e il pannello torna al disco. Una chiave segreta errata viene chiesta di nuovo. Senza alcuna credenziale, Navigator dice di indicare una chiave di accesso o di configurarne una in `~/.aws`.
