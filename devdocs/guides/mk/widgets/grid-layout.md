<!-- source: 579f523063ca -->
# GridLayout

Деца во еднакви ќелии, широко фиксен број колони, пополнети ред по ред. Самиот не исцртува ништо: само ги поставува
своите деца, па тука е прикажан како држи тастатура со копчиња во дијалог.

![Дијалог со девет копчиња во мрежа три на три](../../en/widgets/shots/grid-layout.svg)

## Во јазикот за означување

Децата не земаат `x`, `y` ниту големина: распоредот на секое му дава ќелија. Самиот распоред се поставува како
секое друго дете на дијалогот.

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

## Во Python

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

Дете додадено подоцна (`keys.add(...)`) или скриено (`button.visible = False`) ги преуредува останатите: скриеното
дете не добива ќелија.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `columns` | `1` | Колку ќелии има во еден ред. Редови има онолку колку што им требаат на видливите деца. |
| `spacing` | `0` | Празни ќелии меѓу две колони и меѓу два реда. |

Секоја колона е широка колку секоја друга и секој ред висок колку секој друг; ќелиите што делењето ги остава
вишок одат во последните колони и редови. Нема спојување ќелии ниту големини по колона, а советите `basis` и
`grow` на децата се занемаруваат.

## Видете исто така

- [`GridLayout` во референцата за библиотеката](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md#распореди)
