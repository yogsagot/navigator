<!-- source: c5561b764015 -->
# HorizontalLayout

Otroci drug ob drugem, od leve proti desni, vsak tako visok kot postavitev. Postavitev izračuna širino vsakega
otroka, zato njeni otroci ne dobijo `x`, `width` ali `anchors`: vsak zaprosi za prostor s slogovnima namigoma `basis`
in `grow`. Postavitev sama ne izriše ničesar.

![Vrstica za iskanje: napis, vnosna vrstica, ki vzame preostanek, in gumb](../../en/widgets/shots/horizontal-layout.svg)

## V oznakah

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

Raztegnite pogovorno okno in zraste le vnosna vrstica. Otrok, ki ne pove ničesar, ima `grow: 1` in si preostanek
enakomerno deli s sorojenci. Pravilo v slogovni datoteki to pove za ves razred naenkrat:
`Dialog Button { basis: 10; grow: 0 }`.

Vsak otrok je tako visok kot postavitev. Vrstica je visoka ena, zato je gumb `flat`, saj gumbova senca potrebuje
drugo vrstico.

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

Na gradniku, ki je že zgrajen, `merge_style({"basis": 10, "grow": 0})` doda namige k tistemu, kar že ima.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `spacing` | `0` | Prazne celice med dvema vidnima otrokoma. |
| `justify` | `"start"` | `start`, `center` ali `end`: kje stojijo otroci, kadar nobeden ne raste in ne zapolnijo vrstice. |

Vsak otrok nosi dva slogovna namiga, ki ju prebere postavitev:

| Namig za postavitev | Privzeto | Kaj je |
|---|---|---|
| `basis` | `0` | Celice, za katere otrok zaprosi; dodeljene so najprej, po vrsti. |
| `grow` | `1` | Njegova utež v tistem, kar ostane, ko so dodeljene vse osnove; `0` ga obdrži pri njegovi osnovi. |

Skrit otrok ne dobi ne prostora ne razmika. Sprememba sloga ali skritje otroka znova razporedi ostale.

## Glejte tudi

- [`HorizontalLayout` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md#postavitve)
