<!-- source: 150e2eb92d86 -->
# Spacer

Бош орун: өз аянтын өз фону менен толтурган, башка эч нерсе кылбаган виджет. Жайгаштырууда ал калган орунду ээлеп, кошуналарын бири-биринен алыстатат. Бул жерде ал баскычтар катарында *Help* баскычын сол жакта, *OK* жана *Cancel* баскычтарын оң жакта кармайт.

![Баскычтары бөлүнүп турган диалог: Help сол жакта, OK жана Cancel оң жакта](../../en/widgets/shots/spacer.svg)

## Белгилөөдө

Баскычтар өз кеңдигин (`basis`) сурашат жана калгандан үлүш сурашпайт (`grow: 0`); спейсер эч нерсе айтпайт, ошондуктан ал чоңоёт.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## Python'до

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## Касиеттер

Өзүнүн касиеттери жок. Ал чечилген стилинин фонунда тартылат, ошондуктан стилдер таблицасынын эрежеси же `inline_style` аны боёй алат; жайгаштырууда ал каалаган бала алган `basis` жана `grow` кеңештерин алат (башкача айтылбаса, `grow` 1ге барабар).

`Spacer` Python'до гана жазылган: `render` методу бар кадимки `Widget` туунду классы, белгилөө жарымы жок. Бул Python'дон гана турган компоненттин эң кичине мисалы.

## Ошондой эле караңыз

- [`Spacer` китепкананын маалымдамасында](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Компоненттер](../08-components.md)
