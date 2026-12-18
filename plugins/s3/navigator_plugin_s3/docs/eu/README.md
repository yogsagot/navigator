# Amazon S3

S3 osagarriak bucketak panel batean irekitzen ditu: Amazon S3-n, edo haren protokoloa darabilen edozein zerbitzutan, hala nola MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi edo DigitalOcean Spaces. Arakatu ditzakezu, fitxategiak ikusi eta editatu, eta fitxategiak barrura eta kanpora kopiatu `F5` teklarekin. `boto3` Python paketea behar du, eta osagarria instalatzean hura ere ekartzen da.

## Bucket bat irekitzea

`Tresnak > Esteka > S3 (Amazon S3)...` aukerak (edo `Alt+F1`/`Alt+F2` zerrendako *Esteka* zatiko *S3* aukerak) beste protokoloen antzeko esteka-kudeatzaile bat irekitzen du (Laguntzaren *Konexioak* orria), lerro hauekin:

| Lerroa | Zer den |
|---|---|
| *Amaiera-puntua* | Zerbitzuaren helbidea. Esteka berri bat Amazonenarekin hasten da, `s3.amazonaws.com`; eskualde batekoak ere balio du, adibidez `s3.eu-west-1.amazonaws.com`. Beste edozein helbide, adibidez `minio.lan:9000`, zerbitzu bereizi bat da |
| *Sarbide-gakoa* | Nor zaren. Hutsik, dagoeneko konfiguratuta dauden AWS kredentzialak erabiltzen ditu (ingurunea, `~/.aws`, instantzia baten rola); `~/.aws` profil baten izenak profil hori erabiltzen du; beste edozer sarbide-gakoaren IDa da, eta haren gako sekretua pasahitz gisa galdetzen da |
| *Bucket/karpeta* | Panela hasten den bucketa, eta haren barruko karpeta bat. Hutsik, bucketak zerrendatzen ditu |
| *Zifratu TLS bidez (HTTPS)* | Markatuta, zerbitzura HTTPS bidez iristen da (`s3://`); markatu gabe, HTTP arruntaren bidez (`s3+http://`), ondoko makinako MinIO batekin askotan gertatzen den bezala |

Gako sekretua mahaigainaren gako-sortan gorde daiteke galdetzen denean; ez da inoiz beste inon idazten.

Komando-lerrotik: `nav s3://s3.amazonaws.com/bucket/dir` edo `nav s3+http://KEY@minio.lan:9000/bucket`.

## Zer erakusten den

Erroak kontuaren bucketak zerrendatzen ditu. Haiek zerrendatzeko baimenik ez duen gako batek bucket bat ireki dezake izenez. Bucket baten barruan, karpetak objektuen aurrizkiak dira `/` bat arte.

- Fitxategi bat osorik igotzen da barrura kopiatzen denean: handi bat zatika igotzen da irakurri ahala.
- Fitxategi bati izena aldatzeak zerbitzarian kopiatzen du eta jatorrizkoa ezabatzen du. Karpeta bat kopiatu eta gero ezabatu egiten da.
- Objektuek ez dute ezartzeko baimenik, jaberik edo estekarik, eta haien ordua igo ziren unea da.

## Huts egiten duenean

Iritsi ezin den amaiera-puntu batek konexioa ixten du, eta panela diskora itzultzen da. Gako sekretu okerra berriro galdetzen da. Kredentzialik batere ez badago, Navigator-ek sarbide-gako bat emateko edo `~/.aws`-n bat konfiguratzeko esaten du.
