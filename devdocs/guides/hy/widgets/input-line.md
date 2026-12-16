<!-- source: c5da391243bf -->
# InputLine

Խմբագրվող տեքստի մեկ տող՝ տեքստային կուրսորով (caret). Turbo Vision-ի `TInputLine`-ը։ Սովորաբար այն գտնվում է երկխոսության պատուհանում, հաճախ՝ [Field](field.md)-ի ներսում, որն ավելացնում է մակագրություն և պատմության կոճակ։

![Մուտքագրման տող երկխոսության պատուհանում՝ «readme.txt» տեքստով](../../en/widgets/shots/input-line.svg)

## Նշագրման մեջ

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` հատկությունը ստանում է սկզբնական արժեք, բայց երբեք չի կապվում. վիջեթն այն նշանակում է յուրաքանչյուր ստեղնսեղմման ժամանակ։ Սկզբնական տեքստը տվեք Python-ից (`dialog.new_name.value = "readme.txt"`) կամ կոնստրուկտորի անվանված արգումենտով (keyword)։

## Python-ում

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

Տեքստը հետ կարդացեք `accept()`-ից կամ երկխոսության պատուհանի պատասխանելուց հետո. `name.value`։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `value` | `""` | Տեքստը։ Ստանում է սկզբնական արժեք, երբեք չի կապվում։ |
| `max_length` | `0` | Ընդունվող ամենաերկար տեքստը. `0`՝ առանց սահմանափակման։ |
| `password` | `False` | Յուրաքանչյուր նիշ ցույց է տալիս որպես `*` և դրանից ոչինչ չի պատճենում։ |

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Left, Right, Home, End | Տեղաշարժում են տեքստային կուրսորը. Ctrl+Left/Right՝ բառերով, Shift-ով՝ ընտրում են |
| Backspace, Delete | Ջնջում են նիշը կամ ընտրվածը |
| Ctrl+Insert, Ctrl+C | Պատճենում են ընտրվածը |
| Shift+Insert, Ctrl+V | Տեղադրում են |
| Down | Բացում է պատմությունը, երբ տողն այն ունի |

Սեղմումը տեքստային կուրսորը դնում է մկնիկի ցուցիչի տակ, քաշելը ընտրում է, իսկ կրկնակի սեղմումը ընտրում է բառը։

## Տե՛ս նաև

- [`InputLine` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
