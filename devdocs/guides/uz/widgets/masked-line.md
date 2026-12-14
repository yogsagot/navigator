<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Raqamlari qatʼiy joylarda turadigan satr: sana, vaqt, fayl rejimi. Ajratgichlar satrning bir qismi va ularning ustidan
yozib boʻlmaydi; faqat raqam kiradi, raqam uchun moʻljallangan joyga. Ostida [InputLine](input-line.md) turadi,
shuning uchun u InputLine turadigan joyda turadi.

![Muloqot oynasidagi ikki niqobli satr: sana va sakkizlik fayl rejimi](../../en/widgets/shots/masked-line.svg)

## Belgilashda

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` shaklning oʻzi: `9` raqam uchun joy, `A` 12 soatlik vaqtning `am`/`pm` qismidagi `a` yoki `p` uchun joy,
qolgan hamma narsa oʻzicha chiziladi va ustidan oʻtib ketiladi. `mask_for("%d-%m-%Y")` (shu modulda) niqobni
`strftime` formatidan chiqaradi.

## Python da

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` butun matn, ajratgichlar bilan birga. Boʻsh satr raqam kirmaguncha boʻsh qoladi; shundan keyin boʻsh joy
boʻshliq belgisi boʻladi, shuning uchun `value` ni sana sifatida oʻqishdan oldin uni tekshiring.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `mask` | `""` | Shakl: `9` raqam joyi, `A` `am`/`pm` joyi, qolgani literal. |
| `base` | `10` | Joy qaysi raqamlarni oladi, `0` dan `base - 1` gacha; fayl rejimi uchun sakkiz. |
| `page_keys` | `True` | PgUp va PgDn joyni oʻntadan oʻzgartiradimi; oʻchirilgan boʻlsa, ular tashqariga uzatiladi. |
| `value` | `""` | Matn, [InputLine](input-line.md) dagi kabi. |

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| Raqam | Karet ostidagi joy ustidan yozadi; karet keyingisiga oʻtadi |
| `a`, `p` | Karet qayerda boʻlmasin, `am`/`pm` joyini oʻrnatadi |
| Left, Right, Home, End | Joylar orasida harakatlanish |
| Up, Down | Karet ostidagi sonni joyning qiymatiga oʻzgartiradi, xonani koʻchirib va aylanib |
| PgUp, PgDn | Buning oʻn baravariga oʻzgartiradi |
| Delete, Backspace | Karet ostidagi joyni boʻshatadi; keyin Backspace orqaga qadam tashlaydi |
| Alt+Down | [DateField](date-field.md) yoki [TimeField](time-field.md) da tugmasining tanlagichini ochadi |

Muloqot oynasining oʻz tugmalaridan tashqari boshqa har qanday tugma, harflar va joylashtirish (paste) ham rad etiladi.

## Shuningdek qarang

- [`MaskedLine` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
