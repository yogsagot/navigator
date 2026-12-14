<!-- source: 579f523063ca -->
# GridLayout

Otroci v enakih celicah, v stalnem številu stolpcev, napolnjenih vrstico za vrstico. Sam ne izriše ničesar: le
postavi svoje otroke, zato je tu prikazan s tipkovnico gumbov v pogovornem oknu.

![Pogovorno okno z devetimi gumbi v mreži tri krat tri](../../en/widgets/shots/grid-layout.svg)

## V oznakah

Otroci nimajo `x`, `y` ali velikosti: postavitev vsakemu dodeli celico. Sama postavitev je postavljena kot vsak drug
otrok pogovornega okna.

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

## V Pythonu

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

Otrok, dodan pozneje (`keys.add(...)`), ali skrit (`button.visible = False`) prerazporedi ostale: skrit otrok ne dobi
celice.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `columns` | `1` | Koliko celic je v vrstici. Vrstic je toliko, kolikor jih potrebujejo vidni otroci. |
| `spacing` | `0` | Prazne celice med dvema stolpcema in med dvema vrsticama. |

Vsak stolpec je enako širok kot vsi drugi in vsaka vrstica enako visoka; celice, ki ostanejo pri deljenju, dobijo
zadnji stolpci in vrstice. Raztezanja čez več celic in velikosti posameznih stolpcev ni, namiga za postavitev
`basis` in `grow` pri otrocih pa se ne upoštevata.

## Glejte tudi

- [`GridLayout` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md#postavitve)
