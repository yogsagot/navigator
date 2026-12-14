<!-- source: c47ab470ac06 -->
# DockLayout

Potomkovia ukotvení k okrajom a to, čo zostane v strede, vyplnené. Každý potomok určí kde pokynom pre štýl `dock` a
akú hrúbku pomocou `basis`. Sám nič nevykresľuje; tu drží v dialógovom okne dva zoznamy a dva riadky textu.

![Dialógové okno s riadkom ukotveným hore, jedným dole, zoznamom vľavo a zoznamom, ktorý vypĺňa zvyšok](../../en/widgets/shots/dock-layout.svg)

## V značkovaní

Pokyny patria do bloku `style:` potomka. Potomkovia pri okrajoch si odkrajujú pruhy zo zvyšku v poradí, v akom
prichádzajú, takže prvý `top` je najvyššie a `left` za ním začína pod ním.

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

## V Pythone

Tie isté pokyny sa zadávajú pomocou `merge_style`, slovníkom alebo reťazcom deklarácií:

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

## Pokyny, čítané z každého potomka

| Pokyn | Predvolená hodnota | Čo to je |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` alebo `none`. |
| `basis` | `0` | Hrúbka potomka pri jeho okraji: riadky pre `top` a `bottom`, stĺpce pre `left` a `right`. |

- Každý potomok `fill` dostane **ten istý** zvyšný obdĺžnik, takže viacero z nich tvorí vrstvy, neskorší vykreslený
  cez skorší; umiestnia sa až po všetkých okrajoch, nech sú medzi potomkami kdekoľvek.
- `none` nechá geometriu potomka tak: pre niečo, čo sa vznáša nad zvyškom.
- Skrytý potomok nedostane žiadny pruh a ostatní zaberú jeho miesto.

Rozloženie nemá vlastné vlastnosti.

## Pozri tiež

- [`DockLayout` v referenčnej príručke knižnice](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md#rozloženia)
