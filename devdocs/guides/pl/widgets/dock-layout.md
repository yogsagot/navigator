<!-- source: c47ab470ac06 -->
# DockLayout

Dzieci zadokowane do krawędzi, a to, co zostaje pośrodku, wypełnione. Każde dziecko mówi, gdzie, swoją wskazówką
stylu `dock`, a jak grube, swoim `basis`. Sam układ niczego nie rysuje; tutaj trzyma dwie listy i dwa wiersze tekstu
w oknie dialogowym.

![Okno dialogowe z wierszem zadokowanym u góry, drugim u dołu, listą po lewej i listą wypełniającą resztę](../../en/widgets/shots/dock-layout.svg)

## W znacznikach

Wskazówki trafiają do bloku `style:` dziecka. Dzieci przy krawędziach odcinają swoje pasy z tego, co zostało, w
kolejności, w jakiej występują, więc pierwsze `top` jest najwyżej, a `left` po nim zaczyna się pod nim.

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

## W Pythonie

Te same wskazówki podaje się przez `merge_style`, jako słownik albo napis z deklaracjami:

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

## Wskazówki odczytywane z każdego dziecka

| Wskazówka | Domyślnie | Co to jest |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` lub `none`. |
| `basis` | `0` | Grubość dziecka przy jego krawędzi: wiersze dla `top` i `bottom`, kolumny dla `left` i `right`. |

- Każde dziecko `fill` dostaje **ten sam** pozostały prostokąt, więc kilka takich to warstwy, późniejsze rysowane na
  wcześniejszych; są rozmieszczane po wszystkich krawędziach, niezależnie od tego, gdzie stoją wśród dzieci.
- `none` zostawia geometrię dziecka w spokoju: dla czegoś, co unosi się nad resztą.
- Ukryte dziecko nie dostaje pasa, a pozostałe zajmują jego miejsce.

Układ nie ma własnych właściwości.

## Zobacz też

- [`DockLayout` w dokumentacji biblioteki](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md#układy)
