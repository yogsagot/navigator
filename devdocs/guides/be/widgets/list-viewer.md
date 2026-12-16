<!-- source: 5b7e60cc24ee -->
# ListViewer

Спіс з курсорам і пракруткай, ва ўласнай рамцы: `TListViewer` з Turbo Vision. Ён сам малюе свае радкі, таму радок — гэта любое значэнне, ніколі не віджэт; паласа пракруткі з'яўляецца на правай рамцы, як толькі спіс становіцца даўжэйшым за свае радкі. [TreeView](tree-view.md), [FileList](file-list.md) і [HistoryList](history-list.md) — спісы такога роду.

![Спіс колеравых схем у дыялогу, курсор на «nord»](../../en/widgets/shots/list-viewer.svg)

## У разметцы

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

У дыялогу спіс абыходзіцца без уласнай рамкі (`framed: False`), як было ў DOS Navigator: рамкі дыялога дастаткова, а паласа пракруткі займае апошні слупок. `items` і `cursor` атрымліваюць пачатковае значэнне, але ніколі не прывязваюцца: спіс сам перамяшчае курсор, а спіс, каб лічыцца змененым, замяняюць, а не мяняюць на месцы (`schemes.items = [*schemes.items, "ember"]`).

## У Python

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

`selected` — элемент пад курсорам (`schemes.selected == "nord"`) або `None` у пустым спісе.

Што паказвае радок, подпісы рамкі і што азначае Enter — гэта метады, якія перавызначаюцца:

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

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `items` | `[]` | Тое, што паказваецца ў спісе. Атрымлівае пачатковае значэнне, ніколі не прывязваецца; каб змяніць, замяніце яго. |
| `cursor` | `0` | Радок, на якім стаіць курсор. Атрымлівае пачатковае значэнне, ніколі не прывязваецца. |
| `scroll` | `0` | Першы паказаны радок; ён сам ідзе за курсорам. |
| `header` | `0` | Радкі, што застаюцца пад верхняй рамкай, для загалоўкаў слупкоў. |
| `framed` | `True` | Ці малюе спіс уласную рамку; калі выключана, паласа пракруткі займае апошні слупок. |
| `tooltips` | `[]` | Па адной падказцы на элемент, у парадку элементаў. |
| `page_keys` | `True` | Ці гартаюць PgUp і PgDn спіс па старонках; калі выключана, яны перадаюцца вонкі (да прадстаўлення з укладкамі). |
| `error` | `None` | Паведамленне, паказанае замест радкоў. |

Радок курсора паказваецца толькі тады, калі клавіятура ў спісу.

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Up, Down | Папярэдні або наступны радок |
| PgUp, PgDn | На старонку ўверх або ўніз |
| Home, End | Першы або апошні радок |
| Enter | `choose()`: нічога, пакуль падклас не вызначыць інакш |

Пстрычка перамяшчае курсор, а ўтрыманая кнопка цягне яго, пракручваючы за краі; падвойная пстрычка — гэта `choose()`; кола мышы пракручвае на тры радкі.

## Глядзіце таксама

- [`ListViewer` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
