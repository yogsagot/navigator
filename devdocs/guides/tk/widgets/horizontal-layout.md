<!-- source: c5561b764015 -->
# HorizontalLayout

Çagalar ýanaşyk, çepden saga, her biri ýerleşiş bilen deň beýiklikde. Ýerleşiş her çaganyň giňligini özi hasaplaýar, şonuň üçin onuň çagalary `x`, `width` ýa-da `anchors` almaýar: her biri `basis` we `grow` stil maslahatlary bilen ýer soraýar. Ýerleşiş özi hiç zat çyzmaýar.

![Gözleg setiri: ýazgy, galan ýeri alýan giriş setiri we düwme](../../en/widgets/shots/horizontal-layout.svg)

## Belgilemede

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

Dialog penjiresini giňeldiň, diňe giriş setiri ulalýar. Hiç zat aýtmaýan çaganyň `grow: 1`-i bar we ol galan ýeri doganlary bilen deň paýlaşýar. Stil tablisasynyň düzgüni muny bütin bir klas üçin birden aýdýar: `Dialog Button { basis: 10; grow: 0 }`.

Her çaga ýerleşiş bilen deň beýiklikde. Hatar bir setir beýiklikde, şonuň üçin düwme `flat`, sebäbi düwmäniň kölegesine ikinji setir gerek.

## Python-da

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

Eýýäm gurlan widjetde `merge_style({"basis": 10, "grow": 0})` maslahatlary onuň barlaryna goşýar.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `spacing` | `0` | Iki görünýän çaganyň arasyndaky boş öýjükler. |
| `justify` | `"start"` | `start`, `center` ýa-da `end`: olaryň hiç biri ulalmaýan we hatary doldurmaýan wagty çagalaryň durýan ýeri. |

Her çaga ýerleşişiň okaýan iki stil maslahatyny göterýär:

| Maslahat | Adaty baha | Näme |
|---|---|---|
| `basis` | `0` | Çaganyň soraýan öýjükleri, ilki we tertip boýunça berilýär. |
| `grow` | `1` | Her `basis` berlenden soň galan ýerdäki onuň agramy; `0` ony öz `basis`-ynda saklaýar. |

Gizlin çaga hiç hili ýer we aralyk almaýar. Çaganyň stilini üýtgetmek ýa-da ony gizlemek galanlaryny täzeden ýerleşdirýär.

## Şeýle hem serediň

- [`HorizontalLayout` kitaphana salgylanmasynda](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md#ýerleşişler)
