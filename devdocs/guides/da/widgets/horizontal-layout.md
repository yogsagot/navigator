<!-- source: c5561b764015 -->
# HorizontalLayout

Børn side om side, fra venstre mod højre, hver lige så høj som layoutet. Layoutet beregner hvert barns bredde, så dets
børn får ingen `x`, `width` eller `anchors`: hvert beder om plads med stilhintene `basis` og `grow`. Et layout tegner
intet selv.

![En søgerække: en etiket, en inputlinje, der tager resten, og en knap](../../en/widgets/shots/horizontal-layout.svg)

## I markup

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

Stræk dialogboksen, og kun inputlinjen vokser. Et barn, der ikke siger noget, har `grow: 1` og deler resten ligeligt
med sine søskende. En stylesheet-regel siger det for en hel klasse på én gang: `Dialog Button { basis: 10; grow: 0 }`.

Hvert barn er lige så højt som layoutet. Rækken er én høj, så knappen er `flat`, fordi en knaps skygge kræver en
række mere.

## I Python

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

På en widget, der allerede er bygget, føjer `merge_style({"basis": 10, "grow": 0})` hintene til dem, den har.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `spacing` | `0` | Tomme celler mellem to synlige børn. |
| `justify` | `"start"` | `start`, `center` eller `end`: hvor børnene står, når ingen af dem vokser, og de ikke fylder rækken. |

Hvert barn bærer to stilhint, som layoutet læser:

| Hint | Standard | Hvad det er |
|---|---|---|
| `basis` | `0` | De celler, barnet beder om, tildelt først, i rækkefølge. |
| `grow` | `1` | Dets vægt i det, der er tilbage, når hver basis er tildelt; `0` holder det på dets basis. |

Et skjult barn får ingen plads og intet mellemrum. At give et barn ny stil eller skjule det arrangerer resten igen.

## Se også

- [`HorizontalLayout` i biblioteksreferencen](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md#layouts)
