<!-- source: c5561b764015 -->
# HorizontalLayout

Potomkovia vedľa seba, zľava doprava, každý taký vysoký ako rozloženie. Rozloženie vypočíta šírku každého potomka,
takže jeho potomkovia nedostávajú `x`, `width` ani `anchors`: každý si o miesto žiada pokynmi pre štýl `basis` a
`grow`. Rozloženie samo nič nevykresľuje.

![Riadok hľadania: menovka, vstupný riadok, ktorý zaberie zvyšok, a tlačidlo](../../en/widgets/shots/horizontal-layout.svg)

## V značkovaní

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Roztiahnite dialógové okno a rastie len vstupný riadok. Potomok, ktorý nič neuvádza, má `grow: 1` a o zvyšok sa
rovnakým dielom delí so súrodencami. Pravidlo šablóny štýlov to povie naraz pre celú triedu:
`Dialog Button { basis: 10; grow: 0 }`.

Každý potomok je taký vysoký ako rozloženie. Riadok má výšku jedna, preto je tlačidlo `flat`, lebo tieň tlačidla
potrebuje druhý riadok.

## V Pythone

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

Na už zostavenom widgete pridá `merge_style({"basis": 10, "grow": 0})` pokyny k tomu, čo už má.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `spacing` | `0` | Prázdne bunky medzi dvoma viditeľnými potomkami. |
| `justify` | `"start"` | `start`, `center` alebo `end`: kde potomkovia stoja, keď žiadny z nich nerastie a riadok nevyplnia. |

Každý potomok nesie dva pokyny pre štýl, ktoré číta rozloženie:

| Pokyn | Predvolená hodnota | Čo to je |
|---|---|---|
| `basis` | `0` | Bunky, o ktoré potomok žiada, pridelené ako prvé, v poradí. |
| `grow` | `1` | Jeho váha v tom, čo zostane po pridelení všetkých `basis`; `0` ho ponechá na jeho `basis`. |

Skrytý potomok nedostane miesto ani medzeru. Zmena štýlu alebo skrytie potomka rozmiestni ostatných znova.

## Pozri tiež

- [`HorizontalLayout` v referenčnej príručke knižnice](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md#rozloženia)
