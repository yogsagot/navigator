<!-- source: 579f523063ca -->
# GridLayout

Fëmijë në qeliza të barabarta, me një numër të fiksuar kolonash në gjerësi, të mbushura rresht pas rreshti. Ajo vetë
nuk vizaton asgjë: vetëm i vendos fëmijët e saj, prandaj këtu tregohet duke mbajtur një tastierë numerike me butona në
një kuti dialogu.

![Një kuti dialogu me nëntë butona në një rrjetë tre me tre](../../en/widgets/shots/grid-layout.svg)

## Në shënjim

Fëmijët nuk marrin `x`, `y` ose madhësi: paraqitja i jep secilit një qelizë. Vetë paraqitja vendoset si çdo fëmijë
tjetër i kutisë së dialogut.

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

## Në Python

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

Një fëmijë i shtuar më vonë (`keys.add(...)`) ose një i fshehur (`button.visible = False`) i rirendit të tjerët: një
fëmijë i fshehur nuk merr qelizë.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `columns` | `1` | Sa qeliza ka një rresht. Ka aq rreshta sa u duhen fëmijëve të dukshëm. |
| `spacing` | `0` | Qelizat bosh mes dy kolonave dhe mes dy rreshtave. |

Çdo kolonë është aq e gjerë sa çdo tjetër dhe çdo rresht aq i lartë sa çdo tjetër; qelizat që tepron pjesëtimi u
shkojnë kolonave dhe rreshtave të fundit. Nuk ka shtrirje mbi disa qeliza dhe as madhësi për kolonë, dhe udhëzimet
`basis` e `grow` të fëmijëve shpërfillen.

## Shihni edhe

- [`GridLayout` në referencën e bibliotekës](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md#paraqitjet)
