# Muharrir

`F4` kursor ostidagi faylni muharrirda ochadi. Har bir buyruq *Muharrir* menyusida ham bor, u muharrir ochiq paytda menyu satrida turadi.

![Python faylidagi muharrir: matn ranglangan, pastki ramkada satr, ustun, satr oxiri va kodlash](shots/editor.svg)

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| `F2` | Saqlash |
| `Shift+F2` | Boshqa nom bilan saqlash |
| `Ctrl+F4` | Muharrirni yopish; matn oʻzgargan boʻlsa, avval soʻraydi |
| `Alt+Backspace` | Bekor qilish |
| `Alt+Shift+Backspace` | Qaytarish |
| `Ctrl+Y` | Satrni oʻchirish |
| `Ctrl+Backspace` | Chapdagi soʻzni oʻchirish |
| `Ctrl+N` | Satr qoʻshish |
| `F7`, `Ctrl+F7` | [Topish va almashtirish](#topish-va-almashtirish) |
| `Alt+G` | [Satrga oʻtish](#satrga-oʻtish) |
| `Alt+PgUp` | Avval tahrirlangan fayllar roʻyxati |

## Faylni ochish

| Tugma yoki menyu bandi | Nimani ochadi |
|---|---|
| `F4` | Kursor ostidagi faylni |
| `Alt+F4`, `Ctrl+K`, *Fayl > Tahrir > Muqobil tahrirlash* | Kursor ostidagi faylni boshqa muharrirda: pastga qarang |
| `Shift+F4`, *Fayl > Tahrir > Yangi faylni tahrirlash* | Siz [fayl qutisida](dialogs.md#fayl-tanlash) nomlagan faylni. Hali yoʻq nom saqlaganingizda yaratiladi |
| *Fayl > Tahrir > Ochish...* | Fayl qutisida tanlagan faylingizni, fayl menejerisiz. Hali yoʻq nom saqlaganingizda yaratiladi |
| `Alt+PgUp` | Avval tahrirlangan fayllar roʻyxatidagi faylni |

`F4` Navigator muharririni ishlatadi, *Muqobil tahrirlash* esa boshqa dasturni: `editors.ini` fayl uchun nomlagan dasturni ([fayl assotsiatsiyalari](user-menu.md#fayl-bogʻlanishlari)), aks holda terminalda oʻrnatilgan, `vim` yoki `nano` kabi muharrirlar roʻyxatini, tanlaganingiz esa oʻz oynasida ishlaydi. Sozlamalarning [Tizim](settings.md#tizim) sahifasida *Ichki muharrir* belgisi olib tashlansa, ikki tugma oʻrin almashadi: `F4` `editors.ini` dagi dasturni, u boʻlmasa `$EDITOR` ni ishga tushiradi, *Muqobil tahrirlash* esa Navigator muharririni ishlatadi. `Ctrl+K` shuning uchun bor: koʻp oyna menejerlari `Alt+F4` da terminalni yopadi.

Jildda `F4` uning [fayl atributlarini](file-operations.md#fayl-atributlari) ochadi.

Avval tahrirlangan fayl siz qoldirgan joyda ochiladi.

## Bloklar va almashinuv buferi

Blokni belgilash uchun kursorni siljitayotganda `Shift` ni bosib turing yoki sichqoncha bilan torting.

| Tugma | Nima qiladi |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Blokdan nusxa olish |
| `Shift+Del`, `Ctrl+X` | Blokni qirqib olish |
| `Shift+Ins`, `Ctrl+V` | Qoʻyish |
| `Ctrl+Del` | Blokni oʻchirish |
| `Alt+Shift+I`, `Alt+Shift+O` | Blokni surish va qaytarish |
| `Alt+Shift+U`, `Alt+Shift+L` | Blokni bosh harflarga, kichik harflarga oʻtkazish |
| `Alt+T` | Blok satrlarini saralash |
| `Alt+H` | Blokni yashirish yoki koʻrsatish |

Nusxa olish va qoʻyish tugmalaridan qaysilari qaysi terminalda ishlashini [Nusxa olish va qoʻyish](clipboard.md) tushuntiradi.

*Parametrlar* kichik menyusi shu oynaning xatti-harakatini, masalan avtomatik surish, satr raqamlari va sintaksisni ranglashni oʻzgartiradi. Yangi muharrir nima bilan boshlanishi sozlamalarning [Muharrir/Koʻruvchi](settings.md#muharrirkoʻruvchi) sahifasida belgilanadi.

## Topish va almashtirish

`F7` matnni topadi, `Ctrl+F7` uni almashtiradi. `Shift+F7` oxirgi qidiruvni, almashtirish bilan birga, takrorlaydi.

Quti nimani qidirayotganingiz haqidagi taxmin bilan ochiladi: belgilangan matn bir satrda boʻlsa, shu, aks holda kursor ostidagi soʻz.

![Muharrirning Almashtirish qutisi: topiladigan matn, yangi matn, parametrlar, yoʻnalish, qamrov va boshlanish](shots/editor-replace.svg)

- *Qidiruv matni* — qidiriladigan matn. Satrda `Down` avvalgi qidiruvlar tarixini ochadi.
- *Yangi matn*, almashtirishda, uning oʻrniga qoʻyiladigan matn.

### Parametrlar

- *Registrni hisobga olish* bosh va kichik harflarni farqlaydi.
- *Faqat butun soʻzlar* uzunroq soʻzning qismi boʻlgan moslikni oʻtkazib yuboradi.
- *Almashtirishda soʻrash* har almashtirishdan oldin soʻraydi: *Ha*, *Yoʻq*, shu va keyingi hammasi uchun *Hammasi* yoki *Bekor*.

### Qayerdan qidirish

- *Yoʻnalish*: matn oxiriga qarab *Oldinga* yoki boshiga qarab *Orqaga*.
- *Qamrov*: *Global* butun matnni qidiradi, *Tanlangan matn* faqat belgilangan blokni.
- *Boshlanish*: *Butun qamrov* qamrovning boshidan, *Kursordan* kursordan boshlaydi.

### Almashtirish

*OK* birinchi moslikni almashtiradi. *Hammasini* har birini almashtiradi va nechtasi almashtirilganini aytadi. Har bir almashtirishni alohida bekor qilish mumkin.

### Qidiruv paneli

`Ctrl+F` va `Ctrl+R` quti oʻrniga muharrir oynasi ichida panel ochadi. U siz terayotganda topadi, ekrandagi har bir moslikni yoritadi va muntazam ifoda bilan qidira oladi.

## Satrga oʻtish

![Satrga oʻtish qutisi, satrida oxirgi terilgan 120 raqami bilan](shots/go-to-line.svg)

`Alt+G` satr raqamini soʻraydi va kursorni shu satrga qoʻyadi. Satrlar 1 dan sanaladi. Quti oxirgi terilgan raqam bilan ochiladi.

## Chetlar

![Chetlarni formatlash qutisi: chap chet 0, oʻng chet 72 va xatboshi surilishi 4](shots/margins.svg)

*Muharrir > Xatboshi > Chetlar* xatboshini formatlash ishlaydigan uch raqamni belgilaydi. Ular faqat shu muharrir oynasi uchun amal qiladi; boshlangʻich qiymatlar muharrir sozlamasidan olinadi.

- *Chap chet* — har satr boshlanadigan ustun.
- *Oʻng chet* — satr yetib borishi mumkin boʻlgan oxirgi ustun.
- *Xatboshi* — xatboshining birinchi satri boshlanadigan ustun.

Xatboshini formatlash uchun uni blok qilib belgilang va tekislash uchun `Alt+J`, chap chetga tekislash uchun `Alt+L`, oʻng chetga uchun `Alt+R` yoki markazlash uchun `Alt+C` ni bosing. Butun blok bitta xatboshi sifatida koʻriladi.

## Sintaksisni ranglash

Muharrir va koʻruvchi dastur, veb-sahifa, konfiguratsiya fayli va koʻplab boshqalarning matnini har bir qism nima ekaniga qarab ranglaydi. Fayl qaysi rangni olishi `highlight.ini` da uning nomiga qarab, taniqli kengaytmasi yoʻq skript uchun esa birinchi satriga, masalan `#!/bin/sh` ga qarab belgilanadi: *Parametrlar > Ajratish faylini tahrirlash* shu faylni muharrirda ochadi.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Har bir boʻlim — [fayl niqobi](panels.md#fayl-niqoblari). Faylga mos keladigan va `lexer` nomlagan birinchi boʻlim tilni tanlaydi; hech bir boʻlim olmagan faylni Pygments oʻzi taxmin qiladi.
- `lexer` tilni Pygments nomlagandek nomlaydi (`python3 -m pygments -L lexers` ularni sanab beradi). `none` hech narsani ranglamaydi; `auto` Pygments'ga nomi va mazmuniga qarab taxmin qilishga imkon beradi.
- Boʻlim shu fayllar uchun muharrir parametrlarini ham belgilashi mumkin, ular `navigator.ini` ning `[editor]` boʻlimidagi nomlar bilan: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`, `line_ending` va boshqalar. Har biri uni belgilagan birinchi mos boʻlimdan olinadi. Faylning oʻz izohlari hammasini sanab beradi. Avval tahrirlangan fayl qoldirilgan parametrlarini saqlaydi.

Bitta oyna uchun *Muharrir > Fayl turi* (`Ctrl+Shift+H`) boshqa tilni tanlaydi, *Muharrir > Parametrlar > Sintaksisni ranglash* esa ranglashni oʻchiradi va yoqadi. Ranglar — mavzuniki.
