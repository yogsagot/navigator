<!-- source: c5561b764015 -->
# HorizontalLayout

Bola vidjetlar yonma-yon, chapdan oʻngga, har biri joylashuv balandligida. Joylashuv har bir bola vidjetning kengligini
oʻzi hisoblaydi, shuning uchun uning bola vidjetlari `x`, `width` yoki `anchors` olmaydi: har biri joyni `basis` va
`grow` uslub maslahatlari bilan soʻraydi. Joylashuv oʻzi hech narsa chizmaydi.

![Qidiruv qatori: yorliq, qolgan joyni egallaydigan kiritish satri va tugma](../../en/widgets/shots/horizontal-layout.svg)

## Belgilashda

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Muloqot oynasini choʻzing, faqat kiritish satri kattalashadi. Hech narsa demagan bola vidjetda `grow: 1` boʻladi va
u qolgan joyni qardosh vidjetlari bilan teng boʻlishadi. Uslublar jadvali qoidasi buni butun sinf uchun birdaniga
aytadi: `Dialog Button { basis: 10; grow: 0 }`.

Har bir bola vidjet joylashuv balandligida. Qator bir qator balandlikda, shuning uchun tugma `flat`, chunki tugma
soyasiga ikkinchi qator kerak.

## Python da

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

Allaqachon qurilgan vidjetda `merge_style({"basis": 10, "grow": 0})` maslahatlarni uning bor uslubiga qoʻshadi.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `spacing` | `0` | Ikki koʻrinadigan bola vidjet orasidagi boʻsh kataklar. |
| `justify` | `"start"` | `start`, `center` yoki `end`: hech biri kattalashmasa va ular qatorni toʻldirmasa, bola vidjetlar qayerda turadi. |

Har bir bola vidjet joylashuv oʻqiydigan ikkita uslub maslahatini olib yuradi:

| Maslahat | Standart | Nima u |
|---|---|---|
| `basis` | `0` | Bola vidjet soʻraydigan kataklar, birinchi navbatda, tartib boʻyicha beriladi. |
| `grow` | `1` | Har bir basis berilgandan keyin qolgan joydagi uning ulushi; `0` uni basis da ushlab turadi. |

Yashirin bola vidjet joy ham, oraliq ham olmaydi. Bola vidjet uslubini oʻzgartirish yoki uni yashirish qolganlarini
qaytadan joylashtiradi.

## Shuningdek qarang

- [`HorizontalLayout` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md#joylashuvlar)
