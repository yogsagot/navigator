<!-- source: c47ab470ac06 -->
# DockLayout

Fills acoblats a les vores, i el que queda al mig, omplert. Cada fill diu on amb la seva indicació d'estil `dock` i
quin gruix amb la seva `basis`. No pinta res per si mateixa; aquí conté dues llistes i dues línies de text en un
diàleg.

![Un diàleg amb una línia acoblada a dalt, una a baix, una llista a l'esquerra i una llista que omple la resta](../../en/widgets/shots/dock-layout.svg)

## En marcatge

Les indicacions van al bloc `style:` del fill. Els fills de les vores es retallen les seves franges del que queda en
l'ordre en què apareixen, de manera que el primer `top` és el de més amunt i un `left` posterior comença per sota
d'ell.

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

## En Python

Les mateixes indicacions es donen amb `merge_style`, amb un diccionari o amb una cadena de declaracions:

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

## Indicacions, llegides de cada fill

| Indicació | Per defecte | Què és |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` o `none`. |
| `basis` | `0` | El gruix del fill contra la seva vora: files per a `top` i `bottom`, columnes per a `left` i `right`. |

- Tots els fills `fill` reben **el mateix** rectangle sobrant, de manera que si n'hi ha diversos fan de capes, els
  posteriors pintats damunt dels anteriors; es col·loquen després de totes les vores, sigui on sigui que apareguin
  entre els fills.
- `none` deixa la geometria del fill tal com és: per a una cosa que sura damunt de la resta.
- Un fill amagat no rep cap franja, i els altres n'ocupen l'espai.

La disposició no té propietats pròpies.

## Vegeu també

- [`DockLayout` a la referència de la biblioteca](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md#disposicions)
