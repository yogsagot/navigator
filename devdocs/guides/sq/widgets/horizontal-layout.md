<!-- source: c5561b764015 -->
# HorizontalLayout

Fëmijë krah për krah, nga e majta në të djathtë, secili sa i lartë sa paraqitja. Paraqitja e llogarit gjerësinë e
çdo fëmije, kështu që fëmijët e saj nuk marrin `x`, `width` ose `anchors`: secili kërkon hapësirë me udhëzimet e stilit
`basis` dhe `grow`. Një paraqitje vetë nuk vizaton asgjë.

![Një rresht kërkimi: një etiketë, një rresht i futjes që merr pjesën e mbetur dhe një buton](../../en/widgets/shots/horizontal-layout.svg)

## Në shënjim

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

Zgjateni kutinë e dialogut dhe rritet vetëm rreshti i futjes. Një fëmijë që nuk thotë asgjë ka `grow: 1` dhe e ndan
në mënyrë të barabartë me vëllezërit e tij atë që mbetet. Një rregull i fletës së stilit e thotë këtë për një klasë
të tërë njëherësh: `Dialog Button { basis: 10; grow: 0 }`.

Çdo fëmijë është sa i lartë sa paraqitja. Rreshti është një i lartë, prandaj butoni është `flat`, sepse hija e një
butoni kërkon një rresht të dytë.

## Në Python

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

Te një widget që është ndërtuar tashmë, `merge_style({"basis": 10, "grow": 0})` i shton udhëzimet atyre që ka.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `spacing` | `0` | Qelizat bosh ndërmjet dy fëmijëve të dukshëm. |
| `justify` | `"start"` | `start`, `center` ose `end`: ku qëndrojnë fëmijët kur asnjëri prej tyre nuk rritet dhe ata nuk e mbushin rreshtin. |

Çdo fëmijë mbart dy udhëzime stili, që i lexon paraqitja:

| Udhëzimi | Parazgjedhja | Çfarë është |
|---|---|---|
| `basis` | `0` | Qelizat që kërkon fëmija, të dhëna të parat, me radhë. |
| `grow` | `1` | Pesha e tij në atë që mbetet pasi është dhënë çdo `basis`; `0` e mban te `basis` i tij. |

Një fëmijë i fshehur nuk merr as hapësirë as ndarje. Ndryshimi i stilit ose fshehja e një fëmije i rirendit të tjerët.

## Shihni edhe

- [`HorizontalLayout` në referencën e bibliotekës](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md#paraqitjet)
