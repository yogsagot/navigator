<!-- source: c5561b764015 -->
# HorizontalLayout

Еншілес виджеттер қатар, солдан оңға қарай, әрқайсысы орналасудың биіктігіндей. Орналасу әр еншілес виджеттің енін өзі есептейді, сондықтан оның еншілес виджеттері `x`, `width` немесе `anchors` алмайды: әрқайсысы орынды `basis` және `grow` стиль нұсқаулары арқылы сұрайды. Орналасу өзі ештеңе сызбайды.

![Іздеу жолы: жазу, қалған орынды алатын енгізу жолы және батырма](../../en/widgets/shots/horizontal-layout.svg)

## Белгілеуде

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

Диалог терезесін созсаңыз, тек енгізу жолы ұлғаяды. Ештеңе айтпайтын еншілес виджеттің мәні `grow: 1` болады және ол қалған орынды бауырлас виджеттерімен тең бөліседі. Стильдер кестесінің ережесі мұны бүкіл класс үшін бірден айтады: `Dialog Button { basis: 10; grow: 0 }`.

Әр еншілес виджет орналасудың биіктігіндей. Жол бір жол биіктігінде, сондықтан батырма `flat`, себебі батырманың көлеңкесіне екінші жол керек.

## Python-да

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

Әлдеқашан құрылған виджетте `merge_style({"basis": 10, "grow": 0})` нұсқауларды оның барына қосады.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `spacing` | `0` | Көрінетін екі еншілес виджет арасындағы бос ұяшықтар. |
| `justify` | `"start"` | `start`, `center` немесе `end`: ешбірі ұлғаймағанда және олар жолды толтырмағанда, еншілес виджеттер қай жерде тұрады. |

Әр еншілес виджетте орналасу оқитын екі стиль нұсқауы болады:

| Нұсқау | Әдепкі | Бұл не |
|---|---|---|
| `basis` | `0` | Еншілес виджет сұрайтын ұяшықтар, бірінші кезекте, ретімен беріледі. |
| `grow` | `1` | Әр `basis` берілгеннен кейін қалған орындағы оның салмағы; `0` оны `basis` өлшемінде қалдырады. |

Жасырын еншілес виджет орын да, аралық та алмайды. Еншілес виджеттің стилін өзгерту немесе оны жасыру қалғандарын қайта орналастырады.

## Сондай-ақ қараңыз

- [`HorizontalLayout` кітапхана анықтамалығында](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md#орналасулар)
