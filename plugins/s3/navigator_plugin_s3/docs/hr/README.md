# Amazon S3

Dodatak S3 otvara buckete na ploči: na Amazon S3 ili na bilo kojoj usluzi koja govori njegov protokol, poput MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi ili DigitalOcean Spaces. Pregledavajte ih, prikazujte i uređujte datoteke te ih kopirajte unutra i van tipkom `F5`. Treba mu Python paket `boto3`, koji se instalira zajedno s dodatkom.

## Otvaranje bucketa

`Alati > Veza > S3 (Amazon S3)...` (ili *S3* pod *Veza* u popisu `Alt+F1`/`Alt+F2`) otvara upravitelj veza poput onoga za ostale protokole (stranica *Veze* u Pomoći), s ovim recima:

| Redak | Što je to |
|---|---|
| *Krajnja točka* | Adresa usluge. Nova veza počinje Amazonovom, `s3.amazonaws.com`; radi i regionalna poput `s3.eu-west-1.amazonaws.com`. Svaka druga adresa, poput `minio.lan:9000`, zasebna je usluga |
| *Pristupni ključ* | Tko ste vi. Prazno koristi već postavljene AWS vjerodajnice (okruženje, `~/.aws`, ulogu instance); ime profila iz `~/.aws` koristi taj profil; sve ostalo je ID pristupnog ključa, a njegov tajni ključ traži se kao lozinka |
| *Bucket/mapa* | Bucket, i mapa u njemu, gdje ploča počinje. Prazno ispisuje buckete |
| *Šifriraj s TLS-om (HTTPS)* | Kad je označeno, usluzi se pristupa preko HTTPS-a (`s3://`); kad nije, preko običnog HTTP-a (`s3+http://`), kao što je često slučaj s MinIO-om na susjednom računalu |

Tajni ključ može se čuvati u privjesku ključeva radne površine kad se traži; nikad se ne zapisuje nigdje drugdje.

S naredbenog retka: `nav s3://s3.amazonaws.com/bucket/dir` ili `nav s3+http://KEY@minio.lan:9000/bucket`.

## Što se prikazuje

Korijen ispisuje buckete računa. Ključ koji ih ne smije ispisati ipak može otvoriti bucket po imenu. Unutar bucketa mape su prefiksi objekata do znaka `/`.

- Datoteka se prenosi cijela kad se kopira unutra: velika se šalje u dijelovima dok se čita.
- Preimenovanje datoteke kopira je na poslužitelju i briše izvornik. Mapa se kopira, a zatim briše.
- Objekti nemaju dozvole, vlasnike ni veze koje bi se postavljale, a njihovo je vrijeme trenutak kad su preneseni.

## Kad ne uspije

Krajnja točka do koje se ne može doći zatvara vezu, a ploča se vraća na disk. Pogrešan tajni ključ traži se ponovno. Bez ikakvih vjerodajnica Navigator kaže da treba unijeti pristupni ključ ili ga postaviti u `~/.aws`.
