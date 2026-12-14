<!-- source: c47ab470ac06 -->
# DockLayout

Дочірні віджети, пристиковані до країв, а те, що лишилося посередині, заповнене. Кожен дочірній віджет каже, до
якого краю, своєю підказкою стилю `dock` і якої товщини -- своїм `basis`. Саме компонування нічого не малює; тут
воно тримає два списки й два рядки тексту в діалозі.

![Діалог із рядком, пристикованим угорі, ще одним унизу, списком ліворуч і списком, що заповнює решту](../../en/widgets/shots/dock-layout.svg)

## У розмітці

Підказки пишуться в блоці `style:` дочірнього віджета. Віджети біля країв відрізають свої смуги від того, що
лишилося, у порядку, в якому вони йдуть, тож перший `top` -- найвищий, а `left` після нього починається під ним.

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

## У Python

Ті самі підказки задаються через `merge_style`, словником або рядком оголошень:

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

## Підказки, прочитані з кожного дочірнього віджета

| Підказка | Типово | Що це |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` або `none`. |
| `basis` | `0` | Товщина дочірнього віджета біля свого краю: рядки для `top` і `bottom`, стовпці для `left` і `right`. |

- Кожен дочірній віджет `fill` отримує **той самий** залишковий прямокутник, тож кілька таких віджетів є шарами:
  пізніший малюється поверх ранішого; їх розміщують після всіх віджетів біля країв, хоч би де вони стояли серед
  дочірніх.
- `none` не чіпає геометрію дочірнього віджета: для чогось, що плаває над рештою.
- Прихований дочірній віджет не отримує смуги, і його місце забирають інші.

Компонування не має власних властивостей.

## Див. також

- [`DockLayout` у довіднику бібліотеки](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md#компонування)
