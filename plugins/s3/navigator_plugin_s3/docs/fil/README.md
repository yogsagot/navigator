# Amazon S3

Binubuksan ng S3 plugin ang mga bucket sa isang panel: sa Amazon S3, o sa anumang serbisyong gumagamit ng protocol nito, gaya ng MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi o DigitalOcean Spaces. I-browse ang mga ito, tingnan at i-edit ang mga file, at kopyahin ang mga file papasok at palabas gamit ang `F5`. Kailangan nito ang Python package na `boto3`, na kasamang naii-install ng plugin.

## Pagbubukas ng bucket

Ang `Mga Utility > Link > S3 (Amazon S3)...` (o ang *S3* sa ilalim ng *Link* sa kahon ng `Alt+F1`/`Alt+F2`) ay nagbubukas ng link manager gaya ng sa ibang mga protocol (ang pahinang *Mga koneksyon* ng Help), na may mga linyang ito:

| Linya | Ano ito |
|---|---|
| *Endpoint* | Ang address ng serbisyo. Nagsisimula ang bagong link sa address ng Amazon, `s3.amazonaws.com`; gumagana rin ang panrehiyon, gaya ng `s3.eu-west-1.amazonaws.com`. Ang anumang ibang address, gaya ng `minio.lan:9000`, ay hiwalay na serbisyo |
| *Access key* | Kung sino ka. Kapag walang laman, ginagamit ang mga AWS credential na naka-set up na (ang environment, `~/.aws`, ang role ng isang instance); ang pangalan ng isang profile sa `~/.aws` ay gumagamit ng profile na iyon; ang anumang iba ay access key ID, at hinihingi ang secret key nito bilang password |
| *Bucket/dir* | Ang bucket, at isang direktoryo sa loob nito, kung saan nagsisimula ang panel. Kapag walang laman, inililista ang mga bucket |
| *I-encrypt gamit ang TLS (HTTPS)* | Kapag naka-tick, inaabot ang serbisyo sa HTTPS (`s3://`); kapag hindi, sa karaniwang HTTP (`s3+http://`), gaya ng madalas sa isang MinIO sa katabing makina |

Maaaring ingatan ang secret key sa keyring ng desktop kapag hinihingi ito; hindi ito kailanman isinusulat saanman bukod doon.

Mula sa command line: `nav s3://s3.amazonaws.com/bucket/dir`, o `nav s3+http://KEY@minio.lan:9000/bucket`.

## Ano ang ipinapakita

Inililista ng root ang mga bucket ng account. Ang key na hindi pinapayagang maglista ng mga ito ay makapagbubukas pa rin ng bucket ayon sa pangalan. Sa loob ng bucket, ang mga direktoryo ay ang mga prefix ng mga object hanggang sa isang `/`.

- Buong ina-upload ang file kapag kinopya ito papasok: ang malaking file ay ina-upload nang pabahagi-bahagi habang binabasa.
- Ang pagpapalit ng pangalan ng file ay kumokopya nito sa server at bumubura sa orihinal. Kinokopya ang direktoryo at saka binubura.
- Walang permiso, may-ari o link na maitatakda sa mga object, at ang oras nila ay kung kailan sila na-upload.

## Kapag pumalya

Isinasara ng endpoint na hindi maabot ang koneksyon, at bumabalik ang panel sa disk. Muling hinihingi ang maling secret key. Kapag walang anumang credential, sinasabi ng Navigator na magbigay ng access key o mag-set up ng isa sa `~/.aws`.
