# Amazon S3

S3-laajennus avaa bucketeja paneeliin: Amazon S3:ssa tai missä tahansa palvelussa, joka puhuu sen protokollaa, kuten MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi tai DigitalOcean Spaces. Voit selata niitä, katsella ja muokata tiedostoja sekä kopioida tiedostoja sinne ja sieltä `F5`:llä. Se tarvitsee Python-paketin `boto3`, joka tulee laajennuksen asennuksen mukana.

## Bucketin avaaminen

`Työkalut > Yhteys > S3 (Amazon S3)...` (tai *S3* `Alt+F1`/`Alt+F2`-luettelon osassa *Yhteys*) avaa yhteyshallinnan kuten muillakin protokollilla (ohjeen sivu *Yhteydet*), näillä riveillä:

| Rivi | Mikä se on |
|---|---|
| *Päätepiste* | Palvelun osoite. Uusi yhteys alkaa Amazonin osoitteella `s3.amazonaws.com`; myös alueellinen, kuten `s3.eu-west-1.amazonaws.com`, toimii. Mikä tahansa muu osoite, kuten `minio.lan:9000`, on oma palvelunsa |
| *Käyttöavain* | Kuka olet. Tyhjänä käytetään jo määritettyjä AWS-tunnistetietoja (ympäristö, `~/.aws`, instanssin rooli); `~/.aws`-profiilin nimi käyttää sitä profiilia; mikä tahansa muu on käyttöavaimen tunnus, ja sen salaista avainta kysytään salasanana |
| *Bucket/hak.* | Bucket ja hakemisto sen sisällä, josta paneeli alkaa. Tyhjänä luetellaan bucketit |
| *Salaa TLS:llä (HTTPS)* | Valittuna palveluun yhdistetään HTTPS:n yli (`s3://`); valitsematta tavallisen HTTP:n yli (`s3+http://`), kuten viereisen koneen MinIOon usein |

Salaisen avaimen voi kysyttäessä säilyttää työpöydän avainnipussa; mihinkään muualle sitä ei koskaan kirjoiteta.

Komentoriviltä: `nav s3://s3.amazonaws.com/bucket/dir` tai `nav s3+http://KEY@minio.lan:9000/bucket`.

## Mitä näytetään

Juuri luettelee tilin bucketit. Avain, joka ei saa luetella niitä, voi silti avata bucketin nimellä. Bucketin sisällä hakemistot ovat objektien etuliitteitä `/`-merkkiin asti.

- Sinne kopioitava tiedosto lähetetään kokonaisena: suuri tiedosto lähtee osina sitä mukaa kuin sitä luetaan.
- Tiedoston uudelleennimeäminen kopioi sen palvelimella ja poistaa alkuperäisen. Hakemisto kopioidaan ja sitten poistetaan.
- Objekteilla ei ole asetettavia oikeuksia, omistajia tai linkkejä, ja niiden aika on se, jolloin ne lähetettiin palvelimelle.

## Kun se epäonnistuu

Päätepiste, johon ei saada yhteyttä, sulkee yhteyden, ja paneeli palaa levylle. Väärää salaista avainta kysytään uudelleen. Jos tunnistetietoja ei ole lainkaan, Navigator kehottaa antamaan käyttöavaimen tai määrittämään sellaisen hakemistoon `~/.aws`.
