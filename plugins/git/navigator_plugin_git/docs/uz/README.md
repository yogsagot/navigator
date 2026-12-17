# Git

Git plagini Navigator-ga git-ni olib keladi: panellarda har bir faylning holati va shox, shuningdek PyCharm-ning git
vositalari -- omborning shoxlari bilan tarixi, oʻzgarishlarni indeksga qoʻshish va commit qilish uchun oyna hamda
shoxlar oynachasi. U faol panel turgan ombor ustida ishlaydi va `git` buyrugʻini oʻzi ishga tushiradi, shuning uchun
unga faqat oʻrnatilgan git kerak.

| Buyruq | Tugma | Nimani ochadi |
|---|---|---|
| `Yordamchi dasturlar > Plaginlar > Git > Jurnal` | `Ctrl+Shift+G` | [Jurnal](#jurnal) |
| `Yordamchi dasturlar > Plaginlar > Git > Commit...` | `Alt+Shift+G` | [Commit oynasi](#commit-oynasi) |
| `Yordamchi dasturlar > Plaginlar > Git > Shoxlar...` | `Ctrl+Shift+B` | [Shoxlar](#shoxlar) |

Boshqa plagin yoki sizning tugma biriktirishlaringiz allaqachon ishlatayotgan tugma boʻsh qoldiriladi;
`Parametrlar > Konfiguratsiya > Tugma biriktirishlari` oynalarning tugmalarini *Git jurnali* va *Git commit* ostida
sanab beradi. Ombordan tashqarida buyruqlar kulrang boʻladi va menyu sababini aytadi. Paneldagi faylning sichqoncha
oʻng tugmasi menyusida (*Plaginlar* ostida) *Git: bu fayl tarixi* bor, u faqat shu faylning Jurnalini ochadi.

## Jurnal

Shoxlar chap tomonda: *Barcha shoxlar*, joriy shox (*HEAD*), mahalliy shoxlar, masofaviy shoxlar masofaviy omborlar
boʻyicha va teglar. Ulardan biri ustida `Enter` uning tarixini koʻrsatadi.

Commitlar oʻng tomonda, eng yangisi birinchi, har biri commit grafigi, undagi shox va teglar, mavzusi, muallifi, sanasi
va qisqa xeshi bilan. Yozilgan matn ular ustidagi *Filtr* qatoriga tushadi; u mavzusi, muallifi yoki xeshida yozilgan
har bir soʻz boʻlgan commitlarni qoldiradi. Jurnal `Parametrlar > Sozlamalar > Git` qancha desa, shuncha commit oʻqiydi
(boshida 1000).

Commitlar ostida kursor ostidagi commit (uning xeshi, muallifi, sanasi va butun xabari) hamda u oʻzgartirgan fayllar
turadi. Fayl ustida `Enter` yoki `F3` uni commitdan oldingi versiyasi bilan yonma-yon koʻrsatadi.

| Tugma | Nima qiladi |
|---|---|
| `Tab`, `Shift+Tab` | Shoxlar, commitlar va fayllar oʻrtasida oʻtadi |
| `Enter` | Shox ustida uning tarixini koʻrsatadi; commit ustida uning fayllariga oʻtadi; fayl ustida uning oʻzgarishlarini koʻrsatadi |
| `F3` | Kursor ostidagi fayl commitdan oldingi versiyasi bilan yonma-yon |
| `Ctrl+A` | Barcha shoxlar tarixi |
| `Ctrl+R` | Omborni qayta oʻqiydi |
| `Esc` | Oynani yopadi |

## Commit oynasi

Ishchi daraxtdagi oʻzgarishlar *Ziddiyatlar*, *Indeksda*, *Oʻzgarishlar* va *Kuzatilmaydigan* ostida, har bir fayl
panellar unga beradigan harf bilan: `M` oʻzgartirilgan, `A` qoʻshilgan, `D` oʻchirilgan, `R` nomi oʻzgartirilgan, `?`
kuzatilmaydigan, `U` ziddiyatda. Ham indeksdagi qismida, ham undan keyin oʻzgartirilgan fayl ikki marta sanaladi.

| Tugma | Nima qiladi |
|---|---|
| `Space`, `Ins` | Kursor ostidagi faylni indeksga qoʻshadi, agar indeksda boʻlsa, undan oladi; guruh sarlavhasida butun guruhni. Ziddiyatdagi faylni indeksga qoʻshish uni hal qilingan deb belgilaydi |
| `Gray +`, `Gray -` | Barcha oʻzgarishlarni indeksga qoʻshadi, hammasini indeksdan oladi |
| `Enter`, `F3` | Fayl boshqa versiyasi bilan yonma-yon: indeksdagi fayl HEAD-dagisi bilan, qolganlari indeksdagisi bilan |
| `F4` | Faylni tahrirlaydi |
| `Ctrl+Enter` | Commit qiladi |
| `Ctrl+R` | Ishchi daraxtni qayta oʻqiydi |

Xabarni *Xabar* qatoriga yozing yoki uni toʻliq Navigator muharririda *Xabar...* orqali yozing: uni oʻsha yerda
saqlang, oyna uni qaytarib oladi. Yangi commit yaratish oʻrniga oxirgi commitni oʻzgartirish uchun *Tuzatish*
katagini belgilang; boʻsh xabar shunda oxirgi commit xabari bilan toʻldiriladi. Biror narsa indeksga qoʻshilmaguncha va xabar
boʻlmaguncha *Commit* kulrang boʻladi. *Qaytarish...* soʻragandan keyin kursor ostidagi faylning (yoki sarlavhasida
butun guruhning) oʻzgarishlarini bekor qiladi; git kuzatmaydigan fayllarga tegilmaydi.

Navigator har safar faylni saqlaganda yoki nusxalash, koʻchirish yoki oʻchirishni tugatganda oyna ishchi daraxtni
qayta oʻqiydi.

Boshqa plaginlar oynaning *Git* menyusiga xabar yozish usullarini qoʻshishi mumkin: assistant plaginining *Xabar taklif
qilish (Yordamchi)...* buyrugʻi indeksdagi narsalardan xabar yozadi.

## Shoxlar

Shoxlar oynachasi: joriy shox uning sarlavhasi, keyin *Yangi shox...*, *Teg yoki reviziyaga oʻtish...*, mahalliy
shoxlar va masofaviylari. Shoxni tanlash u bilan nima qilish mumkinligini ochadi:

- *Oʻtish* unga oʻtadi. Masofaviy shox uni kuzatadigan yangi mahalliy shox sifatida olinadi.
- *Bundan yangi shox...* oʻsha yerdan boshlanadigan shox yaratadi va unga oʻtadi.
- *Joriyga birlashtirish* uni joriy shoxga birlashtiradi. Birlashtirish ziddiyatlarda toʻxtaganda, buni oynacha
  aytadi: ularni hal qiling, fayllarni Commit oynasida indeksga qoʻshing va commit qiling.
- *Nomini oʻzgartirish...* mahalliy shoxning nomini oʻzgartiradi.
- *Oʻchirish* soʻragandan keyin mahalliy shoxni oʻchiradi. Commitlari boshqa hech bir shoxda boʻlmagan shox faqat
  ikkinchi savoldan keyin oʻchiriladi.

Git rad etganda (masalan, ishchi daraxtda oʻtish ustidan yozib yuboradigan oʻzgarishlar boʻlsa), uning oʻz xabari
koʻrsatiladi. Har bir oʻzgarishdan keyin panellar va plaginning ochiq oynalari omborni qayta oʻqiydi.

## Panellardagi holat

Git ishchi daraxtida panel sanab beradigan har bir fayl va katalog `Parametrlar > Ranglar` boʻlimidagi *VCS* bandlarining
ranglaridagi harf bilan tugaydi:

| Harf | Maʼnosi |
|---|---|
| `M` | Oʻzgartirilgan |
| `A` | Qoʻshilgan (indeksda) |
| `D` | Oʻchirilgan |
| `R` | Nomi oʻzgartirilgan yoki nusxalangan |
| `?` | Kuzatilmaydigan |
| `!` | Eʼtiborsiz qoldirilgan |
| `U` | Birlashtirilmagan: hal qilinishi kerak boʻlgan ziddiyat |

Katalog ostida oʻzgargan narsalarning eng kuchli harfini oladi (`U`, keyin `M`, `D`, `R`, `A`, `?`); eʼtiborsiz
qoldirilgan fayl oʻz katalogi haqida hech narsa demaydi. Panel sarlavhasi shoxni nomlaydi va uning upstream shoxidan
qanchalik oldinda va orqada ekanini koʻrsatadi (`main ↑2↓1`; ajratilgan HEAD oʻz commitini koʻrsatadi), sarlavhaning
maslahatchisi esa xuddi shuni soʻzlar bilan aytadi. Yoʻl oʻqib boʻlmaydigan darajada qisqartirilishidan oldin shox joy
boʻshatadi.

Git har bir roʻyxatdan keyin plaginning oʻz oqimida oʻqiladi, shuning uchun sekin `git status` hech qachon panelni
ushlab turmaydi. *Panellarni avto yangilash* yoqilgan boʻlsa (`Parametrlar > Fayl menejeri > Sozlash`), Navigator-dan
tashqarida bajarilgan `git add` yoki `git commit` darhol koʻrinadi. Faqat mahalliy disk oʻqiladi, hech qachon arxiv
yoki *Topish:* roʻyxati emas.

## Sozlamalar

`Parametrlar > Sozlamalar > Git`:

| Sozlama | Nima qiladi |
|---|---|
| *Bir martada oʻqiladigan commitlar* | Jurnal nechta commit oʻqishi |
| *Commitlar grafigini chizish* | Mavzular yonidagi grafik |
| *Jurnalni barcha shoxlarda ochish* | Jurnal barcha shoxlar tarixi bilan boshlanadi, aks holda joriy shox bilan |
| *Git holati* | Har bir faylning harfi va panellardagi shox ([Panellardagi holat](#panellardagi-holat)) |
