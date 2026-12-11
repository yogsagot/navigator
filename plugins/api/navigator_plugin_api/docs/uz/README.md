# API mijozi

![API mijozidagi soʻrov: usul va URL, muhit, soʻrovning sahifalari va qaytib kelgan JSON](shots/api-request.svg)

API mijozi HTTP soʻrovlarini yuboradi va nima qaytib kelganini koʻrsatadi, Postman va Bruno kabi. Soʻrovlarni Bruno
kabi saqlaydi: **toʻplam** — ichida `bruno.json` fayli boʻlgan jild, har bir soʻrov esa undagi `.bru` matn fayli,
shuning uchun toʻplamni panelda koʻrib chiqish, git-da saqlash va Bruno-da ham ochish mumkin.

`.bru` faylida `Enter` soʻrovni oʻz oynasida ochadi. Qolgani *Yordamchi dasturlar > Plaginlar > API mijozi* ichida:

| Band | Nima qiladi |
|---|---|
| *Yangi soʻrov...* | Panel jildidagi soʻrov, nomi qutida beriladi. Hech qaysi toʻplamda boʻlmagan jild toʻplamga aylantiriladi |
| *cURL import qilish...* | Qoʻyilgan `curl` buyrugʻi, yangi soʻrov sifatida ochiladi |
| *Postman import qilish...* | Postman toʻplami (v2.1), panel jildining yangi jildida toʻplamga aylantiriladi |
| *OpenAPI import qilish...* | OpenAPI 3 hujjati (JSON yoki YAML) toʻplamga aylantiriladi: har bir operatsiya uchun soʻrov, har bir teg uchun jild, har bir server uchun muhit |
| *Muhitlar...* | Panel turgan toʻplamning muhitlari |
| *Tarix...* | Yuborilganlar, eng yangisi birinchi |

## Soʻrov oynasi

Yuqori qatorda usul, URL va *Yuborish* turadi; uning ostidagi qatorda soʻrovning `{{variables}}` toʻldiriladigan
**muhit**. Ularning ostida soʻrovning sahifalari:

- *Parametrlar*: soʻrov qatori (query). U URL-ga ergashadi, URL esa unga.
- *Sarlavhalar*: soʻrovning oʻz sarlavhalari. Uning jildlari va toʻplamning sarlavhalari (`folder.bru`,
  `collection.bru`) yuborishda qoʻshiladi, soʻrovning oʻziniki ustun keladi.
- *Tana*: uning turi — yoʻq, JSON, matn, XML, URL-kodlangan shakl yoki multipart shakl — va uning matni,
  muharrirda, yoki uning maydonlari. Qiymati `@file(path)` boʻlgan multipart maydon oʻsha faylni yuboradi.
- *Autentifikatsiya*: yoʻq, *inherit* (jildniki yoki toʻplamniki), Basic, Bearer, sarlavhada yoki soʻrov qatorida
  API kaliti, yoki OAuth2 client credentials — uning tokeni bir marta olinadi va muddati tugaguncha saqlanadi.
- *Oʻzgaruvchilar*: soʻrovning oʻz oʻzgaruvchilari.

Qatorlar sahifasida `Ins` qator qoʻshadi, `Enter` uni tahrirlaydi, `Del` oʻchiradi, `Space` esa uni yuboriladigan
va saqlanadigan, lekin yuborilmaydigan holatlar orasida almashtiradi, roʻyxat yonidagi tugmalar kabi.

Sahifalar ostida qaytib kelgani: holat, ketgan vaqt va hajm, soʻng tana — JSON chekinishlar bilan va rangli,
Markdown va HTML `F3` koʻrsatgandek — va sarlavhalar. Hech narsa oʻrnatmaydigan oʻzgaruvchining nomi muhit yonida
koʻrsatiladi va yozilganicha yuboriladi.

| Tugma | Nima qiladi |
|---|---|
| `Ctrl+Enter` | Soʻrovni yuborish. *Soʻrov > Toʻxtatish* uni toʻxtatadi |
| `F2` | Soʻrovni oʻz `.bru` fayliga saqlash. Hech qachon saqlanmagan soʻrov nom soʻraydi |
| `F3` | Javob tanasi koʻruvchi oynasida |
| `Shift+F3` | JSON tanasi `F3` ning maʼlumotlar daraxti sifatida |
| `Shift+F2` | Javob tanasini faylga saqlash |

*Soʻrov > cURL sifatida nusxalash* soʻrovni almashinuv buferiga `curl` buyrugʻi sifatida qoʻyadi, oʻzgaruvchilari
toʻldirilgan va autentifikatsiyasi qoʻshilgan. Saqlash oyna koʻrsatmaydigan narsani ham saqlab qoladi: Bruno-da
yaratilgan toʻplam oʻz skriptlari va testlarini saqlaydi, ularni API mijozi ishga tushirmaydi.

## Oʻzgaruvchilar va muhitlar

URL, sarlavha, maydon yoki tanadagi `{{name}}` soʻrov yuborilganda quyidagilardan uni oʻrnatadigan birinchisidan
toʻldiriladi: soʻrovning oʻz oʻzgaruvchilari, uning jildlariniki (eng yaqini birinchi), tanlangan muhit, soʻng
toʻplamning oʻziniki. `{{process.env.NAME}}` `bruno.json` yonidagi `.env` faylini, soʻng Navigator-ning oʻz
muhitini oʻqiydi.

*Muhitlar...* toʻplamning muhitlarini (`environments/NAME.bru`) va har birining oʻzgaruvchilarini roʻyxatlaydi.
*Maxfiy* deb belgilangan oʻzgaruvchi qiymatini faylda emas, ish stolining kalitlar omborida saqlaydi: fayl faqat
uning nomini aytadi, shuning uchun toʻplamni parollari va tokenlarisiz ulashish mumkin. Kalitlar ombori boʻlmasa,
maxfiy qiymatni oʻsha nom bilan `.env` fayliga yozing.

## Tarix

Har bir yuborilgan soʻrov olgan javobi bilan birga saqlanadi. *Tarix...* ularni roʻyxatlaydi; filtr unga terilgan
narsani oʻz ichiga olgan qatorlarnigina qoldiradi. `Enter` soʻrovni yuborilganidek, saqlanmagan holda, javobi
bilan ochadi; `F3` javobni koʻrsatadi; `Del` yozuvni oʻchiradi. *Parametrlar > Sozlamalar* ning *Ishga tushish* sahifasidagi *Tarixni tozalash* uni Navigator-ning oʻz tarixlari kabi har ishga tushishda boʻshatadi.

## Panellarda

*Usul* ustuni, *Ustunlarni sozlash* ichida belgilanganda, har bir soʻrovning usulini nomi yonida koʻrsatadi. `.bru`
faylida oʻng tugma bosish *API mijozida ochish* va *cURL sifatida nusxalash* ni taklif qiladi, soʻrov yozilganicha.

## Sozlamalar

*Parametrlar > Sozlamalar > API mijozi* ichida kutish vaqti, qayta yoʻnaltirishlarga ergashish va sertifikatlarni
tekshirish, oʻqiladigan eng katta javob tanasi, tarix nechta soʻrovni saqlashi va `.bru` faylida `Enter` uni shu
yerda ochishi bor. Plaginga `httpx` kerak; usiz hech narsa yuborilmaydi va soʻrov oynasi nimani oʻrnatish kerakligini
aytadi.
