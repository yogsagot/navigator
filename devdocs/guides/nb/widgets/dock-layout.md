<!-- source: c47ab470ac06 -->
# DockLayout

Barn festet mot kantene, og det som er igjen i midten, fylt. Hvert barn sier hvor med stilhintet `dock` og hvor tykt
med `basis`. Selv tegner det ingenting; her holder det to lister og to tekstlinjer i en dialogboks.

![En dialogboks med en linje festet øverst, én nederst, en liste til venstre og en liste som fyller resten](../../en/widgets/shots/dock-layout.svg)

## I markering

Hintene står i barnets `style:`-blokk. Kantbarna skjærer stripene sine av det som er igjen i den rekkefølgen de
kommer, så den første `top` er den øverste, og en `left` etter den begynner under den.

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

De samme hintene gis med `merge_style`, som en avbildning eller en deklarasjonsstreng:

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

## Hint, lest av hvert barn

| Hint | Standard | Hva det er |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` eller `none`. |
| `basis` | `0` | Barnets tykkelse mot kanten sin: rader for `top` og `bottom`, kolonner for `left` og `right`. |

- Hvert `fill`-barn får **det samme** gjenværende rektangelet, så flere av dem blir lag, de senere tegnet over de
  tidligere; de plasseres etter alle kantene, uansett hvor de står blant barna.
- `none` lar barnets geometri være i fred: for noe som svever over resten.
- Et skjult barn får ingen stripe, og de andre tar plassen dens.

Oppsettet har ingen egne egenskaper.

## Se også

- [`DockLayout` i bibliotekreferansen](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md#oppsett)
