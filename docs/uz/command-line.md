# Navigator'ni ishga tushirish

Buyruq — `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` va `RIGHT` — ikkala panel ochiladigan jildlar. Bittasi berilsa, ikkala panel ham shu yerda ochiladi; hech
biri berilmasa, ikkalasi joriy jildda ochiladi. Ikkalasi ham diskdan boshqa joyning manzili boʻlishi mumkin,
masalan `sftp://user@host/dir` yoki `trash:///`, yoki [plagin](plugins.md) qoʻshadigan manzil, masalan `ftp://host/`;
qarang:
[Diskdan boshqa joylar](drives.md).

Buyruq satrida berilgan parametr faqat shu seans uchun amal qiladi. U [sozlamalar](settings.md)dan ustun turadi va
ularga hech qachon qaytib yozilmaydi.

## Fayllar va joylar

| Parametr | Nima qiladi |
|---|---|
| `-e FILE`, `--edit FILE` | Faylni boshida [muharrirda](editor.md) ochadi. Koʻproq fayl uchun bir necha marta bering. Hali mavjud boʻlmagan nom saqlaganingizda yaratiladi |
| `--config PATH` | Sozlamalarni `~/.config/navigator/navigator.ini` oʻrniga boshqa fayldan oʻqiydi va unga saqlaydi |
| `--database PATH` | Tarix va xatchoʻplarni `~/.local/state/navigator/navigator.db` oʻrniga boshqa faylda saqlaydi |
| `--version` | Versiyani va Navigator'ning qaysi nusxasi oʻrnatilganini chiqaradi va tugaydi |

`navigator.ini` yonidagi fayllar — [foydalanuvchi menyusi va fayl bogʻlanishlari](user-menu.md), tugma
biriktirishlari, palitralar — `--config` bilan koʻchmaydi: ular `~/.config/navigator` da qoladi.

## Ranglar va belgilar

| Parametr | Nima qiladi |
|---|---|
| `--theme NAME` | Boshqa rang sxemasidan foydalanadi |
| `--list-themes` | Rang sxemalari nomlarini chiqaradi va tugaydi |
| `--palette dos` | Terminalning oʻz rang sxemasidan qatʼi nazar, har bir rangni DOS Navigator'ning VGA kartasi koʻrsatganidek koʻrsatadi |
| `--palette terminal` | Oʻn oltita rangni terminalning oʻz rang sxemasiga qoldiradi |
| `--reprogram-palette` | Navigator ishlayotganda terminalning oʻn oltita rangini DOS ranglariga oʻrnatadi; boshqa yoʻl bilan rang berib boʻlmaydigan terminal uchun |
| `--colors DEPTH` | Terminal nechta rang koʻrsatishi: `mono`, `8`, `16`, `256` yoki `truecolor`. `auto` `$COLORTERM` va `$TERM` ga qarab aniqlaydi |
| `--glyphs SET` | Terminal shrifti qaysi belgilarni chizishi: `ascii` ramkalarni `+` va `-` bilan chizadi, `unicode` qutilar chizadi, `nerd` Nerd Font uchun har bir fayl nomi yoniga belgi qoʻshadi. `auto` taxmin qiladi |
| `--marks LOOK` | Bayroqchalar va radio tugmalar koʻrinishi: `dos` — `[X]` va `(•)`, `brackets` — `[✓]` va `(●)`, `boxes` qavslarsiz |
| `--charset NAME` | UTF-8 boʻlmagan terminalning belgilar toʻplami, masalan `koi8-r`, `cp866` yoki `iso8859-2`. Berilmasa, lokalniki ishlatiladi |
| `--graphics HOW` | Koʻruvchi rasmni qanday chizishi: `kitty`, `sixel` yoki baytlarini koʻrsatish uchun `none`. Berilmasa, terminaldan soʻraladi |
| `--no-dim-modal` | Muloqot oynasi ortidagi narsani xira qilmasdan, toʻliq rangda qoldiradi; `--dim-modal` buni qayta yoqadi |

Mavzular haqida koʻproq maʼlumot [Tugmalar va ranglar](customizing.md#ranglar) sahifasida.

## Til va yoʻnalish

| Parametr | Nima qiladi |
|---|---|
| `--language CODE` | Yozuvlar va xabarlar tili, masalan `lv`, `ru`, `ja` yoki `en`. Berilmasa, sozlamalardagi *Til*, u ham boʻlmasa `$LANG` ishlatiladi |
| `--direction auto` | Til ibroniy yoki arab kabi oʻngdan chapga yozilsa, ekranni akslantiradi. Parametr berilmasa, sozlamalardagi *Matn yoʻnalishi* ishlatiladi, u shundan boshlanadi |
| `--direction rtl` | Tildan qatʼi nazar ekranni akslantiradi, shunda u oʻngdan chapga oʻqiladi |
| `--direction ltr` | Ekranni hech qachon akslantirmaydi |
| `--bidi app` | Navigator oʻngdan chapga yoziladigan matnni yuborishdan oldin oʻzi joylashtiradi. Parametr berilmasa, terminal taniladi va toʻgʻri usul tanlanadi |
| `--bidi words` | Oʻngdan chapga yoziladigan har bir soʻz teskari yuboriladi; uni yana aylantiradigan kitty kabi terminal uchun |

Xuddi shu tanlovlar sozlamalarning [Interfeys](settings.md#interfeys) sahifasida ham bor.

## Nimadir xato ketganda

| Parametr | Nima qiladi |
|---|---|
| `--on-error dialog` | Kutilmagan xato tafsilotlari bilan oyna koʻrsatadi, davom etishingiz mumkin |
| `--on-error crash` | Kutilmagan xato Navigator'dan chiqaradi va tafsilotlarini chop etadi |

Har ikki holda ham xato maʼlumotlar bazasi yonidagi `errors.log` ga qoʻshiladi: `~/.local/state/navigator` da yoki
`--database` koʻrsatgan jildda. Sozlamalarning [Tizim](settings.md#tizim) sahifasida ham xuddi shu tanlov bor.

## Navigator ichida

Navigator'ning oʻz buyruq satrida `nav` yozilsa, ikkinchi nusxa ishga tushmaydi: Navigator allaqachon ishlayotgani va
`Ctrl+O` unga qaytarishi aytiladi.
