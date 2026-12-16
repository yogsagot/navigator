<!-- source: c5561b764015 -->
# HorizontalLayout

Zarok li kêleka hev, ji çepê ber bi rastê, her yek bi qasî rêzkirinê bilind. Rêzkirin firehiya her zarokî hesab dike,
ji ber vê yekê zarokên wê `x`, `width` an `anchors` nagirin: her yek bi şîretên şêwazê `basis` û `grow` cih dixwaze.
Rêzkirin bi xwe tiştekî xêz nake.

![Rêzeke lêgerînê: etîketek, rêzeke têketinê ku yê mayî digire, û bişkojkek](../../en/widgets/shots/horizontal-layout.svg)

## Di nîşankirinê de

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

Diyalogê dirêj bike û tenê rêza têketinê mezin dibe. Zarokek ku tiştekî nabêje `grow: 1` heye û tiştê mayî bi
xwişk û birayên xwe re wekhev parve dike. Rêbazeke pelê şêwazan wê ji bo class-ekê bi tevahî bi carekê re dibêje:
`Dialog Button { basis: 10; grow: 0 }`.

Her zarok bi qasî rêzkirinê bilind e. Rêz yek bilind e, ji ber vê yekê bişkojk `flat` e, çimkî siya bişkojkekê rêzeke
duyem dixwaze.

## Di Python-ê de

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

Li ser widgeteke ku jixwe hatiye avakirin, `merge_style({"basis": 10, "grow": 0})` şîretan li yên ku heye zêde dike.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `spacing` | `0` | Şaneyên vala di navbera du zarokên xuya de. |
| `justify` | `"start"` | `start`, `center` an `end`: zarok li ku rûdinin dema tu yek ji wan mezin nabe û rêzê tije nakin. |

Her zarok du şîretên şêwazê hildigire, ku rêzkirin wan dixwîne:

| Şîret | Pêşdanasîn | Çi ye |
|---|---|---|
| `basis` | `0` | Şaneyên ku zarok dixwaze, pêşî têne dayîn, bi rêzê. |
| `grow` | `1` | Giraniya wê di tiştê ku dimîne de piştî ku hemû bingeh hatin dayîn; `0` wê li ser bingeha wê dihêle. |

Zarokeke veşartî ne cih û ne valahî digire. Guhertina şêwazê an veşartina zarokekê yên mayî dîsa rêz dike.

## Binêre jî

- [`HorizontalLayout` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md#rêzkirin)
