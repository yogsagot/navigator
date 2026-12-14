<!-- source: 5b7e60cc24ee -->
# ListViewer

Seznam s kazalcem, ki se drsi, znotraj lastnega okvirja: `TListViewer` iz Turbo Visiona. Svoje vrstice izriše sam,
zato je vrstica katera koli vrednost, nikoli gradnik; drsni trak se pojavi na desnem robu okvirja, ko je seznam daljši
od vrstic, ki jih ima. [TreeView](tree-view.md), [FileList](file-list.md) in [HistoryList](history-list.md) so seznami
te vrste.

![Seznam barvnih shem v pogovornem oknu, kazalec na „nord“](../../en/widgets/shots/list-viewer.svg)

## V oznakah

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

V pogovornem oknu je seznam brez lastnega okvirja (`framed: False`), kot je bil v DOS Navigatorju: okvir pogovornega
okna zadostuje, drsni trak pa zasede zadnji stolpec. `items` in `cursor` dobita začetno vrednost, nikoli se ne
vežeta: seznam sam premika kazalec, seznam pa je treba zamenjati, ne spremeniti na mestu, da šteje kot spremenjen
(`schemes.items = [*schemes.items, "ember"]`).

## V Pythonu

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

`selected` je element pod kazalcem (`schemes.selected == "nord"`) ali `None` v praznem seznamu.

Kaj piše v vrstici, napisi okvirja in kaj pomeni Enter, so metode, ki jih prepišete:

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

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `items` | `[]` | Kaj je na seznamu. Dobi začetno vrednost, nikoli se ne veže; zamenjajte ga, da ga spremenite. |
| `cursor` | `0` | Vrstica, na kateri je kazalec. Dobi začetno vrednost, nikoli se ne veže. |
| `scroll` | `0` | Prva prikazana vrstica; sama sledi kazalcu. |
| `header` | `0` | Vrstice, pridržane pod zgornjim robom okvirja, za naslove stolpcev. |
| `framed` | `True` | Ali seznam riše lasten okvir; če je izklopljeno, drsni trak zasede zadnji stolpec. |
| `tooltips` | `[]` | Po en namig (tooltip) za vsak element, v vrstnem redu elementov. |
| `page_keys` | `True` | Ali PgUp in PgDn listata seznam po straneh; če je izklopljeno, gresta naprej navzven (k pogledu z zavihki). |
| `error` | `None` | Sporočilo, prikazano namesto vrstic. |

Vrstica s kazalcem je vidna le, dokler ima seznam tipkovnico.

## Tipke

| Tipka | Kaj naredi |
|---|---|
| Up, Down | Prejšnja ali naslednja vrstica |
| PgUp, PgDn | Stran gor ali dol |
| Home, End | Prva ali zadnja vrstica |
| Enter | `choose()`: nič, dokler podrazred ne določi drugače |

Klik premakne kazalec, pridržan gumb ga vleče in seznam se drsi čez robove; dvoklik je `choose()`; kolesce miške
premakne seznam za tri vrstice.

## Glejte tudi

- [`ListViewer` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
