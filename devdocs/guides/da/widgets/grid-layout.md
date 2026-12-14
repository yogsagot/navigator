<!-- source: 579f523063ca -->
# GridLayout

Børn i lige store celler, et fast antal kolonner bredt, fyldt række for række. Det tegner intet selv: det placerer
kun sine børn, så her vises det med et tastatur af knapper i en dialogboks.

![En dialogboks med ni knapper i et gitter på tre gange tre](../../en/widgets/shots/grid-layout.svg)

## I markup

Børnene tager ingen `x`, `y` eller størrelse: layoutet giver hvert af dem en celle. Selve layoutet placeres som
ethvert andet barn af dialogboksen.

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

Et barn, der tilføjes senere (`keys.add(...)`), eller et, der skjules (`button.visible = False`), omarrangerer
resten: et skjult barn får ingen celle.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `columns` | `1` | Hvor mange celler der er i en række. Der er så mange rækker, som de synlige børn kræver. |
| `spacing` | `0` | Tomme celler mellem to kolonner og mellem to rækker. |

Hver kolonne er lige så bred som hver anden og hver række lige så høj; de celler, divisionen levner, går til de
sidste kolonner og rækker. Der er ingen spænd og ingen størrelser pr. kolonne, og børnenes hints `basis` og `grow`
ignoreres.

## Se også

- [`GridLayout` i biblioteksreferencen](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md#layouts)
