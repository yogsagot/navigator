<!-- source: 5b7e60cc24ee -->
# ListViewer

Een scrollende lijst met een cursor, binnen een eigen kader: de `TListViewer` van Turbo Vision. Ze tekent haar eigen
rijen, dus een rij is een willekeurige waarde, nooit een widget; een schuifbalk verschijnt op het rechterkader zodra de
lijst langer is dan haar rijen. [TreeView](tree-view.md), [FileList](file-list.md) en [HistoryList](history-list.md)
zijn lijsten van deze soort.

![Een lijst van kleurenschema's in een dialoogvenster, de cursor op "nord"](../../en/widgets/shots/list-viewer.svg)

## In opmaak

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

In een dialoogvenster heeft een lijst geen eigen kader (`framed: False`), zoals bij DOS Navigator: het kader van het
dialoogvenster is genoeg, en de schuifbalk neemt de laatste kolom. `items` en `cursor` krijgen een beginwaarde en
worden nooit gebonden: de lijst verplaatst de cursor zelf, en een lijst wordt vervangen, niet ter plekke gewijzigd,
om als gewijzigd te tellen (`schemes.items = [*schemes.items, "ember"]`).

## In Python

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

`selected` is het item onder de cursor (`schemes.selected == "nord"`), of `None` in een lege lijst.

Wat een rij zegt, de opschriften van het kader en wat Enter betekent zijn methoden om te overschrijven:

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

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `items` | `[]` | Wat er getoond wordt. Krijgt een beginwaarde, wordt nooit gebonden; vervang het om het te wijzigen. |
| `cursor` | `0` | De rij waarop de cursor staat. Krijgt een beginwaarde, wordt nooit gebonden. |
| `scroll` | `0` | De eerste getoonde rij; ze volgt de cursor vanzelf. |
| `header` | `0` | Regels die onder het bovenste kader worden vrijgehouden, voor kolomkoppen. |
| `framed` | `True` | Of de lijst haar eigen kader tekent; uit, dan neemt de schuifbalk de laatste kolom. |
| `tooltips` | `[]` | Een tooltip per item, in de volgorde van de items. |
| `page_keys` | `True` | Of PgUp en PgDn de lijst per pagina verschuiven; uit, dan gaan ze naar buiten door (naar een tabbladweergave). |
| `error` | `None` | Een melding die in plaats van de rijen wordt getoond. |

De cursorrij is alleen te zien zolang de lijst het toetsenbord heeft.

## Toetsen

| Toets | Wat het doet |
|---|---|
| Up, Down | De vorige of volgende rij |
| PgUp, PgDn | Een pagina omhoog of omlaag |
| Home, End | De eerste of laatste rij |
| Enter | `choose()`: niets, tot een subklasse iets zegt |

Een klik verplaatst de cursor en een ingedrukt gehouden knop sleept hem mee, voorbij de randen scrollend; een
dubbelklik is `choose()`; het wieltje scrolt drie rijen.

## Zie ook

- [`ListViewer` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
