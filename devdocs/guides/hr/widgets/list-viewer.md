<!-- source: 5b7e60cc24ee -->
# ListViewer

Popis koji se pomiče, s pokazivačem, unutar vlastitog okvira: `TListViewer` iz Turbo Visiona. Sam iscrtava svoje
retke, pa je redak bilo koja vrijednost, nikad widget; traka za pomicanje pojavljuje se na desnom rubu okvira čim je
popis dulji od svojih redaka. [TreeView](tree-view.md), [FileList](file-list.md) i [HistoryList](history-list.md)
popisi su ove vrste.

![Popis shema boja u dijaloškom okviru, s pokazivačem na „nord“](../../en/widgets/shots/list-viewer.svg)

## U označavanju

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

U dijaloškom okviru popis ide bez vlastitog okvira (`framed: False`), kao u DOS Navigatoru: okvir dijaloškog okvira
je dovoljan, a traka za pomicanje zauzima posljednji stupac. `items` i `cursor` dobivaju početnu vrijednost, nikad se
ne vežu: popis sam pomiče pokazivač, a popis se zamjenjuje, ne mijenja na mjestu, da bi se računao kao promijenjen
(`schemes.items = [*schemes.items, "ember"]`).

## U Pythonu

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

`selected` je stavka pod pokazivačem (`schemes.selected == "nord"`), ili `None` u praznom popisu.

Što redak prikazuje, natpisi okvira i što znači Enter metode su koje se nadjačavaju:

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

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `items` | `[]` | Ono što se prikazuje. Dobiva početnu vrijednost, nikad se ne veže; zamijenite ga da biste ga promijenili. |
| `cursor` | `0` | Redak na kojem je pokazivač. Dobiva početnu vrijednost, nikad se ne veže. |
| `scroll` | `0` | Prvi prikazani redak; sam slijedi pokazivač. |
| `header` | `0` | Retci zadržani ispod gornjeg ruba okvira, za naslove stupaca. |
| `framed` | `True` | Crta li popis vlastiti okvir; kad je isključeno, traka za pomicanje zauzima posljednji stupac. |
| `tooltips` | `[]` | Savjet (tooltip) po stavci, redoslijedom stavki. |
| `page_keys` | `True` | Listaju li PgUp i PgDn popis po stranicama; kad je isključeno, prosljeđuju se prema van (prikazu s karticama). |
| `error` | `None` | Poruka prikazana umjesto redaka. |

Redak s pokazivačem vidi se samo dok popis ima tipkovnicu.

## Tipke

| Tipka | Što radi |
|---|---|
| Up, Down | Prethodni ili sljedeći redak |
| PgUp, PgDn | Stranicu gore ili dolje |
| Home, End | Prvi ili posljednji redak |
| Enter | `choose()`: ništa, dok podklasa ne kaže drukčije |

Klik pomiče pokazivač, a držana tipka miša vuče ga i pomiče popis preko rubova; dvoklik je `choose()`; kotačić miša
pomiče za tri retka.

## Vidi također

- [`ListViewer` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
