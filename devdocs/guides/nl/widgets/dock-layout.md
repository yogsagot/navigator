<!-- source: c47ab470ac06 -->
# DockLayout

Kinderen gedokt tegen de randen, en wat in het midden overblijft gevuld. Elk kind zegt waar met zijn stijlhint `dock`
en hoe dik met zijn `basis`. De lay-out tekent zelf niets; hier houdt hij twee lijsten en twee regels tekst in een
dialoogvenster.

![Een dialoogvenster met een regel bovenaan gedokt, een onderaan, een lijst links en een lijst die de rest vult](../../en/widgets/shots/dock-layout.svg)

## In opmaak

De hints staan in het `style:`-blok van het kind. De randkinderen snijden hun strook af van wat overblijft, in de
volgorde waarin ze komen, dus de eerste `top` staat het hoogst en een `left` erna begint eronder.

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

## In Python

Dezelfde hints worden gegeven met `merge_style`, als mapping of als declaratiestring:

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

## Hints, van elk kind afgelezen

| Hint | Standaard | Wat het is |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` of `none`. |
| `basis` | `0` | De dikte van het kind tegen zijn rand: rijen voor `top` en `bottom`, kolommen voor `left` en `right`. |

- Elk `fill`-kind krijgt **dezelfde** overgebleven rechthoek, dus meerdere ervan zijn lagen, de latere over de eerdere
  heen getekend; ze worden na alle randen geplaatst, waar ze ook tussen de kinderen staan.
- `none` laat de geometrie van het kind ongemoeid: voor iets dat boven de rest zweeft.
- Een verborgen kind krijgt geen strook, en de andere nemen zijn ruimte in.

De lay-out heeft geen eigen eigenschappen.

## Zie ook

- [`DockLayout` in de bibliotheekreferentie](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md#lay-outs)
