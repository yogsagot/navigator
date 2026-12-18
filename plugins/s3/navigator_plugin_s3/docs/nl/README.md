# Amazon S3

De plugin S3 opent buckets in een paneel: op Amazon S3, of op elke dienst die het protocol ervan spreekt, zoals MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi of DigitalOcean Spaces. Blader erdoor, bekijk en bewerk bestanden, en kopieer bestanden heen en terug met `F5`. De plugin heeft het Python-pakket `boto3` nodig, dat met de installatie van de plugin wordt meegebracht.

## Een bucket openen

`Hulpmiddelen > Link > S3 (Amazon S3)...` (of *S3* onder *Link* in de lijst van `Alt+F1`/`Alt+F2`) opent een verbindingsbeheerder zoals die van de andere protocollen (de helppagina *Verbindingen*), met deze regels:

| Regel | Wat het is |
|---|---|
| *Endpoint* | Het adres van de dienst. Een nieuwe verbinding begint met dat van Amazon, `s3.amazonaws.com`; een regionaal adres zoals `s3.eu-west-1.amazonaws.com` werkt ook. Elk ander adres, zoals `minio.lan:9000`, is een dienst op zich |
| *Access key* | Wie u bent. Leeg gebruikt de AWS-gegevens die al zijn ingesteld (de omgeving, `~/.aws`, de rol van een instantie); de naam van een `~/.aws`-profiel gebruikt dat profiel; al het andere is een access key ID, en om de bijbehorende geheime sleutel wordt gevraagd als om een wachtwoord |
| *Bucket/map* | De bucket, en een map daarin, waar het paneel begint. Leeg somt de buckets op |
| *Versleutelen met TLS (HTTPS)* | Aangevinkt wordt de dienst via HTTPS bereikt (`s3://`); niet aangevinkt via gewoon HTTP (`s3+http://`), zoals een MinIO op de machine ernaast vaak is |

De geheime sleutel kan in de sleutelbos van het bureaublad worden bewaard wanneer erom wordt gevraagd; hij wordt nergens anders weggeschreven.

Vanaf de opdrachtregel: `nav s3://s3.amazonaws.com/bucket/dir` of `nav s3+http://KEY@minio.lan:9000/bucket`.

## Wat er wordt getoond

De wortel somt de buckets van het account op. Een sleutel die ze niet mag opsommen, kan toch een bucket bij naam openen. Binnen een bucket zijn de mappen de voorvoegsels van de objecten tot aan een `/`.

- Een bestand wordt in zijn geheel geüpload wanneer het erheen wordt gekopieerd: een groot bestand gaat in delen omhoog terwijl het wordt gelezen.
- Een bestand hernoemen kopieert het op de server en verwijdert het origineel. Een map wordt gekopieerd en daarna verwijderd.
- Objecten hebben geen rechten, eigenaars of links om in te stellen, en hun tijd is het moment waarop ze werden geüpload.

## Als het mislukt

Een endpoint dat niet bereikbaar is, sluit de verbinding, en het paneel gaat terug naar de schijf. Om een verkeerde geheime sleutel wordt opnieuw gevraagd. Zonder enige toegangsgegevens zegt Navigator dat u een access key moet opgeven of er een in `~/.aws` moet instellen.
