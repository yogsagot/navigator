<!-- source: c5561b764015 -->
# HorizontalLayout

Lapsed kõrvuti, vasakult paremale, igaüks paigutusega sama kõrge. Paigutus arvutab välja iga lapse laiuse, nii et
selle lapsed ei võta `x`-i, `width`-i ega `anchors`-it: igaüks küsib ruumi stiilivihjetega `basis` ja `grow`.
Paigutus ise ei joonista midagi.

![Otsingurida: silt, ülejäänu võttev sisestusrida ja nupp](../../en/widgets/shots/horizontal-layout.svg)

## Märgistuses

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

Venitage dialoogiakent ja kasvab ainult sisestusrida. Laps, mis midagi ei ütle, on `grow: 1` ja jagab ülejäänut oma
õdedega võrdselt. Stiililehe reegel ütleb seda korraga tervele klassile: `Dialog Button { basis: 10; grow: 0 }`.

Iga laps on paigutusega sama kõrge. Rida on ühe kõrgune, seega on nupp `flat`, sest nupu vari vajab teist rida.

## Pythonis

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

Juba ehitatud vidinal lisab `merge_style({"basis": 10, "grow": 0})` vihjed sellele, mis tal juba on.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `spacing` | `0` | Tühjad lahtrid kahe nähtava lapse vahel. |
| `justify` | `"start"` | `start`, `center` või `end`: kuhu lapsed asetuvad, kui ükski neist ei kasva ja nad rida ei täida. |

Iga laps kannab kahte stiilivihjet, mida paigutus loeb:

| Vihje | Vaikimisi | Mis see on |
|---|---|---|
| `basis` | `0` | Lahtrid, mida laps küsib; antakse esimesena, järjekorras. |
| `grow` | `1` | Selle kaal selles, mis jääb üle, kui kõik põhisuurused on antud; `0` hoiab selle põhisuuruse juures. |

Peidetud laps ei saa ruumi ega vahet. Lapse stiili muutmine või peitmine paigutab ülejäänud uuesti.

## Vaata ka

- [`HorizontalLayout` teegi teatmikus](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md#paigutused)
