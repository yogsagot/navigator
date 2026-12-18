# Amazon S3

El connector S3 obre buckets en un plafó: a Amazon S3, o a qualsevol servei que parli el seu protocol, com ara MinIO,
Ceph, Cloudflare R2, Backblaze B2, Wasabi o DigitalOcean Spaces. Podeu navegar-hi, visualitzar i editar fitxers, i
copiar fitxers cap a dins i cap a fora amb `F5`. Necessita el paquet de Python `boto3`, que s'instal·la amb el
connector.

## Obrir un bucket

`Utilitats > Enllaç > S3 (Amazon S3)...` (o *S3* sota *Enllaç* a la llista d'`Alt+F1`/`Alt+F2`) obre un gestor
d'enllaços com el dels altres protocols (la pàgina *Connexions* de l'Ajuda), amb aquestes línies:

| Línia | Què és |
|---|---|
| *Punt d'accés* | L'adreça del servei. Un enllaç nou comença amb la d'Amazon, `s3.amazonaws.com`; una de regional com `s3.eu-west-1.amazonaws.com` també funciona. Qualsevol altra adreça, com `minio.lan:9000`, és un servei a part |
| *Clau d'accés* | Qui sou. Buit, fa servir les credencials d'AWS ja configurades (l'entorn, `~/.aws`, el rol d'una instància); el nom d'un perfil de `~/.aws` fa servir aquest perfil; qualsevol altra cosa és un identificador de clau d'accés (access key ID), i la seva clau secreta es demana com una contrasenya |
| *Bucket/carpeta* | El bucket, i un directori a dins, on comença el plafó. Buit, llista els buckets |
| *Xifra amb TLS (HTTPS)* | Marcada, s'arriba al servei per HTTPS (`s3://`); desmarcada, per HTTP sense xifrar (`s3+http://`), com sovint passa amb un MinIO a la màquina del costat |

La clau secreta es pot desar a l'anell de claus de l'escriptori quan es demana; no s'escriu enlloc més.

Des de la línia d'ordres: `nav s3://s3.amazonaws.com/bucket/dir` o `nav s3+http://KEY@minio.lan:9000/bucket`.

## Què es mostra

L'arrel llista els buckets del compte. Una clau que no els pot llistar encara pot obrir un bucket pel nom. Dins d'un
bucket, els directoris són els prefixos dels objectes fins a una `/`.

- Un fitxer es puja sencer quan s'hi copia: un de gran puja per parts a mesura que es llegeix.
- Canviar el nom d'un fitxer el copia al servidor i suprimeix l'original. Un directori es copia i després se suprimeix.
- Els objectes no tenen permisos, propietaris ni enllaços per establir, i la seva hora és quan es van pujar.

## Quan falla

Un punt d'accés que no es pot assolir tanca la connexió, i el plafó torna al disc. Una clau secreta incorrecta es torna a
demanar. Sense cap credencial, Navigator diu que doneu una clau d'accés o que en configureu una a `~/.aws`.
