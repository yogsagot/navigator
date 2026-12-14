<!-- source: 5b7e60cc24ee -->
# ListViewer

En rullande lista med en markör, inuti en egen ram: Turbo Visions `TListViewer`. Den ritar sina rader själv, så en
rad är vilket värde som helst, aldrig en widget; en rullningslist visas på den högra ramen så snart listan är längre
än sina rader. [TreeView](tree-view.md), [FileList](file-list.md) och [HistoryList](history-list.md) är listor av
det här slaget.

![En lista över färgscheman i en dialogruta, med markören på ”nord”](../../en/widgets/shots/list-viewer.svg)

## I märkspråket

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

I en dialogruta är en lista utan egen ram (`framed: False`), som DOS Navigators var: dialogrutans ram räcker, och
rullningslisten tar den sista kolumnen. `items` och `cursor` får ett startvärde och binds aldrig: listan flyttar
markören själv, och en lista ersätts, i stället för att ändras på plats, för att räknas som ändrad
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

`selected` är posten under markören (`schemes.selected == "nord"`), eller `None` i en tom lista.

Vad en rad säger, ramens rubriker och vad Enter betyder är metoder att åsidosätta:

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

| Egenskap | Standard | Vad det är |
|---|---|---|
| `items` | `[]` | Det som listas. Får ett startvärde, binds aldrig; ersätt den för att ändra den. |
| `cursor` | `0` | Raden som markören står på. Får ett startvärde, binds aldrig. |
| `scroll` | `0` | Den första raden som visas; den följer markören av sig själv. |
| `header` | `0` | Rader som hålls kvar under den övre ramen, för kolumnrubriker. |
| `framed` | `True` | Om listan ritar en egen ram; utan den tar rullningslisten den sista kolumnen. |
| `tooltips` | `[]` | Ett verktygstips per post, i posternas ordning. |
| `page_keys` | `True` | Om PgUp och PgDn bläddrar i listan en sida; utan dem skickas de vidare utåt (till en flikvy). |
| `error` | `None` | Ett meddelande som visas i stället för raderna. |

Markörraden syns bara medan listan har tangentbordet.

## Tangenter

| Tangent | Vad den gör |
|---|---|
| Up, Down | Föregående eller nästa rad |
| PgUp, PgDn | En sida upp eller ned |
| Home, End | Första eller sista raden |
| Enter | `choose()`: ingenting, tills en underklass säger något |

Ett klick flyttar markören och en nedhållen knapp drar den, och rullar förbi kanterna; ett dubbelklick är
`choose()`; mushjulet rullar tre rader.

## Se även

- [`ListViewer` i biblioteksreferensen](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
