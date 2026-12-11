# Plaginlar

Plagin — Navigator mualliflaridan boshqa kimdir yozgan kod boʻlib, Navigator uni ishga tushganda yuklaydi. Plagin
buyruqlar, menyu bandlari, oynalar, sozlamalar, panel ustunlari, ulanishlar va arxiv formatlarini qoʻshishi yoki
amalni rad etishi mumkin (masalan, plagin baʼzi fayllarning oʻchirilishiga yoʻl qoʻymasligi mumkin). Plaginlar DOS
Navigator qismi emas, unda ular umuman boʻlmagan.

**Plagin sizning huquqlaringiz bilan ishlaydi**: u siz qila oladigan hamma narsani oʻqishi va oʻzgartirishi mumkin.
Plaginlarni kimdir oʻqib chiqqan plaginlardan iborat katalogdan yoki oʻzingiz ishonadigan odamlardan oʻrnating.

Plaginlardagi har bir oʻzgarish Navigator keyingi safar ishga tushganda kuchga kiradi. Navigator ishlab turganda hech
qachon plaginni yuklamaydi va yuklanganini chiqarib tashlamaydi.

## Plaginlar menyularga qayerga qoʻshadi

Plaginlar Navigator menyularini uzaytirmaydi. Oʻyin `≡ > Oʻyinlar` ichida boʻladi; u oʻyin plagini oʻrnatilishi bilan
*Oʻyin* oʻrnini egallaydi va Navigatorning oʻz oʻyini birinchi turadi. Plagin boshqa menyuga qoʻshgan narsa shu
menyuning *Plaginlar* ichki menyusida boʻladi (`Yordamchi dasturlar > Plaginlar`, `Disk > Plaginlar`), xuddi
oʻng tugma menyusiga qoʻshgani shu menyuning *Plaginlar* ichki menyusida boʻlgani kabi. Ularning har biri faqat biror
plagin unga nimadir qoʻyganda koʻrinadi.

[Navigatorning oʻz plaginlaridan](#navigatorning-oʻz-plaginlari) biriga aylanishidan oldin Navigator qismi boʻlgan
imkoniyat eski joyida qoladi: *Fayl > Loyihalar*, *Fayl > Kodlash > Shifrlash*, *Muharrir > Parametrlar > Yonma-yon oldindan koʻrish*, *Muharrir > Til serveri*, *Disk > Jild oʻlchamlari*, shuningdek
*Yordamchi dasturlar > Ulanish* va *Yordamchi dasturlar > Masofaviy shell* bandlari.

## Navigatorning oʻz plaginlari

Bu plaginlarni ham Navigator mualliflari yozadi, lekin ular Navigator paketlari qismi emas: birini
[katalogdan](#katalog) yoki `nav plugin install ID` bilan oʻrnating. Oʻrnatilgach, uning qoʻllanmasi Yordam
mundarijasining oxirida *Plaginlar* ostida koʻrsatiladi.

| Plagin | Nima qoʻshadi |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP va FTPS serverlari, Windows va Samba umumiy jildlari, Amazon S3 va unga mos xotiralar, rclone'ning barcha masofaviy xotiralari |
| `containers`, `k8s` | Docker va Podman konteynerlari, adb orqali Android qurilmalari, Kubernetes podlari |
| `documents` | `F3` sahifa sifatida koʻrsatadigan reStructuredText, PDF, EPUB, Word, OpenDocument va boshqalar |
| `encryption` | GnuPG yoki age bilan *Fayl > Kodlash > Shifrlash* |
| `dirsizes` | *Disk > Jild oʻlchamlari*: jild ichida joyni nima egallayotgani |
| `preview` | *Muharrir > Parametrlar > Yonma-yon oldindan koʻrish*: Markdown yoki HTML matnini yonida ishlangan holda koʻrsatish |
| `lsp` | *Muharrir > Til serveri*: Matnni lsp.ini u uchun ko'rsatgan til serverida ochish |
| `api` | *Yordamchi dasturlar > Plaginlar > API mijozi*: Bruno kabi yuboriladigan va saqlanadigan HTTP soʻrovlari, muhitlar va tarix bilan; Postman, OpenAPI va cURL importi |
| `irc` | *Yordamchi dasturlar > Plaginlar > IRC mijoz*: mIRC kabi IRC, har bir kanal va shaxsiy suhbat uchun varaq, jurnallar va DCC fayl uzatmalari bilan |
| `projects` | *Fayl > Loyihalar*: muharrir yonida jild daraxti, uning fayllari varaqlarda |
| `processes`, `services` | Jarayonlar roʻyxati va tizim monitori; tizim xizmatlari |
| `git`, `vcs` | git jurnali, commitlari va tarmoqlari; git, Mercurial, Subversion va Jujutsu uchun holat harflari |

Qolganlarini katalog koʻrsatadi: zaxira nusxalar, snapshotlar, seyflar, teglar, fotosuratlar, musiqa, PDF vositalari,
musiqa pleyeri, cron vazifalari, veb orqali ulashish, yordamchi va oʻyinlar.

## Plaginlar oynasi

`Parametrlar > Plaginlar boshqaruvi` har bir plaginni versiyasi va holati bilan koʻrsatadi:

| Holat | Maʼnosi |
|---|---|
| Ishlamoqda | Yuklangan va ishlayapti |
| Oʻchiq | Nofaol; Navigator uni yuklamaydi |
| Bajarilmadi | Yuklanayotganda yoki ishga tushayotganda xato berdi va chetda qoldirildi. Roʻyxat ostidagi satrlar avval sababini aytadi; [`Nega`](#plagin-ishlamay-qolganda) toʻliq hisobotni koʻrsatadi |
| Bu Navigator uchun emas | Navigatorning yoki uning plagin interfeysining boshqa versiyasi uchun yozilgan va yuklanmaydi |
| Qayta ochilgach yoqiq, Qayta ochilgach oʻchiq, Qayta ochilgach yoʻq, Qayta ochilgach *versiya* | Navigator qayta ishga tushishini kutayotgan oʻzgarish |

Roʻyxat ostidagi satrlar kursor ostidagi plagin haqida: agar ishlamagan yoki chetda qolgan boʻlsa, nega, keyin uning
tavsifi, toifasi va teglari, keyin qayerdan kelgani: Navigator oʻrnatgan, pip bilan oʻrnatilgan yoki
`navigator.ini` yonidagi `plugins/` ichidagi jild.

| Tugma | Nima qiladi |
|---|---|
| Faollash, Faolsizlash | Plaginni keyingi ishga tushishdan boshlab yoqadi yoki oʻchiradi. Bu `navigator.ini` da `[plugins]` ostida yoziladi |
| Oʻchirish | Navigator oʻrnatgan plaginni olib tashlaydi va uning sozlamalari, maʼlumotlar bazasidagi jadvallari va fayllarini ham olib tashlash kerakmi, deb soʻraydi. pip bilan oʻrnatilgan plagin pip bilan olib tashlanadi; `plugins/` ichidagisi esa jildini oʻchirish bilan |
| Oʻrnatish | Plaginni fayldan yoki manzildan oʻrnatadi (pastga qarang) |
| Katalog | [Katalogni](#katalog) ochadi |
| Sozlamalar | Shunday sahifasi bor ishlayotgan plagin uchun `Parametrlar > Sozlamalar` dagi plagin sahifasini ochadi |
| Nega | Ishlamay qolgan yoki chetda qolgan plagin uchun: [nega](#plagin-ishlamay-qolganda), toʻliq |
| Qayta ochish | Oʻzgarishlar kuchga kirishi uchun ish stolidagi oynalarni saqlagan holda Navigatorni qayta ishga tushiradi. Chiqishdagi kabi saqlanmagan matnlar va fondagi ishlar haqida soʻraydi |
| Yopish | Oynani yopadi. Tugmalar qilgan ishlar saqlanib qoladi |

## Plagin ishlamay qolganda

`Nega` plagin nega ishlamay qolgani sababini va uning ostida plagin import qilinayotganda, roʻyxatdan oʻtayotganda
yoki ishga tushayotganda xato berganida Navigator `errors.log` ga (maʼlumotlar bazasi yonida) yozgan hisobotni
koʻrsatadigan oyna ochadi: xato va u kelib chiqqan kod satrlari, oxirgi satr esa xatoning oʻzi. `Nusxalash` sabab va
hisobotni almashinuv buferiga qoʻyadi, shunda ularni plaginni qoʻllab-quvvatlayotgan kishiga yuborasiz. Hech bir kodi
ishga tushmasdan oldin chetda qolgan plaginning (`plugin.toml` fayli oʻqilmadi yoki u boshqa Navigator uchun)
hisoboti yoʻq: faqat sababi bor.

Koʻp uchraydigan sabablar:

| Sabab | Nima qilish kerak |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Plaginga oʻrnatilmagan kutubxona kerak. Uni keraklilarini oʻrnatadigan katalogdan qayta oʻrnating yoki kutubxonani oʻrnating |
| `... is not an installed package` | Kirish nuqtasi Python topa olmaydigan paketni nomlaydi: pip bilan olib tashlangan, lekin toʻliq emas plagin. Uni pip bilan qayta oʻrnating yoki olib tashlang |
| `... has the id` | Ikki plaginning identifikatori bir xil; birinchi topilgani yuklanadi, ikkinchisi chetda qoladi |

## Katalog

`Katalog` plaginlar indeksini, yaʼni Navigator kuzatuvchilari oʻqib chiqqan plaginlar roʻyxatini oʻqiydi va ularni
ekran imkon bergancha katta jadvalda koʻrsatadi. Nomi, tavsifi yoki teglarida yozilgan har bir soʻz bor plaginlarni
qoldirish uchun `Topish` ga yozing (yoki shunchaki jadvalda yozing). `Toifa` bir turdagilarni qoldiradi: fayllar va
disklar, koʻruvchilar va hujjatlar, dasturlash, tizim, multimedia, samaradorlik, SI, oʻyinlar yoki hammasi. Har bir
qator koʻrsatadi:

| Ustun | Nima koʻrsatadi |
|---|---|
| Holat | *Oʻrnatilgan*, *Yangilanish* (sizdagidan yangiroq reliz chiqqan), *Mavjud emas* (bu Navigator, Python yoki kompyuterga mos reliz yoʻq) yoki hech narsa: oʻrnatilmagan |
| Plagin, Nomi | Plagin identifikatori va nomi |
| Toifa | Plagin qanday turda (yetarlicha keng ekranda; aks holda jadval ostida koʻrsatiladi) |
| Eng yangi | Bu Navigator, Python va kompyuterga mos eng yangi relizi |
| Oʻrnatilgan | Sizdagi versiya, agar boʻlsa |
| Tavsif | Nima qilishi (yetarlicha keng ekranda; aks holda jadval ostida koʻrsatiladi) |

Oʻrnatilgan plaginlar roʻyxatning ajratish rangida, yangilanishlar qalin, mavjud boʻlmaganlari esa xira chiziladi.
Ustun sarlavhasini bosing — u boʻyicha saralanadi, yana bosing — tartib teskari boʻladi. Jadval ustidagi satr
koʻrsatilgan plaginlarni, ulardan nechtasi oʻrnatilganini va nechtasida yangilanish borligini sanaydi. Jadval ostida
kursordagi plagin tavsifi, toifasi va teglari hamda undan nima oʻrnatilgani yoziladi.

Uning yonidagi tugma nima qilishini aytadi: `Oʻrnatish` eng yangi mos relizni oʻrnatadi, `Yangilash` sizdagi versiyani
u bilan almashtiradi, eng yangisi sizda boʻlsa, unda `Oʻrnatilgan` yoziladi (va hech narsa qilmaydi). Qatorni ikki
marta bosish yoki unda Enter xuddi shuni qiladi. Katalog ochiq qoladi, qatori *Oʻrnatilgan* boʻladi, shunda keyingi
plaginga oʻtishingiz mumkin. Yuqoridagi `Hammasini yangilash` yangilanishi bor har bir plaginni birin-ketin jarayon
chizigʻi ostida yangilaydi; `Bekor` oʻrnatilayotgan plagin tugashi bilan toʻxtaydi, ishlamay qolgan plagin esa oxirida
aytiladi, qolganlari baribir yangilanadi. Oʻrnatilgani Navigator keyingi safar ishga tushganda ishlaydi: katalogni
yopish Plaginlar oynasiga qaytaradi, u yerda buni `Qayta ochish` qiladi.

Har bir plagin va unga kerakli har bir kutubxona yuklab olinadi va indeks bergan nazorat yigʻindisi bilan
tekshiriladi; farq qiladigan fayl rad etiladi. Indeks imzolangan va `gpg` oʻrnatilgan boʻlsa, Navigator imzoni
tekshiradi. Katalog pastidagi satr indeks tasdiqlanmaganini aytsa, Navigator uni tekshira olmagan va xavfsiz ulanish
hamda nazorat yigʻindilariga tayanadi.

## Fayldan oʻrnatish

`Oʻrnatish` plaginning wheel faylini (`.whl` fayl), paketining `.zip` arxivini yoki ulardan birining `https://`
manzilini soʻraydi. Shu yoʻl bilan oʻrnatilgan plaginni hech kim koʻrib chiqmagan, shuning uchun Navigator uni
oʻrnatishdan oldin soʻraydi.

## Buyruq satridan

`nav plugin` buyrugʻi Navigatorni ochmasdan xuddi shuni qiladi:

```
nav plugin list                    har bir plagin va uning holati
nav plugin search WORDS            katalogdagi shu soʻzlar bor plaginlar (--category ID: bir turdagilar)
nav plugin install NAME            katalogdan plagin (bitta reliz uchun NAME==VERSION)
nav plugin install FILE.whl        fayldan yoki https:// manzildan plagin, soʻragandan keyin
nav plugin update                  katalog oʻrnatganlarining yangi relizlari
nav plugin disable NAME            va enable
nav plugin remove NAME             --purge uning sozlamalari, jadvallari va fayllarini ham olib tashlaydi
nav plugin info NAME               plagin oʻzi haqida nima deydi va qayerda joylashgan
```

`nav --no-plugins` Navigatorni hech qanday plaginsiz ishga tushiradi; bu plagin Navigator ishlashiga xalaqit
berganda yordam beradi.

## Plaginlar qayerda saqlanadi

Navigator oʻzi oʻrnatgan plaginlarni `~/.local/share/navigator/plugins/` da (`$XDG_DATA_HOME` belgilangan boʻlsa,
uning ostida), plaginning oʻz fayllarini esa `~/.local/share/navigator/plugin-data/` da saqlaydi. Navigator boshqa
foydalanuvchi oʻzgartira oladigan jilddan hech qanday plaginni yuklamaydi. Plaginning yordam sahifalari ushbu
yordamning mundarija sahifasida *Plaginlar* ostida koʻrsatiladi.
