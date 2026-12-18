# Amazon S3

Vtičnik S3 odpre na plošči buckete: na Amazon S3 ali na kateri koli storitvi, ki govori njegov protokol, kot so
MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi ali DigitalOcean Spaces. Po njih lahko brskate, prikažete in urejate
datoteke ter jih z `F5` kopirate noter in ven. Potrebuje Pythonov paket `boto3`, ki se namesti skupaj z vtičnikom.

## Odpiranje bucketa

`Orodja > Povezava > S3 (Amazon S3)...` (ali *S3* pod *Povezava* v seznamu `Alt+F1`/`Alt+F2`) odpre upravitelja
povezav, kot ga imajo drugi protokoli (stran *Povezave* v Pomoči), s temi vrsticami:

| Vrstica | Kaj je |
|---|---|
| *Končna točka* | Naslov storitve. Nova povezava se začne z Amazonovim, `s3.amazonaws.com`; deluje tudi regionalni, na primer `s3.eu-west-1.amazonaws.com`. Vsak drug naslov, na primer `minio.lan:9000`, je samostojna storitev |
| *Dostopni ključ* | Kdo ste. Prazno uporabi že nastavljene poverilnice AWS (okolje, `~/.aws`, vlogo instance); ime profila iz `~/.aws` uporabi ta profil; vse drugo je ID dostopnega ključa, njegov skrivni ključ pa se vpraša kot geslo |
| *Bucket/mapa* | Bucket in mapa v njem, kjer se plošča začne. Prazno izpiše buckete |
| *Šifriraj s TLS (HTTPS)* | Če je označeno, se do storitve dostopa prek HTTPS (`s3://`); če ni, prek navadnega HTTP (`s3+http://`), kot pogosto velja za MinIO na sosednjem računalniku |

Skrivni ključ je mogoče, ko se vpraša zanj, hraniti v zbirki ključev namizja; nikamor drugam se ne zapiše.

Iz ukazne vrstice: `nav s3://s3.amazonaws.com/bucket/dir` ali `nav s3+http://KEY@minio.lan:9000/bucket`.

## Kaj je prikazano

Koren izpiše buckete računa. Ključ, ki jih ne sme izpisati, lahko bucket vseeno odpre po imenu. Znotraj bucketa so
mape predpone objektov do znaka `/`.

- Datoteka se ob kopiranju noter naloži v celoti: velika gre gor po delih, kakor se bere.
- Preimenovanje datoteke jo skopira na strežniku in izbriše izvirnik. Mapa se skopira in nato izbriše.
- Objekti nimajo dovoljenj, lastnikov ali povezav, ki bi jih lahko nastavili, njihov čas pa je čas nalaganja.

## Ko kaj ne uspe

Končna točka, ki je ni mogoče doseči, zapre povezavo in plošča se vrne na disk. Za napačen skrivni ključ se vpraša
znova. Brez kakršnih koli poverilnic Navigator pove, naj vnesete dostopni ključ ali ga nastavite v `~/.aws`.
