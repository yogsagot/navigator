# Amazon S3

Insticksprogrammet S3 öppnar buckets i en panel: på Amazon S3, eller på vilken tjänst som helst som talar dess
protokoll, som MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi eller DigitalOcean Spaces. Bläddra i dem, visa och
redigera filer, och kopiera filer in och ut med `F5`. Det behöver Python-paketet `boto3`, som följer med när
insticksprogrammet installeras.

## Öppna en bucket

`Verktyg > Länk > S3 (Amazon S3)...` (eller *S3* under *Länk* i listan `Alt+F1`/`Alt+F2`) öppnar en länkhanterare
som de andra protokollens (Hjälpens sida *Anslutningar*), med dessa rader:

| Rad | Vad den är |
|---|---|
| *Slutpunkt* | Tjänstens adress. En ny länk börjar med Amazons, `s3.amazonaws.com`; en regional som `s3.eu-west-1.amazonaws.com` fungerar också. Varje annan adress, som `minio.lan:9000`, är en egen tjänst |
| *Åtkomstnyckel* | Vem du är. Tom använder de AWS-autentiseringsuppgifter som redan är inställda (miljön, `~/.aws`, en instans roll); namnet på en profil i `~/.aws` använder den profilen; allt annat är ett åtkomstnyckel-ID, och dess hemliga nyckel efterfrågas som ett lösenord |
| *Bucket/kat.* | Bucketen, och en katalog i den, där panelen börjar. Tom listar bucketarna |
| *Kryptera med TLS (HTTPS)* | Markerad nås tjänsten över HTTPS (`s3://`); avmarkerad, över vanlig HTTP (`s3+http://`), som en MinIO på datorn bredvid ofta är |

Den hemliga nyckeln kan sparas i skrivbordets nyckelring när den efterfrågas; den skrivs aldrig någon annanstans.

Från kommandoraden: `nav s3://s3.amazonaws.com/bucket/dir`, eller `nav s3+http://KEY@minio.lan:9000/bucket`.

## Vad som visas

Roten listar kontots buckets. En nyckel som inte får lista dem kan ändå öppna en bucket med namn. Inuti en bucket är
katalogerna objektens prefix fram till ett `/`.

- En fil laddas upp hel när den kopieras in: en stor går upp i delar medan den läses.
- Att byta namn på en fil kopierar den på servern och tar bort originalet. En katalog kopieras och tas sedan bort.
- Objekt har inga behörigheter, ägare eller länkar att ställa in, och deras tid är när de laddades upp.

## När det misslyckas

En slutpunkt som inte går att nå stänger anslutningen, och panelen går tillbaka till disken. En felaktig hemlig nyckel
efterfrågas igen. Utan några autentiseringsuppgifter alls säger Navigator att du ska ange en åtkomstnyckel eller
ställa in en i `~/.aws`.
