# Yordamchi

Yordamchi plagini Anthropicʼning sunʼiy intellekt modeli Claudeʼdan fayllarni tushuntirib berishni, siz tasvirlagan ish uchun shell buyrugʻini yozishni va commit xabarlarini yozishni soʻraydi. U faqat siz uning buyruqlaridan birini tanlaganingizda nimadir yuboradi va seansning birinchi soʻrovidan oldin nima yuborishini aytadi.

Sizga Claude Consoleʼdan (`console.anthropic.com`) olingan Anthropic API kaliti kerak. Uni `Parametrlar > Sozlamalar > Yordamchi` ichida *API kaliti...* orqali yoki `ANTHROPIC_API_KEY` muhit oʻzgaruvchisida oʻrnating. Agar Anthropicʼning buyruq satri vositasida tizimga kirilgan boʻlsa (`ant auth login`), kalit oʻrnatilmaganda oʻsha ishlatiladi. Soʻrovlar uchun toʻlov kalit egasining hisobidan olinadi.

## Buyruqlar

| Buyruq | Qayerda | Nima qiladi |
|---|---|---|
| *Bu faylni tushuntirish* | `Yordamchi dasturlar > Plaginlar > Yordamchi`, faylning oʻng tugma menyusi (*Plaginlar* ostida) | Kursor ostidagi faylni yuboradi va Claude tushuntirishini koʻruvchida ochadi: fayl nima, qanday tuzilgan, unda nima koʻzga tashlanadi |
| *Bu faylni qisqacha bayon qilish* | Oʻsha joylarda | Faylning mazmuni bir necha jumlada va uning asosiy jihatlari |
| *Tavsifdan buyruq...* | `Yordamchi dasturlar > Plaginlar > Yordamchi` | Buyruq nima qilishi kerakligini soʻraydi va Claude yozgan buyruqni nima qilishini aytuvchi izoh bilan buyruq satriga qoʻyadi. **U ishga tushirilmaydi**: uni oʻqing, kerak boʻlsa oʻzgartiring va `Enter` tugmasini oʻzingiz bosing |
| *Xabar taklif qilish (Yordamchi)...* | git plaginining Commit oynasi, `Git` menyusi | Indeksdagini (`git diff --cached`) yuboradi va Claude yozgan xabarni xabar satriga qoʻyadi. Commit qilishdan oldin uni tahrirlang |

*Tushuntirish* va *Qisqacha bayon qilish* javoblari Navigator kesh katalogida saqlanadigan Markdown sahifalaridir, shuning uchun ularni `Fayllarni koʻrish tarixi` orqali qayta ochishingiz mumkin.

## Nima yuboriladi

- *Tushuntirish* va *Qisqacha bayon qilish*: faylning nomi va matni. Sozlamalardagi chegaradan (boshida 256 KiB) katta fayl haqida sizdan soʻraladi: uning birinchi qismini yuborishingiz yoki hech narsa yubormasligingiz mumkin. Ikkilik fayllar yuborilmaydi.
- *Tavsifdan buyruq*: siz yozgan matn, faol panel katalogining yoʻli, shellʼingiz va operatsion tizimingiz nomi. Hech qanday fayl nomi va hech qanday fayl mazmuni yuborilmaydi.
- *Xabar taklif qilish*: indeksdagi oʻzgarishlar, oʻsha chegaragacha.

Har bir Navigator seansining birinchi soʻrovi yuborishdan oldin nima yuborilishini va modelni aytib soʻraydi. Navigator ishga tushganda, katalog roʻyxati olinganda yoki siz faylni koʻrganingizda hech narsa yuborilmaydi.

Model javob berishdan bosh tortganda, bu haqda sizga aytiladi. Opus va Sonnet bilan soʻrov Anthropicʼning server tomonidagi zaxirasini oʻz ichiga oladi: agar bitta model xavfsizlik sababli bosh tortsa, oʻsha soʻrov ichida uning oʻrniga Anthropic tanlagan boshqa model javob beradi.

## Sozlamalar

`Parametrlar > Sozlamalar > Yordamchi`:

| Sozlama | Nima qiladi |
|---|---|
| *Model* | Claude Opus 5.5 (eng qobiliyatlisi, boshida), Sonnet 5.5 (tezroq, yarim narxda) yoki Haiku 5.5 (eng tez va eng arzon) |
| *Harakat darajasi* | Model javob berishdan oldin qancha oʻylashi. Boshida *Oʻrta*; *Yuqori* sekinroq va qimmatroq, *Past* tezroq |
| *Faylning yuboriladigan eng koʻp qismi* | KiBʼdagi chegara, undan katta fayl haqida soʻraladi |
| *Seansning birinchi soʻrovidan oldin soʻrash* | Oʻchirilgan boʻlsa, fayl juda katta boʻlmasa hech narsa soʻralmaydi |
| *API kaliti...* | Kalitni oʻrnatadi; *Kalitlar omborida saqlash* belgilangan boʻlsa, u ish stolining kalitlar omborida, aks holda `navigator.ini` ichida oddiy matn sifatida saqlanadi. Boʻsh kalit uni olib tashlaydi. Uning yonidagi satr ishlatilayotgan kalit qayerdan kelishini aytadi |
