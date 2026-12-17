# Cron

cron plagini ushbu kompyuterda jadval boʻyicha ishlaydigan hamma narsani bitta oynada koʻrsatadi: oʻz crontab'ingizni,
tizim crontab'larini (`/etc/crontab` va `/etc/cron.d`) hamda systemd taymerlarini -- tizimnikini ham, oʻzingiznikini
ham.

## Oyna

`Yordamchi dasturlar > Plaginlar > Cron vazifalari va taymerlar...` uni ochadi. Har bir satr -- vazifa yoki taymer;
eng avval ishga tushadigani birinchi turadi:

| Ustun | Nimani koʻrsatadi |
|---|---|
| *Keyingi* | Keyingi safar qachon ishga tushishi, jadvaldan hisoblangan (taymer uchun systemd aytganidek); yuklashda ishga tushadigan vazifa uchun `@reboot` |
| *Jadval* | cron jadvali (`*/15 * * * *`, `@daily`) yoki *taymer* |
| *Foydalanuvchi* | Kim nomidan ishlashi |
| *Manba* | Sizniki uchun `crontab`, tizim faylining nomi yoki taymerning birligi (oʻzingizniki uchun *(sizniki)*) |
| *Buyruq* | Nima ishga tushishi yoki taymer ishga tushiradigan xizmat |

Satrning maslahat oynasi taymer oxirgi marta qachon ishlaganini, vazifa esa qaysi faylning qaysi satrida
ekanini aytadi. Jadvali boʻyicha boshqa ishga tushmaydigan vazifa xira koʻrsatiladi. `Ctrl+R` hammasini qayta
oʻqiydi.

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| `F4`, `Enter` | *Tahrir*: crontab'ingiz yoki vazifa joylashgan tizim fayli, Navigator muharririda |
| `Ins` | *Yangi*: crontab'ingiz muharrirda, vazifa qanday yozilishini tushuntiruvchi satr bilan |
| `F3` | *Jurnal*: taymer xizmatining jurnali, koʻruvchida kuzatib boriladi (cron vazifalarining chiqishini tizim jurnaliga yozadi yoki pochta orqali yuboradi) |
| `F5` | *Hozir ishga tushirish*: taymer xizmati hozir ishga tushiriladi; cron vazifasining buyrugʻi esa oʻqib, ishga tushirishingiz uchun buyruq satriga qoʻyiladi |

## Crontab'ingizni tahrirlash

Oʻz vazifalaringizdan birida `F4` (yoki `Ins`) crontab'ingizni muharrirda ochadi. Uni saqlaganingizda (`F2`), u
`crontab` orqali oʻrnatiladi va oyna uni qayta oʻqiydi. Agar cron uni rad etsa -- jadvaldagi xato tufayli --, cron
aytgan narsa koʻrsatiladi va hech narsa oʻzgarmaydi: satrni tuzating va qayta saqlang.

Tizim crontab'lari boricha ochiladi; ularni saqlash root huquqini talab qiladi, muharrir buni taklif qiladi (*Root
sifatida*). Taymer -- systemd birligi: uni `Yordamchi dasturlar > Plaginlar > Xizmatlar` ichida (`F4`) tahrirlang.
