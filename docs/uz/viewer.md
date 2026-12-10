# Koʻruvchi

`F3` kursor turgan faylni oʻzgartirmasdan koʻrsatadi. Fayl qanchalik katta boʻlmasin, u darhol ochiladi.

![Python faylidagi koʻruvchi: matni rangli, fayldagi oʻrin esa pastki ramkada](shots/viewer.svg)

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Aylantirish |
| `F2` | Uzun satrlarni koʻchirish yoki koʻchirmaslik |
| `F4` | Matn, hex va dump rejimlari orasida almashish |
| `F5` | Manzilga oʻtish |
| `F6` | Belgilar filtrini oʻzgartirish |
| `F7` | Qidirish; `Shift+F7` yana qidiradi, `Ctrl+F7` orqaga qidiradi |
| `Shift+F3` | Markdown, HTML yoki shunga oʻxshash faylni tayyor sahifa koʻrinishida yoki manba sifatida koʻrsatish |
| `Shift+F4` | Faylni tahrirlash |
| `Shift+F5` | Faylni boshqa nom bilan saqlash |
| `Shift+F6` | Matn oʻqiladigan kodlashni tanlash |
| `Ctrl+T` | Oʻsib borayotgan faylning oxirini kuzatish |
| `Ctrl+G` | Faqat matnga mos keladigan satrlarni koʻrsatish |
| `Alt+PgDn` | Ilgari koʻrilgan fayllar roʻyxati |
| `Esc`, `F3` | Koʻruvchini yopish |

![Xuddi shu fayl hex rejimida: siljish, baytlar va ularga mos belgilar](shots/viewer-hex.svg)

Xuddi shu buyruqlar *Koʻrish* menyusida ham bor; u koʻruvchi ochiq turganda menyu satrida paydo boʻladi.

Hex rejimida baytlarni oʻzgartirish mumkin: ularning ustiga hex raqamlarni yozing yoki `Tab` ni bosib, belgilarni yozing.
`Shift+F2` oʻzgarishlarni faylga yozadi.

## Faylni ochish

| Tugma yoki menyu bandi | Nima qiladi |
|---|---|
| `F3`, *Fayl > Koʻrish > Bor holicha* | Kursor turgan faylni, quyida aytilganidek, turiga eng mos usulda koʻrsatadi |
| `Alt+F3`, *Fayl > Koʻrish > Muqobil koʻruvchi* | Uni Navigator koʻruvchisida koʻrsatadi: hech qachon jadval, arxiv sifatida yoki `viewers.ini` dasturi bilan emas |
| *Fayl > Koʻrish > Matn sifatida*, *Hex sifatida* | Koʻruvchini matn yoki hex rejimida ochadi |
| *Fayl > Koʻrish > Maʼlumotlar bazasi sifatida* | dBase yoki SQLite faylini nomidan qatʼi nazar [jadval](#jadvallar) sifatida ochadi |
| *Fayl > Koʻrish > Elektron jadval sifatida* | CSV yoki TSV faylini jadval sifatida ochadi |
| *Fayl > Koʻrish > Ochish...* | Siz [fayl oynasida](dialogs.md#fayl-tanlash) tanlagan faylni koʻrsatadi, fayl menejeri kerak emas |
| `Alt+PgDn` | Ilgari koʻrilgan fayllar roʻyxatidan faylni koʻrsatadi |

`F3` dBase, SQLite yoki CSV faylini jadval sifatida ochadi va `Enter` kabi arxiv ichiga kiradi. Aks holda, agar
`viewers.ini` fayl uchun dastur koʻrsatgan boʻlsa, uni shu dastur koʻrsatadi ([fayl bogʻlanishlari](user-menu.md#fayl-bogʻlanishlari));
boʻlmasa Navigator koʻruvchisi koʻrsatadi. Sozlamalarning [Tizim](settings.md#tizim) sahifasida *Ichki koʻruvchi*
belgisi olib tashlansa, `F3` `viewers.ini` dasturini, u boʻlmasa `$PAGER` ni ishga tushiradi.

Jildda `F3` bosilsa, uning ichidagi hamma narsaning hajmi hisoblanadi.

## Alohida koʻrsatiladigan narsalar

Baʼzi fayllar matn sifatida emas, boshqacha koʻrsatiladi. `Shift+F3` yoki *Koʻrish > Markup koʻrinishi* shu koʻrinish
bilan faylning oʻz matni orasida almashtiradi; pastki ramkadagi `{Markdown}` kabi belgi matn koʻrinib turganda
chizib tashlanadi, unga bosish ham almashtiradi.

![Sahifa sifatida koʻrsatilgan Markdown fayli: tagiga chizilgan sarlavha, xatboshi, nuqtali roʻyxat, jadval va pastki ramkada {Markdown}](shots/markup-view.svg)

- **Markdown va HTML** sahifa sifatida koʻrsatiladi: sarlavhalar, roʻyxatlar, jadvallar, sitatalar
  va kod bloklari joylashtiriladi, xatboshilar oyna kengligiga moslanadi. Terminalingiz sahifadagi havolani ochishi mumkin.
  `F7` bilan qidirish faylning oʻz matnidan qidiradi va oʻrinni sahifada koʻrsatadi.
- *documents* [plagini](plugins.md) bilan **reStructuredText, EPUB, Word va OpenDocument fayllari** ham sahifa sifatida
  koʻrsatiladi, **PDF** esa sahifa-sahifa matn sifatida: undagi rasmlar tashlab ketiladi, `F7` esa PDF matnini topa olmaydi,
  chunki u fayl ichida siqilgan.
- **ANSI grafikasi** (`.ans`) DOS ekrani yoki BBS uni qanday chizgan boʻlsa, xuddi shunday oʻz ranglarida chiziladi:
  437-kod sahifasining bloklari va chiziqlari, oʻn oltita VGA rangi va kursor harakatlari bilan. `Shift+F3` buning
  oʻrniga uning escape kodlarini koʻrsatadi.
- **Rasm** rasm chizishga qodir terminalda rasm sifatida chiziladi, kitty grafika protokoli yoki sixel orqali.
  Rasmlarning koʻpchiligi uchun Pillow Python paketi kerak (`pip install navigator-fm[images]`);
  usiz faqat kitty'dagi PNG chiziladi. Boshqa joyda rasmning baytlari koʻrsatiladi. Terminalning imkoniyatini soʻrash
  muvaffaqiyatsiz boʻlsa, `--graphics` uni [buyruq satrida](command-line.md#ranglar-va-belgilar) koʻrsatadi.
- **JSON, YAML, TOML, XML va property list** matn sifatida ochiladi, `Shift+F3` esa ularni [maʼlumotlar
  daraxti](#maʼlumotlar-daraxti) sifatida koʻrsatadi.
- **dBase, SQLite va CSV fayllar** yozuvlar [jadvali](#jadvallar) sifatida alohida oynada ochiladi.

4 MB dan katta fayl, 64 MB dan katta rasm matn sifatida koʻrsatiladi. Qaysi turlar alohida koʻrsatilishini va
qaysi fayl niqoblari bilan [Koʻruvchi turlari](settings.md#koʻruvchi-turlari) sozlamalari aytadi.

## Tezkor koʻrish

`Ctrl+Q` kursor turgan faylni ikkinchi panel oʻrnida koʻrsatadi va kursor siljiganda unga ergashadi. `Tab` klaviaturani
koʻruvchiga oʻtkazadi, shunda koʻruvchining tugmalari ishlaydi.

![Oʻng panel oʻrnidagi tezkor koʻrish: chap panel kursori turgan LICENSE faylining matni](shots/quick-view.svg)

## Qidirish

`F7` faylni qidiradi. `Shift+F7` yana qidiradi, `Ctrl+F7` orqaga qidiradi.

![Koʻruvchining Qidirish oynasi: matn, xuddi shu matnning hex baytlari, parametrlar va yoʻnalish](shots/viewer-find.svg)

- *Qidiriladigan* — izlanayotgan matn. *Hex* — xuddi shu qidiruv hex raqamli baytlar bilan yozilgani; qaysi biri
  izlayotganingizga mos kelsa, shu satrga yozing.
- *Registrni hisobga olish* bosh va kichik harflarni farqlaydi.
- *Butun soʻzlar* matn uzunroq soʻzning qismi boʻlgan joylarni oʻtkazib yuboradi.
- *Yoʻnalish*: *Oldinga* fayl oxiriga qarab, *Orqaga* fayl boshiga qarab.

Katta faylni qidirish borishini koʻrsatadi, *Toʻxtat*, `Esc` yoki `Enter` uni tugatadi.

## Manzilga oʻtish

Hex rejimida `F5` *Manzil*, yaʼni fayldagi hex yozilgan oʻrinni soʻraydi va faylni shu joydan koʻrsatadi.

## Satrlarni filtrlash

`Ctrl+G` yoki *Koʻrish > Satrlarni filtrlash* faqat matn bor satrlarni koʻrsatadi.

![Satrlarni filtrlash oynasi: error matni hamda Regulyar ifoda, Registrni hisobga olish va Teskari parametrlari](shots/filter-lines.svg)

- *Regulyar ifoda* matnni regulyar ifoda sifatida qabul qiladi.
- *Registrni hisobga olish* bosh va kichik harflarni farqlaydi.
- *Teskari (mos kelmaydigan satrlar)* matn boʻlmagan satrlarni koʻrsatadi.

## Maʼlumotlar daraxti

JSON, YAML, TOML, XML yoki property-list faylida `Shift+F3` uning maʼlumotlarini daraxt sifatida koʻrsatadi, yana
`Shift+F3` matnga qaytaradi. Pastdagi satr kursor turgan tugunning yoʻli.

![JSON faylining maʼlumotlar daraxti: kalitlari va qiymatlari, panels va servers shoxlari ochiq, pastda kursor turgan tugun yoʻli .panels](shots/data-tree.svg)

| Tugma | Nima qiladi |
|---|---|
| `F7` | Kalit va qiymatlarni qidirish; `Shift+F7` yana qidiradi |
| `Ctrl+S` | Kalitni yozib borganingizda topish |
| `Ctrl+Ins` | Tugun yoʻlini almashinuv buferiga nusxalash |
| `Ctrl+Shift+C` | Tugun qiymatini almashinuv buferiga nusxalash |
| `Shift+F4` | Faylni tahrirlash |
| `Esc` | Oynani yopish |

*Maʼlumotlar* menyusida xuddi shu buyruqlar va *Hammasini ochish* bor.

## Jadvalda qidirish

Jadvalda `F7` yozuvlardan matnni qidiradi. `Shift+F7` qidiruvni takrorlaydi.

- *Qidiruv matni* — izlanayotgan matn.
- *Registrni hisobga olish* bosh va kichik harflarni farqlaydi.
- *Qamrov*: *Kursor maydonida* faqat kursor turgan ustundan, *Barcha maydonlar* hamma ustunlardan qidiradi.
- *Yoʻnalish*: *Oldinga* kursordan oxirgi yozuvga qarab, *Orqaga* birinchi yozuvga qarab, yoki *Butun qamrov*
  birinchi yozuvdan boshlab.

## Jadvallar

dBase, SQLite yoki CSV fayli yozuvlar jadvali sifatida ochiladi.

![Jadval sifatidagi CSV fayli: besh ustunli sarlavha qatori va sakkizta yozuv, pastki ramkada 1/8](shots/table-view.svg)

- `F2` jadval tuzilishini koʻrsatadi: maydonlari va ularning turlari.
- Memo maydonida `F3` memo matnini oynada koʻrsatadi, unda koʻruvchining tugmalari ishlaydi.
- SQLite faylida `F6` soʻrov soʻraydi. Faqat oʻqiydigan soʻrov bajariladi; fayl hech qachon oʻzgartirilmaydi.
- CSV yoki TSV faylida `Shift+F6` uning kataklarga qanday boʻlinishini belgilaydi: *Ajratkich* (*Vergul*,
  *Nuqtali vergul*, *Tab*, *Payp* yoki yoniga belgi yoziladigan *Boshqa*), *Birinchi satr sarlavha* ekanligi va
  *Kodlash*.
