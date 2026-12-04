# Fayl amallari

Nusxalash, koʻchirish, havola yaratish, boʻlish va kodlash tanlangan fayllar ustida bajariladi: faol panelning
belgilangan fayllari yoki hech narsa belgilanmagan boʻlsa, kursor turgan fayl. Koʻpchiligi natija qoʻyiladigan joy
sifatida ikkinchi panelning jildini taklif qiladi.

## Nusxalash va koʻchirish

`F5` tanlanganni nusxalaydi, `F6` esa nomini oʻzgartiradi yoki koʻchiradi. Ikkalasi ham bir xil oynani ochadi: qayerga
ekanini koʻrsatuvchi satr, nusxalash rejimlari va toʻrtta parametr.

![Nusxalash oynasi: qayerga nusxalash, u yerda allaqachon bor fayllar bilan nima qilish va toʻrtta parametr](shots/copy.svg)

### Qayerga

Satrga yozganingiz nima boʻlishini belgilaydi:

| Siz yozasiz | Bu nimani anglatadi |
|---|---|
| Mavjud jild yoki `/` bilan tugaydigan nom | Fayllar shu jildga tushadi |
| `*` yoki `?` bor nom | Har bir faylning nomi borgan joyida shu niqob boʻyicha oʻzgartiriladi |
| Boshqa har qanday nom, bitta fayl tanlangan boʻlsa | Faylning yangi nomi |
| Boshqa har qanday nom, bir nechta fayl tanlangan boʻlsa | Yaratilib, ichiga nusxalanadigan jild |

Niqob nomga va kengaytmaga alohida qoʻllanadi: `*.bak` har bir faylga `bak` kengaytmasini beradi. Nuqtasiz niqob
butun nomni qamraydi, shuning uchun `*` har bir nomni oʻz holicha qoldiradi.

`F10` yoki *Daraxt* tugmasi jildni daraxtdan tanlaydi. Satrda `Down` bosilsa, ilgari nusxalagan joylaringiz tarixi
ochiladi.

### U yerda allaqachon bor fayllar bilan nima qilish

| Rejim | Nima qiladi |
|---|---|
| *Barcha mavjud fayllar ustidan yozish* | Soʻramasdan almashtiradi |
| *Barcha mavjud fayllarga qoʻshish* | Har bir faylni u yerda turgan faylning oxiriga qoʻshadi |
| *Ustidan yozishni soʻrash* | Har biri uchun soʻraydi. Javob qolganlarining hammasiga ham qoʻllanishi mumkin |
| *Barcha mavjud fayllarni oʻtkazib yuborish* | Ularga tegmaydi va qolganlarini nusxalaydi |
| *Eski fayllarni yangilash* | Faylni faqat nusxalanayotgani yangiroq boʻlsagina almashtiradi |

Soʻraganda *Nomlash* nusxaga boshqa nom berishga imkon beradi.

### Parametrlar

- *Diskdagi boʻsh joyni tekshirish* manzilda joy kam boʻlsa, nusxalashdan oldin toʻxtaydi.
- *Atributlarni saqlash* nusxalarda ruxsatlar, egasi va vaqtlarni saqlaydi. Saqlab boʻlmagani haqida xabar beriladi;
  nusxalashning oʻzi baribir muvaffaqiyatli tugaydi.
- *Havolaga oʻt* havolaning oʻzini emas, u koʻrsatgan narsani nusxalaydi.
- *Aslini oʻchir* asllarini nusxalab boʻlgach oʻchiradi, bu nusxalashni koʻchirishga aylantiradi.

Rejim va parametrlar Navigatordan chiqquningizcha eslab qolinadi.

### Ishlayotganda

Jarayon oynasi tezlik va qolgan vaqtni koʻrsatadi. *Fon* nusxalashni chetga yuboradi, shunda ishlashni davom ettira
olasiz: menyu satrida foiz paydo boʻladi, unga bosish oynani qaytaradi. Nusxalash chetda turganda savoli chiqsa,
foiz yonida `?` koʻrinadi va u sizni kutadi. *Toʻxtat* nusxalashni tashlab ketishdan oldin soʻraydi.

Nusxalangan fayllar belgisini yoʻqotadi; oʻtkazib yuborilganlari belgisini saqlab qoladi.

`Ctrl+Z` nusxalashni qaytaradi; [Bekor qilish](#bekor-qilish) boʻlimiga qarang.

## Jild yaratish

`F7` faol panelda jild yaratadi. Yoʻldagi hamma jildlarni yaratish uchun `a/b/c` kabi yoʻl yozing yoki bir nechtasini
yaratish uchun nomlarni `;` bilan ajrating.

![Jild yaratish oynasi, nom uchun satr bilan](shots/make-directory.svg)

## Tez nom oʻzgartirish

`Shift+F6` yoki *Fayl > Nom oʻzgartirish vositalari > Tez nom oʻzgartirish* kursor turgan faylning yangi nomini kichik
oynada soʻraydi. U bitta faylning nomini joyida oʻzgartiradi; faylni koʻchirish yoki bir nechtasining nomini niqob
bilan oʻzgartirish uchun `F6` dan foydalaning.

## Koʻp nom oʻzgartirish

`Alt+A` yoki *Fayl > Nom oʻzgartirish vositalari > Koʻp nom oʻzgartirish* belgilangan fayllarning nomini bitta shablon
boʻyicha oʻzgartiradi. Pastki yarmidagi roʻyxat hech narsa qilinmasdan oldin har bir yangi nomni koʻrsatadi, uning
ostidagi satr esa nomni ishlatib boʻlmasa, nima notoʻgʻriligini aytadi: boʻsh nom, ichida `/` bor nom, bitta nom
berilgan ikki fayl yoki allaqachon band boʻlgan nom.

![Koʻp nom oʻzgartirish oynasi: niqoblar, qidirish va almashtirish, parametrlar, sanagich hamda eski va yangi nomlar roʻyxati](shots/multi-rename.svg)

Yangi nom uch bosqichda hosil boʻladi.

**Niqoblar.** *Nom niqobi* nomni, *Kengaytma niqobi* kengaytmani hosil qiladi. Matn oʻz holicha olinadi, kvadrat
qavsdagi oʻrin egasi esa almashtiriladi:

| Oʻrin egasi | Nimani bildiradi |
|---|---|
| `[N]` | Eski nom, kengaytmasiz |
| `[N3]` | Uning uchinchi belgisi |
| `[N2-5]` | Uning ikkinchidan beshinchigacha belgilari |
| `[N2-]` | Ikkinchisidan boshlab |
| `[N2,4]` | Ikkinchisidan boshlab toʻrtta belgi |
| `[N-3-]` | Oxirgi uchta belgi |
| `[E]` | Eski kengaytma, xuddi shunday qirqiladi |
| `[P]` | Fayl turgan jild nomi, xuddi shunday qirqiladi |
| `[C]` | *Sanagich*, *Qadam* va *Raqamlar* dan olinadigan sanagich |
| `[C10+5:3]` | 10 dan boshlanadigan, 5 qadam bilan oshadigan va uch raqamli sanagich: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Faylning oʻzgartirilgan sanasi va vaqti |
| `[[]` `[]]` | `[` va `]` belgilari |

Kengaytma niqobi boʻsh boʻlsa, nom nuqtasiz qoladi.

**Qidirish va almashtirish.** *Qidiriladigan* va *Almashtirish* niqoblar hosil qilgan butun nomga ishlaydi.

- *Regulyar ifoda* qidiruvni regulyar ifoda sifatida oladi; shunda almashtirishda guruh uchun `\1` ni ishlatish mumkin.
- *Registrni hisobga olish* bosh va kichik harflarni farqlaydi.
- *Faqat birinchi moslik* har bir nomda hamma moslikni emas, bittasini almashtiradi.

**Harf registri.** *Oʻzgarishsiz*, *kichik*, *KATTA*, *Soʻzlar Bosh Harf* yoki *Faqat birinchi*.

*Nomlarni tozalash* nomlarni uch bosqichdan oldin tuzatadi: UTF-8 boʻlmagan baytlar siz tanlagan *Kod sahifasi* da
oʻqiladi, boshqaruv belgilari `_` ga aylanadi, bir jilddagi faqat registri bilan farq qiluvchi nomlar raqamlanadi.

Nomi oʻzgarmay chiqadigan fayl oʻz holicha qoldiriladi. Fayllar oʻrtasida almashadigan nomlar, `a` dan `b` ga va `b`
dan `a` ga, toʻgʻri qayta nomlanadi.

### Tozalash kerak boʻlgan nomlar

*Fayl > Nom oʻzgartirish vositalari > Yomon nomlarni tanlash* paneldagi nomini *Nomlarni tozalash* oʻzgartiradigan
har bir faylni belgilaydi: yaroqli UTF-8 boʻlmagan nom, ajratilgan Unicode shaklida yozilgan nom, ichida boshqaruv
belgisi bor nom va boshqasidan faqat bosh harflari bilan farq qiladigan nomlar. Soʻng *Nomlarni tozalash* belgilangan
holda `Alt+A` ularning nomini oʻzgartiradi.

## Oʻchirish

`F8` yoki buyruq satri boʻsh boʻlganda `Del` tanlanganni soʻraganidan keyin oʻchiradi. `Shift+F8`, `Shift+Del` yoki
*Fayl > Yakka faylni oʻchirish* nima belgilanganidan qatʼi nazar kursor turgan faylni oʻchiradi.

![Faylni oʻchirish yoki oʻchirmaslikni soʻrayotgan Oʻchirish oynasi, Rekursiv oʻchirish parametri bilan](shots/erase.svg)

- *Rekursiv oʻchirish* jildlarni ichidagi hamma narsa bilan, har biri haqida soʻramasdan oʻchiradi.
- *Savatga koʻchirish* [Savat](drives.md#savat) ishlatilayotganda koʻrsatiladi. Belgisi olib tashlansa, fayllar
  butunlay oʻchiriladi.

*Rekursiv oʻchirish* boʻlmasa, boʻsh boʻlmagan jild haqida va yozish mumkin boʻlmagan fayllar haqida soʻraladi; har bir
savolga javob qolganlarining hammasiga ham berilishi mumkin. Umuman qaysi savollar berilishi sozlamalarning
[Tasdiqlar](settings.md#tasdiqlar) sahifasida belgilanadi.

Uzoq oʻchirishni nusxalash kabi fonga yuborish mumkin.

## Bekor qilish

`Ctrl+Z` yoki *Fayl > Fayl amalini bekor qilish* oxirgi fayl amalini, qayta bosilsa undan oldingisini, ellikta gacha
qaytaradi. U nima qilmoqchi ekanini aytadi va avval soʻraydi.

| Amal | Bekor qilish nima qiladi |
|---|---|
| Nusxalash, `F5` yoki qoʻyish | Nusxalash yaratganini olib tashlaydi, lekin faqat shundan keyin hech narsa oʻzgartirmagan fayllarni: diskda Savatga, boshqa joyda butunlay |
| Koʻchirish, `F6` yoki kesib qoʻyish | Fayllarni orqaga koʻchiradi |
| Nom oʻzgartirish, `F6`, `Alt+F6`, `Shift+F6` yoki `Alt+A` | Eski nomlarni qaytaradi |
| [Savat](drives.md#savat) ga oʻchirish | Fayllarni Savatdan tiklaydi |
| `F7` yaratgan yangi jild | Hali boʻsh boʻlsa, uni olib tashlaydi |

Nusxalash yoki koʻchirish almashtirgan fayl butunlay yoʻqoladi va savolda ulardan nechtasi boʻlgani aytiladi.
Butunlay oʻchirishni, atributlar va havolalarni qaytarib boʻlmaydi, arxivga yoki arxivdan nusxalash va koʻchirishni
ham. Amallar roʻyxati Navigator chiqquniga qadar saqlanadi va hamma fayl menejeri oynalari uchun umumiy. Buyruq
satrida matn boʻlganda `Ctrl+Z` buyruq satriga qoldiriladi.

## Fayl atributlari

`Alt+E` tanlanganning atributlarini oʻzgartiradi. Faqat oʻzgartirganingiz qoʻllanadi, shuning uchun boshqa jihatlari
bilan farq qiladigan fayllar oʻz farqlarini saqlab qoladi. *Rekursiv* oʻzgarishni jildlar ichidagi hamma narsaga ham
qoʻllaydi.

![Fayl atributlari oynasi, Rejim sahifasida: ruxsat bitlari, sakkizlik rejim, foydalanuvchi, guruh va sana](shots/file-attributes.svg)

- *Rejim* ruxsatlarni oʻz ichiga oladi: egasi, guruh va boshqalar uchun oʻqish, yozish va bajarish katakchalari, xuddi
  sakkizlik son kabi, shuningdek egasi va guruhi hamda sana va vaqt. Katakchalarda `R`, `W` va `X` butun qatorni
  belgilaydi.
- *ACL* rejimdan tashqari kirishni boshqarish yozuvlarini koʻrsatadi, ularni qoʻshadi, tahrirlaydi va oʻchiradi.
- *Xattr* kengaytirilgan atributlarni koʻrsatadi.
- *Bayroqlar* fayl tizimi bayroqlarini oʻz ichiga oladi, masalan oʻzgarmas va faqat qoʻshiladigan.

`?` koʻrsatgan maydon fayllarning shu joyda farq qilishini bildiradi; har bir fayl oʻz holicha qolishi uchun unga
tegmang.

### ACL yozuvlari

*ACL* sahifasidagi *Qoʻshish* va *Tahrir* bitta yozuvni ochadi. *Turi* u foydalanuvchini yoki guruhni nomlashini
aytadi, *Nom* qaysini tanlashni, *Ruxsatlar* esa *Oʻqish*, *Yozish* va *Bajarish*. *Standart, yangi fayllar meros oladi*
uni jildning standart yozuviga aylantiradi: jild ichida yaratilgan narsa uni meros qilib oladi.

### Kengaytirilgan atributlar

*Xattr* sahifasidagi *Qoʻshish* va *Tahrir* bitta atributni, uning *Nom* i va *Qiymat* ini ochadi. Qiymat matn, yoki `0x`
va undan keyin oʻn oltilik raqamlar, yoki `0s` va undan keyin base64 boʻladi. Qiymat atrofidagi tirnoqlar uni matn
sifatida saqlaydi.

## Havolalar

`Shift+F5` tanlangan fayllarga siz nomlagan jildda havolalar yaratadi.

![Havola yaratish oynasi: havola qayerga qoʻyiladi, simvolik yoki qattiq va Nisbiy havola parametri](shots/links.svg)

- *Simvolik havola* aslining yoʻlini saqlaydigan kichik fayl yaratadi. U jildga va boshqa diskka ham koʻrsata oladi.
- *Qattiq havola* faylga ikkinchi nom beradi. U faqat fayllar uchun va faqat bir fayl tizimida ishlaydi.
- *Nisbiy havola* yoʻlni havolaga nisbatan yozadi, shuning uchun havola va asl nusxani birga koʻchirish mumkin. U
  faqat simvolik havolalarga qoʻllanadi.

*Fayl > Havolalar* da yana koʻproq narsa bor: havola qayerga koʻrsatishini tahrirlash, havolalarni nisbiy yoki mutlaq
qilish, uzilgan havolalarni belgilash va qattiq havolali faylning har bir nomini koʻrsatish.

### Havolalar koʻrsatadigan joyni oʻzgartirish

*Fayl > Havolalar > Havola manzilini tahrirlash* tanlangan simvolik havolalarni oʻzgartiradi.

- Bitta havola tanlansa, satrda uning manzili tahrirlash uchun turadi. *Nisbiy havola* yangi manzilni havolaga nisbatan
  yozadi.
- Bir nechtasi tanlansa, *Qidiriladigan* va *Almashtirish* har bir manzilning bir xil qismini oʻzgartiradi, koʻchirilgan
  daraxt uchun aynan shu kerak.

*Nisbiy qilish* va *Mutlaq qilish* har bir tanlangan havolaning manzilini boshqacha yozib qayta yozadi, bunda xuddi
shu faylga yetib boriladi. *Uzilgan havolalarni tanlash* paneldagi hech qayerga koʻrsatmaydigan har bir havolani
belgilaydi: roʻyxatda belgisiz koʻrinishda `!` bilan belgilanganlar.

### Faylning har bir nomi

Qattiq havolali faylning bir nechta nomi boʻladi, ehtimol turli jildlarda. *Fayl > Havolalar > Qattiq havolalarni
koʻrsatish* kursor turgan faylning fayl tizimidagi har bir nomini topadi va [Faylni qidirish](panels.md#faylni-topish)
topganini roʻyxatlagani kabi panelda roʻyxatlaydi; `..` da `Enter` orqaga qaytaradi. Oʻqishga ruxsatingiz yoʻq
jildlar oʻtkazib yuboriladi, shuning uchun faylning nomlaridan kamrogʻi topilishi mumkin. Batafsil koʻrinishdagi
*Havolalar* ustuni faylning nechta nomi borligini koʻrsatadi.

## Boʻlish va birlashtirish

*Fayl > Boʻlish/birlashtirish* kursor turgan faylga ishlaydi, ikkisidan qaysi birini bajarishni esa faylning nomi
belgilaydi.

### Boʻlish

Har qanday oddiy fayl siz nomlagan jildda `NAME.001`, `NAME.002` va hokazo nomli qismlarga boʻlinadi.

![Faylni boʻlish oynasi: qismlar qayerga qoʻyiladi, qism oʻlchami va nazorat yigʻindisi fayli parametri](shots/split.svg)

- *Qism oʻlchami* har bir qismning oʻlchami: baytlar soni yoki son va undan keyin `K`, `M` yoki `G`, masalan `100M`
  yoki `1.44M`.
- *Nazorat yigʻindisi faylini yozish (.crc)* yana `NAME.crc` ni yozadi, unda faylning nomi, oʻlchami va nazorat
  yigʻindisi bor. Shu bilan birlashtirilgan faylni tekshirish mumkin.

Bir qismdan katta boʻlmagan fayl boʻlinmaydi. Bu qismlarni Total Commander, Double Commander va 7-Zip birlashtira oladi.

### Birlashtirish

Toʻplamning qismida (`NAME.001`) yoki `NAME.crc` faylida buyruq faylni siz nomlagan jildda qayta yigʻadi. U qismlarni
bittasi yetishmaguncha tartib bilan oʻqiydi. `.crc` fayli boʻlsa, natijani ham tekshiradi; nazorat yigʻindisi mos
kelmasa, fayl saqlanadi va sizga aytiladi.

## UU kodlash va dekodlash

UU kodlash har qanday faylni faqat matn ruxsat etilgan joyga yuborish mumkin boʻlgan oddiy matnga aylantiradi.

### Kodlash

`Ctrl+F7` kursor turgan faylni `NAME.uue` ga kodlaydi. Katta fayl qismlarga boʻlib yoziladi, har bir qism bitta fayl.

![UU kodlash oynasi: yoziladigan fayl, prefikslar, nazorat darajasi, qismdagi satrlar va satr oxirlari](shots/uu-encode.svg)

- *Prefikslar* maʼlumotlardan oldin satrlar qoʻshadi: faylning sanasi va vaqti, ishlatilgan belgilar jadvali va
  statistika.
- *Nazorat darajasi* nazorat yigʻindilarini qoʻshadi, shunda dekodlashda shikast topiladi: yoʻq, butun fayl, har bir
  qism, har bir satr yoki 64 bitli.
- *Qismdagi satrlar* bir qismga qancha maʼlumot satri tushishini bildiradi.
- *Manzil fayl formati* satrlar qanday tugashini tanlaydi: DOS dagidek yoki UNIX dagidek.

### Dekodlash

`Ctrl+F8` kursor turgan faylni siz nomlagan jildga dekodlaydi. Bitta fayl bir nechta kodlangan fayl va ularning
qismlarini istalgan tartibda oʻz ichiga olishi mumkin.

- *Mavjud fayllarni tekshirish* allaqachon bor faylni almashtirishdan oldin soʻraydi.
- *Xato xabarlarini koʻrsatish* maʼlumotlarda topilgan har bir xatoni koʻrsatadi.
- *Buzilgan fayllarni saqlash* maʼlumotlari shikastlangan boʻlsa ham faylni yozadi.

## Nazorat yigʻindilari

Nazorat yigʻindilari roʻyxati har bir fayl uchun dayjestni saqlaydi, shunda fayllarni keyinroq shikast yoki
oʻzgarish uchun tekshirish mumkin.

![Nazorat yigʻindilarini hisoblash oynasi: beshta algoritm, bitta roʻyxat yoki har bir fayl uchun roʻyxat va roʻyxat nomi](shots/checksums.svg)

*Fayl > Kodlash > Nazorat yigʻindilari > Hisoblash* belgilangan fayllarni va belgilangan jild ichidagi hamma narsani
xeshlaydi.

- *Algoritm* — *MD5*, *SHA-1*, *SHA-256*, *SHA-512* yoki *BLAKE2b*.
- *Hammasiga bitta roʻyxat* *Roʻyxat fayli* satrida nomlangan bitta roʻyxat yozadi. *Har faylga oʻz roʻyxati* har bir
  fayl yoniga roʻyxat yozadi.

*Tekshirish* belgilangan roʻyxatlarni yoki kursor turgan roʻyxatni oʻqiydi, ular nomlagan fayllarni qayta xeshlaydi va
nechtasi mos kelganini xabar qiladi. Mos kelmagan yoki yetishmayotgan fayllar *Muammolar* ostida koʻrsatiladi.

Roʻyxatlar `md5sum`, `sha256sum` va ularning qarindoshlari yozadigan va tekshiradigan roʻyxatlar, shuning uchun har ikki
tomon bir-birinikini tekshira oladi. Roʻyxat algoritmi uning nomidan bilinadi, masalan `.sha256sum`, `.sha256` yoki
`SHA256SUMS`, aks holda dayjestlarining uzunligidan.

## Shifrlash

*Fayl > Kodlash > Shifrlash* fayllarni GnuPG (`gpg`) yoki `age` bilan shifrlaydi va shifrini ochadi. Oʻrnatilmagan
dastur xira koʻrsatiladi.

![Fayllarni shifrlash oynasi: dastur, parol iborasi yoki oluvchilar kalitlari va ikkita parametr](shots/encryption.svg)

*Shifrlash* belgilangan fayllarga va belgilangan jild ichidagi hamma narsaga ishlaydi. Har bir fayl oʻz yoniga
`NAME.gpg` yoki `NAME.age` sifatida yoziladi.

- *Dastur* — *GnuPG (gpg)* yoki *age*.
- *Kimga shifrlash*: ikki marta yoziladigan *Parol iborasi* ga yoki *Oluvchilar kalitlari* ga. Oluvchilar boʻshliq bilan
  ajratiladi: gpg uchun kalit ID lari yoki barmoq izlari, age uchun kalitlar yoki kalit fayllari. *Kalitlar...* gpg
  kalitlaridan tanlaydi.
- *ASCII zirh* shifrlangan fayllarni matn sifatida yozadi; gpg ularni `NAME.asc` deb nomlaydi.
- *Asl nusxalarni oʻchirish* shifrlangan nusxasi yozilgach har bir faylni olib tashlaydi.

*Shifrni ochish* belgilangan shifrlangan fayllarga yoki kursor turgan faylga ishlaydi va har birini oʻz yoniga
tugallanishi olib tashlangan nom bilan qayta yozadi. Parol iborasi faqat fayl talab qilganda soʻraladi va hammasi
uchun bir marta.

## Matnni oʻgirish

*Fayl > Kodlash > Matnni oʻgirish* belgilangan matn fayllarini yoki kursor turgan faylni boshqa kodlashda yoki boshqa
satr oxirlari bilan qayta yozadi. Har bir fayl joyida oʻzgartiriladi.

![Matn fayllarini oʻgirish oynasi: yoziladigan kodlash, boshqa fayllarni qanday oʻqish va satr oxirlari](shots/convert-text.svg)

- *Kodlash* fayllar yoziladigan kodlash.
- *UTF-8 boʻlmasa* UTF-8 boʻlmagan va bayt tartibi belgisi yoʻq fayl uchun taxmin qilinadigan kodlash. Hech biri
  tanlanmasa, bunday fayl oʻz holicha qoldiriladi.
- *Satr oxirlari*: *Har satrnikini saqlash*, *LF (Unix)*, *CRLF (DOS, Windows)* yoki *CR (klassik Mac)*.
- *Fayl vaqtlarini saqlash* har bir qayta yozilgan faylga uning avvalgi vaqtini beradi.

Ikkilik koʻrinadigan fayl, matnini tanlangan kodlash yoza olmaydigan fayl va juda katta fayl oʻz holicha qoldiriladi
va sababi aytiladi. Oʻzgarmay chiqadigan fayl yozilmaydi.

## Bunda ochish

*Fayl > Bunda ochish* kursor turgan faylni ish stoli ilovalaridan birida ochadi, uning turini qayta ishlaydiganlar
roʻyxatidan tanlanadi, odatdagisi birinchi.

- *Boshqa ilovalar* oʻrnatilgan har bir boshqa ilovani koʻrsatadi.
- *Standart qilish* shu tur bundan keyin qaysi ilovada ochilishini tanlaydi va hech narsa ochmaydi.
- *Buyruq...* oʻzingizning buyruq satringizni soʻraydi. Undagi `!.!` faylni bildiradi; usiz fayl nomi oxiriga
  qoʻyiladi. Buyruq konsolda ishlaydi va har bir kengaytma ishlatilgan buyruqlar tarixini saqlaydi.

Buning uchun ish stolining `gio` yoki KDE vositalari kerak; sozlamalarning [Aloqa](settings.md#aloqa)
sahifasidagi *Ish stoli bilan integratsiya* ga qarang. Serverdagi fayl avval olib kelinadi. Ilova oʻzgartirganlari
qaytarib yuborilmaydi; *Buyruq...* oʻzgartirganlari buyruq tugagach yuboriladi.

`extensions.ini` dagi hech bir yozuv qabul qilmaydigan faylda `Enter` ham uni ish stoli ilovasida ochadi, buning
uchun [Fayl panellari](settings.md#fayl-panellari) sahifasida *Boshqa fayllar ish stoliga* belgilangan boʻlishi kerak.

## Chop etish

`Ctrl+F9` yoki *Fayl > Chop* tanlangan fayllarni soʻraganidan keyin chop etadi. Ular tizim printeriga `lp` orqali, u
boʻlmasa `lpr` orqali yuboriladi, ular `$PRINTER` da yoki standart printerda chop etadi. Jildlar oʻtkazib yuboriladi
va har bir fayl printerga ketgach belgisi olinadi. Muharrir oʻz matnini `F8` bilan chop etadi.
