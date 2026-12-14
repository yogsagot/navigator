<!-- source: c47ab470ac06 -->
# DockLayout

Børn forankret mod kanterne, og det, der er tilbage i midten, fyldt ud. Hvert barn siger hvor med sit stilhint
`dock`, og hvor tykt med sit `basis`. Det tegner selv intet; her holder det to lister og to linjer tekst i en
dialogboks.

![En dialogboks med en linje forankret øverst, én nederst, en liste til venstre og en liste, der fylder resten](../../en/widgets/shots/dock-layout.svg)

## I markup

Hintene står i barnets `style:`-blok. Kantbørnene skærer deres strimler af det, der er tilbage, i den rækkefølge, de
kommer, så det første `top` er det øverste, og et `left` efter det begynder under det.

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

De samme hints gives med `merge_style`, som en mapping eller en deklarationsstreng:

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

## Hints, læst af hvert barn

| Hint | Standard | Hvad det er |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` eller `none`. |
| `basis` | `0` | Barnets tykkelse mod sin kant: rækker for `top` og `bottom`, kolonner for `left` og `right`. |

- Hvert `fill`-barn får **det samme** resterende rektangel, så flere af dem er lag, hvor det senere tegnes oven på
  det tidligere; de placeres efter alle kanterne, uanset hvor de står blandt børnene.
- `none` lader barnets geometri være: til noget, der svæver over resten.
- Et skjult barn får ingen strimmel, og de andre tager dets plads.

Layoutet har ingen egne egenskaber.

## Se også

- [`DockLayout` i biblioteksreferencen](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md#layouts)
