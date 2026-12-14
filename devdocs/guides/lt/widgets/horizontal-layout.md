<!-- source: c5561b764015 -->
# HorizontalLayout

Vaikai vienas šalia kito, iš kairės į dešinę, kiekvienas tokio pat aukščio kaip išdėstymas. Išdėstymas pats
apskaičiuoja kiekvieno vaiko plotį, todėl jo vaikams nenurodomi `x`, `width` ar `anchors`: kiekvienas vietos prašo
stiliaus užuominomis `basis` ir `grow`. Išdėstymas pats nieko nepiešia.

![Paieškos eilutė: užrašas, likusią vietą užimanti įvesties eilutė ir mygtukas](../../en/widgets/shots/horizontal-layout.svg)

## Žymėjime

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

Ištempkite dialogo langą, ir platėja tik įvesties eilutė. Vaikas, kuris nieko nenurodo, turi `grow: 1` ir tai, kas
lieka, po lygiai dalijasi su savo broliais. Stilių lapo taisyklė tai nurodo iškart visai klasei:
`Dialog Button { basis: 10; grow: 0 }`.

Kiekvienas vaikas yra tokio pat aukščio kaip išdėstymas. Eilutė yra vieno langelio aukščio, todėl mygtukas yra
`flat`, nes mygtuko šešėliui reikia antros eilutės.

## Python kalba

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

Jau sukurtam valdikliui `merge_style({"basis": 10, "grow": 0})` prideda užuominas prie tų, kurias jis jau turi.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `spacing` | `0` | Tušti langeliai tarp dviejų matomų vaikų. |
| `justify` | `"start"` | `start`, `center` arba `end`: kur stovi vaikai, kai nė vienas neplatėja ir jie neužpildo eilutės. |

Kiekvienas vaikas turi dvi stiliaus užuominas, kurias skaito išdėstymas:

| Užuomina | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `basis` | `0` | Langeliai, kurių vaikas prašo; jie skiriami pirmiausia, iš eilės. |
| `grow` | `1` | Jo svoris dalijant tai, kas lieka paskyrus visus `basis`; `0` palieka jį ties jo `basis`. |

Paslėptas vaikas negauna nei vietos, nei tarpo. Pakeitus vaiko stilių arba jį paslėpus, likusieji išdėstomi iš naujo.

## Taip pat žr.

- [`HorizontalLayout` bibliotekos žinyne](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md#išdėstymai)
