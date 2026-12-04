# Panellar

Fayl menejeri yonma-yon ikki panelni koʻrsatadi, har biri bitta jild fayllarini roʻyxatlaydi. Ulardan biri faol:
unda kursor chizigʻi bor, buyruqlar uning fayllari ustida ishlaydi va natijani qoʻyish joyi sifatida odatda
ikkinchi panelning jildini taklif qiladi.

![Panel: avval jildlar, soʻng oʻlchamlari bilan fayllar va kursor ostidagi fayl haqida uch satr](shots/panel.svg)

## Panel boʻylab yurish

| Tugma | Vazifasi |
|---|---|
| `Tab` | Ikkinchi panelga oʻtish |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Kursorni siljitish |
| `Enter` | Jildga yoki arxivga kirish, dasturni ishga tushirish yoki faylni ochish |
| `Backspace`, `Ctrl+PgUp` | Yuqori jildga oʻtish |
| `Ctrl+\` | Ildiz jildga oʻtish |
| `Ctrl+R` | Jildni qayta oʻqish |
| `Alt+Backspace` | Siz boʻlgan jildlar roʻyxatini koʻrsatish |
| `Alt+=` | Xuddi shu jildni ikkinchi panelda koʻrsatish |
| `Ctrl+U` | Ikki panelning oʻrnini almashtirish |

Harflarni terish panellar ostidagi buyruq satriga yoziladi; [buyruq satri](console.md) haqida qarang.

Jildda biror narsa oʻzgarsa, panel uni oʻzi qayta oʻqiydi.

## Koʻrinishlar

`Ctrl+Y` panelning uch koʻrinishi boʻylab aylantiradi:

![Batafsil koʻrinishdagi panel: har bir faylning nomi, oʻlchami, atributlari va sanasi ustunlarda](shots/panel-detailed.svg)

- *Oddiy*: nomlar va oʻlchamlar.
- *Batafsil*: nomlar, ustunlarda oʻlcham, atributlar, egasi va sana. Ustunlarni `Alt+K` tanlaydi.
- *Roʻyxat*: faqat nomlar, bir necha ustunda.

Oddiy va batafsil koʻrinishlarda `Left` va `Right` uzun nomlarni surib koʻrsatadi. Batafsil koʻrinishda ustun
sarlavhasini bosish shu ustun boʻyicha saralaydi, ikkinchi marta bosish tartibni teskari qiladi.

`Ctrl+H` yashirin fayllarni koʻrsatadi yoki yashiradi, `Alt+I` esa roʻyxat ostidagi satrlarni koʻrsatadi yoki
yashiradi.

## Saralash

`Alt+B` panel tartibini tanlaydi: nomi, kengaytmasi, oʻlchami, vaqti, atributlari, egasi yoki turi boʻyicha, har
biri istalgan yoʻnalishda, yoki saralamasdan. Jildlar fayllardan oldin roʻyxatlanadi.

## Fayllarni belgilash

Buyruqlar belgilangan fayllar ustida ishlaydi, hech biri belgilanmagan boʻlsa, kursor ostidagi fayl ustida.

| Tugma | Vazifasi |
|---|---|
| `Ins` yoki buyruq satri boʻsh paytda `Space` | Faylni belgilash yoki belgisini olib tashlash va pastga tushish |
| `Gray +` | Niqobga mos fayllarni belgilash |
| `Gray -` | Niqobga mos fayllarning belgisini olib tashlash |
| `Gray *` | Belgilarni teskari qilish |
| `Ctrl+A` | Hammasini belgilash |

Sichqonchada oʻrta tugma faylni belgilaydi, u bilan sudrash esa oʻtilgan har bir faylni belgilaydi. Chap tugma
bosilganda `Shift` yoki `Ctrl` kursordan bosilgan faylgacha belgilaydi.

Roʻyxat ostidagi satrlar nechta fayl belgilanganini va ularning umumiy oʻlchamini aytadi.

## Tezkor qidiruv

`Ctrl+S` nom boʻyicha qidiruvni boshlaydi: birinchi harflarni tering, kursor ulardan boshlanadigan birinchi nomga
oʻtadi. Yana `Ctrl+S` keyingisiga oʻtadi. `Esc` qidiruvni tugatadi; boshqa har qanday tugma uni tugatadi va oʻz
odatiy ishini bajaradi, shuning uchun `Enter` topilgan jildga darhol kiradi.

## Almashinuv buferi orqali nusxalash

`Ctrl+C` tanlanganlarni nusxalaydi, `Ctrl+X` kesib oladi; boshqa jildda `Ctrl+V` fayllarni oʻsha yerga qoʻyadi va
[nusxalash va koʻchirish](file-operations.md#nusxalash-va-koʻchirish) kabi soʻraydi. `Esc` fayllarni unutadi. Bu tugmalar
buyruq satri boʻsh paytda panelda ishlaydi.

## Ikkinchi tomon

Faol boʻlmagan tomon panel oʻrnida boshqa narsani koʻrsatishi mumkin:

| Tugma | Nimani koʻrsatadi |
|---|---|
| `Ctrl+T` | Jildlar daraxti |
| `Ctrl+Q` | Kursor ostidagi faylni tez koʻrish |
| `Ctrl+L` | Jild, disk va kursor ostidagi fayl haqida [maʼlumot](#maʼlumot-paneli) |

Xuddi shu tugma panelni joyiga qaytaradi. `Ctrl+F1` va `Ctrl+F2` chap va oʻng tomonni yashiradi, `Ctrl+P`
faol boʻlmagan tomonni yashiradi, `Alt+Left` va `Alt+Right` esa tomonlar orasidagi chegarani siljitadi.

`Alt+F12` Miller ustunlariga oʻtkazadi: yoʻldagi har bir jild uchun bittadan tor ustunlar qatori va kursor
ostidagi narsaning oldindan koʻrinishi.

![Miller ustunlari: src jildi, uning ichidagi navkit jildi (kursor widget.py da) va widget.py matnining boshi](shots/miller.svg)

## Maʼlumot paneli

`Ctrl+L` faol panel haqidagi maʼlumotni ikkinchi panel oʻrniga qoʻyadi, yana `Ctrl+L` panelni joyiga qaytaradi.
U siz yurgan sari faol panelni kuzatadi:

![Maʼlumot paneli: jild va uning jami, kursor ostidagi fayl (turi, oʻlchami, vaqtlari, atributlari, egasi va havolalari), diskning oʻlchami, boʻsh joyi va yorligʻi hamda xotira](shots/info-panel.svg)

- jildning nomi, unda nechta fayl borligi va ularning oʻlchami;
- kursor ostidagi fayl: turi, oʻlchami, vaqtlari, atributlari, egasi, havolalar soni va inode. Rasm, tovush,
  video, PDF va dastur koʻproq maʼlumot oladi: piksellardagi oʻlchami, uzunligi, oqimlari, sahifalari yoki
  dastur talab qiladigan kutubxonalar. Tovush yoki video olishi uchun FFmpeg ning `ffprobe` i kerak;
- jild joylashgan fayl tizimi: uning oʻlchami, boʻsh joyi va qurilmasi yoki yorligʻi. Serverda server va
  ulanish qanday qilinganligi; arxivda arxivning oʻzi;
- kompyuter xotirasi, dasturlar hali ishlata oladigan qismi va Navigator oʻzi egallagani;
- jildning maʼlumot fayli, `DirInfo` yoki `File_ID.DIZ`, agar mavjud boʻlsa.

Sigʻmaydigan darajada koʻp boʻlsa, `Tab` klaviaturani unga oʻtkazadi va strelkalar, `PgUp` hamda `PgDn` bilan
aylantirish mumkin; sichqoncha gʻildiragi ham aylantiradi. Qaysi satrlar koʻrsatilishini sozlamalarning
[Maʼlumot paneli](settings.md#maʼlumot-paneli) sahifasi tanlaydi.

## Bir nechta fayl menejeri

`Ctrl+F3` yana bir fayl menejeri oynasini ochadi. Oynalar orasida yurish uchun [Oynalar](windows.md) ga qarang.

## Fayl niqoblari

Bir nechta qutilar fayl niqobini qabul qiladi. Niqob `;` bilan ajratilgan bir yoki bir nechta andozadan iborat,
bunda `*` istalgan matnni, `?` istalgan bitta belgini bildiradi. `-` bilan boshlanadigan andoza mos kelganini
chiqarib tashlaydi, nomga mos kelgan oxirgi andoza qarorni belgilaydi: `*;-*.bak` zaxira nusxalardan tashqari
har bir fayl.

## Panel parametrlari

`Alt+S` yoki *Panel > Panelni sozlash* faol panel fayllarni qanday roʻyxatlashini belgilaydi. Har bir yangi panel
uchun xuddi shu tanlovlar [sozlamalar](settings.md#panel-standartlari)ning *Panel standartlari* sahifasida.

- *Saralash* tartibni tanlaydi: nomi, kengaytmasi, oʻlchami, vaqti, atributlari, egasi yoki turi boʻyicha, yoki
  saralamasdan. *Teskari tartib* uni teskari qiladi.
- *Jild hajmi* har bir jildning oʻlchamini hisoblab koʻrsatadi.
- *Joriy fayl*, *Tanlangan fayllar*, *Jami* va *Boʻsh joy* roʻyxat ostida koʻrsatiladigan satrlarni tanlaydi.
- *Fayllarni ajratish* fayllarni turi boʻyicha ranglaydi.
- *Avval bajariladiganlar* va *Avval arxivlar* shu fayllarni qolganlardan oldin roʻyxatlaydi.
- *Fayl niqobi* panelni [niqob](#fayl-niqoblari)ga mos fayllar bilan cheklaydi.

## Filtr

`Alt+Del` yoki *Panel > Tanlov > Kengaytirilgan filtr* panel qaysi fayllarni kengaytmalari boʻyicha
koʻrsatishini tanlaydi. Qutida `*` va jilddagi har bir kengaytma uchun bittadan niqob roʻyxatlanadi.

![Filtr qutisi: jilddagi har bir kengaytma uchun bittadan niqob, ikkitasi belgilangan](shots/filter.svg)

- `Space` yoki `Ins` niqobni belgilaydi va keyingisiga oʻtadi. `+` hammasini belgilaydi, `-` birortasini
  belgilamaydi, `*` belgilarni teskari qiladi.
- *Koʻrsat* panelga belgilangan niqoblarni koʻrsattiradi, hech biri belgilanmagan boʻlsa, kursor ostidagisini.
- *Yashirish* panelga ularni chiqarib tashlatadi.
- *Yopish* qutini yopadi. U *Koʻrsat* va *Yashirish* dan keyin ochiq qoladi, shuning uchun tanlashni
  davom ettirish mumkin.

`*` ni tanlash yana hammasini koʻrsatadi.

## Faylni topish

`Alt+F7` yoki *Fayl > Topish* fayllarni nomi va tarkibi boʻyicha qidiradi.

![Faylni topish qutisi: fayl niqobi, topiladigan matn, parametrlar va qidiruv doirasi](shots/find-file.svg)

- *Fayl niqobi* qaysi nomlarni izlashni belgilaydi. `*` va nuqtasiz oddiy soʻz u bilan boshlanadigan har bir
  nomni topadi.
- *Qidiruv matni* qidiruvni shu matnni oʻz ichiga olgan fayllar bilan cheklaydi. Faqat nom boʻyicha qidirish
  uchun boʻsh qoldiring.

### Parametrlar

- *Kengaytirilgan qidiruv* *Kengaytirilgan* tugmasi bilan belgilangan cheklovlarni ham qoʻllaydi.
- *Registrni hisobga olish* matndagi bosh va kichik harflarni farqlaydi.
- *Rekursiv qidiruv* ichki jildlarda ham qidiradi.
- *Butun soʻzlar* uzunroq soʻzning qismi boʻlgan matnni oʻtkazib yuboradi.
- *Regulyar ifoda* matnni satrlar boʻylab moslashtiriladigan regulyar ifoda sifatida oʻqiydi.

### Doira

- *Butun disk* panel turgan diskning hammasini qidiradi.
- *Joriy jild* panel jildini qidiradi.
- *Barcha disklar* har bir diskni qidiradi.

### Natijalar

Topilgan fayllar panelda roʻyxatlanadi, sarlavhasi *Topish:* va niqob. Ularni u yerda har qanday boshqa fayllar
kabi koʻrish, tahrirlash, nusxalash va oʻchirish mumkin; panel ostidagi satr har birining qaysi jildda ekanini
aytadi. `..` da `Enter` qidirgan jildingizga qaytaradi.

### Kengaytirilgan qidiruv

*Kengaytirilgan* tugmasi *Kengaytirilgan qidiruv* belgilanganda amal qiladigan cheklovlarni belgilaydi:

- *Sana keyin* va *Sana oldin* fayllarni oʻzgartirilgan vaqti boʻyicha cheklaydi. Sanalar yil-oy-kun
  koʻrinishida yoziladi, masalan `2026-01-31`.
- *Hajmi katta* va *Hajmi kichik* ularni oʻlchami boʻyicha cheklaydi.
- *Turi* ularni bajariladigan fayllar, simvolik havolalar, yashirin fayllar, faqat oʻqiladigan fayllar yoki
  buzilgan havolalar bilan cheklaydi.

*Tozalash* har bir cheklovni olib tashlaydi.

### Fayllarda almashtirish

`Alt+Shift+F7` xuddi shu qutini bitta qoʻshimcha satr, *Almashtirish* bilan ochadi. U fayllarni xuddi shunday
topadi va ularning har birida matnni almashtiradi.

## Roʻyxat faylini yaratish

`Alt+L` yoki *Panel > Roʻyxat faylini yaratish* belgilangan fayllar nomlarini matn fayliga yozadi.

![Roʻyxat faylini yaratish qutisi: roʻyxat nomi, har bir fayl uchun amal va ikkita parametr](shots/make-list.svg)

- *Fayl nomi* yoziladigan fayl. U allaqachon mavjud boʻlsa, uni almashtirish yoki oxiriga qoʻshish soʻraladi.
- *Amal*, toʻldirilsa, roʻyxatni skriptga aylantiradi: har bir fayl uchun bir satr, fayl nomi siz bergan matnga
  qoʻyiladi. Bir fayl uchun bir necha satr `;` bilan ajratiladi.
- *Yoʻl nomlarini roʻyxat fayliga saqlash* har bir faylning nomini emas, toʻliq yoʻlini yozadi.
- *Yoʻl nomlari zarurligini avto aniqlash* yoʻlni faqat roʻyxat faylining oʻz jildida boʻlmagan fayl uchun
  yozadi.

Amalda bular har bir fayl nomining qismlarini bildiradi:

| Siz yozasiz | U nimaga aylanadi |
|---|---|
| `!` | Kengaytmasiz nom |
| `.!` | Nuqtasi bilan kengaytma |
| `!\` | Faylning jildi, oxirida `/` bilan |
| `!/` | Faylning jildi, oxiridagi `/` siz |
| `!!` | Bitta `!` |

Bulardan birortasi boʻlmagan amalga fayl nomi oxiriga qoʻshiladi: `cp` `cp name` boʻladi.

## Guruhni tanlash

`Gray +` panelning [fayl niqobi](#fayl-niqoblari)ga mos fayllarini belgilaydi, `Gray -` esa belgisini olib tashlaydi.
Ular *Panel* menyusida ham *Guruhni tanlash* va *Guruh tanlovini bekor qilish* sifatida bor.

![Tanlash qutisi: fayl niqobi va Istisno niqobi parametri](shots/select-group.svg)

*Istisno niqobi* niqobni teskari qiladi: unga mos kelmagan fayllar belgilanadi yoki belgisi olib tashlanadi.

## Ustunlarni sozlash

`Alt+K` yoki *Panel > Ustunlarni sozlash* batafsil koʻrinish har bir nom yonida nimani koʻrsatishini tanlaydi:
*Oʻlcham*, *Atributlar*, *Havolalar*, *Egasi* va *Sana*.

![Ustunlarni sozlash qutisi: Oʻlcham va Sana belgilangan](shots/columns-setup.svg)

- *OK* belgilangan ustunlarni koʻrsatadi.
- *Qisqa* faqat nomlarni koʻrsatadi.
- *Toʻliq* *Havolalar* dan tashqari har bir ustunni koʻrsatadi.

Yangi panel qaysi ustunlar bilan boshlanishi sozlamalarning [Ustunlar](settings.md#ustunlar) sahifasida.

## Dublikatlarni topish

*Panel > Dublikatlarni topish* panel jildi ostida tarkibi bir xil fayllarni qidiradi va qidiruv kabi ularni
panelda roʻyxatlaydi.

![Dublikatlarni topish qutisi: rasmlar uchun fayl niqobi, minimal hajm va Ichki jildlarda qidirish belgilangan](shots/find-duplicates.svg)

- *Fayl niqobi* qaysi fayllar solishtirilishini tanlaydi.
- *Minimal hajm* kichikroq fayllarni chiqarib tashlaydi.
- *Ichki jildlarda qidirish* pastdagi jildlarda ham qidiradi.

Eng koʻp joyni isrof qiladigan guruhlar birinchi turadi, guruh fayllari panel qanday saralanganidan qatʼi nazar
birga qoladi. Hech narsa belgilanmaydi: keraksiz nusxalarni oʻzingiz belgilab, `F8` bilan oʻchiring. Simvolik
havolalar oʻtkazib yuboriladi, bir faylning ikki qattiq havola nomi esa dublikat hisoblanmaydi.

## Buyruqni panelga chiqarish

`Alt+Y` yoki *Panel > Buyruqni panelga chiqarish* panel jildida shell buyrugʻini ishga tushiradi va u chop
etgan fayllarni, har satrda bitta fayl nomi, panel roʻyxati sifatida koʻrsatadi. U «qaysi fayllar?» deb javob
beradigan buyruqlar uchun:

![Buyruqni panelga chiqarish qutisi, unda git ls-files --modified terilgan](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

`|` bilan boshlanadigan buyruq satri xuddi shuni qutisiz bajaradi.

## Jildlar tarixi

`Alt+BkSp` yoki *Panel > Jildlar tarixi* panellar boʻlgan jildlarni roʻyxatlaydi, oxirgisi birinchi. *Oʻtish*
kursor ostidagisini faol panelda ochadi, *Yozuvni oʻchir* uni roʻyxatdan olib tashlaydi.

![Jildlar tarixi qutisi: yetti jild, oxirgi tashrif buyurilgani birinchi, hamda Oʻtish, Yozuvni oʻchir va Bekor tugmalari](shots/directory-history.svg)

## Jildni eslab qolish

*Panel > Bu jild uchun eslab qolish* panel hozir koʻrsatayotgan saralash tartibi, koʻrinish va fayl niqobini
saqlaydi va panel shu jildda boʻlganda doim ulardan foydalanadi. *Ichki jildlari uchun ham* pastdagi har bir
jildni xuddi shunday koʻrsatadi, agar biri oʻzi uchun eslab qolinmagan boʻlsa.

*Eslab qolingan jildlar* eslab qolingan jildlarni koʻrsatadi. `Enter` bittasiga oʻtadi, `Del` uni unutadi.
