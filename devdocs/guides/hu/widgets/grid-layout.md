<!-- source: 579f523063ca -->
# GridLayout

Gyermekek egyenlő cellákban, rögzített számú oszlop szélességben, sorról sorra kitöltve. Maga semmit sem rajzol:
csak elhelyezi a gyermekeit, ezért itt egy párbeszédablakban, gombokból álló számbillentyűzetet tartva látható.

![Egy párbeszédablak kilenc gombbal, háromszor hármas rácsban](../../en/widgets/shots/grid-layout.svg)

## A jelölőnyelvben

A gyermekek nem kapnak `x`, `y` értéket vagy méretet: az elrendezés mindegyiknek ad egy cellát. Magát az
elrendezést úgy helyezi el, mint a párbeszédablak bármely más gyermekét.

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

## Pythonban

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

Egy később hozzáadott (`keys.add(...)`) vagy elrejtett (`button.visible = False`) gyermek átrendezi a többit: egy
rejtett gyermek nem kap cellát.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `columns` | `1` | Hány cella jut egy sorra. Annyi sor van, amennyire a látható gyermekeknek szükségük van. |
| `spacing` | `0` | Üres cellák két oszlop és két sor között. |

Minden oszlop ugyanolyan széles, és minden sor ugyanolyan magas; az osztásból megmaradó cellák az utolsó
oszlopokhoz és sorokhoz kerülnek. Nincsenek átívelő cellák és oszloponkénti méretek, a gyermekek `basis` és
`grow` tippjeit pedig figyelmen kívül hagyja.

## Lásd még

- [`GridLayout` a könyvtári referenciában](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md#elrendezések)
