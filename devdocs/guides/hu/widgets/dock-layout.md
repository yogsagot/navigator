<!-- source: c47ab470ac06 -->
# DockLayout

A szélekhez rögzített (dokkolt) gyermekek, és ami középen megmarad, az kitöltve. Minden gyermek a `dock`
stílustippjével mondja meg, hová kerül, és a `basis` értékével, milyen vastag. Maga semmit sem rajzol; itt két
listát és két sor szöveget tart egy párbeszédablakban.

![Párbeszédablak egy felülre és egy alulra rögzített sorral, egy bal oldali listával és egy, a maradékot kitöltő listával](../../en/widgets/shots/dock-layout.svg)

## A jelölőnyelvben

A tippek a gyermek `style:` blokkjába kerülnek. A szélekhez rögzített gyermekek a megjelenésük sorrendjében vágják
le sávjukat abból, ami megmaradt, így az első `top` a legfelső, és egy utána jövő `left` alatta kezdődik.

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

## Pythonban

Ugyanezeket a tippeket a `merge_style` adja meg, egy leképezéssel vagy egy deklarációs karakterlánccal:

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

## Tippek, minden gyermekről leolvasva

| Tipp | Alapérték | Mi ez |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` vagy `none`. |
| `basis` | `0` | A gyermek vastagsága a széle mentén: sorok `top` és `bottom` esetén, oszlopok `left` és `right` esetén. |

- Minden `fill` gyermek **ugyanazt** a megmaradt téglalapot kapja, így ha több van belőlük, rétegek lesznek, a
  későbbit a korábbi fölé rajzolja; minden szél után kerülnek a helyükre, bárhol állnak is a gyermekek között.
- A `none` érintetlenül hagyja a gyermek geometriáját: valamihez, ami a többi fölött lebeg.
- Egy rejtett gyermek nem kap sávot, és a többiek elfoglalják a helyét.

Az elrendezésnek nincsenek saját tulajdonságai.

## Lásd még

- [`DockLayout` a könyvtári referenciában](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md#elrendezések)
