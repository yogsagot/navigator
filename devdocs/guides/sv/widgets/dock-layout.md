<!-- source: c47ab470ac06 -->
# DockLayout

Barn dockade mot kanterna, och det som blir kvar i mitten fyllt. Varje barn säger var med sitt stiltips `dock` och
hur tjockt med sin `basis`. Den ritar själv ingenting; här håller den två listor och två textrader i en dialogruta.

![En dialogruta med en rad dockad överst, en nederst, en lista till vänster och en lista som fyller resten](../../en/widgets/shots/dock-layout.svg)

## I märkspråket

Tipsen står i barnets `style:`-block. Kantbarnen skär av sina remsor från det som är kvar i den ordning de kommer,
så den första `top` är den översta och en `left` efter den börjar under den.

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

## I Python

Samma tips ges med `merge_style`, som en mappning eller en deklarationssträng:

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

## Tips, avlästa från varje barn

| Tips | Standard | Vad det är |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` eller `none`. |
| `basis` | `0` | Barnets tjocklek mot sin kant: rader för `top` och `bottom`, kolumner för `left` och `right`. |

- Varje `fill`-barn får **samma** överblivna rektangel, så flera sådana är lager där de senare ritas över de
  tidigare; de placeras efter alla kanter, var de än kommer bland barnen.
- `none` lämnar barnets geometri i fred: för något som svävar över resten.
- Ett dolt barn får ingen remsa, och de andra tar dess utrymme.

Layouten har inga egna egenskaper.

## Se även

- [`DockLayout` i biblioteksreferensen](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md#layouter)
