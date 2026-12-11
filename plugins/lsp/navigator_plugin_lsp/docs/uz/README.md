# Til serverlari

Til serveri — bitta tilni, Python, C, Rust, Go, TypeScript va boshqalarni tushunadigan va matn yozilayotganda unda nima notoʻgʻriligini aytadigan dastur. *Muharrir > Parametrlar > Til serveri* yoqilganda muharrir matnni oʻz fayl turi uchun serverda ochadi, unga siz terayotganingizni yuboradi va server xabar bergan joyni tagiga chizadi. *Satr raqamlari* yoqilgan boʻlsa, raqam yonidagi belgi satrni koʻrsatadi: xato, ogohlantirish yoki eslatma.

Server matndagi nomlarni ham biladi: har biri qayerda eʼlon qilingan, qayerda ishlatilgan va u nima.

| Tugma | Nima qiladi |
|---|---|
| `Alt+Down` | Keyingi muammoga oʻtish, oxirgisidan keyin birinchisiga; uning xabari oʻtayotganda koʻrinadi |
| `Alt+Up` | Oldingisiga oʻtish |
| `F12` | Kursordagi nom eʼlon qilingan joyga oʻtish, boshqa fayl boʻlsa uni ochib — loyihada (*projects* plagini) loyiha oynasining varagʻida; bir nechta joy qutida taklif qilinadi |
| `Shift+F12` | Kursordagi nom ishlatilgan har bir joy, qutida; biriga oʻtish uchun tanlang |
| `Ctrl+Alt+Left` | Oxirgi `F12` yoki havola olingan joyga qaytish; yana bosilsa, undan oldingisiga |
| `Ctrl+Shift+I` | Server kursordagi nom haqida nima deydi — uning turi, hujjati — yoniga, keyingi tugmagacha |
| `Ctrl+Space` | Kursor oʻrniga qoʻyish mumkin boʻlgan nomlar, uning ostidagi qutida; terish roʻyxatni toraytiradi, `Enter` tanlanganini boshlangan nom oʻrniga qoʻyadi. Bittasi boʻlsa, darhol qoʻyiladi |
| `Ctrl+Shift+Space` | Kursor turgan chaqiruv: uning parametrlari, terilayotgani ajratib koʻrsatiladi |
| `Ctrl+Alt+L` | Matnni server qiladigandek joylashtirish: surishlar, boʻsh joylar, satr uzilishlari. Blok belgilangan boʻlsa, server qila olsa, faqat uning satrlari |
| `Shift+F6` | Kursordagi nomni qayta nomlash: yangi nomni soʻraydi, keyin uni ishlatilgan hamma joyda oʻzgartiradi |
| `Alt+Enter` | Server shu yerda nima qilishni taklif qiladi — kursor ostidagi muammoni tuzatish, importlarni tartibga solish — qutida; bajarish uchun birini tanlang |

Ular oʻzgartirgan narsa muharrirda oʻzgaradi, hech qachon bevosita diskda emas: oʻzgarish yetib boradigan ochiq boʻlmagan fayl oʻz oynasida ochiladi, matn oʻzgartirilib saqlanmay qoldiriladi, shunda uni koʻrib saqlash — yoki shu yerda bekor qilish mumkin, har bir fayl uchun bir qadam. Import kerak boʻlgan toʻldirish uni ham olib keladi, xuddi shu bekor qilish qadamida.

Baʼzilari siz terayotganda oʻzi keladi: `.` dan keyin nomlar qutisi ochiladi, `(` dan keyin esa chaqiruv parametrlari kursor yonida koʻrinadi va vergullarni terayotganingizda birindan keyingisiga ergashadi — qaysi belgilar buni qilishi serverning tanlovi.

Ularning hammasi *Muharrir > Til serveri* da va matnda oʻng tugma bilan *Til serveri vositalari* da bor, shuningdek *Muammolar...* (`Ctrl+Alt+P`) har bir muammoni qutida roʻyxatlab, biridan tanlashga imkon beradi. Sichqonchani tagiga chizilgan soʻz ustida tutish ham uning xabarini koʻrsatadi. `Ctrl+Shift+I` va `Ctrl+Shift+Space` Navigator'ga faqat kitty klaviatura protokolini bilgan terminalda yetib boradi; boshqa joyda menyudan foydalaning.

Yangi muharrir uchun parametr oʻchiq; *Parametrlar > Sozlamalar > Til serveri* dagi *Til serveri* uni hammasi uchun yoqadi. Qaysi fayl uchun qaysi server ishlashi `navigator.ini` yonidagi `lsp.ini` da, uni *Parametrlar > Til serverlari faylini tahrirlash* ochadi:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Har bir boʻlim — [fayl niqobi](../panels.md#fayl-niqoblari); faylga mos keladigan birinchisi serverni tanlaydi.
- `command` — serverning buyruq satri. Boʻsh yoki `none` shu fayllar uchun server yoʻq degani.
- `language` — serverlar biladigan til nomi.
- `roots` loyihaning yuqori jildini belgilaydigan fayl yoki jildlarni nomlaydi, ular faylning jildidan yuqoriga qarab qidiriladi. Server har bir loyiha uchun bir marta ishga tushiriladi, undagi hamma fayllar uni baham koʻradi va oxirgi fayli yopilgandan bir daqiqa keyin toʻxtatiladi.

Fayl odatdagi serverlarni sanaydi: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`, `bash-language-server`, `lua-language-server` va `jdtls`. Ular Navigator tarkibiga kirmaydi: keraklarini oʻrnating. Oʻrnatilmagani fayl uni birinchi marta soʻraganda bir marta aytiladi. Faqat diskdagi fayllar serverda ochiladi; masofaviy diskdagi yoki arxivdagi fayl avvalgidek tahrirlanadi.
