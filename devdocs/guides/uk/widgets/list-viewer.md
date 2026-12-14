<!-- source: 5b7e60cc24ee -->
# ListViewer

Прокручуваний список із курсором у власній рамці: `TListViewer` Turbo Vision. Він сам малює свої рядки, тож рядок --
це будь-яке значення, ніколи не віджет; смуга прокручування з'являється на правій рамці, щойно список стає довшим за
кількість рядків. [TreeView](tree-view.md), [FileList](file-list.md) і [HistoryList](history-list.md) -- списки
такого типу.

![Список кольорових схем у діалозі, курсор на «nord»](../../en/widgets/shots/list-viewer.svg)

## У розмітці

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

У діалозі список обходиться без власної рамки (`framed: False`), як це було в DOS Navigator: рамки діалогу
досить, а смуга прокручування займає останній стовпець. `items` і `cursor` задають початковими значеннями, ніколи не
прив'язують: список сам рухає курсор, а щоб список вважався зміненим, його замінюють, а не змінюють на місці
(`schemes.items = [*schemes.items, "ember"]`).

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

`selected` -- пункт під курсором (`schemes.selected == "nord"`) або `None` у порожньому списку.

Що каже рядок, надписи рамки і що означає Enter -- це методи, які можна перевизначити:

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

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `items` | `[]` | Те, що показується. Задається початковим значенням, ніколи не прив'язується; щоб змінити, замініть його. |
| `cursor` | `0` | Рядок, на якому курсор. Задається початковим значенням, ніколи не прив'язується. |
| `scroll` | `0` | Перший показаний рядок; сам іде за курсором. |
| `header` | `0` | Рядки, залишені під верхньою рамкою, для заголовків стовпців. |
| `framed` | `True` | Чи малює список власну рамку; якщо ні, смуга прокручування займає останній стовпець. |
| `tooltips` | `[]` | Підказка для кожного пункту, у порядку пунктів. |
| `page_keys` | `True` | Чи гортають PgUp і PgDn список посторінково; якщо ні, вони передаються назовні (до вкладок). |
| `error` | `None` | Повідомлення, показане замість рядків. |

Рядок курсора видно лише тоді, коли клавіатура в списку.

## Клавіші

| Клавіша | Що робить |
|---|---|
| Up, Down | Попередній чи наступний рядок |
| PgUp, PgDn | На сторінку вгору чи вниз |
| Home, End | Перший чи останній рядок |
| Enter | `choose()`: нічого, доки підклас не скаже інакше |

Клацання переміщує курсор, а утримувана кнопка тягне його, прокручуючи за краї; подвійне клацання -- це `choose()`;
коліщатко прокручує на три рядки.

## Див. також

- [`ListViewer` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
