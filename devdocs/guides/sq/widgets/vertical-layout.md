<!-- source: 61af99a2ba22 -->
# VerticalLayout

Fëmijë njëri nën tjetrin, nga lart poshtë, secili sa i gjerë sa paraqitja. Paraqitja e llogarit lartësinë e çdo
fëmije, kështu që fëmijët e saj nuk marrin `y`, `height` ose `anchors`: secili kërkon hapësirë me udhëzimet e stilit
`basis` dhe `grow`. Një paraqitje vetë nuk vizaton asgjë.

![Një kolonë rreshtash të futjes me etiketa, me një rresht butonash në fund](../../en/widgets/shots/vertical-layout.svg)

## Në shënjim

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

Çdo fëmijë ka një `basis` të fiksuar dhe `grow: 0`, përveç etiketës bosh, e cila merr atë që mbetet: bëjeni kutinë e
dialogut më të lartë dhe butonat mbeten në fund. Një paraqitje brenda një paraqitjeje është mënyra se si ndërtohet
një kuti nga rreshta dhe kolona.

## Në Python

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `spacing` | `0` | Rreshtat bosh ndërmjet dy fëmijëve të dukshëm. |
| `justify` | `"start"` | `start`, `center` ose `end`: ku qëndrojnë fëmijët kur asnjëri prej tyre nuk rritet dhe ata nuk e mbushin kolonën. |

Çdo fëmijë mbart dy udhëzime stili, që i lexon paraqitja:

| Udhëzimi | Parazgjedhja | Çfarë është |
|---|---|---|
| `basis` | `0` | Rreshtat që kërkon fëmija, të dhënë të parët, me radhë. |
| `grow` | `1` | Pesha e tij në atë që mbetet pasi është dhënë çdo `basis`; `0` e mban te `basis` i tij. |

Një fëmijë i fshehur nuk merr as hapësirë as ndarje, kështu që fshehja e njërit e mbyll boshllëkun. Një fëmijë që
mbetet pa rreshta kufizohet në zero në vend që të shtrydhë ata para tij.

## Shihni edhe

- [`VerticalLayout` në referencën e bibliotekës](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md#paraqitjet)
