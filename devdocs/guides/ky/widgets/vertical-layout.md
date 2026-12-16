<!-- source: 61af99a2ba22 -->
# VerticalLayout

Балдар бири-биринин астында, үстүнөн ылдый, ар бири жайгаштыруунун туурасындай. Жайгаштыруу ар бир баланын
бийиктигин өзү эсептейт, ошондуктан анын балдары `y`, `height` же `anchors` алышпайт: ар бири `basis` жана `grow`
стиль кеңештери менен орун сурайт. Жайгаштыруу өзү эч нерсе тартпайт.

![Белгилери бар киргизүү саптарынын мамычасы, анын этегинде баскычтар катары](../../en/widgets/shots/vertical-layout.svg)

## Белгилөөдө

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

Ар бир баланын туруктуу basis'и жана `grow: 0` бар, калган орунду ээлеген бош белгиден башка: диалогду бийигирээк
кылыңыз, ошондо баскычтар этегинде калат. Жайгаштыруунун ичиндеги жайгаштыруу — кутучаны саптардан жана мамычалардан
куруунун жолу.

## Python'до

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `spacing` | `0` | Эки көрүнгөн баланын ортосундагы бош саптар. |
| `justify` | `"start"` | `start`, `center` же `end`: эч бири чоңойбогондо жана алар мамычаны толтурбаганда балдар кайда турат. |

Ар бир бала жайгаштыруу окуучу эки стиль кеңешин алып жүрөт:

| Кеңеш | Демейки | Эмне |
|---|---|---|
| `basis` | `0` | Бала сураган саптар, биринчи кезекте, тартиби менен берилет. |
| `grow` | `1` | Ар бир basis берилгенден кийин калган орундагы анын салмагы; `0` аны basis'инде калтырат. |

Жашырылган бала орун да, аралык да албайт, ошондуктан аны жашыруу боштукту жабат. Сапсыз калган бала өзүнөн мурункуларды
кысуунун ордуна нөлгө чейин кичирейтилет.

## Ошондой эле караңыз

- [`VerticalLayout` китепкананын маалымдамасында](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md#жайгаштыруулар)
