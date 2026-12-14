<!-- source: c47ab470ac06 -->
# DockLayout

Kinder, an die Ränder angedockt, und was in der Mitte übrig bleibt, gefüllt. Jedes Kind sagt mit seinem Stilhinweis
`dock`, wo, und mit seinem `basis`, wie dick. Es zeichnet selbst nichts; hier hält es zwei Listen und zwei Textzeilen
in einem Dialog.

![Ein Dialog mit einer Zeile oben angedockt, einer unten, einer Liste links und einer Liste, die den Rest füllt](../../en/widgets/shots/dock-layout.svg)

## In Markup

Die Hinweise stehen im `style:`-Block des Kindes. Die Randkinder schneiden ihre Streifen in der Reihenfolge, in der
sie kommen, von dem ab, was übrig ist: Das erste `top` ist also das oberste, und ein `left` danach beginnt unter ihm.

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

Dieselben Hinweise werden mit `merge_style` gegeben, als Mapping oder als Deklarationszeichenkette:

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

## Hinweise, von jedem Kind gelesen

| Hinweis | Standard | Bedeutung |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` oder `none`. |
| `basis` | `0` | Die Dicke des Kindes an seinem Rand: Zeilen für `top` und `bottom`, Spalten für `left` und `right`. |

- Jedes `fill`-Kind erhält **dasselbe** übrige Rechteck, mehrere davon sind also Ebenen, das spätere über das
  frühere gezeichnet; sie werden nach allen Rändern platziert, wo immer sie unter den Kindern stehen.
- `none` lässt die Geometrie des Kindes unverändert: für etwas, das über dem Rest schwebt.
- Ein verstecktes Kind erhält keinen Streifen, und die anderen nehmen seinen Platz ein.

Das Layout hat keine eigenen Eigenschaften.

## Siehe auch

- [`DockLayout` in der Bibliotheksreferenz](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md#layouts)
