<!-- source: 579f523063ca -->
# GridLayout

Barn i lika stora celler, ett fast antal kolumner brett, fyllda rad för rad. Den ritar ingenting själv: den placerar
bara sina barn, så här visas den med en knappsats av knappar i en dialogruta.

![En dialogruta med nio knappar i ett rutnät på tre gånger tre](../../en/widgets/shots/grid-layout.svg)

## I märkspråket

Barnen tar inget `x`, `y` eller någon storlek: layouten ger var och en en cell. Själva layouten placeras som vilket
annat barn som helst i dialogrutan.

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

Ett barn som läggs till senare (`keys.add(...)`) eller som döljs (`button.visible = False`) ordnar om de övriga: ett
dolt barn får ingen cell.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `columns` | `1` | Hur många celler en rad har. Det blir så många rader som de synliga barnen behöver. |
| `spacing` | `0` | Tomma celler mellan två kolumner och mellan två rader. |

Varje kolumn är lika bred som alla andra och varje rad lika hög; de celler som delningen lämnar över går till de
sista kolumnerna och raderna. Det finns inga sammanslagna celler och inga storlekar per kolumn, och barnens tips
`basis` och `grow` ignoreras.

## Se även

- [`GridLayout` i biblioteksreferensen](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md#layouter)
