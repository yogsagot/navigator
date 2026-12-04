# Diskdan boshqa joylar

Panel faqat diskingiz jildlarini emas, koʻproq narsani koʻrsatishi mumkin. U qayerda boʻlmasin, fayllar bir xil
usulda koʻriladi, tahrirlanadi, nusxalanadi va oʻchiriladi.

## Arxivlar

Arxivda, masalan zip yoki tar faylida, `Enter` uning ichiga xuddi jilddek kiradi. Fayllarni undan chiqarish yoki
unga qoʻyish `F5` bilan. Yaratish va chiqarib olish [Arxivlar](archives.md) sahifasida.

## Serverlar, konteynerlar va qurilmalar

*Yordamchi dasturlar > Ulanish* boshqa mashina yoki xizmatda panel ochadi. Har bir band qilgan ulanishlaringiz
roʻyxatini yana ulanish uchun saqlaydi; uning qutisi [Ulanishlar](connections.md) sahifasida tasvirlangan.

| Band | Nimaga ulanadi |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | SSH orqali serverga |
| *FTP* | FTP yoki FTPS serveriga |
| *SMB* | Windows ulushiga |
| *S3* | S3 yoki unga mos xizmatdagi bakketga |
| *Docker konteyneri*, *Podman konteyneri* | Ishlayotgan konteyner ichidagi fayllarga |
| *Android qurilmasi* | `adb` orqali telefon yoki planshetga |
| *rclone masofaviy joyi* | `rclone` da sozlangan istalgan masofaviy joyga, masalan Google Drive yoki Dropbox |
| *GVfs/KIO ulanishi* | Ish stoli yeta oladigan har qanday joyga, masalan MTP orqali telefon yoki WebDAV serveriga |

Band uchun kerakli dastur oʻrnatilmagan boʻlsa, u xira boʻladi; uning maslahatida dastur nomi bor.

Jild soʻralgan joyga manzilni ham yozish mumkin, masalan `sftp://user@host/dir` yoki `smb://host/share`.

*Yordamchi dasturlar > Masofaviy shell* serverda, konteynerda yoki qurilmada shell ochadi. *Yordamchi dasturlar >
Uzish*, `Alt+H`, ulanishni yopadi; uni koʻrsatib turgan panel diskka qaytadi.

## Hajmlar

*Disk > Hajmlar* disklar va olinadigan tashuvchilarni roʻyxatlaydi hamda ularni ulaydi, uzadi va chiqaradi.

![Hajmlar oynasi: uchta hajm, ularning turi, qanchalik toʻlgani, boʻsh joyi va oʻlchami](shots/volumes.svg)

### Disk obrazlari

Disk obrazida, `.iso` yoki `.img` faylida, `Enter` yoki kursor shunday fayl ustida turganda *Disk > Obrazni
ulash* uni faqat oʻqish uchun ulaydi va panelda ochadi. *Disk > Obrazni uzish*, obraz ichida yoki ustida, uni
yana uzadi va ichida boʻlgan panellarni obraz fayliga qaytaradi. Bunga udisks2 kerak, uni koʻp ish stollari
ishga tushiradi; sozlamalarning [Fayl panellari](settings.md#fayl-panellari) sahifasidagi *ENTER disk obrazlarini
ulaydi* `Enter` ulushini oʻchiradi.

## Savat

![Panelda Savat: jild va oʻchirilgan toʻrtta fayl, kursor ostidagi fayl qayerdan kelgani va qachon oʻchirilgani](shots/trash.svg)

Sozlamalarning [Fayl panellari](settings.md#fayl-panellari) sahifasida *F8 Savatga koʻchiradi* belgilangan boʻlsa,
`F8` diskdagi fayllarni oʻchirmasdan Savatga koʻchiradi. Shunda [Oʻchirish](file-operations.md#oʻchirish) qutisida
*Savatga koʻchirish* belgilangan boʻladi; fayllarni butunlay oʻchirish uchun belgini oling.
[Bekor qilish](file-operations.md#bekor-qilish), `Ctrl+Z`, Savatga oxirgi koʻchirishni qaytaradi.

*Disk > Savat* yoki savat belgisini ikki marta bosish Savatdagi fayllarni faol panelda koʻrsatadi. Panel
ostidagi satr kursor ostidagi fayl qayerdan kelgani va qachon oʻchirilganini aytadi.

- *Fayl > Savatdan tiklash* tanlangan fayllarni kelgan joyiga qaytaradi.
- U yerda `F8` ularni butunlay oʻchiradi.
- `F5` ularni har qanday jilddan kabi nusxalab chiqaradi.

*Disk > Savatni boʻshatish* Savatdagi hamma narsani soʻraganidan keyin butunlay oʻchiradi.

## Xatchoʻplar

`Alt+F1` va `Alt+F2` chap va oʻng panel uchun xatchoʻp qilingan jildlar roʻyxatini ochadi, `Alt+C` faol panel
uchun. Roʻyxat tugmalari [Xatchoʻplar](bookmarks.md) sahifasida.
