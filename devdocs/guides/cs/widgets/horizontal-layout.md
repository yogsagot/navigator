<!-- source: c5561b764015 -->
# HorizontalLayout

Potomci vedle sebe, zleva doprava, každý tak vysoký jako rozvržení. Rozvržení spočítá šířku každého potomka, takže
jeho potomci neberou `x`, `width` ani `anchors`: každý si o místo řekne pokyny pro styl `basis` a `grow`. Rozvržení
samo nic nevykresluje.

![Řádek hledání: popisek, vstupní řádek, který zabere zbytek, a tlačítko](../../en/widgets/shots/horizontal-layout.svg)

## Ve značkování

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

Roztáhněte dialogové okno a poroste jen vstupní řádek. Potomek, který nic neuvádí, má `grow: 1` a o zbytek se dělí
rovným dílem se sourozenci. Pravidlo šablony stylů to řekne pro celou třídu najednou:
`Dialog Button { basis: 10; grow: 0 }`.

Každý potomek je vysoký jako rozvržení. Řádek je vysoký jedna, proto je tlačítko `flat`, protože stín tlačítka
potřebuje druhý řádek.

## V Pythonu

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

U widgetu, který už je sestaven, přidá `merge_style({"basis": 10, "grow": 0})` pokyny k tomu, co už má.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `spacing` | `0` | Prázdné buňky mezi dvěma viditelnými potomky. |
| `justify` | `"start"` | `start`, `center` nebo `end`: kde potomci stojí, když žádný neroste a řádek nevyplní. |

Každý potomek nese dva pokyny pro styl, které čte rozvržení:

| Pokyn | Výchozí | Co to je |
|---|---|---|
| `basis` | `0` | Buňky, o které potomek žádá, přidělené nejdříve, v pořadí. |
| `grow` | `1` | Jeho váha při dělení zbytku, když je každý `basis` přidělen; `0` ho drží na jeho `basis`. |

Skrytý potomek nedostane žádné místo ani mezeru. Změna stylu nebo skrytí potomka rozmístí ostatní znovu.

## Viz také

- [`HorizontalLayout` v referenční příručce knihovny](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md#rozvržení)
