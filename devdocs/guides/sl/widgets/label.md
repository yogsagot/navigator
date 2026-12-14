<!-- source: b17231b80132 -->
# Label

Napis, ki pripada kontrolniku ob njem: `TLabel` iz Turbo Visiona. Njegova označena črka ali klik nanj postavi
tipkovnico v kontrolnik, ki ga navede njegov `link`, napis pa zasveti, dokler ima ta kontrolnik tipkovnico.

![Dva napisa ob dveh vnosnih vrsticah v pogovornem oknu](../../en/widgets/shots/label.svg)

## V oznakah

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

`link` sprejme `id` iz istega dokumenta. Napis in vrstica drug ob drugem sta dovolj pogosta, da imata lasten gradnik:
[Field](field.md).

## V Pythonu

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

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `text` | `""` | Napis z enim odsekom `~A~`, ki označuje črko, s katero se ga doseže. |
| `align` | `"left"` | `left`, `center` ali `right`. |
| `link` | `None` | Kontrolnik, kateremu ta napis pripada; v oznakah `id` iz istega dokumenta. |

## Tipke

| Tipka | Kaj naredi |
|---|---|
| Alt+črka | Postavi tipkovnico v povezani kontrolnik; črka je tista, ki jo označi `~` |

Klik na napis naredi isto. Sam napis nikoli ne prevzame tipkovnice.

## Glejte tudi

- [`Label` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
