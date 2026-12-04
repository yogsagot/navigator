# Kalkulyator

`Ctrl+F6` yoki *Yordamchi dasturlar > Kalkulyator* kalkulyatorni ochadi. Ifodani satrga yozasiz, uning qiymati
yozish bilan hisoblanib turadi. `Enter` uni baholaydi: ifoda satr tarixiga tushadi, qiymat esa belgilangan
holda qoladi, shuning uchun raqam yangi hisobni boshlaydi, amal belgisi esa qiymatdan davom ettiradi.

![Kalkulyatorning Oddiy koʻrinishi: satrda ifoda va uning ostida qiymat](shots/calculator.svg)

## Toʻrt koʻrinish

Kalkulyatorning toʻrt koʻrinishi bor; ular tepadagi chiziqdan, *Kalkulyator* menyusidan yoki keyingisiga
oʻtish uchun `Ctrl+F6` ni yana bosib tanlanadi. U oxirgi ishlatgan koʻrinishingizni eslab qoladi.

- *Oddiy* — choʻntak kalkulyatori: raqamlar va toʻrt amal.
- *Klassik* qiymatni bir vaqtda beshta shaklda koʻrsatadi: oʻnlik, oltilik, ikkilik, sakkizlik va ilmiy yozuv.
- *Ilmiy* funksiyalarni, burchak birligini tanlashni, xotirani va oxirgi javobni qoʻshadi.
- *Dasturchi* tanlangan oʻlchamdagi butun sonlar bilan, toʻrt asosda ishlaydi.

*Oddiy*, *Ilmiy* va *Dasturchi* da satr ostidagi tugmalar paneli klaviatura kabi unga yozadi. Funksiya
tugmasi kursor oldidagi sonni oʻraydi: `9` va keyin `√` `SQRT(9)` beradi.

## Ifodalar

| Siz yozasiz | Nima ekani |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Sonlar |
| `$FF`, `0FFh`, `0x1F` | Oltilik sonlar |
| `101b`, `0b101` | Ikkilik sonlar |
| `17o` | Sakkizlik son |
| `+`, `-`, `*`, `/` | Toʻrt amal |
| `^` | Daraja: `2^10` |
| `%` | Ikki butun sonni boʻlishdagi qoldiq |
| `&`, `\|`, `\`, `~` | Bitli «va», «yoki», istisno «yoki» va «emas» |
| `<<`, `>>` | Siljitishlar |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Taqqoslashlar, 1 yoki 0 beradi |
| `&&`, `\|\|` | Ikki chin qiymatning «va», «yoki» amali |
| `(`, `)` | Qavslar |
| `PI` | π soni |

Bosh va kichik harflar bir xil. Koʻpaytirish va boʻlish qoʻshish va ayirishdan oldin bajariladi, daraja esa
hammasidan oldin.

Funksiyalar: `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (kvadrat), `SQRT` (kvadrat ildiz), `LN`, `LG`
(oʻnlik logarifm), `EXP`, `SIGN` va `IF(shart, a, b)`; u shart chin boʻlsa `a`, aks holda `b` boʻladi.

## Klassik

![Klassik koʻrinish: 2*(3+4) ifodasi va uning 14 qiymati oʻnlik, oltilik, ikkilik, sakkizlik va daraja shaklida, Format qaysi biri nusxalanishini tanlaydi](shots/calculator-classic.svg)

Beshta satr qiymatni har bir shaklda koʻrsatadi; butun boʻlmagan son oltilik, ikkilik va sakkizlik shaklda
faqat butun qismini koʻrsatadi.

- *Hisoblash* ifodani `Enter` kabi hisoblaydi.
- *Format* shaklni tanlaydi, *Nusxa* esa qiymatni oʻsha shaklda almashinuv buferiga qoʻyadi.
- *Yopish* kalkulyatorni yopadi.

## Ilmiy

![Ilmiy koʻrinish: sqrt(2)*sin(45) daraja birligida 1 deb hisoblangan, Deg, Rad va Grad hamda funksiyalar tugmalar paneli](shots/calculator-scientific.svg)

- *Deg*, *Rad* va *Grad* trigonometrik funksiyalar qabul qiladigan va beradigan birlikni tanlaydi.
- Qoʻshimcha funksiyalar: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`,
  `LOG2`, `FACT` va sondan keyingi `!` uning faktoriali uchun. `E` — e soni.
- `ANS` yoki *Ans* tugmasi — oxirgi hisoblangan qiymat.
- Xotira tugmalari: *MS* qiymatni saqlaydi, *MR* uni chaqiradi, *M+* va *M−* unga qoʻshadi va undan ayiradi,
  *MC* esa uni tozalaydi.
- *2nd* va *hyp* funksiya tugmalari nimani yozishini oʻzgartiradi: teskari funksiyalar va giperbolik
  funksiyalar.

## Dasturchi

![Dasturchi koʻrinishi: 255*3+1 toʻrt asosda 2FE, 766, 1 376 va 10 1111 1110 shaklida, soʻz oʻlchami, Ishorali va oltilik raqamlar hamda bit amallari tugmalar paneli](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* va *BIN* sonlarni qaysi asosda yozishingizni tanlaydi. Qiymat toʻrttasida ham
  koʻrsatiladi.
- *QWORD*, *DWORD*, *WORD* va *BYTE* sonning oʻlchamini tanlaydi: 64, 32, 16 yoki 8 bit. Sigʻmagan natija
  shu oʻlchamga qirqiladi.
- *Ishorali* sonni ishorali deb oʻqiydi. Belgisi olingan boʻlsa, u hech qachon manfiy boʻlmaydi.
- Boʻlish butun son beradi.
- Amallarni soʻzlar bilan ham yozish mumkin: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`,
  `SAR`, `ROL` va `ROR`.
- *Kalkulyator* menyusidagi *Bitlarni almashtirish klaviaturasi* tugmalar oʻrnida 64 bitni koʻrsatadi.
  Bosish yoki `Space` bitni almashtiradi.

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| `Enter` | Hisoblash |
| `Ctrl+F6` | Keyingi koʻrinish |
| `Ctrl+1` dan `Ctrl+4` gacha | Oddiy, Klassik, Ilmiy, Dasturchi, terminal bu tugmalarni yuborgan joyda |
| Satrda `Down` | Ifodalar tarixi |
| `Esc` | Kalkulyatorni yopish |
