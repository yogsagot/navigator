<!-- source: b17231b80132 -->
# Label

Ondoko kontrolari dagokion etiketa: Turbo Vision-en `TLabel`. Bere letra markatuak, edo haren gaineko klik batek, teklatua bere `link` propietateak izendatzen duen kontrolean jartzen du, eta kontrol horrek teklatua duen bitartean argiztatuta geratzen da.

![Bi etiketa bi sarrera-lerroren ondoan elkarrizketa-koadro batean](../../en/widgets/shots/label.svg)

## Markaketan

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

`link` propietateak dokumentu bereko `id` bat hartzen du. Etiketa bat eta bere lerroa elkarren ondoan hain ohikoak dira, non widget propioa baitute: [Field](field.md).

## Pythonen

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

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `text` | `""` | Etiketa, hara iristeko letra markatzen duen `~A~` zati bakarrarekin. |
| `align` | `"left"` | `left`, `center` edo `right`. |
| `link` | `None` | Etiketa hau zein kontrolari dagokion; markaketan, dokumentu bereko `id` bat. |

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| Alt+letra | Teklatua lotutako kontrolean jartzen du; letra `~` ikurrak markatzen duena da |

Etiketaren gaineko klik batek gauza bera egiten du. Etiketak berak ez du inoiz teklatua hartzen.

## Ikusi hauek ere

- [`Label` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
