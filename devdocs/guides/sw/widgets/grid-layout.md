<!-- source: 579f523063ca -->
# GridLayout

Watoto katika visanduku sawa, idadi isiyobadilika ya safu wima kwa upana, vikijazwa safu kwa safu. Haichori chochote yenyewe: huwaweka watoto wake tu, kwa hiyo inaonyeshwa hapa ikishikilia kibodi ya nambari ya vitufe katika kisanduku cha mazungumzo.

![Kisanduku cha mazungumzo chenye vitufe tisa katika gridi ya tatu kwa tatu](../../en/widgets/shots/grid-layout.svg)

## Katika markup

Watoto hawapokei `x`, `y` wala ukubwa: muundo (layout) humpa kila mmoja kisanduku. Muundo wenyewe huwekwa kama mtoto mwingine yeyote wa kisanduku cha mazungumzo.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Katika Python

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Mtoto aliyeongezwa baadaye (`keys.add(...)`) au aliyefichwa (`button.visible = False`) hupanga upya waliobaki: mtoto aliyefichwa hapati kisanduku.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `columns` | `1` | Visanduku vingapi kwa safu. Kuna safu nyingi kadiri watoto wanaoonekana wanavyohitaji. |
| `spacing` | `0` | Seli tupu kati ya safu wima mbili, na kati ya safu mbili. |

Kila safu wima ina upana sawa na nyingine na kila safu urefu sawa; seli ambazo mgawanyo unaziacha huenda kwa safu wima na safu za mwisho. Hakuna kuunganisha visanduku wala ukubwa kwa kila safu wima, na vidokezo vya `basis` na `grow` vya watoto hupuuzwa.

## Tazama pia

- [`GridLayout` katika marejeo ya maktaba](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md#miundo)
