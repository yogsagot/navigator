<!-- source: 61af99a2ba22 -->
# VerticalLayout

Mga child na isa sa ilalim ng isa, mula itaas pababa, bawat isa ay kasinlapad ng layout. Ang layout ang kumukuwenta sa
taas ng bawat child, kaya hindi tumatanggap ang mga child nito ng `y`, `height` o `anchors`: humihingi ng puwang ang
bawat isa gamit ang mga style hint na `basis` at `grow`. Walang iginuguhit ang layout mismo.

![Isang column ng mga input line na may label, na may hilera ng mga button sa paanan nito](../../en/widgets/shots/vertical-layout.svg)

## Sa markup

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

Bawat child ay may nakapirming basis at `grow: 0` maliban sa walang lamang label, na kumukuha ng natitira: patangkarin
ang dialog box at mananatili ang mga button sa paanan. Ang layout sa loob ng isang layout ang paraan ng pagbuo ng
isang kahon mula sa mga hilera at column.

## Sa Python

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

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `spacing` | `0` | Mga bakanteng hilera sa pagitan ng dalawang nakikitang child. |
| `justify` | `"start"` | `start`, `center` o `end`: kung saan nakalagay ang mga child kapag walang lumalaki sa kanila at hindi nila napupuno ang column. |

Bawat child ay may dalang dalawang style hint, na binabasa ng layout:

| Hint | Default | Ano ito |
|---|---|---|
| `basis` | `0` | Ang mga hilerang hinihingi ng child, unang ibinibigay, ayon sa pagkakasunod-sunod. |
| `grow` | `1` | Ang bigat nito sa natitira kapag naibigay na ang bawat basis; pinananatili ito ng `0` sa basis nito. |

Ang nakatagong child ay walang puwang at walang spacing, kaya isinasara ng pagtatago ng isa ang puwang. Ang child na
naiwang walang hilera ay ginagawang wala sa halip na ipitin ang mga nauna rito.

## Tingnan din

- [`VerticalLayout` sa sanggunian ng library](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Mga dialog at control](../09-dialogs-and-controls.md#mga-layout)
