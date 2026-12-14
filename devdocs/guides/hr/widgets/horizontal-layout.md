<!-- source: c5561b764015 -->
# HorizontalLayout

Djeca jedno pokraj drugoga, slijeva nadesno, svako visoko kao raspored. Raspored izračunava širinu svakog djeteta, pa
njegova djeca ne primaju `x`, `width` ni `anchors`: svako traži prostor stilskim naputcima `basis` i `grow`. Raspored
sam ništa ne iscrtava.

![Redak za pretraživanje: natpis, redak za unos koji uzima ostatak i gumb](../../en/widgets/shots/horizontal-layout.svg)

## U označavanju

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

Rastegnite dijaloški okvir i raste samo redak za unos. Dijete koje ništa ne kaže ima `grow: 1` i ravnomjerno dijeli
ostatak sa svojom braćom. Pravilo stilske tablice kaže to odjednom za cijelu klasu:
`Dialog Button { basis: 10; grow: 0 }`.

Svako je dijete visoko kao raspored. Redak je visok jedan, pa je gumb `flat`, jer gumbova sjena treba drugi redak.

## U Pythonu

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

Na widgetu koji je već izgrađen `merge_style({"basis": 10, "grow": 0})` dodaje naputke onome što već ima.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `spacing` | `0` | Prazne ćelije između dvoje vidljive djece. |
| `justify` | `"start"` | `start`, `center` ili `end`: gdje stoje djeca kad nijedno ne raste i ne ispunjavaju redak. |

Svako dijete nosi dva stilska naputka, koja raspored čita:

| Naputak | Zadano | Što je |
|---|---|---|
| `basis` | `0` | Ćelije koje dijete traži, dodijeljene prve, redom. |
| `grow` | `1` | Njegova težina u onome što ostane kad se dodijele sve osnovice; `0` ga drži na njegovoj osnovici. |

Skriveno dijete ne dobiva ni prostor ni razmak. Promjena stila ili skrivanje djeteta ponovno raspoređuje ostale.

## Vidi također

- [`HorizontalLayout` u referentnom priručniku knjižnice](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md#rasporedi)
