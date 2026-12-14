<!-- source: 579f523063ca -->
# GridLayout

Potomkovia v rovnakých bunkách, v pevnom počte stĺpcov, plnení riadok po riadku. Sám nič nevykresľuje: iba
umiestňuje svojich potomkov, preto je tu ukázaný, ako drží klávesnicu z tlačidiel v dialógovom okne.

![Dialógové okno s deviatimi tlačidlami v mriežke tri krát tri](../../en/widgets/shots/grid-layout.svg)

## V značkovaní

Potomkovia neberú `x`, `y` ani veľkosť: každému pridelí bunku rozloženie. Samotné rozloženie sa umiestňuje ako každý
iný potomok dialógového okna.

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

## V Pythone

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

Potomok pridaný neskôr (`keys.add(...)`) alebo skrytý (`button.visible = False`) zostávajúcich preusporiada: skrytý
potomok nedostane žiadnu bunku.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `columns` | `1` | Koľko buniek má jeden riadok. Riadkov je toľko, koľko potrebujú viditeľní potomkovia. |
| `spacing` | `0` | Prázdne bunky medzi dvoma stĺpcami a medzi dvoma riadkami. |

Každý stĺpec je rovnako široký ako ostatné a každý riadok rovnako vysoký; bunky, ktoré po delení zvýšia, dostanú
posledné stĺpce a riadky. Nie sú tu žiadne zlúčené bunky ani veľkosti jednotlivých stĺpcov a pokyny potomkov `basis`
a `grow` sa ignorujú.

## Pozri tiež

- [`GridLayout` v referenčnej príručke knižnice](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md#rozloženia)
