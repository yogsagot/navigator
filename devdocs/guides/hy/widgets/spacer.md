<!-- source: 150e2eb92d86 -->
# Spacer

Դատարկ տարածք. վիջեթ, որն իր տարածքը լրացնում է իր ֆոնով և ուրիշ ոչնչով։ Դասավորության մեջ այն զբաղեցնում է մնացած տեղը՝ հեռացնելով իր հարևաններին իրարից։ Այստեղ այն կոճակների շարքում *Help*-ը պահում է ձախում, իսկ *OK*-ն ու *Cancel*-ը՝ աջում։

![Երկխոսության պատուհան, որի կոճակները հեռու են իրարից. Help-ը ձախում, OK-ն ու Cancel-ը աջում](../../en/widgets/shots/spacer.svg)

## Նշագրման մեջ

Կոճակները խնդրում են իրենց լայնությունը (`basis`) և ոչ մի բաժին մնացածից (`grow: 0`). բացատիչը ոչինչ չի ասում, ուստի այն ձգվում է։

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## Python-ում

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## Հատկություններ

Սեփական հատկություններ չունի։ Այն նկարվում է իր վերջնական ոճի ֆոնով, ուստի ոճերի աղյուսակի կանոնը կամ `inline_style`-ը կարող է գունավորել այն. դասավորության մեջ այն ընդունում է `basis` և `grow` հուշումները, ինչպես ցանկացած զավակ (`grow`-ը 1 է, եթե այլ բան նշված չէ)։

`Spacer`-ը գրված է միայն Python-ով. սովորական `Widget` ենթադաս՝ `render`-ով, առանց նշագրման կեսի։ Այն միայն Python-ով գրված բաղադրիչի ամենափոքր օրինակն է։

## Տե՛ս նաև

- [`Spacer` գրադարանի տեղեկատուում](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Բաղադրիչներ](../08-components.md)
