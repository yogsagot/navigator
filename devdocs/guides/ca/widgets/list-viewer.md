<!-- source: 5b7e60cc24ee -->
# ListViewer

Una llista desplaçable amb cursor, dins d'un marc propi: el `TListViewer` de Turbo Vision. Pinta les seves pròpies
files, de manera que una fila és qualsevol valor, mai un giny; apareix una barra de desplaçament al marc dret quan la
llista és més llarga que les files que té. [TreeView](tree-view.md), [FileList](file-list.md) i
[HistoryList](history-list.md) són llistes d'aquest tipus.

![Una llista d'esquemes de colors en un quadre de diàleg, amb el cursor a «nord»](../../en/widgets/shots/list-viewer.svg)

## En marcatge

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

En un quadre de diàleg una llista va sense marc propi (`framed: False`), com feia DOS Navigator: el marc del diàleg
n'hi ha prou, i la barra de desplaçament ocupa l'última columna. `items` i `cursor` s'inicialitzen, mai es vinculen:
la llista mou el cursor per si mateixa, i una llista se substitueix, no es canvia in situ, perquè compti com a
canviada (`schemes.items = [*schemes.items, "ember"]`).

## En Python

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` és l'element sota el cursor (`schemes.selected == "nord"`), o `None` en una llista buida.

El que diu una fila, els rètols del marc i el que significa Enter són mètodes per sobreescriure:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `items` | `[]` | Què es llista. S'inicialitza, mai es vincula; substituïu-la per canviar-la. |
| `cursor` | `0` | La fila on és el cursor. S'inicialitza, mai es vincula. |
| `scroll` | `0` | La primera fila que es mostra; segueix el cursor per si mateixa. |
| `header` | `0` | Línies reservades sota el marc superior, per als encapçalaments de columna. |
| `framed` | `True` | Si la llista dibuixa el seu propi marc; desactivat, la barra de desplaçament ocupa l'última columna. |
| `tooltips` | `[]` | Una indicació emergent per element, en l'ordre dels elements. |
| `page_keys` | `True` | Si PgUp i PgDn passen pàgina a la llista; desactivat, passen cap enfora (a una vista de pestanyes). |
| `error` | `None` | Un missatge que es mostra en lloc de les files. |

La fila del cursor només es veu mentre la llista té el teclat.

## Tecles

| Tecla | Què fa |
|---|---|
| Up, Down | La fila anterior o la següent |
| PgUp, PgDn | Una pàgina amunt o avall |
| Home, End | La primera o l'última fila |
| Enter | `choose()`: res, fins que una subclasse ho digui |

Un clic mou el cursor i un botó mantingut premut l'arrossega, desplaçant més enllà de les vores; un doble clic és
`choose()`; la roda del ratolí desplaça tres files.

## Vegeu també

- [`ListViewer` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
