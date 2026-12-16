<!-- source: c47ab470ac06 -->
# DockLayout

Gyralara berkidilen çagalar, ortada galan ýer bolsa doldurylýar. Her çaga nirededigini öz `dock` stil maslahaty bilen, galyňlygyny bolsa `basis` bilen aýdýar. Ol özi hiç zat çyzmaýar; bu ýerde ol dialog penjiresinde iki sanawy we iki setir teksti saklaýar.

![Ýokarda bir setir, aşakda bir setir, çepde bir sanaw we galan ýeri doldurýan sanaw berkidilen dialog penjiresi](../../en/widgets/shots/dock-layout.svg)

## Belgilemede

Maslahatlar çaganyň `style:` blokunda ýazylýar. Gyradaky çagalar öz zolaklaryny galan ýerden gelýän tertibinde kesip alýar, şonuň üçin birinji `top` iň ýokardakydyr, ondan soňky `left` bolsa onuň aşagyndan başlaýar.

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

## Python-da

Şol maslahatlar `merge_style` bilen, sözlük (mapping) ýa-da yglan setiri görnüşinde berilýär:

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

## Her çagadan okalýan maslahatlar

| Maslahat | Adaty baha | Näme |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` ýa-da `none`. |
| `basis` | `0` | Çaganyň öz gyrasyna garşy galyňlygy: `top` we `bottom` üçin setirler, `left` we `right` üçin sütünler. |

- Her `fill` çaga galan **şol bir** gönüburçlugy alýar, şonuň üçin olaryň birnäçesi gatlaklardyr, soňkusy öňküsiniň üstünden çyzylýar; çagalaryň arasynda nirede gelseler-de, olar ähli gyralardan soň ýerleşdirilýär.
- `none` çaganyň geometriýasyna degmeýär: galanlarynyň üstünde ýüzýän bir zat üçin.
- Gizlin çaga zolak almaýar, onuň ýerini beýlekiler eýeleýär.

Ýerleşişiň öz häsiýetleri ýok.

## Şeýle hem serediň

- [`DockLayout` kitaphana salgylanmasynda](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md#ýerleşişler)
