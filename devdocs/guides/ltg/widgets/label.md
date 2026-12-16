<!-- source: b17231b80132 -->
# Label

Paraksts, kurs pīdar vadeiklai blakus: Turbo Vision `TLabel`. Juo atzeimātais burts voi klikšķs iz juo līk tastaturu vadeiklā, kuru nūsauc juo `link`, i jis izagaismoj, kamār tai vadeiklai ir tastatura.

![Divi paraksti blakus divom īvodrindom dialogā](../../en/widgets/shots/label.svg)

## Īzeimēšonā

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

`link` pajem `id` nu tuo poša dokumenta. Paraksts i juo rinda blakus ir tik bīži, ka jim ir sovs lūgreiks: [Field](field.md).

## Python kodā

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

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `text` | `""` | Paraksts ar vīnu `~A~` puosmu, kurs atzeimoj burtu, ar kū jū sasnīdz. |
| `align` | `"left"` | `left`, `center` voi `right`. |
| `link` | `None` | Vadeikla, kurai pīdar itys paraksts; īzeimēšonā `id` nu tuo poša dokumenta. |

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| Alt+burts | Līk tastaturu pīsaisteitajā vadeiklā; burts ir tys, kuru atzeimoj `~` |

Klikšķs iz paraksta dora tū pošu. Pats paraksts nikod napajem tastaturu.

## Verīs ari

- [`Label` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
