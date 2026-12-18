# Amazon S3

S3 spraudnis atver panelī kausus (buckets): Amazon S3 vai jebkurā pakalpojumā, kas runā tā protokolā, piemēram,
MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi vai DigitalOcean Spaces. Tos var pārlūkot, failus skatīt un
rediģēt, kā arī kopēt failus turp un atpakaļ ar `F5`. Vajadzīga Python pakotne `boto3`, ko atnes spraudņa
instalēšana.

## Kausa atvēršana

`Rīki > Savienojumi > S3 (Amazon S3)...` (vai *S3* daļā *Savienojumi* lodziņā `Alt+F1`/`Alt+F2`) atver savienojumu
pārvaldnieku tādu pašu kā citiem protokoliem (palīdzības lapa *Savienojumi*), ar šīm rindām:

| Rinda | Kas tā ir |
|---|---|
| *Galapunkts* | Pakalpojuma adrese. Jauns savienojums sākas ar Amazon adresi `s3.amazonaws.com`; der arī reģionāla, piemēram, `s3.eu-west-1.amazonaws.com`. Jebkura cita adrese, piemēram, `minio.lan:9000`, ir atsevišķs pakalpojums |
| *Piekļuves atslēga* | Kas jūs esat. Tukša izmanto jau iestatītos AWS akreditācijas datus (vidi, `~/.aws`, instances lomu); `~/.aws` profila nosaukums izmanto šo profilu; jebkas cits ir piekļuves atslēgas ID, un tās slepenā atslēga tiek prasīta kā parole |
| *Kauss/dir.* | Kauss un direktorija tajā, kur panelis sākas. Tukšs uzskaita kausus |
| *Šifrēt ar TLS (HTTPS)* | Atzīmēts, pakalpojumu sasniedz caur HTTPS (`s3://`); neatzīmēts, caur vienkāršu HTTP (`s3+http://`), kā tas bieži ir ar MinIO blakus datorā |

Slepeno atslēgu var glabāt darbvirsmas atslēgu saišķī, kad tā tiek prasīta; nekur citur tā netiek ierakstīta.

No komandrindas: `nav s3://s3.amazonaws.com/bucket/dir` vai `nav s3+http://KEY@minio.lan:9000/bucket`.

## Kas tiek parādīts

Saknē ir uzskaitīti konta kausi. Atslēga, kurai nav atļauts tos uzskaitīt, tomēr var atvērt kausu pēc nosaukuma.
Kausa iekšienē direktorijas ir objektu prefiksi līdz `/`.

- Fails, to iekopējot, tiek augšupielādēts vesels: liels fails tiek sūtīts pa daļām, kamēr to lasa.
- Faila pārdēvēšana to nokopē serverī un izdzēš oriģinālu. Direktorija tiek nokopēta un pēc tam izdzēsta.
- Objektiem nav iestatāmu atļauju, īpašnieku vai saišu, un to laiks ir augšupielādes laiks.

## Kad tas neizdodas

Galapunkts, ko nevar sasniegt, aizver savienojumu, un panelis atgriežas uz disku. Nepareiza slepenā atslēga tiek
prasīta vēlreiz. Ja akreditācijas datu nav vispār, Navigator aicina norādīt piekļuves atslēgu vai iestatīt to
`~/.aws`.
