<!-- source: c5561b764015 -->
# HorizontalLayout

Bērni blakus cits citam, no kreisās uz labo, katrs tikpat augsts kā izkārtojums. Izkārtojums aprēķina katra bērna platumu, tāpēc tā bērniem nav `x`, `width` vai `anchors`: katrs pieprasa vietu ar stila norādēm `basis` un `grow`. Izkārtojums pats neko nezīmē.

![Meklēšanas rinda: uzraksts, ievades rinda, kas aizņem atlikušo, un poga](../../en/widgets/shots/horizontal-layout.svg)

## Iezīmēšanā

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

Izstiepiet dialogu, un aug tikai ievades rinda. Bērns, kas neko nenorāda, saņem `grow: 1` un vienādi dala atlikušo ar saviem brāļiem. Stila lapas likums to pasaka visai klasei uzreiz: `Dialog Button { basis: 10; grow: 0 }`.

Katrs bērns ir tikpat augsts kā izkārtojums. Rinda ir vienu augsta, tāpēc poga ir `flat`, jo pogas ēnai vajag otru rindu.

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

Logrīkam, kas jau ir izveidots, `merge_style({"basis": 10, "grow": 0})` pievieno norādes tam, kas tam jau ir.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `spacing` | `0` | Tukšas šūnas starp diviem redzamiem bērniem. |
| `justify` | `"start"` | `start`, `center` vai `end`: kur novietojas bērni, ja neviens no tiem neaug un tie neaizpilda rindu. |

Katram bērnam ir divas stila norādes, ko nolasa izkārtojums:

| Norāde | Noklusējums | Kas tā ir |
|---|---|---|
| `basis` | `0` | Šūnas, ko bērns pieprasa; tās piešķir vispirms, pēc kārtas. |
| `grow` | `1` | Tā svars atlikušajā, kad katrs `basis` ir piešķirts; `0` patur to pie tā `basis`. |

Paslēpts bērns nesaņem ne vietu, ne atstarpi. Bērna stila maiņa vai paslēpšana izkārto pārējos no jauna.

## Skatīt arī

- [`HorizontalLayout` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md#izkārtojumi)
