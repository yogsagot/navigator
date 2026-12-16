<!-- source: c5561b764015 -->
# HorizontalLayout

Haurrak elkarren ondoan, ezkerretik eskuinera, bakoitza antolamenduaren altuera berekoa. Antolamenduak haur bakoitzaren zabalera kalkulatzen du, beraz haren haurrek ez dute `x`, `width` edo `anchors` hartzen: bakoitzak `basis` eta `grow` estilo-aholkuekin eskatzen du lekua. Antolamendu batek ez du ezer margotzen berak.

![Bilaketa-errenkada bat: etiketa bat, gainerako lekua hartzen duen sarrera-lerro bat eta botoi bat](../../en/widgets/shots/horizontal-layout.svg)

## Markaketan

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

Luzatu elkarrizketa-koadroa, eta sarrera-lerroa bakarrik handitzen da. Ezer esaten ez duen haur batek `grow: 1` du, eta gelditzen dena berdin banatzen du bere anai-arrebekin. Estilo-orriko arau batek klase oso batentzat esaten du aldi berean: `Dialog Button { basis: 10; grow: 0 }`.

Haur bakoitza antolamenduaren altuera berekoa da. Errenkadak altuera bat du, beraz botoia `flat` da, botoi baten itzalak bigarren errenkada bat behar baitu.

## Pythonen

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

Dagoeneko eraikita dagoen widget batean, `merge_style({"basis": 10, "grow": 0})` deiak aholkuak gehitzen dizkio lehendik duenari.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `spacing` | `0` | Ikusgai dauden bi haurren arteko gelaxka hutsak. |
| `justify` | `"start"` | `start`, `center` edo `end`: haurrak non kokatzen diren, haietako bat ere handitzen ez denean eta errenkada betetzen ez dutenean. |

Haur bakoitzak bi estilo-aholku ditu, antolamenduak irakurtzen dituenak:

| Aholkua | Lehenetsia | Zer den |
|---|---|---|
| `basis` | `0` | Haurrak eskatzen dituen gelaxkak, lehenik ematen direnak, ordenan. |
| `grow` | `1` | Haren pisua basis guztiak eman ondoren gelditzen denean; `0` balioak bere basis-ean mantentzen du. |

Ezkutatutako haur batek ez du ez lekurik ez tarterik jasotzen. Haur baten estiloa aldatzeak edo hura ezkutatzeak gainerakoak berriro antolatzen ditu.

## Ikusi hauek ere

- [`HorizontalLayout` liburutegiaren erreferentzian](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md#antolamenduak)
