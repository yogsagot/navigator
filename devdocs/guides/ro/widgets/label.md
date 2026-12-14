<!-- source: b17231b80132 -->
# Label

Un titlu care aparține controlului de lângă el: `TLabel` din Turbo Vision. Litera sa marcată, sau un clic pe el, mută tastatura în controlul numit de `link`, iar eticheta se luminează cât timp acel control are tastatura.

![Două etichete lângă două linii de introducere într-o casetă de dialog](../../en/widgets/shots/label.svg)

## În marcaj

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

`link` primește un `id` din același document. Un titlu și linia sa, unul lângă altul, sunt destul de des întâlnite ca să aibă un widget propriu: [Field](field.md).

## În Python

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

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `text` | `""` | Titlul, cu o secvență `~A~` care marchează litera ce ajunge la el. |
| `align` | `"left"` | `left`, `center` sau `right`. |
| `link` | `None` | Controlul căruia îi aparține acest titlu; în marcaj, un `id` din același document. |

## Taste

| Tastă | Ce face |
|---|---|
| Alt+literă | Mută tastatura în controlul legat, litera fiind cea marcată cu `~` |

Un clic pe etichetă face același lucru. Eticheta însăși nu primește niciodată tastatura.

## Vedeți și

- [`Label` în referința bibliotecii](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
