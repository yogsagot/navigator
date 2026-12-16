<!-- source: c5561b764015 -->
# HorizontalLayout

Деца едно до друго, од лево кон десно, секое високо колку распоредот. Распоредот ја пресметува ширината на секое дете,
па неговите деца не земаат `x`, `width` ниту `anchors`: секое бара простор со стилските совети `basis` и `grow`.
Распоредот сам не исцртува ништо.

![Ред за пребарување: ознака, линија за внес што го зема остатокот и копче](../../en/widgets/shots/horizontal-layout.svg)

## Во јазикот за означување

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

Растегнете го дијалогот и расте само линијата за внес. Дете што не кажува ништо има `grow: 1` и она што останува го
дели рамномерно со своите браќа и сестри. Правило во листот со стилови го кажува тоа за цела класа одеднаш:
`Dialog Button { basis: 10; grow: 0 }`.

Секое дете е високо колку распоредот. Редот е висок еден, па копчето е `flat`, бидејќи на сенката на копчето ѝ треба
втор ред.

## Во Python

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

На виџет што е веќе изграден, `merge_style({"basis": 10, "grow": 0})` ги додава советите на она што веќе го има.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `spacing` | `0` | Празни ќелии меѓу две видливи деца. |
| `justify` | `"start"` | `start`, `center` или `end`: каде стојат децата кога ниедно не расте и не го пополнуваат редот. |

Секое дете носи два стилски совети, што ги чита распоредот:

| Совет | Основно | Што е |
|---|---|---|
| `basis` | `0` | Ќелиите што ги бара детето, доделени први, по ред. |
| `grow` | `1` | Неговата тежина во она што останува откако ќе се доделат сите `basis`; `0` го задржува на неговиот `basis`. |

Скриено дете не добива простор ниту растојание. Менувањето на стилот или криењето на дете ги распоредува другите
одново.

## Видете исто така

- [`HorizontalLayout` во референцата за библиотеката](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md#распореди)
