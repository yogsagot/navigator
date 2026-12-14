<!-- source: 579f523063ca -->
# GridLayout

Djeca u jednakim ćelijama, širine stalnog broja stupaca, popunjena redak po redak. Sam ništa ne iscrtava: samo
postavlja svoju djecu, pa je ovdje prikazan kako drži tipkovnicu od gumba u dijaloškom okviru.

![Dijaloški okvir s devet gumba u mreži tri puta tri](../../en/widgets/shots/grid-layout.svg)

## U označavanju

Djeca ne primaju `x`, `y` ni veličinu: raspored svakome daje ćeliju. Sam raspored postavlja se kao svako drugo dijete
dijaloškog okvira.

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

## U Pythonu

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

Dijete dodano kasnije (`keys.add(...)`) ili skriveno (`button.visible = False`) preraspoređuje ostale: skriveno dijete
ne dobiva ćeliju.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `columns` | `1` | Koliko ćelija ide u redak. Redaka ima onoliko koliko trebaju vidljiva djeca. |
| `spacing` | `0` | Prazne ćelije između dvaju stupaca i između dvaju redaka. |

Svaki je stupac širok kao svaki drugi i svaki redak visok kao svaki drugi; ćelije koje dijeljenje ostavi viška idu
posljednjim stupcima i recima. Nema protezanja preko više ćelija ni veličina po stupcu, a naputci djece `basis` i
`grow` zanemaruju se.

## Vidi također

- [`GridLayout` u referentnom priručniku knjižnice](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md#rasporedi)
