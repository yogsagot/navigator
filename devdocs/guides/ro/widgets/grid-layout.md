<!-- source: 579f523063ca -->
# GridLayout

Copii în celule egale, pe un număr fix de coloane, umplute rând cu rând. Nu desenează nimic el însuși: doar își
plasează copiii, așa că este arătat aici ținând o tastatură numerică din butoane într-o casetă de dialog.

![O casetă de dialog cu nouă butoane într-o grilă de trei pe trei](../../en/widgets/shots/grid-layout.svg)

## În marcaj

Copiii nu primesc `x`, `y` sau dimensiune: aranjarea îi dă fiecăruia o celulă. Aranjarea însăși este plasată ca orice
alt copil al casetei de dialog.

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

## În Python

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

Un copil adăugat mai târziu (`keys.add(...)`) sau unul ascuns (`button.visible = False`) le rearanjează pe celelalte:
un copil ascuns nu primește nicio celulă.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `columns` | `1` | Câte celule are un rând. Există atâtea rânduri câte au nevoie copiii vizibili. |
| `spacing` | `0` | Celule goale între două coloane și între două rânduri. |

Fiecare coloană este la fel de lată ca oricare alta și fiecare rând la fel de înalt; celulele rămase din împărțire
revin ultimelor coloane și rânduri. Nu există celule care se întind peste mai multe coloane și nici dimensiuni pe
coloană, iar indicațiile `basis` și `grow` ale copiilor sunt ignorate.

## Vedeți și

- [`GridLayout` în referința bibliotecii](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md#aranjări)
