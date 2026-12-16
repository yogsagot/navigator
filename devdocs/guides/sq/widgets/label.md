<!-- source: b17231b80132 -->
# Label

Një titull që i përket kontrollit pranë tij: `TLabel` i Turbo Vision. Shkronja e tij e shënuar, ose një klikim mbi të, e çon tastierën te kontrolli që emërton `link` i tij, dhe ndriçohet ndërsa ai kontroll ka tastierën.

![Dy etiketa pranë dy rreshtave të futjes në një kuti dialogu](../../en/widgets/shots/label.svg)

## Në shënjim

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

`link` merr një `id` nga i njëjti dokument. Një titull dhe rreshti i tij krah për krah janë aq të zakonshëm sa kanë një widget më vete: [Field](field.md).

## Në Python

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

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `text` | `""` | Titulli, me një varg `~A~` që shënon shkronjën që e arrin. |
| `align` | `"left"` | `left`, `center` ose `right`. |
| `link` | `None` | Kontrolli të cilit i përket ky titull; në shënjim, një `id` nga i njëjti dokument. |

## Tastet

| Tasti | Çfarë bën |
|---|---|
| Alt+shkronja | E çon tastierën te kontrolli i lidhur; shkronja është ajo që shënon `~` |

Një klikim mbi etiketën bën të njëjtën gjë. Vetë etiketa nuk e merr kurrë tastierën.

## Shihni edhe

- [`Label` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
