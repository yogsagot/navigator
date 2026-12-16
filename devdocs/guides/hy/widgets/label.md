<!-- source: b17231b80132 -->
# Label

Մակագրություն, որը պատկանում է իր կողքի կառավարման տարրին. Turbo Vision-ի `TLabel` դասը։ Նրա նշված տառը կամ նրա վրա սեղմումը ստեղնաշարը տեղափոխում է այն կառավարման տարր, որը նշում է իր `link`-ը, և այն լուսավորվում է, քանի դեռ այդ տարրի մոտ է ստեղնաշարը։

![Երկու պիտակ երկու մուտքագրման տողի կողքին երկխոսության պատուհանում](../../en/widgets/shots/label.svg)

## Նշագրման մեջ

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

`link`-ը ընդունում է նույն փաստաթղթի `id`։ Մակագրությունը և նրա տողը կողք կողքի այնքան հաճախ են հանդիպում, որ առանձին վիջեթ ունեն՝ [Field](field.md)։

## Python-ում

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

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `text` | `""` | Մակագրությունը՝ մեկ `~A~` հատվածով, որը նշում է դրան հասնող տառը։ |
| `align` | `"left"` | `left`, `center` կամ `right`։ |
| `link` | `None` | Կառավարման տարրը, որին պատկանում է այս մակագրությունը. նշագրման մեջ՝ նույն փաստաթղթի `id`։ |

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Alt+տառ | Ստեղնաշարը տեղափոխում է կապված կառավարման տարր. տառն այն է, որը նշում է `~`-ը |

Պիտակի վրա սեղմումն անում է նույնը։ Պիտակն ինքը երբեք ստեղնաշարը չի վերցնում։

## Տե՛ս նաև

- [`Label` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
