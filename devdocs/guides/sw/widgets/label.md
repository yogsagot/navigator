<!-- source: b17231b80132 -->
# Label

Maelezo yanayomilikiwa na kidhibiti kilicho kando yake: `TLabel` ya Turbo Vision. Herufi yake iliyowekwa alama, au kuibofya, huweka kibodi kwenye kidhibiti ambacho `link` yake inakitaja, na huwaka wakati kidhibiti hicho kina kibodi.

![Lebo mbili kando ya mistari miwili ya kuingiza katika kisanduku cha mazungumzo](../../en/widgets/shots/label.svg)

## Katika markup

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

`link` hupokea `id` kutoka hati ileile. Maelezo na mstari wake kando kwa kando ni jambo la kawaida kiasi cha kuwa na wijeti yake yenyewe: [Field](field.md).

## Katika Python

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

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `text` | `""` | Maelezo, yenye kipande kimoja `~A~` kinachoonyesha herufi inayoyafikia. |
| `align` | `"left"` | `left`, `center` au `right`. |
| `link` | `None` | Kidhibiti ambacho maelezo haya ni yake; katika markup, `id` kutoka hati ileile. |

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| Alt+herufi | Huweka kibodi kwenye kidhibiti kilichounganishwa, herufi ikiwa ile ambayo `~` inaiwekea alama |

Kubofya lebo hufanya vivyo hivyo. Lebo yenyewe haichukui kibodi kamwe.

## Tazama pia

- [`Label` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
