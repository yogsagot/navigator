<!-- source: c47ab470ac06 -->
# DockLayout

Шеттерге бекітілген еншілес виджеттер және ортада қалған орынды толтыратын виджет. Әр еншілес виджет қайда екенін
өзінің `dock` стиль нұсқауымен, ал қалыңдығын өзінің `basis`-імен айтады. Орналасудың өзі ештеңе сызбайды; мұнда ол
диалог терезесінде екі тізім мен екі жол мәтінді ұстайды.

![Жоғарыға бір жол, төменге бір жол бекітілген, сол жақта тізім, ал қалған орынды басқа тізім толтыратын диалог терезесі](../../en/widgets/shots/dock-layout.svg)

## Белгілеуде

Нұсқаулар еншілес виджеттің `style:` блогында жазылады. Шеттік еншілес виджеттер келу ретімен қалған орыннан өз
жолақтарын кесіп алады, сондықтан бірінші `top` ең жоғарғысы болады, ал одан кейінгі `left` оның астынан басталады.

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

## Python-да

Сол нұсқаулар `merge_style` арқылы, сөздік (mapping) немесе жариялау жолы түрінде беріледі:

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

## Әр еншілес виджеттен оқылатын нұсқаулар

| Нұсқау | Әдепкі | Бұл не |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` немесе `none`. |
| `basis` | `0` | Еншілес виджеттің өз шетіне қатысты қалыңдығы: `top` пен `bottom` үшін жолдар, `left` пен `right` үшін бағандар. |

- Әр `fill` еншілес виджет **бірдей** қалған тіктөртбұрышты алады, сондықтан олардың бірнешеуі қабаттар болады,
  кейінгісі алдыңғысының үстіне сызылады; еншілес виджеттердің арасында қай жерде тұрса да, олар барлық шеттіктерден
  кейін орналастырылады.
- `none` еншілес виджеттің геометриясына тиіспейді: қалғандарының үстінде қалқып тұратын нәрсе үшін.
- Жасырын еншілес виджет жолақ алмайды, ал қалғандары оның орнын алады.

Орналасудың өз қасиеттері жоқ.

## Сондай-ақ қараңыз

- [`DockLayout` кітапхана анықтамалығында](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md#орналасулар)
