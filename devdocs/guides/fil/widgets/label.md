<!-- source: b17231b80132 -->
# Label

Isang caption na pag-aari ng control sa tabi nito: ang `TLabel` ng Turbo Vision. Ang minarkahang titik nito, o ang click dito, ay naglalagay ng keyboard sa control na pinangangalanan ng `link` nito, at umiilaw ito habang nasa control na iyon ang keyboard.

![Dalawang label sa tabi ng dalawang input line sa isang dialog box](../../en/widgets/shots/label.svg)

## Sa markup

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

Tumatanggap ang `link` ng isang `id` mula sa parehong dokumento. Sapat na karaniwan ang caption at ang linya nito na magkatabi upang magkaroon ng sariling widget: [Field](field.md).

## Sa Python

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

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `text` | `""` | Ang caption, na may isang `~A~` na nagmamarka ng titik na umaabot dito. |
| `align` | `"left"` | `left`, `center` o `right`. |
| `link` | `None` | Ang control na pinag-aarian ng caption na ito; sa markup, isang `id` mula sa parehong dokumento. |

## Mga key

| Key | Ginagawa nito |
|---|---|
| Alt+letter | Inilalagay ang keyboard sa naka-link na control, ang titik ay ang minarkahan ng `~` |

Ganoon din ang ginagawa ng click sa label. Hindi kailanman kinukuha ng label mismo ang keyboard.

## Tingnan din

- [`Label` sa sanggunian ng library](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
