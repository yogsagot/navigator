# Amazon S3

Pluginul S3 deschide bucket-uri într-un panou: pe Amazon S3 sau pe orice serviciu care vorbește protocolul său, cum ar fi MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi sau DigitalOcean Spaces. Le puteți răsfoi, puteți vizualiza și edita fișiere și puteți copia fișiere înăuntru și în afară cu `F5`. Are nevoie de pachetul Python `boto3`, pe care instalarea pluginului îl aduce.

## Deschiderea unui bucket

`Utilitare > Legătură > S3 (Amazon S3)...` (sau *S3* sub *Legătură* în lista `Alt+F1`/`Alt+F2`) deschide un manager de legături ca al celorlalte protocoale (pagina de ajutor *Conexiuni*), cu aceste linii:

| Linie | Ce este |
|---|---|
| *Endpoint* | Adresa serviciului. O legătură nouă pornește cu cea a Amazon, `s3.amazonaws.com`; merge și una regională, cum ar fi `s3.eu-west-1.amazonaws.com`. Orice altă adresă, cum ar fi `minio.lan:9000`, este un serviciu aparte |
| *Cheie de acces* | Cine sunteți. Goală, folosește credențialele AWS deja configurate (mediul, `~/.aws`, rolul unei instanțe); numele unui profil din `~/.aws` folosește acel profil; orice altceva este un ID de cheie de acces, iar cheia sa secretă este cerută ca o parolă |
| *Bucket/dosar* | Bucket-ul și un director din el unde pornește panoul. Gol, listează bucket-urile |
| *Criptare cu TLS (HTTPS)* | Bifată, serviciul este accesat prin HTTPS (`s3://`); nebifată, prin HTTP simplu (`s3+http://`), cum este adesea un MinIO de pe mașina de alături |

Cheia secretă poate fi păstrată în portcheiul desktopului când este cerută; nu este scrisă niciodată în altă parte.

Din linia de comandă: `nav s3://s3.amazonaws.com/bucket/dir` sau `nav s3+http://KEY@minio.lan:9000/bucket`.

## Ce se afișează

Rădăcina listează bucket-urile contului. O cheie care nu are voie să le listeze poate totuși deschide un bucket după nume. Într-un bucket, directoarele sunt prefixele obiectelor până la un `/`.

- Un fișier este încărcat întreg când este copiat înăuntru: unul mare urcă pe bucăți pe măsură ce este citit.
- Redenumirea unui fișier îl copiază pe server și șterge originalul. Un director este copiat și apoi șters.
- Obiectele nu au permisiuni, proprietari sau legături de setat, iar ora lor este cea la care au fost încărcate.

## Când nu reușește

Un endpoint care nu poate fi atins închide conexiunea, iar panoul revine la disc. O cheie secretă greșită este cerută din nou. Fără nicio credențială, Navigator spune să dați o cheie de acces sau să configurați una în `~/.aws`.
