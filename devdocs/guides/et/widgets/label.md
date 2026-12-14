<!-- source: b17231b80132 -->
# Label

Pealdis, mis kuulub kõrvalolevale juhtelemendile: Turbo Visioni `TLabel`. Selle märgitud täht või klõps sellel viib
klaviatuuri juhtelementi, mille nimetab selle `link`, ja see süttib, kui sellel juhtelemendil on klaviatuur.

![Kaks pealdist kahe sisestusrea kõrval dialoogiaknas](../../en/widgets/shots/label.svg)

## Märgistuses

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

`link` võtab `id` samast dokumendist. Pealdis ja selle rida kõrvuti on piisavalt levinud, et sellel on oma vidin:
[Field](field.md).

## Pythonis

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

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `text` | `""` | Pealdis, milles üks `~A~` märgib tähe, mis selleni jõuab. |
| `align` | `"left"` | `left`, `center` või `right`. |
| `link` | `None` | Juhtelement, millele see pealdis kuulub; märgistuses `id` samast dokumendist. |

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| Alt+täht | Viib klaviatuuri seotud juhtelementi; täht on see, mille `~` märgib |

Klõps pealdisel teeb sama. Pealdis ise ei võta kunagi klaviatuuri.

## Vaata ka

- [`Label` teegi teatmikus](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
