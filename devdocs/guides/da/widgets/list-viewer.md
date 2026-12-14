<!-- source: 5b7e60cc24ee -->
# ListViewer

En rullende liste med en markør, inden for sin egen ramme: Turbo Visions `TListViewer`. Den tegner selv sine rækker,
så en række er en hvilken som helst værdi, aldrig en widget; en rullebjælke dukker op i den højre ramme, så snart
listen er længere end dens rækker. [TreeView](tree-view.md), [FileList](file-list.md) og
[HistoryList](history-list.md) er lister af denne slags.

![En liste over farveskemaer i en dialogboks, markøren på "nord"](../../en/widgets/shots/list-viewer.svg)

## I markup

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

I en dialogboks står en liste uden sin egen ramme (`framed: False`), som DOS Navigators gjorde: dialogboksens ramme
er nok, og rullebjælken tager den sidste kolonne. `items` og `cursor` får en startværdi, men bindes aldrig: listen
flytter selv markøren, og en liste skal udskiftes, ikke ændres på stedet, for at tælle som ændret
(`schemes.items = [*schemes.items, "ember"]`).

## I Python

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

`selected` er elementet under markøren (`schemes.selected == "nord"`), eller `None` i en tom liste.

Hvad en række siger, rammens tekster og hvad Enter betyder, er metoder, der kan tilsidesættes:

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

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `items` | `[]` | Det, der vises. Får en startværdi, bindes aldrig; udskift den for at ændre den. |
| `cursor` | `0` | Den række, markøren står på. Får en startværdi, bindes aldrig. |
| `scroll` | `0` | Den første viste række; den følger selv markøren. |
| `header` | `0` | Linjer, der holdes under den øverste ramme, til kolonneoverskrifter. |
| `framed` | `True` | Om listen tegner sin egen ramme; slået fra tager rullebjælken den sidste kolonne. |
| `tooltips` | `[]` | Et tooltip pr. element, i elementernes rækkefølge. |
| `page_keys` | `True` | Om PgUp og PgDn bladrer i listen; slået fra går de videre udad (til en fanevisning). |
| `error` | `None` | En meddelelse, der vises i stedet for rækkerne. |

Markørens række vises kun, mens listen har tastaturet.

## Taster

| Tast | Hvad den gør |
|---|---|
| Up, Down | Den forrige eller næste række |
| PgUp, PgDn | En side op eller ned |
| Home, End | Den første eller sidste række |
| Enter | `choose()`: intet, indtil en underklasse siger noget |

Et klik flytter markøren, og en holdt knap trækker den og ruller forbi kanterne; et dobbeltklik er `choose()`;
musehjulet ruller tre rækker.

## Se også

- [`ListViewer` i biblioteksreferencen](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
