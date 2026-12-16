<!-- source: c5561b764015 -->
# HorizontalLayout

Балдар катар, солдон оңго, ар бири жайгаштыруунун бийиктигиндей. Жайгаштыруу ар бир баланын туурасын өзү эсептейт,
ошондуктан анын балдары `x`, `width` же `anchors` алышпайт: ар бири `basis` жана `grow` стиль кеңештери менен орун
сурайт. Жайгаштыруу өзү эч нерсе тартпайт.

![Издөө сабы: белги, калган орунду ээлеген киргизүү сабы жана баскыч](../../en/widgets/shots/horizontal-layout.svg)

## Белгилөөдө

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

Диалогду чоюңуз, ошондо киргизүү сабы гана чоңоёт. Эч нерсе айтпаган бала `grow: 1` алат жана калган орунду бир
туугандары менен тең бөлүшөт. Стилдер таблицасынын эрежеси муну бүтүндөй класс үчүн бир жолу айтат:
`Dialog Button { basis: 10; grow: 0 }`.

Ар бир бала жайгаштыруунун бийиктигиндей. Катар бир сап бийик, ошондуктан баскыч `flat`, анткени баскычтын көлөкөсүнө
экинчи сап керек.

## Python'до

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

Мурунтан курулган виджетте `merge_style({"basis": 10, "grow": 0})` кеңештерди анда барларына кошот.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `spacing` | `0` | Эки көрүнгөн баланын ортосундагы бош уячалар. |
| `justify` | `"start"` | `start`, `center` же `end`: эч бири чоңойбогондо жана алар катарды толтурбаганда балдар кайда турат. |

Ар бир бала жайгаштыруу окуучу эки стиль кеңешин алып жүрөт:

| Кеңеш | Демейки | Эмне |
|---|---|---|
| `basis` | `0` | Бала сураган уячалар, биринчи кезекте, тартиби менен берилет. |
| `grow` | `1` | Ар бир basis берилгенден кийин калган орундагы анын салмагы; `0` аны basis'инде калтырат. |

Жашырылган бала орун да, аралык да албайт. Баланын стилин өзгөртүү же аны жашыруу калгандарын кайра жайгаштырат.

## Ошондой эле караңыз

- [`HorizontalLayout` китепкананын маалымдамасында](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md#жайгаштыруулар)
