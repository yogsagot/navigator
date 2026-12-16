<!-- source: c5561b764015 -->
# HorizontalLayout

Bārni blokus, nu kreisuos iz lobū, kotrs tik augsts kai izkuortuojums. Izkuortuojums aprēķinoj kotra bārna plotumu, tuo ka juo bārni napajem `x`, `width` voi `anchors`: kotrs prosa vītu ar stila mājīnim `basis` i `grow`. Izkuortuojums pats nikuo nazeimej.

![Meklēšonys rinda: paraksts, īvodrinda, kura aizjem atlykušū, i poga](../../en/widgets/shots/horizontal-layout.svg)

## Īzeimēšonā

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

Izstīpit dialogu, i aug viņ īvodrinda. Bārnam, kurs nikuo nasoka, ir `grow: 1`, i jis daleibā ar bruoļim leidzeigi daloj atlykušū. Stilu lopys nūteikums tū pasoka vysai klasei uzreiz: `Dialog Button { basis: 10; grow: 0 }`.

Kotrs bārns ir tik augsts kai izkuortuojums. Rinda ir vīnu augsta, tuo ka poga ir `flat`, deļtuo ka pogys ēnai vajag ūtrys rindys.

## Python kodā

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

Lūgreikam, kurs jau ir izveiduots, `merge_style({"basis": 10, "grow": 0})` pīlik mājīnus pi tuo, kas jam jau ir.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `spacing` | `0` | Tukšys šyunys storp diviem radzamim bārnim. |
| `justify` | `"start"` | `start`, `center` voi `end`: kur bārni nūsastuoj, kod nivīns nu jim naaug i jī naaizpylda rindys. |

Kotram bārnam ir divi stila mājīni, kurus nūlasa izkuortuojums:

| Mājīņs | Nūklusiejums | Kas tys ir |
|---|---|---|
| `basis` | `0` | Šyunys, kū bārns prosa, pīškiertys pyrmuos, piec kuorteibys. |
| `grow` | `1` | Juo svors tymā, kas palīk, kod vysi `basis` pīškierti; `0` jū patur juo `basis` lelumā. |

Slāptam bārnam natyk nikaidys vītys i nikaida atstarpis. Bārna stila maiņa voi juo nūslēpšona izkuortoj puorejūs vēļreiz.

## Verīs ari

- [`HorizontalLayout` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md#izkuortuojumi)
