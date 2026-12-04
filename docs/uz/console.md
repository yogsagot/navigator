# Buyruq satri va konsol

Panellar ostida buyruq satri, oynalar ortida esa konsol bor: unda shellingiz ishlaydigan terminal.

## Buyruq satri

Panel klaviaturani tutib turganda yozgan hamma narsangiz buyruq satriga tushadi. `Enter` uni shellda faol panel
jildida ishga tushiradi, natija konsolda paydo boʻladi.

![Buyruq satrida «cat s» yozilgan va uni toʻldiradigan ikki nomli roʻyxat](shots/completion.svg)

| Tugma | Nima qiladi |
|---|---|
| `Enter` | Buyruqni ishga tushirish |
| `Ctrl+Enter` | Kursor turgan fayl nomini satrga qoʻyish |
| `Ctrl+E`, `Ctrl+X` | Oldingi va keyingi buyruqni chaqirish |
| `Tab` | Satrda matn boʻlsa, yozilayotgan soʻzni toʻldirish |
| `Esc` | Satrni tozalash |

Satrda matn boʻlsa, `Left`, `Right`, `Home` va `End` uni tahrirlaydi. Panelda dasturda `Enter` uni ishga tushiradi.

Buyruqdan keyin panellar jildlarini qayta oʻqiydi, buyruq jildni oʻzgartirgan boʻlsa faol panel shellga ergashadi.

## Konsol

`Ctrl+O` oynalarni yashirib, konsolni koʻrsatadi; yana `Ctrl+O` ularni qaytaradi. Oynalar yashirin turganda tugmalar
shellga yoki unda ishlayotgan dasturga boradi.

![Konsol: shell taklifida yozilgan ikki buyruq, ls -l va git status --short, ularning natijasi va pastda buyruq satri](shots/console.svg)

`Shift+PgUp` va `Shift+PgDn` konsol koʻrsatgan narsalarni orqaga aylantiradi, `Shift+Up` va `Shift+Down` bir satrdan
aylantiradi.

Konsolda dastur ishlayotganda u har bir tugmani oladi, `F1` va `F10` ham; avval dasturdan oʻz usulida chiqing.

## Oynadagi buyruq

Buyruq konsolda emas, panellar yonidagi oʻz oynasida ishlashi mumkin. Buyruq satrini `&` bilan boshlang yoki `Enter`
oʻrniga `Shift+Enter` ni bosing.

![ssh backup@files.example.org nomli oynadagi masofaviy shell: serverning salomi va df buyrugʻi natijasi bilan](shots/command-window.svg)

Oynadagi dastur boshqa oynani oldinga chiqaradigan tugmalardan tashqari hamma tugmani oladi. U tugaganda oyna
natijani saqlab qoladi, sarlavhasi esa qanday tugaganini aytadi; `Esc` yoki `Enter` uni yopadi. Dastur ishlab turganda
oynani yopish dasturni tugatadi.

*Yordamchi dasturlar > Masofaviy shell* serverdagi, konteynerdagi yoki qurilmadagi shellni shunday oynada ochadi.

## Buyruqni bajarish

*Fayl > OT buyrugʻini bajarish* buyruq satri tarixini baham koʻradigan satrda buyruq soʻraydi.

- *Oynada* uni konsolda emas, oʻz oynasida ishga tushiradi.
- *Kattalashtirilgan* shu oynani butun ish stoli ustida ochadi.
- *Modal* oyna yopilgunicha klaviaturani shu oynada ushlab turadi.

## Buyruqlar tarixi

`Alt+F8` yoki *Yordamchi dasturlar > Buyruqlar tarixi* siz yozgan buyruqlarni roʻyxatlaydi, eng yangisi oxirida.

![Buyruqlar tarixi oynasi: oltita buyruq, birinchisi saqlanadigan deb belgilangan, hamda Ishlatish, Tashlash, Tahrir, Kill va Bekor tugmalari](shots/command-history.svg)

- *Ishlatish* yoki `Enter` kursor turgan buyruqni ishga tushiradi.
- *Tashlash* uni ishga tushirmasdan buyruq satriga qoʻyadi.
- *Tahrir* uni oynada oʻzgartiradi; oʻzgargan buyruq eng yangisi boʻladi.
- *Kill* yoki `Del` uni tarixdan olib tashlaydi.

Roʻyxatda yozgan narsa uning ustidagi *Filtr* satriga tushadi, roʻyxat esa faqat shu matnni oʻz ichiga olgan buyruqlarni, har qanday registrda koʻrsatadi; `Esc` uni tozalaydi, yonidagi *X* ham.

*Yordamchi dasturlar > Noaniq tarix qidiruvi*, `Alt+Shift+F8`, bu yerda va shellda yozilgan buyruqlarni `fzf` bilan qidiradi.

## Fayllar tarixi

`Alt+PgDn` ilgari koʻrilgan fayllarni, `Alt+PgUp` ilgari tahrirlangan fayllarni roʻyxatlaydi; ular *Yordamchi dasturlar*
menyusidagi *Fayllarni koʻrish tarixi* va *Fayllarni tahrirlash tarixi*. *Ochish* kursor turgan faylni yana ochadi,
*Yozuvni oʻchir* uni roʻyxatdan olib tashlaydi.
