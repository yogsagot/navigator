# Amazon S3

Shtojca S3 hap kova (bucket) në një panel: në Amazon S3, ose në çdo shërbim që flet protokollin e tij, si MinIO,
Ceph, Cloudflare R2, Backblaze B2, Wasabi ose DigitalOcean Spaces. Mund t'i shfletoni, të shfaqni dhe të redaktoni
skedarë, dhe me `F5` të kopjoni skedarë brenda e jashtë. Ajo ka nevojë për paketën Python `boto3`, të cilën e sjell
instalimi i shtojcës.

## Hapja e një bucket-i

`Mjetet > Lidhje > S3 (Amazon S3)...` (ose *S3* nën *Lidhja* në listën `Alt+F1`/`Alt+F2`) hap një menaxher lidhjesh
si ai i protokolleve të tjera (faqja *Lidhjet* e Ndihmës), me këto rreshta:

| Rreshti | Çfarë është |
|---|---|
| *Pika fundore* | Adresa e shërbimit. Një lidhje e re fillon me atë të Amazon-it, `s3.amazonaws.com`; funksionon edhe një rajonale si `s3.eu-west-1.amazonaws.com`. Çdo adresë tjetër, si `minio.lan:9000`, është një shërbim më vete |
| *Çelësi i qasjes* | Kush jeni. Bosh përdor kredencialet AWS të konfiguruara tashmë (mjedisin, `~/.aws`, rolin e një instance); emri i një profili të `~/.aws` përdor atë profil; çdo gjë tjetër është një ID e çelësit të qasjes, dhe çelësi i tij sekret kërkohet si fjalëkalim |
| *Bucket/dosja* | Bucket-i dhe një dosje brenda tij, ku fillon paneli. Bosh liston bucket-et |
| *Enkripto me TLS (HTTPS)* | Kur është shënuar, shërbimi arrihet përmes HTTPS (`s3://`); kur nuk është, përmes HTTP të thjeshtë (`s3+http://`), siç është shpesh një MinIO në makinën ngjitur |

Çelësi sekret mund të ruhet në mbajtësen e çelësave të desktopit kur kërkohet; ai nuk shkruhet asgjëkundi tjetër.

Nga rreshti i komandave: `nav s3://s3.amazonaws.com/bucket/dir`, ose `nav s3+http://KEY@minio.lan:9000/bucket`.

## Çfarë shfaqet

Rrënja liston bucket-et e llogarisë. Një çelës që nuk lejohet t'i listojë mund të hapë përsëri një bucket sipas
emrit. Brenda një bucket-i, dosjet janë parashtesat e objekteve deri te një `/`.

- Një skedar ngarkohet i tëri kur kopjohet brenda: një i madh ngjitet në pjesë, ndërsa lexohet.
- Riemërtimi i një skedari e kopjon atë në server dhe fshin origjinalin. Një dosje kopjohet dhe pastaj fshihet.
- Objektet nuk kanë leje, pronarë ose lidhje për t'u vendosur, dhe koha e tyre është kur u ngarkuan.

## Kur dështon

Një pikë fundore që nuk mund të arrihet e mbyll lidhjen, dhe paneli kthehet në disk. Një çelës sekret i gabuar kërkohet
përsëri. Pa asnjë kredencial, Navigator thotë të jepni një çelës qasjeje ose ta konfiguroni një në `~/.aws`.
