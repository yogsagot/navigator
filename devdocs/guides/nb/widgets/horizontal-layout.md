<!-- source: c5561b764015 -->
# HorizontalLayout

Barn side om side, fra venstre mot høyre, hvert like høyt som oppsettet. Oppsettet regner ut hvert barns bredde, så
barna tar ingen `x`, `width` eller `anchors`: hvert ber om plass med stilhintene `basis` og `grow`. Et oppsett tegner
ingenting selv.

![En søkerad: en etikett, en inndatalinje som tar resten, og en knapp](../../en/widgets/shots/horizontal-layout.svg)

## I markering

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

Strekk dialogboksen, og bare inndatalinjen vokser. Et barn som ikke sier noe, har `grow: 1` og deler det som er igjen
likt med søsknene sine. En stilarkregel sier det for en hel klasse på én gang: `Dialog Button { basis: 10; grow: 0 }`.

Hvert barn er like høyt som oppsettet. Raden er én høy, så knappen er `flat`, fordi en knapps skygge trenger en rad
til.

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

På en widget som allerede er bygd, legger `merge_style({"basis": 10, "grow": 0})` hintene til det den har.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `spacing` | `0` | Tomme celler mellom to synlige barn. |
| `justify` | `"start"` | `start`, `center` eller `end`: hvor barna står når ingen av dem vokser og de ikke fyller raden. |

Hvert barn har to stilhint, som oppsettet leser:

| Hint | Standard | Hva det er |
|---|---|---|
| `basis` | `0` | Cellene barnet ber om, tildelt først, i rekkefølge. |
| `grow` | `1` | Vekten i det som er igjen når hver basis er tildelt; `0` holder det på sin basis. |

Et skjult barn får ingen plass og ingen avstand. Å endre stilen på eller skjule et barn ordner resten på nytt.

## Se også

- [`HorizontalLayout` i bibliotekreferansen](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md#oppsett)
