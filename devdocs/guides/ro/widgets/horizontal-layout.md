<!-- source: c5561b764015 -->
# HorizontalLayout

Copii unul lângă altul, de la stânga la dreapta, fiecare la fel de înalt ca aranjarea (layout). Aranjarea calculează
lățimea fiecărui copil, așa că copiii ei nu primesc `x`, `width` sau `anchors`: fiecare cere spațiu prin indicațiile de
stil `basis` și `grow`. O aranjare nu desenează nimic ea însăși.

![Un rând de căutare: o etichetă, o linie de introducere care ia restul și un buton](../../en/widgets/shots/horizontal-layout.svg)

## În marcaj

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

Întindeți caseta de dialog și crește doar linia de introducere. Un copil care nu spune nimic are `grow: 1` și împarte
în mod egal cu frații săi ce a rămas. O regulă a unei foi de stil spune același lucru pentru o clasă întreagă deodată:
`Dialog Button { basis: 10; grow: 0 }`.

Fiecare copil este la fel de înalt ca aranjarea. Rândul are înălțimea unu, așa că butonul este `flat`, pentru că umbra
unui buton are nevoie de un al doilea rând.

## În Python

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

Pe un widget deja construit, `merge_style({"basis": 10, "grow": 0})` adaugă indicațiile la ceea ce are.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `spacing` | `0` | Celulele goale dintre doi copii vizibili. |
| `justify` | `"start"` | `start`, `center` sau `end`: unde stau copiii când niciunul nu crește și nu umplu rândul. |

Fiecare copil poartă două indicații de stil, citite de aranjare:

| Indicație | Implicit | Ce este |
|---|---|---|
| `basis` | `0` | Celulele pe care le cere copilul, acordate primele, în ordine. |
| `grow` | `1` | Ponderea lui în ce rămâne după ce fiecare `basis` a fost acordat; `0` îl ține la `basis`. |

Un copil ascuns nu primește nici spațiu, nici spațiere. Restilizarea sau ascunderea unui copil îi aranjează din nou pe
ceilalți.

## Vedeți și

- [`HorizontalLayout` în referința bibliotecii](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md#aranjări)
