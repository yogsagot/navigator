<!-- source: 579f523063ca -->
# GridLayout

Балдар бирдей уячаларда, мамычалардын саны туруктуу, катар-катар менен толтурулат. Ал өзү эч нерсе тартпайт, балдарын
гана жайгаштырат, ошондуктан бул жерде диалогдогу баскычтар клавиатурасын кармаган түрдө көрсөтүлгөн.

![Үчкө үч тордо тогуз баскычы бар диалог](../../en/widgets/shots/grid-layout.svg)

## Белгилөөдө

Балдар `x`, `y` же өлчөм албайт: жайгаштыруу ар бирине уяча берет. Жайгаштыруунун өзү диалогдун башка балдарындай эле
жайгаштырылат.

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

## Python'до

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

Кийин кошулган бала (`keys.add(...)`) же жашырылган бала (`button.visible = False`) калгандарын кайра жайгаштырат:
жашырылган бала уяча албайт.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `columns` | `1` | Бир катарда канча уяча. Катарлар көрүнгөн балдарга канча керек болсо, ошончо. |
| `spacing` | `0` | Эки мамычанын ортосундагы жана эки катардын ортосундагы бош уячалар. |

Ар бир мамыча башкаларындай кенен, ар бир катар башкаларындай бийик; бөлүүдөн ашып калган уячалар акыркы мамычаларга
жана катарларга берилет. Бир нече уячага созулуу жана мамычага өзүнчө өлчөм жок, балдардын `basis` жана `grow`
кеңештери эске алынбайт.

## Ошондой эле караңыз

- [`GridLayout` китепкананын маалымдамасында](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md#жайгаштыруулар)
