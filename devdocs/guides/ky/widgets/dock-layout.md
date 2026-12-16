<!-- source: c47ab470ac06 -->
# DockLayout

Четтерге бекитилген балдар, ал эми ортодо калган орун толтурулат. Ар бир бала кайда экенин `dock` стиль кеңеши менен, канча калың экенин `basis` менен айтат. Өзү эч нерсе тартпайт; бул жерде ал диалогдун ичинде эки тизмени жана эки сап текстти кармайт.

![Үстүндө бекитилген бир сап, астында бир сап, сол жакта бир тизме жана калганын толтурган бир тизме бар диалог](../../en/widgets/shots/dock-layout.svg)

## Белгилөөдө

Кеңештер баланын `style:` блогуна жазылат. Чет балдары өз тилкелерин калган орундан келген тартибинде кесип алышат, ошондуктан биринчи `top` эң үстүңкүсү болот, ал эми андан кийинки `left` анын астынан башталат.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## Python'до

Ошол эле кеңештер `merge_style` аркылуу берилет, сөздүк (mapping) же декларация сабы катары:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## Ар бир баладан окулган кеңештер

| Кеңеш | Демейки | Эмне |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` же `none`. |
| `basis` | `0` | Баланын өз четине карата калыңдыгы: `top` жана `bottom` үчүн саптар, `left` жана `right` үчүн мамычалар. |

- Ар бир `fill` баласы калган **ошол эле** тик бурчтукту алат, ошондуктан алардын бир нечеси катмарлар болуп калат, кийинкиси мурункусунун үстүнө тартылат; алар балдардын арасында кайда турбасын, бардык четтерден кийин жайгаштырылат.
- `none` баланын геометриясына тийбейт: калгандарынын үстүндө калкып турган нерсе үчүн.
- Жашырылган бала тилке албайт, анын ордун башкалары ээлейт.

Жайгаштыруунун өз касиеттери жок.

## Ошондой эле караңыз

- [`DockLayout` китепкананын маалымдамасында](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md#жайгаштыруулар)
