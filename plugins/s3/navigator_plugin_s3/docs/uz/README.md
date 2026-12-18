# Amazon S3

S3 plagini bucketlarni panelda ochadi: Amazon S3 da yoki uning protokolida ishlaydigan istalgan xizmatda, masalan
MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi yoki DigitalOcean Spaces. Ularni koʻzdan kechiring, fayllarni koʻring
va tahrirlang, `F5` bilan fayllarni ichkariga va tashqariga nusxalang. Unga `boto3` Python paketi kerak, u plagin
bilan birga oʻrnatiladi.

## Bucketni ochish

`Yordamchi dasturlar > Ulanish > S3 (Amazon S3)...` (yoki `Alt+F1`/`Alt+F2` oynasida *Havola* ostidagi *S3*) boshqa
protokollarniki kabi ulanishlar menejerini ochadi (Yordamning *Ulanishlar* sahifasi), quyidagi satrlar bilan:

| Satr | Bu nima |
|---|---|
| *Yakuniy nuqta* | Xizmatning manzili. Yangi ulanish Amazonning manzili, `s3.amazonaws.com` bilan boshlanadi; `s3.eu-west-1.amazonaws.com` kabi mintaqaviy manzil ham ishlaydi. `minio.lan:9000` kabi boshqa har qanday manzil alohida xizmatdir |
| *Kirish kaliti* | Siz kimsiz. Boʻsh boʻlsa, allaqachon sozlangan AWS hisob maʼlumotlari ishlatiladi (muhit, `~/.aws`, instansiya roli); `~/.aws` profilining nomi oʻsha profilni ishlatadi; boshqa har qanday qiymat kirish kalitining ID si boʻlib, uning maxfiy kaliti parol sifatida soʻraladi |
| *Bucket/jild* | Panel boshlanadigan bucket va uning ichidagi jild. Boʻsh boʻlsa, bucketlar roʻyxati chiqadi |
| *TLS bilan shifrlash (HTTPS)* | Belgilangan boʻlsa, xizmatga HTTPS orqali ulaniladi (`s3://`); belgilanmagan boʻlsa, oddiy HTTP orqali (`s3+http://`), qoʻshni mashinadagi MinIO koʻpincha shunday boʻladi |

Maxfiy kalit soʻralganda uni ish stolining kalitlar omborida saqlash mumkin; u boshqa hech qayerga yozilmaydi.

Buyruq satridan: `nav s3://s3.amazonaws.com/bucket/dir` yoki `nav s3+http://KEY@minio.lan:9000/bucket`.

## Nimalar koʻrsatiladi

Ildiz hisobning bucketlarini roʻyxatlaydi. Ularni roʻyxatlashga ruxsati boʻlmagan kalit ham bucketni nomi boʻyicha
ocha oladi. Bucket ichida jildlar -- obyektlarning `/` gacha boʻlgan prefikslari.

- Ichkariga nusxalangan fayl butunligicha yuklanadi: katta fayl oʻqilishi bilan qismlarga boʻlib yuboriladi.
- Faylni qayta nomlash uni serverda nusxalaydi va aslini oʻchiradi. Jild nusxalanadi, soʻng oʻchiriladi.
- Obyektlarda oʻrnatiladigan ruxsatlar, egalar yoki havolalar yoʻq, ularning vaqti esa yuklangan vaqtidir.

## Ishlamay qolganda

Yetib boʻlmaydigan yakuniy nuqta ulanishni yopadi va panel diskka qaytadi. Notoʻgʻri maxfiy kalit qayta soʻraladi. Hisob
maʼlumotlari umuman boʻlmasa, Navigator kirish kalitini berishni yoki uni `~/.aws` da sozlashni aytadi.
