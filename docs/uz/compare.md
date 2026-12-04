# Solishtirish

## Jildlarni solishtirish

*Panel > Jildlarni solishtirish* ikki panelning fayllarini nomi boʻyicha solishtiradi.

![Jildlarni solishtirish oynasi: nimani solishtirish va farq qiladigan fayllar bilan nima qilish](shots/compare-directories.svg)

- *Hajmni solishtirish*, *Vaqtni solishtirish*, *Atributlar* va *Mazmunni solishtirish* bir xil nomli ikki fayl nima
  bilan bir xil hisoblanishini tanlaydi. Faqat *Mazmunni solishtirish* fayllarni oʻqiydi va koʻproq vaqt oladi.
- *Tanlash* har bir panelda ikkinchisida mosi yoʻq fayllarni belgilaydi. Belgilangan fayllarni narigi tomonga
  nusxalash boshqa jildni yangilaydi.
- *Tanlovni bekor qilish* oʻrniga shu fayllardan belgini olib tashlaydi.
- *Oyna, rekursiv* jildlarni ichidagi hamma narsa bilan solishtiradi va Sinxronlash oynasini ochadi.

## Sinxronlash

Sinxronlash oynasi faqat bir tomonda bor yoki farq qiladigan har bir faylni roʻyxatlaydi, chap panelning jildi
chapda. Har bir qatorda amal bor: oʻngga nusxalash, chapga nusxalash, oʻchirish yoki oʻtkazib yuborish. Oyna birini
taklif qiladi, *Sinxronlash* menyusi esa uni kursor turgan qator uchun yoki barcha qatorlar uchun birdaniga
oʻzgartiradi.

![Sinxronlash oynasi: farq qiladigan uchta fayl, har birining qaysi tomonga nusxalanishi va ikkala tomondagi oʻlchamlar hamda sanalar](shots/synchronize.svg)

- *Sinxronlash*, `F5`, amallarni avval soʻrab bajaradi.
- *Fayllarni solishtirish*, `Enter` yoki `F3`, qatorning ikki faylini yonma-yon koʻrsatadi.
- *Qayta solishtirish*, `Ctrl+R`, ikkala jildni qayta oʻqiydi.
- *Faqat chapni koʻrsatish*, *Faqat oʻngni koʻrsatish*, *Farqlilarni koʻrsatish* va *Bir xillarni koʻrsatish* qaysi
  qatorlar roʻyxatlanishini tanlaydi.
- *Daraxt koʻrinishi*, `Ctrl+T`, qatorlarni jildlar daraxti sifatida roʻyxatlaydi.
- *Parametrlar* fayllar qanday solishtirilishini va qaysi fayllarga qaralishi uchun [fayl niqobi](panels.md#fayl-niqoblari)
  ni belgilaydi.

### Parametrlar

Sinxronlash oynasidagi *Parametrlar* nima va qanday solishtirilishini belgilaydi. *OK* ikkala jildni qayta
solishtiradi.

- *Fayl niqobi* qaysi fayllarga qaralishini tanlaydi; boʻsh boʻlsa, hammasi solishtiriladi. Andozalar `;` bilan
  ajratiladi. Andoza oldidagi `-` uning fayllarini chiqarib tashlaydi, andozadan keyingi `/` jildlarni nomlaydi:
  `*.py;-.git/`.
- *Vaqtlar bir xil* ikki vaqt bir-biriga qanchalik yaqin boʻlishi kerakligini aytadi: *Aniq, soniyagacha*, *2 soniya
  ichida (FAT)* yoki *Bir daqiqa ichida (FTP)*.
- *Yoki roppa-rosa bir soat farq* bir soat farq qiladigan vaqtlarni ham bir xil deb oladi, yozgi vaqtga oʻtish FAT
  diskda shunday qiladi.
- *Asimmetrik: oʻng chapning nusxasi boʻladi* faqat oʻng tomonda bor narsani oʻchirishni va farq qiladigan har bir
  faylni qaysi biri yangiligidan qatʼi nazar oʻngga nusxalashni taklif qiladi.

## Fayllarni solishtirish

*Fayl > Fayllarni solishtirish* ikki faylni farqlari belgilangan holda yonma-yon koʻrsatadi. U faol panelning ikkita
belgilangan faylini oladi. Hech biri belgilanmagan boʻlsa, kursor turgan faylni va ikkinchi paneldagi shu nomli
faylni oladi yoki bunday nomli fayl boʻlmasa, ikkinchi panel kursori turgan faylni.

![Faylning ikki versiyasi yonma-yon, oʻzgargan va qoʻshilgan satrlar belgilangan](shots/compare-files.svg)
