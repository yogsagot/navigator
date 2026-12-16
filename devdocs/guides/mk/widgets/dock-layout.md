<!-- source: c47ab470ac06 -->
# DockLayout

Деца прикачени на рабовите, а она што останува во средината е пополнето. Секое дете кажува каде со својот стилски совет `dock` и колку е дебело со својот `basis`. Самиот тој не исцртува ништо; тука држи две листи и два реда текст во дијалог.

![Дијалог со еден ред прикачен горе, еден долу, листа лево и листа што го пополнува остатокот](../../en/widgets/shots/dock-layout.svg)

## Во јазикот за означување

Советите одат во блокот `style:` на детето. Децата на рабовите ги отсекуваат своите ленти од она што останува, по редоследот по кој доаѓаат, па првото `top` е најгорно, а `left` по него почнува под него.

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

## Во Python

Истите совети се даваат со `merge_style`, како пресликување (mapping) или како низа со декларации:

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

## Совети, прочитани од секое дете

| Совет | Основно | Што е |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` или `none`. |
| `basis` | `0` | Дебелината на детето кон неговиот раб: редови за `top` и `bottom`, колони за `left` и `right`. |

- Секое дете `fill` го добива **истиот** преостанат правоаголник, па неколку такви се слоеви, подоцнежните исцртани врз претходните; тие се поставуваат по сите рабови, каде и да се наоѓаат меѓу децата.
- `none` ја остава геометријата на детето неизменета: за нешто што лебди над останатото.
- Скриеното дете не добива лента, а другите го заземаат неговиот простор.

Распоредот нема свои својства.

## Видете исто така

- [`DockLayout` во референцата за библиотеката](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md#распореди)
