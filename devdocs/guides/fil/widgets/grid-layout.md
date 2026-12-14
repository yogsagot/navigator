<!-- source: 579f523063ca -->
# GridLayout

Mga child sa magkakasinlaking cell, may nakapirming bilang ng column ang lapad, pinupuno hilera bawat hilera. Wala
itong pinipinta mismo: inilalagay lang nito ang mga child nito, kaya ipinapakita ito rito na may hawak na keypad ng
mga button sa isang dialog box.

![Isang dialog box na may siyam na button sa grid na tatlo por tatlo](../../en/widgets/shots/grid-layout.svg)

## Sa markup

Walang `x`, `y` o laki ang mga child: binibigyan ng layout ng cell ang bawat isa. Ang layout mismo ay inilalagay
gaya ng anumang ibang child ng dialog box.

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

## Sa Python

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

Ang child na idinagdag sa kalaunan (`keys.add(...)`) o itinago (`button.visible = False`) ay muling nag-aayos sa
iba: walang cell ang nakatagong child.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `columns` | `1` | Ilang cell sa isang hilera. Kasindami ng hilera ang kailangan ng mga nakikitang child. |
| `spacing` | `0` | Mga bakanteng cell sa pagitan ng dalawang column, at sa pagitan ng dalawang hilera. |

Magkakasinlapad ang bawat column at magkakasintaas ang bawat hilera; ang mga cell na natitira sa paghahati ay
napupunta sa mga huling column at hilera. Walang span at walang laki bawat column, at hindi pinapansin ang mga hint
na `basis` at `grow` ng mga child.

## Tingnan din

- [`GridLayout` sa sanggunian ng library](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Mga dialog at control](../09-dialogs-and-controls.md#mga-layout)
