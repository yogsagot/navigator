<!-- source: 579f523063ca -->
# GridLayout

Vaikai vienodo dydžio langeliuose, fiksuoto stulpelių skaičiaus pločio, pildomi eilutė po eilutės. Jis pats nieko
nepiešia: tik išdėsto savo vaikus, todėl čia parodytas su mygtukų klaviatūrėle dialogo lange.

![Dialogo langas su devyniais mygtukais tinklelyje trys iš trijų](../../en/widgets/shots/grid-layout.svg)

## Žymėjime

Vaikams nenurodomi `x`, `y` ar dydis: išdėstymas kiekvienam skiria langelį. Pats išdėstymas dedamas kaip bet kuris
kitas dialogo lango vaikas.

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

## Python kalba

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

Vėliau pridėtas vaikas (`keys.add(...)`) arba paslėptas (`button.visible = False`) iš naujo išdėsto kitus:
paslėptas vaikas langelio negauna.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `columns` | `1` | Kiek langelių eilutėje. Eilučių yra tiek, kiek reikia matomiems vaikams. |
| `spacing` | `0` | Tušti langeliai tarp dviejų stulpelių ir tarp dviejų eilučių. |

Visi stulpeliai vienodo pločio, o visos eilutės vienodo aukščio; dalijant likę langeliai atitenka paskutiniams
stulpeliams ir eilutėms. Nėra nei sujungtų langelių, nei atskirų stulpelių dydžių, o vaikų užuominos `basis` ir
`grow` nepaisomos.

## Taip pat žr.

- [`GridLayout` bibliotekos žinyne](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md#išdėstymai)
