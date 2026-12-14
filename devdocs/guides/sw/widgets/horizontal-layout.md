<!-- source: c5561b764015 -->
# HorizontalLayout

Watoto kando kwa kando, kutoka kushoto kwenda kulia, kila mmoja akiwa na urefu sawa na muundo (layout). Muundo hukokotoa upana wa kila mtoto, kwa hiyo watoto wake hawapokei `x`, `width` wala `anchors`: kila mmoja huomba nafasi kwa vidokezo vya mtindo `basis` na `grow`. Muundo hauchori chochote wenyewe.

![Safu ya utafutaji: lebo, mstari wa ingizo unaochukua nafasi iliyobaki, na kitufe](../../en/widgets/shots/horizontal-layout.svg)

## Katika markup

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

Panua kisanduku cha mazungumzo na mstari wa ingizo pekee ndio hukua. Mtoto asiyesema chochote ana `grow: 1` na hugawana kwa usawa kilichobaki na ndugu zake. Kanuni ya laha ya mitindo husema hivyo kwa darasa zima mara moja: `Dialog Button { basis: 10; grow: 0 }`.

Kila mtoto ana urefu sawa na muundo. Safu ina urefu wa mstari mmoja, kwa hiyo kitufe ni `flat`, kwa sababu kivuli cha kitufe kinahitaji mstari wa pili.

## Katika Python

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

Kwenye wijeti iliyokwisha jengwa, `merge_style({"basis": 10, "grow": 0})` huongeza vidokezo kwa vile ilivyonavyo.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `spacing` | `0` | Seli tupu kati ya watoto wawili wanaoonekana. |
| `justify` | `"start"` | `start`, `center` au `end`: mahali watoto wanapokaa wakati hakuna kati yao anayekua na hawajazi safu. |

Kila mtoto hubeba vidokezo viwili vya mtindo, vinavyosomwa na muundo:

| Kidokezo cha muundo | Chaguomsingi | Ni nini |
|---|---|---|
| `basis` | `0` | Seli ambazo mtoto huomba, hutolewa kwanza, kwa mpangilio. |
| `grow` | `1` | Uzito wake katika kilichobaki baada ya kila basis kutolewa; `0` humbakiza kwenye basis yake. |

Mtoto aliyefichwa hapati nafasi wala spacing. Kubadilisha mtindo wa mtoto au kumficha hupanga upya wengine.

## Tazama pia

- [`HorizontalLayout` katika marejeo ya maktaba](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md#miundo)
