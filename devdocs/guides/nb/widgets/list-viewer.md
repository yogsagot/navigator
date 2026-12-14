<!-- source: 5b7e60cc24ee -->
# ListViewer

En rullende liste med markør, inne i en egen ramme: Turbo Visions `TListViewer`. Den tegner radene sine selv, så en rad er en hvilken som helst verdi, aldri en widget; et rullefelt dukker opp på den høyre rammen så snart listen er lengre enn radene den har.
[TreeView](tree-view.md), [FileList](file-list.md) og [HistoryList](history-list.md) er lister av dette slaget.

![En liste over fargeskjemaer i en dialogboks, med markøren på «nord»](../../en/widgets/shots/list-viewer.svg)

## I markering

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

I en dialogboks står en liste uten egen ramme (`framed: False`), slik DOS Navigators gjorde: dialogboksens ramme er nok, og rullefeltet tar den siste kolonnen. `items` og `cursor` fylles inn med en startverdi og bindes aldri: listen flytter markøren selv, og en liste må erstattes, ikke endres på stedet, for å regnes som endret (`schemes.items = [*schemes.items, "ember"]`).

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

Hva en rad sier, rammens tekster og hva Enter betyr, er metoder å overstyre:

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

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `items` | `[]` | Det som vises. Fylles inn med en startverdi, bindes aldri; erstatt den for å endre den. |
| `cursor` | `0` | Raden markøren står på. Fylles inn med en startverdi, bindes aldri. |
| `scroll` | `0` | Den første raden som vises; den følger markøren av seg selv. |
| `header` | `0` | Linjer som holdes under den øverste rammen, for kolonneoverskrifter. |
| `framed` | `True` | Om listen tegner sin egen ramme; er den av, tar rullefeltet den siste kolonnen. |
| `tooltips` | `[]` | Et verktøytips per element, i elementenes rekkefølge. |
| `page_keys` | `True` | Om PgUp og PgDn blar en side i listen; er den av, sendes de videre utover (til en fanevisning). |
| `error` | `None` | En melding som vises i stedet for radene. |

Markørraden vises bare mens listen har tastaturet.

## Taster

| Tast | Hva den gjør |
|---|---|
| Up, Down | Forrige eller neste rad |
| PgUp, PgDn | En side opp eller ned |
| Home, End | Første eller siste rad |
| Enter | `choose()`: ingenting, før en underklasse sier noe |

Et klikk flytter markøren, og en knapp som holdes nede, drar den og ruller forbi kantene; et dobbeltklikk er `choose()`; hjulet ruller tre rader.

## Se også

- [`ListViewer` i bibliotekreferansen](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
