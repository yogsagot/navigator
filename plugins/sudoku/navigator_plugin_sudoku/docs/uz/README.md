# Sudoku

Toʻrni shunday toʻldiringki, har bir qatorda, har bir ustunda va har bir 3 × 3 blokda 1 dan 9 gacha raqamlarning har
biri bir martadan boʻlsin. `≡ > Oʻyinlar > Sudoku` bandini tanlang. Har bir boshqotirma yangidan tuziladi va uning
aniq bitta yechimi bor.

## Oʻynash

| Tugma | Nima qiladi |
|---|---|
| Strelkalar | Kursorni surish (chetdan oʻtsa, qarama-qarshi tomondan chiqadi) |
| `1`–`9` | Raqamni kiritish; xuddi shu raqam yana kiritilsa, uni oʻchiradi |
| `Del`, `Backspace`, `0` | Katakni tozalash |
| `Ins`, `P` | Qalam rejimini yoqish yoki oʻchirish: shunda raqamlar qayd boʻladi |
| `Alt+1`–`Alt+9` | Qayd, istalgan rejimda |
| `F3` | Maslahat |
| `F6` | Tekshir |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Bekor qilish / Qaytar |
| `F2` | Yangi boshqotirma |
| `F4` | Eng yaxshi vaqtlar |
| `F5` | Sozlash |
| `Esc` | Oynani yopish |

Sichqoncha bilan bosish katakni tanlaydi. Boshqotirmaning oʻz raqamlari qalin va ularni oʻzgartirib boʻlmaydi. Oʻz
qatori, ustuni yoki blokidagi boshqa raqam bilan toʻqnashgan raqam qizil rangda koʻrsatiladi, kursordagi raqam
turgan har bir katak esa belgilanadi.

**Qaydlar**: katakdagi kichik raqamlar (koʻpi bilan uchtasi koʻrsatiladi; toʻr ostidagi satr kursordagi katakning
barcha qaydlarini sanab beradi). Raqam kiritilganda u atrofdagi qaydlardan olib tashlanadi.

**Maslahat** bitta katakni toʻldiradi va sababini aytadi: unga mos keladigan yagona raqam yoki raqam uchun oʻz
qatori, ustuni yoki blokida qolgan yagona joy. **Tekshir** notoʻgʻri kiritilgan kataklarni keyingi yurishingizgacha
belgilaydi.

## Boshqotirmaga qaytish

Boshqotirma tugallanmay turib oynani yopsangiz yoki Navigator dan chiqsangiz, Sudoku ni keyingi safar ochganingizda u
siz qoldirgan holatda (qaydlar, vaqt va hammasi bilan) qaytadi. `F2` esa uning oʻrniga yangisini boshlaydi.

## Eng yaxshi vaqtlar

Har bir qiyinlik uchun oʻnta eng yaxshi vaqt saqlanadi. Maslahat bilan yechilgan boshqotirma reytingga kirmaydi.

## Sozlash

| Qiyinlik | Yechish uchun nima kerak |
|---|---|
| Oson | Faqat bitta raqamgina mos keladigan kataklar; kamida 36 ta raqam berilgan |
| Oʻrta | Shuningdek, qator, ustun yoki blokda bitta joyi qolgan raqamlar |
| Qiyin | Undan ham koʻprogʻi: juftliklar, zanjirlar yoki raqamni sinab koʻrish |

OK yangi boshqotirma tuzadi. U `navigator.ini` faylida `[plugin_sudoku]` ostida `difficulty` sifatida saqlanadi.
