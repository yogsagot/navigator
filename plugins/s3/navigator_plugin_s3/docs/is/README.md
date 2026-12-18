# Amazon S3

S3-viðbótin opnar fötur (buckets) í spjaldi: á Amazon S3, eða á hvaða þjónustu sem talar samskiptareglu þess, svo sem MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi eða DigitalOcean Spaces. Flettu í þeim, skoðaðu og breyttu skrám, og afritaðu þær inn og út með `F5`. Hún þarf Python-pakkann `boto3`, sem kemur með þegar viðbótin er sett upp.

## Fata opnuð

`Tól > Tenging > S3 (Amazon S3)...` (eða *S3* undir *Tenging* í lista `Alt+F1`/`Alt+F2`) opnar tengingastjóra eins og hjá hinum samskiptareglunum (síðan *Tengingar* í hjálpinni), með þessum línum:

| Lína | Hvað hún er |
|---|---|
| *Endapunktur* | Vistfang þjónustunnar. Ný tenging byrjar með vistfangi Amazon, `s3.amazonaws.com`; svæðisbundið eins og `s3.eu-west-1.amazonaws.com` virkar líka. Hvert annað vistfang, svo sem `minio.lan:9000`, er sérstök þjónusta |
| *Aðgangslykill* | Hver þú ert. Autt notar AWS-auðkenni sem þegar eru uppsett (umhverfið, `~/.aws`, hlutverk tilviks); heiti sniðs í `~/.aws` notar það snið; allt annað er auðkenni aðgangslykils, og beðið er um leynilykil hans eins og lykilorð |
| *Bucket/mappa* | Fatan, og mappa í henni, þar sem spjaldið byrjar. Autt listar föturnar |
| *Dulkóða með TLS (HTTPS)* | Sé hakað við er þjónustan sótt um HTTPS (`s3://`); sé ekki hakað við, um venjulegt HTTP (`s3+http://`), eins og MinIO á næstu vél er oft |

Hægt er að geyma leynilykilinn í lyklakippu skjáborðsins þegar beðið er um hann; hann er aldrei skrifaður neins staðar annars staðar.

Frá skipanalínunni: `nav s3://s3.amazonaws.com/bucket/dir`, eða `nav s3+http://KEY@minio.lan:9000/bucket`.

## Hvað er sýnt

Rótin listar fötur reikningsins. Lykill sem má ekki lista þær getur samt opnað fötu eftir heiti. Inni í fötu eru möppur forskeyti hlutanna fram að `/`.

- Skrá er hlaðið upp í heilu lagi þegar hún er afrituð inn: stór skrá fer upp í hlutum um leið og hún er lesin.
- Endurnefning skrár afritar hana á netþjóninum og eyðir upprunanum. Mappa er afrituð og henni síðan eytt.
- Hlutir hafa engar heimildir, eigendur eða tengla til að stilla, og tími þeirra er sá þegar þeim var hlaðið upp.

## Þegar það mistekst

Endapunktur sem ekki næst til lokar tengingunni, og spjaldið fer aftur á diskinn. Beðið er aftur um rangan leynilykil. Án nokkurra auðkenna segir Navigator að gefa upp aðgangslykil eða setja einn upp í `~/.aws`.
