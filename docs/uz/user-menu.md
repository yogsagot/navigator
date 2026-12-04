# Foydalanuvchi menyusi va fayl bogʻlanishlari

## Foydalanuvchi menyusi

`F2` oʻz buyruqlaringiz menyusini ochadi. Navigator panel jildida va uning yuqoridagi har bir jildida
`.navigator-menu.ini` nomli faylni qidiradi; bu *mahalliy* menyu. U boʻlmasa, Navigator sozlamalar jildidagi
`menu.ini`, yaʼni *global* menyudan foydalanadi.

![Navigator bilan keladigan foydalanuvchi menyusi: toʻrtta buyruq va beshta kichik menyu](shots/user-menu.svg)

Menyuda `F2` mahalliy va global menyu orasida almashtiradi, `F4` koʻrsatilganini muharrirda ochadi.
*Parametrlar > Global menyu taʼrifi* va *Mahalliy menyu taʼrifi* ham ularni tahrirlaydi.

### Menyu yozish

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` — band. Uning ostidagi chekinishli satrlar xuddi shu band uchun qoʻshimcha buyruqlar.
- `[Name]` kichik menyuni, `[Name/Inner]` uning ichidagisini boshlaydi.
- Faqat `-` dan iborat satr — ajratgich.
- Harf oldidagi `~` uni bandning tezkor tugmasi qiladi. `F1` dan `F12` gacha va boʻshliq bilan boshlanadigan sarlavhali
  bandni shu tugma bilan tanlash mumkin.

Bular faol paneldagi kursor turgan faylni bildiradi:

| Yozasiz | Nimaga aylanadi |
|---|---|
| `!` | Kengaytmasiz nom |
| `.!` | Nuqtali kengaytma |
| `!.!` | Toʻliq nom |
| `!\` | Jild, oxiri `/` bilan |
| `!/` | Jild, oxirgi `/` siz |
| `!!` | Bitta `!` |

`!` oʻrniga `$` bilan yozilganlari ikkinchi paneldagi faylni bildiradi, shuning uchun oʻzingizning `$` belgingiz uchun
`$$` yozing. `%1` faol paneldagi belgilangan nomlarni roʻyxatlaydigan fayl, `%2` — ikkinchi paneldagi.

`%3` dan `%9` gacha — band ishga tushganda sizdan soʻraladigan soʻzlar. `<Title` satri savolga sarlavha beradi,
`<=text` esa javobni boshlanishi uchun toʻldirib qoʻyadi.

Nomlar kerak joyda shell uchun qoʻshtirnoqqa olinadi, shuning uchun ularni oʻzingiz qoʻshtirnoqqa olmang. Buyruqlar
konsol shellida, xuddi oʻzingiz yozgandek ishlaydi.

## Fayl bogʻlanishlari

Sozlamalar jildidagi yana beshta fayl har bir fayl turi qanday ishlanishini aytadi. Har birida har bir fayl niqobi uchun
boʻlim bor.

| Fayl | Nimani belgilaydi | Qayerdan tahrirlanadi |
|---|---|---|
| `extensions.ini` | Fayl uchun `Enter` nimani ishga tushiradi | *Parametrlar > Kengaytmalar faylini tahrirlash* |
| `viewers.ini` | `F3` koʻruvchi oʻrnida nimani ishga tushiradi | *Parametrlar > Koʻruvchilar* |
| `editors.ini` | `F4` muharrir oʻrnida nimani ishga tushiradi | *Parametrlar > Muharrirlar* |
| `quickrun.ini` | `Ctrl+Shift+F1` dan `Ctrl+Shift+F10` gacha nimani ishga tushiradi | *Parametrlar > Tez ishga tushirish faylini tahrirlash* |
| `highlight.ini` | Muharrir va koʻruvchi faylni qanday ranglashi hamda muharrirning u uchun parametrlari | *Parametrlar > Ajratish faylini tahrirlash* |

`Alt+F3` har doim Navigator'ning oʻz koʻruvchisidan foydalanadi. `Alt+F4` `editors.ini` dasturidan, `F4` esa Navigator
muharriridan foydalanadi, yoki aksincha; qarang: [muharrir](editor.md#faylni-ochish). Har bir fayl Navigator birinchi
marta ishga tushganda namunalar bilan yoziladi. `highlight.ini` [Sintaksisni ajratish](editor.md#sintaksisni-ranglash)
boʻlimida tasvirlangan.
