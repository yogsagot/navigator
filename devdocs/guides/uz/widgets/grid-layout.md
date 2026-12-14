<!-- source: 579f523063ca -->
# GridLayout

Bola vidjetlar teng kataklarda, ustunlar soni qatʼiy, qatorma-qator toʻldiriladi. Uning oʻzi hech narsa chizmaydi:
faqat bola vidjetlarini joylashtiradi, shuning uchun bu yerda muloqot oynasidagi tugmalardan iborat raqamli panelni
(keypad) saqlagan holda koʻrsatilgan.

![Uchga uch panjarada toʻqqizta tugma bor muloqot oynasi](../../en/widgets/shots/grid-layout.svg)

## Belgilashda

Bola vidjetlar `x`, `y` yoki oʻlcham olmaydi: joylashuv har biriga katak beradi. Joylashuvning oʻzi muloqot
oynasining boshqa har qanday bola vidjeti kabi joylashtiriladi.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Python da

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Keyinroq qoʻshilgan (`keys.add(...)`) yoki yashirilgan (`button.visible = False`) bola vidjet qolganlarini qayta
joylashtiradi: yashirin bola vidjetga katak berilmaydi.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `columns` | `1` | Bir qatorda nechta katak. Qatorlar koʻrinadigan bola vidjetlarga qancha kerak boʻlsa, shuncha. |
| `spacing` | `0` | Ikki ustun orasidagi va ikki qator orasidagi boʻsh ekran kataklari. |

Har bir ustun boshqasi bilan bir xil kenglikda, har bir qator bir xil balandlikda; boʻlishdan ortib qolgan kataklar
oxirgi ustun va qatorlarga beriladi. Bir necha katakni egallash (span) ham, ustunlarga alohida oʻlchamlar ham yoʻq,
bola vidjetlarning `basis` va `grow` maslahatlari esa eʼtiborga olinmaydi.

## Shuningdek qarang

- [`GridLayout` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md#joylashuvlar)
