<!-- source: b17231b80132 -->
# Label

Teksti, joka kuuluu viereiselle ohjausobjektille: Turbo Visionin `TLabel`. Sen merkitty kirjain tai napsautus siihen
siirtää näppäimistön ohjausobjektiin, jonka sen `link` nimeää, ja teksti korostuu, kun näppäimistö on siinä
ohjausobjektissa.

![Kaksi nimiötä kahden syöttörivin vieressä valintaikkunassa](../../en/widgets/shots/label.svg)

## Merkintäkielellä

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` ottaa saman dokumentin `id`:n. Teksti ja sen rivi rinnakkain on niin yleinen, että sille on oma widgetinsä:
[Field](field.md).

## Pythonilla

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `text` | `""` | Teksti, jossa yksi `~A~`-jakso merkitsee kirjaimen, joka tavoittaa sen. |
| `align` | `"left"` | `left`, `center` tai `right`. |
| `link` | `None` | Ohjausobjekti, jolle tämä teksti kuuluu; merkintäkielessä saman dokumentin `id`. |

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Alt+kirjain | Siirtää näppäimistön linkitettyyn ohjausobjektiin; kirjain on se, jonka `~` merkitsee |

Napsautus nimiöön tekee saman. Nimiö itse ei koskaan ota näppäimistöä.

## Katso myös

- [`Label` kirjastoviitteessä](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
