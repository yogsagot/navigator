# Amazon S3

Plugin S3 avab paneelil bucketid: Amazon S3-s või mis tahes teenuses, mis räägib sama protokolli, näiteks MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi või DigitalOcean Spaces. Saate neid sirvida, faile vaadata ja redigeerida ning faile sinna ja sealt kopeerida klahviga `F5`. See vajab Pythoni paketti `boto3`, mis tuleb plugina paigaldamisel kaasa.

## Bucketi avamine

`Tööriistad > Ühendus > S3 (Amazon S3)...` (või *S3* `Alt+F1`/`Alt+F2` loendi osas *Ühendus*) avab ühenduste halduri nagu teistel protokollidel (abi leht *Ühendused*), nende ridadega:

| Rida | Mis see on |
|---|---|
| *Lõpp-punkt* | Teenuse aadress. Uus ühendus algab Amazoni omaga, `s3.amazonaws.com`; töötab ka piirkondlik, näiteks `s3.eu-west-1.amazonaws.com`. Iga muu aadress, näiteks `minio.lan:9000`, on omaette teenus |
| *Juurdepääsuvõti* | Kes te olete. Tühjana kasutatakse juba seadistatud AWS-i mandaate (keskkond, `~/.aws`, eksemplari roll); `~/.aws` profiili nimi kasutab seda profiili; kõik muu on juurdepääsuvõtme ID ja selle salajast võtit küsitakse paroolina |
| *Bucket/kat.* | Bucket ja kataloog selle sees, kust paneel alustab. Tühjana loetletakse bucketid |
| *Krüpteeri TLS-iga (HTTPS)* | Märgituna jõutakse teenuseni üle HTTPS-i (`s3://`); märkimata üle tavalise HTTP (`s3+http://`), nagu kõrvalmasina MinIO puhul sageli |

Salajast võtit saab küsimisel hoida töölaua võtmerõngas; mujale seda kunagi ei kirjutata.

Käsurealt: `nav s3://s3.amazonaws.com/bucket/dir` või `nav s3+http://KEY@minio.lan:9000/bucket`.

## Mida näidatakse

Juur loetleb konto bucketid. Võti, millel pole lubatud neid loetleda, saab siiski avada bucketi nime järgi. Bucketi sees on kataloogid objektide eesliited kuni märgini `/`.

- Sinna kopeeritud fail laaditakse üles tervikuna: suur fail läheb üles osade kaupa, nii nagu seda loetakse.
- Faili ümbernimetamine kopeerib selle serveris ja kustutab originaali. Kataloog kopeeritakse ja seejärel kustutatakse.
- Objektidel pole õigusi, omanikke ega linke, mida määrata, ja nende aeg on nende üleslaadimise aeg.

## Kui see ebaõnnestub

Lõpp-punkt, milleni ei jõuta, sulgeb ühenduse ja paneel läheb tagasi kettale. Vale salajast võtit küsitakse uuesti. Kui mandaate pole üldse, ütleb Navigator, et andke juurdepääsuvõti või seadistage see kataloogis `~/.aws`.
