<!-- source: c47ab470ac06 -->
# DockLayout

Даччыныя віджэты, прыстыкаваныя да краёў, і тое, што засталося пасярэдзіне, запоўненае. Кожны даччыны віджэт кажа,
куды, сваёй падказкай стылю `dock`, і якой таўшчыні, сваім `basis`. Сама кампаноўка нічога не малюе; тут яна
трымае два спісы і два радкі тэксту ў дыялогу.

![Дыялог з радком, прыстыкаваным уверсе, радком унізе, спісам злева і спісам, які запаўняе астатняе](../../en/widgets/shots/dock-layout.svg)

## У разметцы

Падказкі пішуцца ў блоку `style:` даччынага віджэта. Даччыныя віджэты на краях адразаюць свае палосы ад таго, што
засталося, у тым парадку, у якім яны ідуць, таму першы `top` — самы верхні, а `left` пасля яго пачынаецца пад ім.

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

Тыя ж падказкі задаюцца праз `merge_style`, слоўнікам або радком аб'яваў:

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

## Падказкі, прачытаныя з кожнага даччынага віджэта

| Падказка | Па змаўчанні | Што гэта |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` або `none`. |
| `basis` | `0` | Таўшчыня даччынага віджэта ўздоўж яго краю: радкі для `top` і `bottom`, слупкі для `left` і `right`. |

- Кожны даччыны віджэт з `fill` атрымлівае **адзін і той жа** прамавугольнік, які застаўся, таму некалькі такіх
  віджэтаў — гэта пласты, і пазнейшы малюецца паверх ранейшага; яны размяшчаюцца пасля ўсіх краёў, дзе б ні стаялі
  сярод даччыных віджэтаў.
- `none` пакідае геаметрыю даччынага віджэта як ёсць: для таго, што плавае над астатнім.
- Схаваны даччыны віджэт не атрымлівае паласы, і іншыя займаюць яго месца.

Уласных уласцівасцей у кампаноўкі няма.

## Глядзіце таксама

- [`DockLayout` у даведніку па бібліятэцы](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md#кампаноўкі)
