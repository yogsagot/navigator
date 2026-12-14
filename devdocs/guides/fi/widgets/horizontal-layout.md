<!-- source: c5561b764015 -->
# HorizontalLayout

Lapset rinnakkain vasemmalta oikealle, kukin asettelun korkuinen. Asettelu laskee jokaisen lapsen leveyden, joten sen
lapset eivät ota `x`-, `width`- eikä `anchors`-arvoa: kukin pyytää tilaa tyylivihjeillä `basis` ja `grow`. Asettelu
ei piirrä itse mitään.

![Hakurivi: nimiö, loput tilasta vievä syöttörivi ja painike](../../en/widgets/shots/horizontal-layout.svg)

## Merkintäkielellä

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

Venytä valintaikkunaa, niin vain syöttörivi kasvaa. Lapsella, joka ei sano mitään, on `grow: 1`, ja se jakaa
jäljelle jäävän tasan sisarustensa kanssa. Tyylitiedoston sääntö sanoo sen koko luokalle kerralla:
`Dialog Button { basis: 10; grow: 0 }`.

Jokainen lapsi on asettelun korkuinen. Rivi on yhden korkuinen, joten painike on `flat`, koska painikkeen varjo
tarvitsee toisen rivin.

## Pythonilla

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

Jo rakennetussa widgetissä `merge_style({"basis": 10, "grow": 0})` lisää vihjeet siihen, mitä sillä jo on.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `spacing` | `0` | Tyhjät solut kahden näkyvän lapsen välissä. |
| `justify` | `"start"` | `start`, `center` tai `end`: missä lapset ovat, kun mikään niistä ei kasva eivätkä ne täytä riviä. |

Kullakin lapsella on kaksi tyylivihjettä, jotka asettelu lukee:

| Vihje | Oletus | Mikä se on |
|---|---|---|
| `basis` | `0` | Solut, joita lapsi pyytää; ne myönnetään ensin, järjestyksessä. |
| `grow` | `1` | Sen paino siinä, mitä jää jäljelle, kun jokainen basis on myönnetty; `0` pitää sen basis-koossaan. |

Piilotettu lapsi ei saa tilaa eikä väliä. Lapsen tyylin muuttaminen tai piilottaminen järjestää muut uudelleen.

## Katso myös

- [`HorizontalLayout` kirjastoviitteessä](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md#asettelut)
