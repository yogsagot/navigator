# Ulanishlar

Panel serverga qanday qoʻyiladi va ishlatadigan ulanishlaringiz qanday saqlanadi. Har bir joy nima ekani va unga
yetishning boshqa yoʻllari [Diskdan boshqa joylar](drives.md) sahifasida.

## Ulanishlar menejeri

*Yordamchi dasturlar > Ulanish* ning har bir bandi, masalan *SSH (SFTP)* (`Alt+F11`), chapda shu protokol uchun
saqlangan ulanishlarni, oʻngda esa bitta ulanishning satrlarini ochadi.

![SSH ulanishi oynasi: chapda uchta saqlangan ulanish, oʻngda birinchisining nomi, hosti, logini, porti va jildi](shots/link-manager.svg)

- Oyna satrlari boʻsh holda ochiladi. Saqlanmaydigan ulanish uchun ularni toʻldiring va *Ulanish* ni bosing.
- Ulanishni satrlarga qoʻyish uchun *Saqlangan* ostidan tanlang. Ikki marta bosish unga ulanadi.
- *Yangi* saqlanadigan ulanish yaratadi, nomini ustidan yozish mumkin. *Saqlash* oʻzgartirganingizni saqlaydi;
  oʻzgartirilgan ulanish `*` bilan belgilanadi va undan chiqishda saqlash-saqlamaslik soʻraladi. *Oʻchirish*
  ulanishni olib tashlaydi.
- *Ulanish* faol panelni shu yerga yuboradi. *Yordamchi dasturlar > Masofaviy shell* dan ochilsa, oʻrniga oynada
  shell ochadi.

Satrlar [ulanish](#ulanish) satrlaridir. Har biri avval nima borligini eslab qoladi; satrda `Down` uning
tarixini ochadi.

SSH menejerida yana uchtasi bor:

- *ssh sozlamasi* masofaviy shell ochilganda `ssh` ga beriladi.
- *Yoʻnaltirishlar* ulanishning [port yoʻnaltirishlari](#port-yoʻnaltirishlari) ni belgilaydi.
- *Kalitni nusxalash* ochiq kalitlaringizdan birini serverga qoʻyadi, shunda keyingi ulanishlar parol talab qilmaydi.

rclone menejerining *Sozlash* i masofaviy xizmatlarni sozlash uchun `rclone config` ni ishga tushiradi.

## Ulanish

![Toʻldirilgan SSH ulanishi oynasi: host, login, port, jild va nom hamda Ulanishlar roʻyxatida saqlash](shots/connect.svg)

| Satr | Bu nima |
|---|---|
| *Host* | Serverning nomi yoki manzili. SSH uchun `~/.ssh/config` dagi `Host` nomi ishlaydi, fayl aytgani esa boʻsh qoldirilgan login va portni toʻldiradi |
| *Login* | Ulanadigan foydalanuvchi |
| *Port* | Port, protokolning odatdagisi boʻlmasa |
| *Jild* | Panel serverda qayerdan boshlanadi |
| *Nom* | Ulanish saqlanadigan nom |

Satrlar protokollarga qarab biroz farq qiladi: FTP ulanishida FTPS qiladigan *TLS bilan shifrlash* bor, GVfs/KIO
joyida esa faqat *Nom* va *URI* bor.

*Ulanishlar roʻyxatida saqlash* ulanishni nomi bilan saqlaydi, shunda qayta bir qadamda ulanish mumkin.

## Parollar va parol iboralari

Serverning paroli yoki shaxsiy kalitning parol iborasi ulanishga kerak boʻlganda soʻraladi. *Kalitlar omborida
saqlash* uni ish stolining kalitlar omborida eslab qoladi, shunda qayta soʻralmaydi. U faqat uni saqlaydigan kalitlar
ombori bor joyda koʻrsatiladi.

## Notanish host kaliti

SSH serveriga birinchi marta ulanganingizda uning host kaliti `~/.ssh/known_hosts` da boʻlmaydi va `ssh` kabi davom
ettirish-ettirmaslik soʻraladi.

![Notanish SSH host savoli: host, uning kalit turi va barmoq izi hamda Qabul qilish, Saqlash va Bekor tugmalari](shots/host-key.svg)

- *Qabul qilish* kalitga faqat shu ulanish uchun ishonadi.
- *Saqlash* uni yana `~/.ssh/known_hosts` ga yozadi, shunda qayta soʻralmaydi.
- *Bekor* ulanmaydi.

Qabul qilishdan oldin koʻrsatilgan barmoq izini server maʼmuridan olganingiz bilan solishtiring.

## Port yoʻnaltirishlari

SSH menejeridagi *Yoʻnaltirishlar* ulanishning port yoʻnaltirishlarini roʻyxatlaydi. *Qoʻshish*, *Tahrir* va
*Oʻchirish* roʻyxatni oʻzgartiradi, u saqlaganingizda ulanish bilan birga saqlanadi.

![Port yoʻnaltirishlari oynasi: ikkita mahalliy yoʻnaltirish, bitta uzoq va bitta dinamik SOCKS, Qoʻshish, Tahrir va Oʻchirish bilan](shots/port-forwards.svg)

| Turi | Nima qiladi |
|---|---|
| *Mahalliy (-L)* | Shu kompyuterdagi port serverdan turib yetiladigan manzilga olib boradi |
| *Uzoq (-R)* | Serverdagi port shu kompyuterdan turib yetiladigan manzilga olib boradi |
| *Dinamik, SOCKS (-D)* | Shu kompyuterdagi port server orqali ishlaydigan SOCKS proksi boʻladi |

*Tinglash manzili* va *Tinglash porti* ulanishlarni kutadigan uch, *Manzil hosti* va *Manzil porti* esa ular
yuboriladigan joy. Dinamik yoʻnaltirishning manzili yoʻq.

## Saqlangan ulanishlar

*Yordamchi dasturlar > Saqlangan ulanishlar* har bir protokolning saqlangan ulanishlarini bitta oynada roʻyxatlaydi.
*Ulanish* kursor turganini ochadi, *Tahrir* uni oʻzgartiradi, *Qoʻshish* yangisini yaratadi, *Oʻchirish* esa uni olib
tashlaydi. Oʻzgarishlar *OK* bilan chiqqaningizda saqlanadi.

![Saqlangan ulanishlar oynasi: SFTP, FTP, SMB va S3 boʻyicha beshta ulanish, har birining nomi, protokoli va serveri](shots/saved-links.svg)

*Yordamchi dasturlar > Uzish*, `Alt+H`, ulanishni yopadi; uni koʻrsatib turgan panel diskka qaytadi.
