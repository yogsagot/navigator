<!-- source: c47ab470ac06 -->
# DockLayout

Дъщерни уиджети, закачени за краищата, а каквото остане в средата се запълва. Всеки дъщерен уиджет казва къде с
подсказката за стила си `dock` и колко дебел е с `basis`. Самата подредба не изрисува нищо; тук тя съдържа два
списъка и два реда текст в диалогов прозорец.

![Диалогов прозорец с ред, закачен отгоре, един отдолу, списък отляво и списък, който запълва останалото](../../en/widgets/shots/dock-layout.svg)

## В маркирането

Подсказките се пишат в блока `style:` на дъщерния уиджет. Дъщерните уиджети по краищата отрязват своите ивици от
онова, което е останало, в реда, в който идват, така че първият `top` е най-горен, а `left` след него започва под
него.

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

## В Python

Същите подсказки се задават с `merge_style`, с речник или с низ от декларации:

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

## Подсказки, прочетени от всеки дъщерен уиджет

| Подсказка | По подразбиране | Какво е |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` или `none`. |
| `basis` | `0` | Дебелината на дъщерния уиджет срещу неговия край: редове за `top` и `bottom`, колони за `left` и `right`. |

- Всеки дъщерен уиджет с `fill` получава **един и същ** останал правоъгълник, така че няколко такива са слоеве, като
  по-късният се изрисува върху по-ранния; те се поставят след всички краища, където и да стоят сред дъщерните уиджети.
- `none` оставя геометрията на дъщерния уиджет непроменена: за нещо, което плава над останалото.
- Скрит дъщерен уиджет не получава ивица и другите заемат мястото му.

Подредбата няма собствени свойства.

## Вижте също

- [`DockLayout` в справочника на библиотеката](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md#подредби)
