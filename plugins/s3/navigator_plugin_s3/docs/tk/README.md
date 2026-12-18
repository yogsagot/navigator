# Amazon S3

S3 plagini segmentleri (bucket) panelde açýar: Amazon S3-de ýa-da onuň protokolynda işleýän islendik hyzmatda,
meselem MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi ýa-da DigitalOcean Spaces. Olary gözden geçiriň, faýllary
görüň we redaktirläň, `F5` bilen faýllary içine we daşyna göçüriň. Oňa `boto3` Python paketi gerek, ol plagin
gurnalanda bile gelýär.

## Segmenti açmak

`Gurallar > Baglanyşyk > S3 (Amazon S3)...` (ýa-da `Alt+F1`/`Alt+F2` penjiresinde *Baglanyşyk* bölüminiň
aşagyndaky *S3*) beýleki protokollaryňky ýaly baglanyşyk dolandyryjysyny açýar (Kömegiň *Baglanyşyklar* sahypasy),
şu setirler bilen:

| Setir | Ol näme |
|---|---|
| *Nokat* | Hyzmatyň salgysy. Täze baglanyşyk Amazonyň salgysy, `s3.amazonaws.com` bilen başlaýar; `s3.eu-west-1.amazonaws.com` ýaly sebit salgysy hem işleýär. Beýleki islendik salgy, meselem `minio.lan:9000`, aýratyn hyzmatdyr |
| *Giriş açary* | Siziň kimdigiňiz. Boş bolsa, eýýäm sazlanan AWS hasap maglumatlary ulanylýar (gurşaw, `~/.aws`, nusganyň roly); `~/.aws` profiliniň ady şol profili ulanýar; beýleki islendik zat giriş açarynyň ID-sidir, onuň gizlin açary bolsa parol hökmünde soralýar |
| *Segment/dir* | Panelin başlaýan segmenti we onuň içindäki bukja. Boş bolsa, segmentler sanawlanýar |
| *TLS bilen şifrlemek (HTTPS)* | Bellenen bolsa, hyzmata HTTPS arkaly ýetilýär (`s3://`); bellenmedik bolsa, adaty HTTP arkaly (`s3+http://`), goňşy maşyndaky MinIO köplenç şeýle bolýar |

Gizlin açar soralanda ony iş stolunyň açarlar toplumynda saklap bolýar; ol başga hiç ýere ýazylmaýar.

Buýruk setirinden: `nav s3://s3.amazonaws.com/bucket/dir` ýa-da `nav s3+http://KEY@minio.lan:9000/bucket`.

## Näme görkezilýär

Kök hasabyň segmentlerini sanawlaýar. Olary sanawlamaga rugsady bolmadyk açar hem segmenti ady boýunça açyp bilýär.
Segmentiň içinde bukjalar obýektleriň `/` belgisine çenli prefiksleridir.

- Içine göçürilýän faýl bütinleýin ýüklenýär: uly faýl okalyşyna görä bölekleýin ýüklenýär.
- Faýlyň adyny üýtgetmek ony serwerde göçürýär we asyl nusgasyny pozýar. Bukja göçürilýär, soňra pozulýar.
- Obýektleriň bellenip bilinjek rugsatlary, eýeleri ýa-da baglanyşyklary ýok, wagty bolsa olaryň ýüklenen
  wagtydyr.

## Şowsuz bolanda

Ýetip bolmaýan nokat birikmäni ýapýar we panel diske gaýdyp gelýär. Nädogry gizlin açar täzeden soralýar. Hasap
maglumatlary asla ýok bolsa, Navigator giriş açaryny bermegi ýa-da ony `~/.aws` içinde sazlamagy maslahat berýär.
