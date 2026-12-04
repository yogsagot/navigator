# Makroslar

Navigator'da ikki xil makros bor: istalgan joyda yozib olinadigan va ijro etiladigan tugmalar hamda muharrir uchun faylda yozilgan makroslar.

## Tugma makroslari

Tugma makrosi — siz terayotgan narsaning yozuvi. Ularning toʻqqiztasi bor, 1 dan 9 gacha raqamlangan, va ular seansdan seansga saqlanadi.

| Tugma | Nima qiladi |
|---|---|
| `Ctrl+J` `R` `1` dan `9` gacha | Shu makrosga yozib olishni boshlash |
| `Ctrl+J` `R` va istalgan raqam, yozib olish paytida | Yozib olishni toʻxtatish |
| `Ctrl+J` `1` dan `9` gacha | Shu makrosni ijro etish |

Tugmalarni birin-ketin bosing: `Ctrl+J`, keyin `R`, keyin raqam. Makros yozib olinayotganda soat yonida `>MACRO<` koʻrsatiladi.

Siz terayotgan hamma narsa va qoʻyayotgan matn, istalgan oyna yoki muloqot oynasida, yozib olinadi. Muloqot oynasi ochiq paytda yozib olishni boshlab ham, toʻxtatib ham boʻlmaydi, shuning uchun oynani yozib olishni boshlagandan keyin oching va toʻxtatishdan oldin yoping.

Konsolda yoki buyruq oynasida dastur ishlayotgan paytda `Ctrl+J` dasturga yuboriladi.

## Muharrir makroslari

Muharrir makrosi — nomli muharrir buyruqlari roʻyxati. [Muharrir](editor.md)dagi `Ctrl+J` `0` tahrirlanayotgan fayl uchun makroslar roʻyxatini koʻrsatadi va siz tanlaganini ijro etadi.

Makroslar `macros.ini` faylida turadi, uni *Parametrlar > Konfiguratsiya > Makros faylini tahrirlash* ochadi. Boʻlim oʻz makroslari moʻljallangan fayllarni nomlaydi, niqoblar `;` bilan ajratiladi. `[*]` boʻlimi hamma fayllar uchun.

```ini
[*]
MACRO Date and time
  InsertDate
  PRINT ' '
  InsertTime
ENDMACRO

[*.c;*.h]
MACRO Block
  PRINT '{'^M'}'
  MoveUp
ENDMACRO
```

Makrosning har bir satri quyidagilardan biri:

| Satr | Nima qiladi |
|---|---|
| `PRINT 'text', n` | Matnni `n` marta teradi; `n` ni tushirib qoldirish mumkin |
| `GOTOXY x, y` | Kursorni `y` satrning `x` ustuniga oʻtkazadi, ikkalasi ham 0 dan sanaladi |
| `GOTOX x`, `GOTOY y` | Faqat ustunga yoki faqat satrga oʻtadi |
| `MARK n`, `GOTO n` | `n` belgisini, 1 dan 9 gacha, oʻrnatadi yoki unga oʻtadi |
| `Command, n` | Muharrir buyrugʻini `n` marta bajaradi |

`PRINT` da matn bitta tirnoq ichida yoziladi, ularning ichidagi `''` esa tirnoqning oʻzi. Tirnoqlardan tashqarida `^M` — boshqaruv belgisi, bu yerda `Enter`, `#13` esa kodi bilan berilgan belgi.

Buyruq DOS Navigator bergan nomi bilan yoziladi, masalan `WordLeft`, `MoveUp` yoki `DelChar`, yoki `keybindings.ini` dagi nomi bilan, masalan `word_left`. Nomaʼlum nom oʻtkazib yuboriladi va sizga qaysi biri ekani aytiladi.

`;` bilan boshlanadigan satr — izoh.
