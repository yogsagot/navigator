<!-- source: c47ab470ac06 -->
# DockLayout

Potomci ukotvení k okrajům a to, co zbude uprostřed, vyplněné. Každý potomek říká kde svým pokynem pro styl `dock`
a jak silný svým `basis`. Sám nic nevykresluje; zde v dialogovém okně drží dva seznamy a dva řádky textu.

![Dialogové okno s řádkem ukotveným nahoře, jedním dole, seznamem vlevo a seznamem, který vyplňuje zbytek](../../en/widgets/shots/dock-layout.svg)

## Ve značkování

Pokyny patří do bloku `style:` potomka. Potomci u okrajů si odkrajují své pruhy ze zbývajícího místa v pořadí, v jakém
přicházejí, takže první `top` je nejvýš a `left` za ním začíná pod ním.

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

Tytéž pokyny se zadávají metodou `merge_style`, slovníkem nebo řetězcem deklarací:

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

## Pokyny čtené z každého potomka

| Pokyn | Výchozí | Co to je |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` nebo `none`. |
| `basis` | `0` | Tloušťka potomka podél jeho okraje: řádky pro `top` a `bottom`, sloupce pro `left` a `right`. |

- Každý potomek `fill` dostane **tentýž** zbývající obdélník, takže několik takových tvoří vrstvy, pozdější vykreslené
  přes dřívější; umisťují se až po všech okrajích, ať mezi potomky přicházejí kdekoli.
- `none` nechá geometrii potomka být: pro něco, co se vznáší nad ostatním.
- Skrytý potomek nedostane žádný pruh a ostatní zaberou jeho místo.

Rozvržení nemá žádné vlastní vlastnosti.

## Viz také

- [`DockLayout` v referenční příručce knihovny](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md#rozvržení)
