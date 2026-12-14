<!-- source: c5561b764015 -->
# HorizontalLayout

Деца једно поред другог, слева надесно, свако високо колико и распоред. Распоред сам израчунава ширину сваког
детета, па његова деца не примају `x`, `width` ни `anchors`: свако тражи простор наговештајима стила `basis` и
`grow`. Распоред сам ништа не исцртава.

![Ред за претрагу: натпис, ред за унос који заузима остатак и дугме](../../en/widgets/shots/horizontal-layout.svg)

## У означавању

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

Развуците дијалог и расте само ред за унос. Дете које ништа не каже има `grow: 1` и равноправно дели остатак са
браћом и сестрама. Правило табеле стилова то каже за целу класу одједном: `Dialog Button { basis: 10; grow: 0 }`.

Свако дете је високо колико и распоред. Ред је висок један, па је дугме `flat`, јер сенци дугмета треба други ред.

## У Python-у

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

На виџету који је већ направљен, `merge_style({"basis": 10, "grow": 0})` додаје наговештаје ономе што већ има.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `spacing` | `0` | Празне ћелије између два видљива детета. |
| `justify` | `"start"` | `start`, `center` или `end`: где стоје деца када ниједно не расте и не испуњавају ред. |

Свако дете носи два наговештаја стила, које распоред чита:

| Наговештај | Подразумевано | Шта је |
|---|---|---|
| `basis` | `0` | Ћелије које дете тражи, додељене прве, редом. |
| `grow` | `1` | Његова тежина у ономе што остане када се додели свака основа; `0` га задржава на основи. |

Скривено дете не добија ни простор ни размак. Промена стила или скривање детета поново распоређује остала.

## Видети такође

- [`HorizontalLayout` у референтном приручнику библиотеке](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md#распореди)
