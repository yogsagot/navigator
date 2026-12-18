# PDF vositalari

PDF vositalari paneldagi tanlangan PDF fayllar bilan ishlaydi: belgilanganlari yoki kursor ostidagi fayl bilan. Ular
`Yordamchi dasturlar > Plaginlar > PDF vositalari` ichida; *Sahifalarni burish* va *Sahifalarni ajratish* PDF ning
oʻng tugma menyusida ham bor (*Plaginlar* ostida).

Har bir yangi fayl asl faylning yonida, oʻsha jildda yaratiladi va mavjud fayl hech qachon ustidan yozilmaydi: band
nomga raqam qoʻshiladi, masalan `merged (2).pdf`. Yagona istisno — *Asl nusxani almashtirish* bilan
*Sahifalarni burish*. Fayl yo toʻliq yoziladi, yo umuman yozilmaydi, uzoq davom etadigan amal esa oʻz jarayonini koʻrsatadi va uni
toʻxtatish mumkin.

## Birlashtirish

`Birlashtirish...` tanlangan PDF larning (ikki yoki undan koʻp) sahifalarini yangi faylga ketma-ket joylaydi. Oyna
ularni sahifalari keladigan tartibda koʻrsatadi: birini *Yuqoriga* va *Pastga* bilan siljiting va yangi faylga nom
bering (dastlab `merged.pdf`).

## Sahifalarga boʻlish

Tanlangan har bir PDF ning har bir sahifasi alohida faylga aylanadi: `report.pdf` dan `report-001.pdf`,
`report-002.pdf` va hokazo hosil boʻladi.

## Sahifalarni ajratish

Qaysi sahifalar ekanini soʻraydi, soʻng ularni yozilgan tartibda, ularning nomini olgan yangi faylga yozadi:
`report-p1-3,5.pdf`. Sahifalar chop etish oynasidagidek yoziladi: `1-3, 5, 8-` — bu 1 dan 3 gacha sahifalar, 5-sahifa
va 8-sahifadan oxirigacha; `3,1` 3-sahifani 1-sahifadan oldin qoʻyadi.

## Sahifalarni burish

Qaysi sahifalar (dastlab hammasi) va qaysi tomonga ekanini soʻraydi: soat millari boʻyicha 90 daraja, 180 daraja yoki
soat millariga qarshi 90 daraja. Natija `report-rotated.pdf` ga yoki, *Asl nusxani almashtirish* bilan, faylning
oʻzining ustiga yoziladi.

## Shifrlash va shifrni ochish

`Shifrlash...` parolni ikki marta soʻraydi va `report-encrypted.pdf` ni yozadi, u ochilganda shu parolni soʻraydi.
`cryptography` Python paketi oʻrnatilgan boʻlsa, AES-256 ishlatiladi; usiz kuchsizroq RC4 ishlatiladi va bu haqda
sizga aytiladi.

`Shifrni ochish...` tanlangan shifrlangan PDF larning parolini soʻraydi va parolsiz `report-decrypted.pdf` ni yozadi.

Parol talab qiladigan PDF ni birlashtirib, boʻlib, undan sahifa ajratib yoki burib boʻlmaydi: avval uning shifrini
oching.
