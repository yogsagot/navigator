# Yordamchi dasturlar

## Muhitni tahrirlash

*Yordamchi dasturlar > Muhitni tahrirlash* Navigator'dan ishga tushirilgan dasturlarga beriladigan muhit
oʻzgaruvchilarini koʻrsatadi va ularni oʻzgartirishga imkon beradi.

![Muhit oʻzgaruvchilari muharriri: roʻyxatdagi oʻzgaruvchilar va kursor turgan oʻzgaruvchining qiymati](shots/environment.svg)

- *Oʻzgaruvchi* nomlarni roʻyxatlaydi. Kursor turgan oʻzgaruvchining qiymati *Qiymat* satrida, uni shu yerda
  tahrirlash mumkin.
- *Nomlash* oʻzgaruvchiga boshqa nom beradi.
- *Qoʻshish* yangi oʻzgaruvchi qoʻshadi.
- *Oʻchirish* kursor turgan oʻzgaruvchini olib tashlaydi.
- *OK* oʻzgarishlarni saqlaydi; *Bekor* hammasini bekor qiladi.

Oʻzgarishlar shundan keyin Navigator ishga tushiradigan dasturlarga taʼsir qiladi: tashqi koʻruvchi va muharrir,
foydalanuvchi menyusi buyruqlari va konsoldagi shell. Ular Navigator'dan chiqquningizcha saqlanadi.

## Tizim maʼlumoti

*Yordamchi dasturlar > Tizim maʼlumoti* mashina nima ekanini koʻrsatadi: *Ona plata* va protsessor, *Disklar*,
*Xotira*, hamda *Boshqa* ostida tizim, uning yadrosi, kompyuter nomi va qancha vaqtdan beri ishlayotgani.

![Tizim maʼlumoti oynasi: ona plata, disklar, xotira va tizim](shots/system-information.svg)

## Taqvim

*Yordamchi dasturlar > Taqvim* bir oyni koʻrsatadi, bugungi kun belgilangan. Haftalar ostida kursor turgan kun
[Mamlakat](settings.md#mamlakat) sozlamalaridagi sana formatida yoziladi.

![2026-yil yanvari koʻrsatilgan Taqvim oynasi](shots/calendar.svg)

| Tugma | Nima qiladi |
|---|---|
| Strelkalar | Kundan kunga siljish |
| `PgUp`, `PgDn` | Oldingi va keyingi oy |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Oldingi va keyingi yil |
| `M`, `Y` | Oyni yoki yilni roʻyxatdan tanlash |
| `T` | Bugunga oʻtish; shuningdek *Bugungi sanaga oʻtish* tugmasi |
| `C` | Boshqa taqvim va Grigorian taqvim orasida almashish |
| `Esc` | Taqvimni yopish |

*Taqvim* menyusida xuddi shu buyruqlar va yana ikkitasi bor. *Taqvim tizimi* oyni boshqa taqvimda, masalan ibroniy,
islom yoki fors taqvimida koʻrsatadi. *Taqvim koʻrinishi* Grigorian oy yonida uning nimasi koʻrsatilishini belgilaydi:
faqat uning oyi, Grigorian oy ostida unda yozilgan kun, uning oyi va ostida yozilgan Grigorian kun, yoki ikkala oy yonma-yon.

## Belgilar jadvali

`Ctrl+B` yoki *Yordamchi dasturlar > Belgilar jadvali* belgini topadi va kursor turgan joyga yozadi.

![Belgilar jadvali oynasi: chapda bloklar, Basic Latin belgilari, tanlangan belgining nomi va kodlari](shots/character-table.svg)

- *Qidirish* belgilarni nomi boʻyicha topadi, masalan `arrow` yoki `euro`.
- Chapdagi roʻyxat belgilar guruhini tanlaydi, uning ostidagi satr guruhlarni nomi boʻyicha toraytiradi.
- Oʻngdagi katakchalar guruhni koʻrsatadi. Kursor turgan belgi pastda tasvirlanadi.
- *Qoʻyish* belgini yozadi, *Nusxa* uni almashinuv buferiga qoʻyadi.

Oddiy ASCII belgilarga sozlangan terminalda jadval DOS Navigator'ning *ASCII Chart* jadvali boʻladi: 256 ta belgi,
kursor turgan belgining kodi oʻnlik va hex koʻrinishda.

## SmartPad

`Alt+Q` yoki `≡` menyusidagi *SmartPad* seansdan seansga saqlanadigan bloknotni ochadi. U har safar ochilganda oxiriga
sana va vaqt bilan satr qoʻshadi va kursorni uning ostiga qoʻyadi, shunda bloknot jurnal kabi oʻqiladi.
Bu [muharrir](editor.md) oynasi, yopganingizda oʻzi saqlanadi.

## Tizim menyusi

Menyu satrining chap chetidagi `≡` menyusida butun Navigator'ga tegishli narsalar bor.

| Band | Nima qiladi |
|---|---|
| *Dastur haqida* | Versiya, litsenziya va muallifni koʻrsatadi |
| *Buyruqlar palitrasi* | Istalgan [buyruq](windows.md#buyruqlar-palitrasi)ni bir necha harfi bilan topadi |
| *Ekranni yangilash* | Butun ekranni boshqa dastur qoldirgan narsa ustidan qayta chizadi |
| *Ekran dam olishi* | Ekran saqlagichni hozir ishga tushiradi |
| *Ekran tutqichi*, `Shift+Alt+Ins` | Ekranning toʻrtburchagini almashinuv buferiga nusxalaydi |
| *Foydalanuvchi ekrani*, `Alt+F5` | [Konsol](console.md#konsol)ni tugma bosilguncha koʻrsatadi |
| *Chiqish oynasi*, `Ctrl+O` | Konsolda yozish uchun oynalarni olib qoʻyadi va qaytaradi |
| *SmartPad*, `Alt+Q` | [Bloknot](#smartpad)ni ochadi |
| *Savat yoq/oʻchir* | Oʻchirish uchun fayllar tashlanadigan savatni koʻrsatadi yoki yashiradi |
| *Oʻyin*, `Alt+F9` | [Oʻyin](game.md)ni ochadi |

`Alt+X` Navigator'dan chiqadi. U avval soʻraydi; savoldagi *Boshqa soʻramaslik* yoki [Tasdiqlar](settings.md#tasdiqlar)
sahifasidagi *Chiqishni tasdiqlash* savolni oʻchiradi.
