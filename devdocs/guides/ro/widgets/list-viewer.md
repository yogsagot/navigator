<!-- source: 5b7e60cc24ee -->
# ListViewer

O listă care se derulează, cu un cursor, într-un cadru propriu: `TListViewer` din Turbo Vision. Își desenează singură
rândurile, așa că un rând este orice valoare, niciodată un widget; o bară de derulare apare pe cadrul din dreapta de
îndată ce lista este mai lungă decât rândurile sale. [TreeView](tree-view.md), [FileList](file-list.md) și
[HistoryList](history-list.md) sunt liste de acest fel.

![O listă de scheme de culori într-o casetă de dialog, cu cursorul pe „nord”](../../en/widgets/shots/list-viewer.svg)

## În marcaj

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

Într-o casetă de dialog, o listă nu are cadru propriu (`framed: False`), cum era și în DOS Navigator: cadrul casetei de
dialog este suficient, iar bara de derulare ocupă ultima coloană. `items` și `cursor` primesc o valoare inițială, nu se
leagă: lista mută singură cursorul, iar o listă se înlocuiește, nu se modifică pe loc, pentru a conta ca modificată
(`schemes.items = [*schemes.items, "ember"]`).

## În Python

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

`selected` este elementul de sub cursor (`schemes.selected == "nord"`) sau `None` într-o listă goală.

Ce spune un rând, titlurile din cadru și ce înseamnă Enter sunt metode de suprascris:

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

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `items` | `[]` | Ce se listează. Primește o valoare inițială, nu se leagă; înlocuiți-o pentru a o schimba. |
| `cursor` | `0` | Rândul pe care se află cursorul. Primește o valoare inițială, nu se leagă. |
| `scroll` | `0` | Primul rând afișat; urmează singur cursorul. |
| `header` | `0` | Linii păstrate sub cadrul de sus, pentru titlurile coloanelor. |
| `framed` | `True` | Dacă lista își desenează propriul cadru; fără el, bara de derulare ocupă ultima coloană. |
| `tooltips` | `[]` | Câte un indiciu pentru fiecare element, în ordinea elementelor. |
| `page_keys` | `True` | Dacă PgUp și PgDn derulează lista câte o pagină; dezactivat, trec mai departe în afară (către o vedere cu file). |
| `error` | `None` | Un mesaj afișat în locul rândurilor. |

Rândul cursorului se vede doar cât timp lista are tastatura.

## Taste

| Tastă | Ce face |
|---|---|
| Up, Down | Rândul anterior sau următor |
| PgUp, PgDn | O pagină în sus sau în jos |
| Home, End | Primul sau ultimul rând |
| Enter | `choose()`: nimic, până când o subclasă spune altceva |

Un clic mută cursorul, iar un buton ținut apăsat îl trage, derulând dincolo de margini; un dublu clic înseamnă
`choose()`; rotița mouse-ului derulează trei rânduri.

## Vedeți și

- [`ListViewer` în referința bibliotecii](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
