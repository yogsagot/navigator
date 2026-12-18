# FTP

FTP plagini FTP yoki FTPS serverining fayllarini panelda ochadi: ularni koʻzdan kechiring, fayllarni koʻring va
tahrirlang, `F5` bilan ichkariga va tashqariga nusxalang. Unga hech narsa oʻrnatish kerak emas: FTP Python tarkibiga
kiradi.

## Serverni ochish

`Yordamchi dasturlar > Ulanish > FTP...` (yoki `Alt+F1`/`Alt+F2` oynasida *Havola* ostidagi *FTP*) boshqa
protokollarniki kabi ulanishlar menejerini ochadi (Yordamning *Ulanishlar* sahifasi), bitta qoʻshimcha satr bilan:

- *TLS bilan shifrlash (FTPS)*: belgilangan boʻlsa, seans va maʼlumotlar TLS orqali oʻtadi (`ftps://`);
  belgilanmagan boʻlsa, oddiy FTP (`ftp://`). Yangi ulanish belgilanmagan holda boshlanadi.

Boʻsh qoldirilgan *Login* anonim sifatida kiradi. Server parol talab qilsa, parol soʻraladi va uni ish stolining
kalitlar omborida saqlash mumkin.

Buyruq satridan: `nav ftp://user@host/dir` yoki `nav ftps://host/`.

## Nimalar ishlaydi

Roʻyxatlash, koʻrish, tahrirlash, ichkariga va tashqariga nusxalash, katalog yaratish, nomini oʻzgartirish, oʻchirish
va ruxsatlarni oʻzgartirish diskdagidek ishlaydi. Fayllarini `MLSD` bilan roʻyxatlaydigan server ularning aniq
vaqtlarini beradi; eskiroq serverning `LIST` javobi imkon qadar yaxshi oʻqiladi. Server uzib qoʻygan ulanish qayta
oʻrnatiladi.
