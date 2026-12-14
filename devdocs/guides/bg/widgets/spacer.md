<!-- source: 150e2eb92d86 -->
# Spacer

Празно място: уиджет, който запълва областта си с фона си и с нищо друго. В подредба той заема мястото, което е
останало, и раздалечава съседите си. Тук той държи *Help* отляво в ред бутони, а *OK* и *Cancel* — отдясно.

![Диалогов прозорец, чиито бутони стоят раздалечени: Help отляво, OK и Cancel отдясно](../../en/widgets/shots/spacer.svg)

## В маркирането

Бутоните искат своята ширина (`basis`) и никакъв дял от останалото (`grow: 0`); запълването не казва нищо, затова
расте.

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

## В Python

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

## Свойства

Няма собствени. Изрисува се с фона на изчисления си стил, така че правило в стиловия лист или `inline_style` може да
го оцвети; в подредба той приема подсказките `basis` и `grow`, които приема всеки дъщерен уиджет (`grow` е 1, освен
ако не е зададено друго).

`Spacer` е написан само на Python: обикновен подклас на `Widget` с `render`, без половина с маркиране. Това е
най-малкият пример за компонент, който е само Python.

## Вижте също

- [`Spacer` в справочника на библиотеката](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Компоненти](../08-components.md)
