<!-- source: c47ab470ac06 -->
# DockLayout

Fëmijë të ngjitur pas skajeve, dhe ajo që mbetet në mes e mbushur. Secili fëmijë tregon ku me udhëzimin e stilit
`dock` dhe sa i trashë me `basis`. Vetë nuk vizaton asgjë; këtu mban dy lista dhe dy rreshta teksti në një kuti
dialogu.

![Një kuti dialogu me një rresht të ngjitur lart, një poshtë, një listë majtas dhe një listë që mbush pjesën tjetër](../../en/widgets/shots/dock-layout.svg)

## Në shënjim

Udhëzimet shkojnë në bllokun `style:` të fëmijës. Fëmijët e skajeve presin rripat e tyre nga ajo që mbetet sipas
radhës në të cilën vijnë, ndaj `top` i parë është më i sipërmi dhe një `left` pas tij fillon poshtë tij.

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

## Në Python

Të njëjtat udhëzime jepen me `merge_style`, një fjalor (mapping) ose një varg deklaratash:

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

## Udhëzimet, të lexuara nga çdo fëmijë

| Udhëzimi | Parazgjedhja | Çfarë është |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` ose `none`. |
| `basis` | `0` | Trashësia e fëmijës përgjatë skajit të tij: rreshta për `top` dhe `bottom`, kolona për `left` dhe `right`. |

- Çdo fëmijë `fill` merr **të njëjtin** drejtkëndësh të mbetur, ndaj disa prej tyre janë shtresa, i mëvonshmi i
  vizatuar mbi të mëparshmin; vendosen pas çdo skaji, kudo që të vijnë mes fëmijëve.
- `none` e lë gjeometrinë e fëmijës siç është: për diçka që qëndron pezull mbi të tjerat.
- Një fëmijë i fshehur nuk merr rrip, dhe të tjerët zënë vendin e tij.

Paraqitja nuk ka veti të vetat.

## Shihni edhe

- [`DockLayout` në referencën e bibliotekës](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md#paraqitjet)
