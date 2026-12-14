<!-- source: c5561b764015 -->
# HorizontalLayout

Gyermekek egymás mellett, balról jobbra, mindegyik olyan magas, mint az elrendezés. Az elrendezés minden gyermek
szélességét maga számítja ki, ezért a gyermekei nem kapnak `x`, `width` vagy `anchors` értéket: mindegyik a `basis`
és a `grow` stílustippel kér helyet. Az elrendezés maga semmit sem rajzol.

![Egy keresősor: egy címke, egy beviteli sor, amely a maradékot kitölti, és egy gomb](../../en/widgets/shots/horizontal-layout.svg)

## A jelölőnyelvben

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

Nyújtsa meg a párbeszédablakot, és csak a beviteli sor nő. Az a gyermek, amely semmit sem mond, `grow: 1` értéket
kap, és a maradékon egyenlően osztozik a testvéreivel. Egy stíluslapszabály egy egész osztályra egyszerre mondja
ki: `Dialog Button { basis: 10; grow: 0 }`.

Minden gyermek olyan magas, mint az elrendezés. A sor egy magas, ezért a gomb `flat`, mert egy gomb árnyékának
második sor kell.

## Pythonban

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

Egy már felépített widgeten a `merge_style({"basis": 10, "grow": 0})` hozzáadja a tippeket ahhoz, ami már megvan.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `spacing` | `0` | Üres cellák két látható gyermek között. |
| `justify` | `"start"` | `start`, `center` vagy `end`: hol állnak a gyermekek, ha egyikük sem nő, és nem töltik ki a sort. |

Minden gyermek két stílustippet hordoz, amelyeket az elrendezés olvas:

| Tipp | Alapérték | Mi ez |
|---|---|---|
| `basis` | `0` | A cellák, amelyeket a gyermek kér; ezeket kapja meg elsőként, sorrendben. |
| `grow` | `1` | A súlya abban, ami minden alapméret kiosztása után megmarad; `0` az alapméretén tartja. |

Egy rejtett gyermek nem kap helyet és térközt sem. Egy gyermek újrastílusozása vagy elrejtése újrarendezi a többit.

## Lásd még

- [`HorizontalLayout` a könyvtári referenciában](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md#elrendezések)
