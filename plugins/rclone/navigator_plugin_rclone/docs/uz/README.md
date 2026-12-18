# rclone

rclone plagini `rclone` biladigan istalgan masofaviy joyni panelda ochadi -- Google Drive, OneDrive, Dropbox, Box,
pCloud, Mega, Backblaze B2, WebDAV serveri va yana yetmishga yaqini: ularni koʻzdan kechiring, fayllarni koʻring va
tahrirlang, `F5` bilan ichkariga va tashqariga nusxalang. Unga `rclone` buyrugʻi kerak; usiz uning bandi kulrang
boʻladi.

## Masofaviy joyni ochish

`Yordamchi dasturlar > Ulanish > rclone masofaviy joyi...` (yoki `Alt+F1`/`Alt+F2` oynasida *Havola* ostidagi
*rclone masofaviy joyi*) boshqa protokollarniki kabi ulanishlar menejerini ochadi (Yordamning *Ulanishlar*
sahifasi). Saqlangan ulanishlaringiz ostida u `rclone config` sozlagan har bir masofaviy joyni turi bilan
roʻyxatlaydi; bittasini tanlang va *Bogʻlanish* tugmasini bosing. `Ctrl+R` roʻyxatni qayta oʻqiydi.

- *Masofaviy joy* -- masofaviy joyning nomi, aynan `rclone config` uni qanday nomlagan boʻlsa.
- *Jild* -- panel boshlanadigan joy; boʻsh boʻlsa, masofaviy joyning ildizi.
- *Sozlash...* masofaviy joylarni sozlash, oʻzgartirish yoki oʻchirish uchun `rclone config` ni oynada ishga
  tushiradi.

Shifrlangan holda saqlanadigan rclone konfiguratsiyasi parolini bir marta soʻraydi, uni ish stolining kalitlar
omborida saqlash mumkin.

Buyruq satridan: `nav rclone://REMOTE/dir`.

## Nimalar ishlaydi

Roʻyxatlash, koʻrish, tahrirlash, ichkariga va tashqariga nusxalash, katalog yaratish, nomini oʻzgartirish va
oʻchirish xizmat imkon bergan darajada diskdagidek ishlaydi: katalog nomini oʻzgartira olmaydigan masofaviy joyda
katalog nusxalanadi va asli oʻchiriladi.
