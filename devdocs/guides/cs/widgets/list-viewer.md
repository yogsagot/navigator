<!-- source: 5b7e60cc24ee -->
# ListViewer

Posuvný seznam s kurzorem, ve vlastním rámečku: `TListViewer` z Turbo Vision. Své řádky si vykresluje sám, takže
řádek je libovolná hodnota, nikdy widget; jakmile je seznam delší než jeho řádky, objeví se na pravém okraji rámečku
posuvník. [TreeView](tree-view.md), [FileList](file-list.md) a [HistoryList](history-list.md) jsou seznamy tohoto
druhu.

![Seznam barevných schémat v dialogovém okně, kurzor na „nord“](../../en/widgets/shots/list-viewer.svg)

## Ve značkování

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

V dialogovém okně je seznam bez vlastního rámečku (`framed: False`), jako tomu bylo v DOS Navigatoru: rámeček
dialogového okna stačí a posuvník zabere poslední sloupec. `items` a `cursor` se zadávají počáteční hodnotou, nikdy
se nenavazují: seznam si kurzor posouvá sám a seznam se nahrazuje, nemění se na místě, aby se počítal za změněný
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

`selected` je položka pod kurzorem (`schemes.selected == "nord"`), v prázdném seznamu `None`.

Co řádek říká, popisky rámečku a co znamená Enter, jsou metody k přepsání:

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

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `items` | `[]` | Co se vypisuje. Zadává se počáteční hodnotou, nikdy se nenavazuje; ke změně jej nahraďte. |
| `cursor` | `0` | Řádek, na kterém je kurzor. Zadává se počáteční hodnotou, nikdy se nenavazuje. |
| `scroll` | `0` | První zobrazený řádek; sleduje kurzor sám. |
| `header` | `0` | Řádky ponechané pod horním rámečkem, pro záhlaví sloupců. |
| `framed` | `True` | Zda seznam kreslí vlastní rámeček; bez něj zabere posuvník poslední sloupec. |
| `tooltips` | `[]` | Tip (tooltip) ke každé položce, v pořadí položek. |
| `page_keys` | `True` | Zda PgUp a PgDn listují seznamem po stránkách; vypnuto, předávají se dál ven (do zobrazení s kartami). |
| `error` | `None` | Zpráva zobrazená místo řádků. |

Řádek s kurzorem je vidět jen tehdy, když má seznam klávesnici.

## Klávesy

| Klávesa | Co dělá |
|---|---|
| Up, Down | Předchozí nebo další řádek |
| PgUp, PgDn | O stránku nahoru nebo dolů |
| Home, End | První nebo poslední řádek |
| Enter | `choose()`: nic, dokud podtřída neřekne jinak |

Kliknutí přesune kurzor a držené tlačítko jej táhne a posouvá seznam za okraje; dvojklik je `choose()`; kolečko
myši posune o tři řádky.

## Viz také

- [`ListViewer` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
