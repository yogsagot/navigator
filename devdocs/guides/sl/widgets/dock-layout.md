<!-- source: c47ab470ac06 -->
# DockLayout

Otroci, pripeti k robovom, in to, kar ostane na sredini, zapolnjeno. Vsak otrok s slogovnim namigom `dock` pove,
kam, z `basis` pa, kako debel je. Sam ne izriše ničesar; tukaj v pogovornem oknu drži dva seznama in dve vrstici
besedila.

![Pogovorno okno z vrstico, pripeto na vrhu, eno na dnu, seznamom na levi in seznamom, ki zapolni preostanek](../../en/widgets/shots/dock-layout.svg)

## V oznakah

Namigi gredo v otrokov blok `style:`. Otroci na robovih odrežejo svoje pasove od tega, kar ostane, v vrstnem redu,
v katerem pridejo, zato je prvi `top` čisto na vrhu, `left` za njim pa se začne pod njim.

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

## V Pythonu

Enake namige podate z `merge_style`, s preslikavo ali z nizom deklaracij:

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

## Namigi za postavitev, prebrani z vsakega otroka

| Namig za postavitev | Privzeto | Kaj je |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` ali `none`. |
| `basis` | `0` | Debelina otroka ob njegovem robu: vrstice za `top` in `bottom`, stolpci za `left` in `right`. |

- Vsak otrok `fill` dobi **isti** preostali pravokotnik, zato je več takih plasti, poznejši izrisan čez prejšnjega;
  postavljeni so za vsemi robovi, ne glede na to, kje med otroki pridejo.
- `none` pusti otrokovo geometrijo pri miru: za nekaj, kar lebdi nad ostalim.
- Skrit otrok ne dobi pasu, njegov prostor pa zavzamejo drugi.

Postavitev nima lastnih lastnosti.

## Glejte tudi

- [`DockLayout` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md#postavitve)
