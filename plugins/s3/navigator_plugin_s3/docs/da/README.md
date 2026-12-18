# Amazon S3

S3-pluginnet åbner buckets i et panel: på Amazon S3 eller på enhver tjeneste, der taler dens protokol, såsom MinIO,
Ceph, Cloudflare R2, Backblaze B2, Wasabi eller DigitalOcean Spaces. Gennemse dem, vis og rediger filer, og kopiér
filer ind og ud med `F5`. Det kræver Python-pakken `boto3`, som følger med, når pluginnet installeres.

## Åbne en bucket

`Værktøjer > Link > S3 (Amazon S3)...` (eller *S3* under *Link* i listen fra `Alt+F1`/`Alt+F2`) åbner en
linkhåndtering som de andre protokollers (Hjælps side *Forbindelser*), med disse linjer:

| Linje | Hvad den er |
|---|---|
| *Endepunkt* | Tjenestens adresse. Et nyt link starter med Amazons, `s3.amazonaws.com`; en regional som `s3.eu-west-1.amazonaws.com` virker også. Enhver anden adresse, såsom `minio.lan:9000`, er en tjeneste for sig |
| *Adgangsnøgle* | Hvem du er. Tom bruger de AWS-legitimationsoplysninger, der allerede er sat op (miljøet, `~/.aws`, en instans' rolle); navnet på en profil i `~/.aws` bruger den profil; alt andet er et adgangsnøgle-id (access key ID), og dets hemmelige nøgle spørges om som en adgangskode |
| *Bucket/mappe* | Den bucket og en mappe i den, hvor panelet starter. Tom viser listen over buckets |
| *Kryptér med TLS (HTTPS)* | Afkrydset nås tjenesten over HTTPS (`s3://`); ikke afkrydset over almindelig HTTP (`s3+http://`), som en MinIO på maskinen ved siden af ofte er |

Den hemmelige nøgle kan gemmes i skrivebordets nøglering, når der spørges om den; den skrives aldrig andre steder.

Fra kommandolinjen: `nav s3://s3.amazonaws.com/bucket/dir` eller `nav s3+http://KEY@minio.lan:9000/bucket`.

## Hvad vises

Roden viser kontoens buckets. En nøgle, der ikke må vise dem, kan stadig åbne en bucket ved navn. Inde i en bucket er
mapperne objekternes præfikser op til en `/`.

- En fil uploades hel, når den kopieres ind: en stor fil sendes op i dele, mens den læses.
- Omdøbning af en fil kopierer den på serveren og sletter originalen. En mappe kopieres og slettes derefter.
- Objekter har ingen rettigheder, ejere eller links at sætte, og deres tid er, hvornår de blev uploadet.

## Når det mislykkes

Et endepunkt, der ikke kan nås, lukker forbindelsen, og panelet går tilbage til disken. En forkert hemmelig nøgle
spørges om igen. Uden nogen legitimationsoplysninger overhovedet beder Navigator om en adgangsnøgle eller om at sætte
en op i `~/.aws`.
