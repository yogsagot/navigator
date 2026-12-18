# Veb ulashish

Veb ulashish plagini fayllarni oʻsha tarmoqdagi telefon, planshet yoki boshqa kompyuterga kabelsiz, bulutsiz va ilovalarsiz yuboradi: Navigator fayllarni vaqtinchalik veb-sahifada taklif qiladi, boshqa qurilma esa QR kodni skanerlab, uni ochadi.

## Ulashish

Fayllarni (va jildlarni) belgilang va `Yordamchi dasturlar > Plaginlar > Veb ulashish...` ni yoki oʻng tugma menyusida (*Plaginlar* ostida) *Tarmoqda ulashish...* ni tanlang. Quyidagilar boʻlgan oyna ochiladi:

- QR kod: sahifani ochish uchun uni telefon kamerasi bilan skanerlang;
- boshqa kompyuter brauzerida teriladigan manzil (*Nusxalash* uni almashinuv buferiga qoʻyadi);
- biror narsa necha marta yuklab olingani, sarlavhada va manzil yonida.

Sahifa ulashilgan narsalarni koʻrsatadi: har bir fayl yuklab olish uchun, har bir jild ichidagilarning zip arxivi sifatida, bittadan koʻp boʻlsa esa hammasi bitta zip sifatida. Ulashishni tugatish uchun oynani yoping yoki *Toʻxtatish* tugmasini bosing; ulashish Navigator yopilganda ham tugaydi. Ulashish davom etayotganda Navigatorda ishlashda davom etishingiz mumkin.

## Xavfsizlik haqida bilish kerak boʻlganlar

- Manzilda tasodifiy kod bor. Unsiz — yoki notoʻgʻri kod bilan — kelgan qurilma *not found* javobini oladi va unga hech qachon boshqa hech narsa taklif qilinmaydi: faqat siz belgilagan narsalar, kompyuterning boshqa fayllari esa hech qachon. Ulashilgan jild ichidagi undan tashqariga olib chiqadigan havola jildning zip arxiviga kiritilmaydi.
- Ulashish faqat mahalliy tarmoqda boʻladi va faqat oynasi ochiq turgan paytda davom etadi.
- Sahifa HTTPS emas, oddiy HTTP: shu tarmoqda manzilni koʻrgan har kim fayllarni olishi mumkin. Undan oʻzingiz ishonadigan tarmoqda foydalaning (uyda, kafening Wi-Fi tarmogʻida emas).
- Bu kompyuterdagi xavfsizlik devori boshqa qurilmalarni kiritmasligi mumkin: manzilda koʻrsatilgan portga ruxsat bering yoki doimiy port belgilang (quyida) va unga ruxsat bering.

## Fayllarni qabul qilish

`allow_upload` yoqiq boʻlsa, sahifada *Send files here* (Fayllarni shu yerga yuboring) ham boʻladi: telefondan yuborilgan fayllar panelning jildiga oʻz nomlari bilan tushadi (nom band boʻlsa, raqamlanadi), har biri chegaradan katta boʻlmaydi. Boshida oʻchiq.

## Sozlamalar

`navigator.ini` ichida, `[plugin_share]` ostida:

| Sozlama | Nima qiladi |
|---|---|
| `allow_upload` | Sahifa unga yuborilgan fayllarni qabul qiladi (boshida oʻchiq) |
| `max_upload_mib` | Yuborish mumkin boʻlgan eng katta fayl, MiB da (2048) |
| `address` | Ulashish manzili; boʻsh boʻlsa, bu kompyuterning mahalliy tarmoqdagi manzili |
| `port` | Port; 0 (boshida) boʻlsa, istalgan boʻsh port |

QR kod uchun `segno` Python paketi kerak; usiz oyna faqat manzilni koʻrsatadi.
