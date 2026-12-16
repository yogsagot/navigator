<!-- source: b17231b80132 -->
# Label

Yfirskrift sem tilheyrir stýringunni við hlið hennar: `TLabel` úr Turbo Vision. Merktur stafur hennar, eða smellur á
hana, setur lyklaborðið í stýringuna sem `link` hennar nefnir, og hún lýsist upp meðan sú stýring hefur lyklaborðið.

![Tveir merkimiðar við hlið tveggja innsláttarlína í svarglugga](../../en/widgets/shots/label.svg)

## Í ívafi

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

`link` tekur `id` úr sama skjali. Yfirskrift og lína hlið við hlið er nógu algengt til að eiga sér eigin
viðmótshluta: [Field](field.md).

## Í Python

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

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `text` | `""` | Yfirskriftin, með einni `~A~`-runu sem merkir stafinn sem nær í hana. |
| `align` | `"left"` | `left`, `center` eða `right`. |
| `link` | `None` | Stýringin sem þessi yfirskrift tilheyrir; í ívafi, `id` úr sama skjali. |

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Alt+stafur | Setur lyklaborðið í tengdu stýringuna, stafurinn er sá sem `~` merkir |

Smellur á merkimiðann gerir það sama. Merkimiðinn sjálfur tekur aldrei lyklaborðið.

## Sjá einnig

- [`Label` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
