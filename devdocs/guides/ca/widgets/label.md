<!-- source: b17231b80132 -->
# Label

Un rètol que pertany al control que té al costat: el `TLabel` de Turbo Vision. La seva lletra marcada, o un clic
damunt seu, porta el teclat al control que anomena el seu `link`, i s'il·lumina mentre aquell control té el teclat.

![Dues etiquetes al costat de dues línies d'entrada en un quadre de diàleg](../../en/widgets/shots/label.svg)

## En marcatge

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

`link` pren un `id` del mateix document. Un rètol i la seva línia l'un al costat de l'altre és prou habitual per tenir
un giny propi: [Field](field.md).

## En Python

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

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `text` | `""` | El rètol, amb un tram `~A~` que marca la lletra que hi porta. |
| `align` | `"left"` | `left`, `center` o `right`. |
| `link` | `None` | El control al qual pertany aquest rètol; en marcatge, un `id` del mateix document. |

## Tecles

| Tecla | Què fa |
|---|---|
| Alt+lletra | Porta el teclat al control vinculat; la lletra és la que marca `~` |

Un clic sobre l'etiqueta fa el mateix. L'etiqueta mateixa no pren mai el teclat.

## Vegeu també

- [`Label` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
