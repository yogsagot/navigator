<!-- source: 579f523063ca -->
# GridLayout

Kinder in gleich großen Zellen, eine feste Anzahl Spalten breit, Zeile für Zeile gefüllt. Es zeichnet selbst nichts, sondern platziert nur seine Kinder; deshalb ist es hier mit einem Tastenfeld aus Schaltflächen in einem Dialog gezeigt.

![Ein Dialog mit neun Schaltflächen in einem Raster aus drei mal drei](../../en/widgets/shots/grid-layout.svg)

## In Markup

Die Kinder bekommen kein `x`, `y` und keine Größe: Das Layout gibt jedem eine Zelle. Das Layout selbst wird platziert wie jedes andere Kind des Dialogs.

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

## In Python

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

Ein später hinzugefügtes Kind (`keys.add(...)`) oder ein verborgenes (`button.visible = False`) ordnet die übrigen neu an: Ein verborgenes Kind bekommt keine Zelle.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `columns` | `1` | Wie viele Zellen eine Zeile hat. Es gibt so viele Zeilen, wie die sichtbaren Kinder brauchen. |
| `spacing` | `0` | Leere Zellen zwischen zwei Spalten und zwischen zwei Zeilen. |

Jede Spalte ist so breit wie jede andere und jede Zeile so hoch; die Zellen, die bei der Teilung übrig bleiben, gehen an die letzten Spalten und Zeilen. Es gibt keine Spannen und keine Größen pro Spalte, und die Hinweise `basis` und `grow` der Kinder werden ignoriert.

## Siehe auch

- [`GridLayout` in der Bibliotheksreferenz](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md#layouts)
