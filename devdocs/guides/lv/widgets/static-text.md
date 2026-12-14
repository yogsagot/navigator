<!-- source: ca0c83f4b971 -->
# StaticText

Teksta bloks, kas pārnesas jaunā rindā un nekad nesaņem tastatūru: Turbo Vision `TStaticText`. Tajā ieliek paša dialoga vārdus. Paraksts, kas pieder vadīklai un fokusē to, ir nevis šis, bet [Label](label.md).

![Statisks teksts dialogā: pārnesta rindkopa un centrēta rinda](../../en/widgets/shots/static-text.svg)

## Iezīmēšanā

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` ir vienu rindu augsts, ja vien nav norādīts citādi: pārnesamam tekstam dodiet `height`.

## Python kodā

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

To, ko tas saka, maina, piešķirot `text`; tas pārzīmējas.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `text` | `""` | Teksts. Tajā var būt jaunas rindas un viens posms `~A~`, kas tiek zīmēts īsinājumtaustiņa krāsā. |
| `align` | `"left"` | `left`, `center` vai `right`, katrai rindai atsevišķi. |
| `wrap` | `False` | Pārnes rindu, kas garāka par logrīku, uz nākamo; izslēgts, rinda tiek apgriezta. |
| `links` | `False` | Raksta tekstā esošu `http://` vai `https://` adresi kā hipersaiti, ko terminālis var atvērt. |

## Skatīt arī

- [`StaticText` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
