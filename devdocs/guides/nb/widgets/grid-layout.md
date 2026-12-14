<!-- source: 579f523063ca -->
# GridLayout

Barn i like store celler, et fast antall kolonner bredt, fylt rad for rad. Det tegner ingenting selv: det plasserer bare barna sine, så her vises det med et tastatur av knapper i en dialogboks.

![En dialogboks med ni knapper i et rutenett på tre ganger tre](../../en/widgets/shots/grid-layout.svg)

## I markering

Barna tar ingen `x`, `y` eller størrelse: oppsettet gir hvert av dem en celle. Selve oppsettet plasseres som ethvert annet barn av dialogboksen.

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

## I Python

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

Et barn som legges til senere (`keys.add(...)`), eller et som skjules (`button.visible = False`), ordner resten på nytt: et skjult barn får ingen celle.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `columns` | `1` | Hvor mange celler det er i en rad. Det er så mange rader som de synlige barna trenger. |
| `spacing` | `0` | Tomme celler mellom to kolonner og mellom to rader. |

Hver kolonne er like bred som de andre og hver rad like høy; cellene som blir til overs ved delingen, går til de siste kolonnene og radene. Det finnes ingen spenn og ingen størrelser per kolonne, og barnas hint `basis` og `grow` ignoreres.

## Se også

- [`GridLayout` i bibliotekreferansen](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md#oppsett)
