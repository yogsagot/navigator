<!-- source: c5561b764015 -->
# HorizontalLayout

Дъщерни уиджети един до друг, отляво надясно, всеки с височината на подредбата. Подредбата изчислява ширината на всеки
дъщерен уиджет, така че те не приемат `x`, `width` или `anchors`: всеки иска място с подсказките за стила `basis` и
`grow`. Подредбата сама не рисува нищо.

![Ред за търсене: надпис, поле за въвеждане, което заема останалото, и бутон](../../en/widgets/shots/horizontal-layout.svg)

## В маркирането

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Разтегнете диалоговия прозорец и само полето за въвеждане расте. Дъщерен уиджет, който не казва нищо, има `grow: 1` и
дели останалото поравно със съседите си. Правило в стиловия лист го казва наведнъж за цял клас:
`Dialog Button { basis: 10; grow: 0 }`.

Всеки дъщерен уиджет е висок колкото подредбата. Редът е висок едно, затова бутонът е `flat`: сянката на бутона се
нуждае от втори ред.

## В Python

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

Върху уиджет, който вече е изграден, `merge_style({"basis": 10, "grow": 0})` добавя подсказките към това, което има.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `spacing` | `0` | Празни клетки между два видими дъщерни уиджета. |
| `justify` | `"start"` | `start`, `center` или `end`: къде стоят дъщерните уиджети, когато никой от тях не расте и не запълват реда. |

Всеки дъщерен уиджет носи две подсказки за стила, които подредбата чете:

| Подсказка | По подразбиране | Какво е |
|---|---|---|
| `basis` | `0` | Клетките, които уиджетът иска, отпуснати първи, по ред. |
| `grow` | `1` | Теглото му в това, което остава, след като всеки е получил исканото; `0` го оставя на исканото. |

Скрит дъщерен уиджет не получава нито място, нито разстояние. Промяната на стила или скриването на дъщерен уиджет
подрежда останалите наново.

## Вижте също

- [`HorizontalLayout` в справочника на библиотеката](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md#подредби)
