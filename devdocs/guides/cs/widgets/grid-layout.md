<!-- source: 579f523063ca -->
# GridLayout

Potomci ve stejných buňkách, s pevným počtem sloupců, plnění po řádcích. Sám nic nevykresluje: jen umisťuje své
potomky, proto je zde ukázán, jak drží klávesnici z tlačítek v dialogovém okně.

![Dialogové okno s devíti tlačítky v mřížce tři krát tři](../../en/widgets/shots/grid-layout.svg)

## Ve značkování

Potomci nedostávají `x`, `y` ani velikost: rozvržení dá každému buňku. Samotné rozvržení se umisťuje jako každý
jiný potomek dialogového okna.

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

Potomek přidaný později (`keys.add(...)`) nebo skrytý (`button.visible = False`) přeuspořádá ostatní: skrytý potomek
žádnou buňku nedostane.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `columns` | `1` | Kolik buněk připadá na řádek. Řádků je tolik, kolik viditelní potomci potřebují. |
| `spacing` | `0` | Prázdné buňky mezi dvěma sloupci a mezi dvěma řádky. |

Každý sloupec je stejně široký jako ostatní a každý řádek stejně vysoký; buňky, které dělení nechá navíc, připadnou
posledním sloupcům a řádkům. Nejsou žádná rozpětí ani velikosti jednotlivých sloupců a pokyny potomků `basis` a
`grow` se ignorují.

## Viz také

- [`GridLayout` v referenční příručce knihovny](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md#rozvržení)
