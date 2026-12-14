<!-- source: c47ab470ac06 -->
# DockLayout

Copii lipiți de margini, iar ce rămâne la mijloc este umplut. Fiecare copil spune unde, prin indicația de stil
`dock`, și cât de gros, prin `basis`. Aranjarea (layout) nu desenează nimic ea însăși; aici ține două liste și două
linii de text într-o casetă de dialog.

![O casetă de dialog cu o linie lipită sus, una jos, o listă în stânga și o listă care umple restul](../../en/widgets/shots/dock-layout.svg)

## În marcaj

Indicațiile se pun în blocul `style:` al copilului. Copiii de pe margini își decupează fâșiile din ce a rămas, în
ordinea în care vin, deci primul `top` este cel mai de sus, iar un `left` care vine după el începe sub el.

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

## În Python

Aceleași indicații se dau cu `merge_style`, ca dicționar sau ca șir de declarații:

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

## Indicații, citite de la fiecare copil

| Indicație | Implicit | Ce este |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` sau `none`. |
| `basis` | `0` | Grosimea copilului față de marginea sa: rânduri pentru `top` și `bottom`, coloane pentru `left` și `right`. |

- Fiecare copil `fill` primește **același** dreptunghi rămas, deci mai mulți astfel de copii sunt straturi, cei de
  mai târziu desenați peste cei de mai devreme; ei sunt așezați după toate marginile, oriunde s-ar afla printre copii.
- `none` lasă geometria copilului neatinsă: pentru ceva care plutește deasupra restului.
- Un copil ascuns nu primește nicio fâșie, iar ceilalți îi iau locul.

Aranjarea nu are proprietăți proprii.

## Vedeți și

- [`DockLayout` în referința bibliotecii](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md#aranjări)
