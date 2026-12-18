# Amazon S3

Utvidelsen S3 åpner bucketer i et panel: på Amazon S3, eller på enhver tjeneste som snakker protokollen, som MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi eller DigitalOcean Spaces. Bla gjennom dem, vis og rediger filer, og kopier filer inn og ut med `F5`. Den trenger Python-pakken `boto3`, som følger med når utvidelsen installeres.

## Åpne en bucket

`Verktøy > Kobling > S3 (Amazon S3)...` (eller *S3* under *Kobling* i `Alt+F1`/`Alt+F2`-listen) åpner en koblingsbehandler som for de andre protokollene (hjelpesiden *Tilkoblinger*), med disse linjene:

| Linje | Hva den er |
|---|---|
| *Endepunkt* | Tjenestens adresse. En ny kobling starter med Amazons, `s3.amazonaws.com`; en regional som `s3.eu-west-1.amazonaws.com` virker også. Enhver annen adresse, som `minio.lan:9000`, er en egen tjeneste |
| *Tilgangsnøkkel* | Hvem du er. Tom bruker AWS-legitimasjonen som allerede er satt opp (miljøet, `~/.aws`, en instans' rolle); navnet på en `~/.aws`-profil bruker den profilen; alt annet er en tilgangsnøkkel-ID, og den hemmelige nøkkelen spørres det om som et passord |
| *Bucket/mappe* | Bucketen, og en mappe inne i den, der panelet starter. Tom lister bucketene |
| *Krypter med TLS (HTTPS)* | Avkrysset nås tjenesten over HTTPS (`s3://`); uten avkrysning over vanlig HTTP (`s3+http://`), slik en MinIO på maskinen ved siden av ofte er |

Den hemmelige nøkkelen kan lagres i skrivebordets nøkkelring når det spørres om den; den skrives aldri noe annet sted.

Fra kommandolinjen: `nav s3://s3.amazonaws.com/bucket/dir` eller `nav s3+http://KEY@minio.lan:9000/bucket`.

## Hva som vises

Roten lister kontoens bucketer. En nøkkel som ikke får liste dem, kan likevel åpne en bucket ved navn. Inne i en bucket er mappene objektenes prefikser fram til en `/`.

- En fil lastes opp hel når den kopieres inn: en stor fil sendes opp i deler mens den leses.
- Å endre navn på en fil kopierer den på tjeneren og sletter originalen. En mappe kopieres og slettes deretter.
- Objekter har ingen tillatelser, eiere eller lenker å sette, og tiden deres er når de ble lastet opp.

## Når det feiler

Et endepunkt som ikke kan nås, lukker tilkoblingen, og panelet går tilbake til disken. Det spørres på nytt om en feil hemmelig nøkkel. Uten noen legitimasjon i det hele tatt ber Navigator deg oppgi en tilgangsnøkkel eller sette opp en i `~/.aws`.
