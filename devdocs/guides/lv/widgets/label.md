<!-- source: b17231b80132 -->
# Label

Paraksts, kas pieder blakus esošajai vadīklai: Turbo Vision `TLabel`. Tā iezīmētais burts vai klikšķis uz tā ieliek
tastatūru vadīklā, ko nosauc tā `link`, un tas izgaismojas, kamēr šai vadīklai ir tastatūra.

![Divi paraksti blakus divām ievades rindām dialogā](../../en/widgets/shots/label.svg)

## Iezīmēšanā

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

`link` pieņem `id` no tā paša dokumenta. Paraksts un tā rinda blakus ir tik bieži sastopami, ka tiem ir savs logrīks:
[Field](field.md).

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

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `text` | `""` | Paraksts ar vienu `~A~` posmu, kas iezīmē burtu, ar kuru to sasniedz. |
| `align` | `"left"` | `left`, `center` vai `right`. |
| `link` | `None` | Vadīkla, kurai šis paraksts pieder; iezīmēšanā -- `id` no tā paša dokumenta. |

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Alt+burts | Ieliek tastatūru piesaistītajā vadīklā; burts ir tas, ko iezīmē `~` |

Klikšķis uz paraksta dara to pašu. Pats paraksts tastatūru nekad nepaņem.

## Skatīt arī

- [`Label` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
