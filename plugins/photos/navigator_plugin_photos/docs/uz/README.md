# Fotosuratlar

Fotosuratlar plagini rasmning EXIF maʼlumotida nima yozilganini panellarda koʻrsatadi, rasmlarni suratga olingan
vaqti boʻyicha nomlaydi va koʻp rasmni birdaniga oʻzgartiradi. Unga Pillow, Python rasm kutubxonasi kerak
(`pip install Pillow`); usiz buyruqlar kulrang boʻladi va buni aytadi.

## Panellarda

*Ustunlarni sozlash* oynasida (`Alt+K`) batafsil koʻrinish uchun uchta ustun bor, boshida hammasi oʻchiq:

| Ustun | Nimani koʻrsatadi |
|---|---|
| *Olingan* | Rasm qachon suratga olingani, kamera yozganidek |
| *Kamera* | Kameraning ishlab chiqaruvchisi va modeli |
| *Piksellar* | Uning eni va boʻyi, koʻrinishidagidek (kamera burilgan deb yozgan rasm burilgan holda koʻrsatiladi) |

`Alt+B` (saralash tartibi) *suratga olingan sana boʻyicha* tartibini beradi: eng eskisidan boshlab rasmlar, keyin
qachon suratga olinganini aytmaydigan fayllar.

Rasmlar faqat shu ustunlardan biri koʻrsatilganda yoki panel suratga olingan sana boʻyicha saralanganda oʻqiladi,
shuning uchun ularni ishlatmaydigan jildda plagin hech narsaga tushmaydi. JPEG, TIFF, PNG, WebP va (Pillow ning ular
uchun plaginlari bilan) HEIC va AVIF rasmlari oʻqiladi.

## Suratga olingan sana boʻyicha nomlash

Rasmlarni belgilang va `Yordamchi dasturlar > Plaginlar > Fotosuratlar (EXIF) > Suratga olingan sana boʻyicha nomlash...`
ni tanlang yoki rasmning oʻng tugma menyusidagi xuddi shu bandni (*Plaginlar* ostida). U koʻp nom oʻzgartirish
oynasini (`Alt+A`) ochadi, unda har bir rasmning suratga olingan sanasi uning vaqti boʻladi, nom niqobi esa
`[Y]-[M]-[D]_[h][m][s]` boʻladi, shunday qilib `IMG_4021.jpg` `2026-07-14_183302.jpg` ga aylanadi. Oyna qiladigan
hamma narsa bor: niqobni oʻzgartiring (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), biror narsa nomlanishidan oldin har bir
yangi nomni koʻring va nomlashni `Ctrl+Z` bilan bekor qiling. Qachon suratga olinganini aytmaydigan rasm oʻz
faylining vaqtidan foydalanadi.

Bu yerda boshlagan niqobingiz oynaning oʻz niqobi sifatida saqlanmaydi: keyingi `Alt+A` u yerda oxirgi marta
ishlatganingizdan boshlanadi.

## Rasmlarni oʻzgartirish

Rasmlarni belgilang va `Yordamchi dasturlar > Plaginlar > Fotosuratlar (EXIF) > Rasmlarni oʻzgartirish...` ni
tanlang:

| Tanlov | Nima qiladi |
|---|---|
| *Tik holatga burish* | Har bir rasmni kamera yozganidek, u qanday tutilgan boʻlsa, shunday buradi, shuning uchun u hamma joyda toʻgʻri koʻrinadi |
| *Kichraytirish* | Eng uzun tomoni berilgan piksellar sonidan katta boʻlgan rasmni kichraytiradi; kichigi oʻz holicha qoladi |
| *Metamaʼlumotni oʻchirish* | EXIF (kamera, sozlamalar, suratga olingan joy) va rang profilini tashlab ketadi. Rasmlarni ulashishdan oldin shuni qiling |
| *Fayl vaqtlarini saqlash* | Yangi fayllar asl fayllarning oʻzgartirilgan vaqtlarini saqlaydi |
| *Fayl formati* | JPEG, PNG, WebP yoki TIFF sifatida, yoki har birini oʻz formatida saqlaydi |
| *Sifat* | JPEG va WebP uchun: 95 asl nusxadan deyarli farq qilmaydi, pastrogʻi kichikroq |
| *Yozish* | Asl fayllar ustidan yoki nomlariga qoʻshimcha qoʻshilgan yangi fayllar sifatida (`photo_edited.jpg`) |

JPEG ni qayta saqlash, nima tanlangan boʻlmasin, har safar biroz sifatni yoʻqotadi. Boshqa formatga oʻgirish yangi
fayl (`photo.png`) yozadi va asl faylni qoldiradi. Har bir rasm yo toʻliq yoziladi, yo umuman yozilmaydi:
muvaffaqiyatsiz boʻlgani oxirida sanab oʻtiladi, qolganlari bajariladi.
