<!-- source: b17231b80132 -->
# Label

Навиштаҷоте, ки ба унсури идоракунии паҳлӯяш тааллуқ дорад: `TLabel`-и Turbo Vision. Ҳарфи нишондодашудаи он ё зер
кардан дар он клавиатураро ба унсури идоракуние, ки `link`-и он ном мебарад, мегузорад, ва то даме ки он унсур
клавиатураро дорад, навиштаҷот равшан мешавад.

![Ду навиштаҷот дар паҳлӯи ду сатри ворид дар равзанаи гуфтугӯ](../../en/widgets/shots/label.svg)

## Дар нишонагузорӣ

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

`link` `id`-еро аз ҳамон ҳуҷҷат мегирад. Навиштаҷот ва сатри он дар паҳлӯи ҳам он қадар маъмул аст, ки виҷети худро
дорад: [Field](field.md).

## Дар Python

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

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `text` | `""` | Навиштаҷот, бо як пораи `~A~`, ки ҳарферо нишон медиҳад, ки ба он мерасад. |
| `align` | `"left"` | `left`, `center` ё `right`. |
| `link` | `None` | Унсури идоракуние, ки ин навиштаҷот ба он тааллуқ дорад; дар нишонагузорӣ `id`-е аз ҳамон ҳуҷҷат. |

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Alt+ҳарф | Клавиатураро ба унсури идоракунии пайвастшуда мегузорад; ҳарф ҳамон аст, ки `~` нишон медиҳад |

Зер кардан дар навиштаҷот ҳамин корро мекунад. Худи навиштаҷот ҳеҷ гоҳ клавиатураро намегирад.

## Инчунин нигаред

- [`Label` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
