<!-- source: 5b7e60cc24ee -->
# ListViewer

Ritināms saraksts ar kursoru savā paša rāmī: Turbo Vision `TListViewer`. Tas pats zīmē savas rindas, tāpēc rinda ir
jebkura vērtība, nekad ne logrīks; ritjosla parādās labajā rāmī, tiklīdz saraksts ir garāks par tā rindām.
[TreeView](tree-view.md), [FileList](file-list.md) un [HistoryList](history-list.md) ir šāda veida saraksti.

![Krāsu shēmu saraksts dialogā, kursors uz "nord"](../../en/widgets/shots/list-viewer.svg)

## Iezīmēšanā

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

Dialogā saraksts ir bez sava rāmja (`framed: False`), kā tas bija DOS Navigator: pietiek ar dialoga rāmi, un ritjosla
aizņem pēdējo kolonnu. `items` un `cursor` tiek iepriekš aizpildīti, nekad nepiesaistīti: saraksts kursoru pārvieto
pats, un saraksts ir jāaizstāj, nevis jāmaina uz vietas, lai tas skaitītos mainīts
(`schemes.items = [*schemes.items, "ember"]`).

## Python kodā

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

`selected` ir elements zem kursora (`schemes.selected == "nord"`) vai `None` tukšā sarakstā.

Ko saka rinda, rāmja uzraksti un ko nozīmē Enter, ir metodes, ko pārrakstīt:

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

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `items` | `[]` | Kas tiek parādīts. Iepriekš aizpildīts, nekad nepiesaistīts; lai to mainītu, aizstājiet to. |
| `cursor` | `0` | Rinda, uz kuras ir kursors. Iepriekš aizpildīts, nekad nepiesaistīts. |
| `scroll` | `0` | Pirmā parādītā rinda; tā pati seko kursoram. |
| `header` | `0` | Rindas, ko patur zem augšējā rāmja, kolonnu virsrakstiem. |
| `framed` | `True` | Vai saraksts zīmē pats savu rāmi; ja ne, ritjosla aizņem pēdējo kolonnu. |
| `tooltips` | `[]` | Rīka padoms katram elementam, elementu secībā. |
| `page_keys` | `True` | Vai PgUp un PgDn pāršķir sarakstu pa lappusei; ja ne, tie tiek nodoti tālāk uz āru (cilņu skatam). |
| `error` | `None` | Ziņojums, ko parāda rindu vietā. |

Kursora rinda ir redzama tikai tad, kad sarakstam ir tastatūra.

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Up, Down | Iepriekšējā vai nākamā rinda |
| PgUp, PgDn | Lappusi augšup vai lejup |
| Home, End | Pirmā vai pēdējā rinda |
| Enter | `choose()`: neko, kamēr apakšklase nenosaka citādi |

Klikšķis pārvieto kursoru, un turēta poga to velk, ritinot pāri malām; dubultklikšķis ir `choose()`; ritenis ritina
trīs rindas.

## Skatīt arī

- [`ListViewer` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
