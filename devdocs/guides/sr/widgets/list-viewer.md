<!-- source: 5b7e60cc24ee -->
# ListViewer

Списак који се помера, са курсором, у сопственом оквиру: `TListViewer` из Turbo Vision-а. Сам исцртава своје
редове, па је ред било каква вредност, никада виџет; клизач се појављује на десној ивици оквира чим је списак дужи
од својих редова. [TreeView](tree-view.md), [FileList](file-list.md) и [HistoryList](history-list.md) су спискови
ове врсте.

![Списак шема боја у дијалогу, курсор на „nord“](../../en/widgets/shots/list-viewer.svg)

## У означавању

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

У дијалогу списак иде без сопственог оквира (`framed: False`), као што је било у DOS Navigator-у: оквир дијалога је
довољан, а клизач заузима последњу колону. `items` и `cursor` се задају почетном вредношћу, никада не везују:
списак сам помера курсор, а списак се замењује, не мења на месту, да би се рачунао као промењен
(`schemes.items = [*schemes.items, "ember"]`).

## У Python-у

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

`selected` је ставка под курсором (`schemes.selected == "nord"`) или `None` у празном списку.

Шта ред каже, натписи оквира и шта значи Enter су методе које се преклапају:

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

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `items` | `[]` | Шта се приказује. Задаје се почетном вредношћу, никада не везује; замените га да бисте га променили. |
| `cursor` | `0` | Ред на коме је курсор. Задаје се почетном вредношћу, никада не везује. |
| `scroll` | `0` | Први приказани ред; сам прати курсор. |
| `header` | `0` | Редови задржани испод горње ивице оквира, за наслове колона. |
| `framed` | `True` | Да ли списак црта сопствени оквир; без њега клизач заузима последњу колону. |
| `tooltips` | `[]` | Савет за сваку ставку, редом ставки. |
| `page_keys` | `True` | Да ли PgUp и PgDn листају списак по страницама; искључено, прослеђују се даље навише (језичцима). |
| `error` | `None` | Порука приказана уместо редова. |

Ред са курсором се приказује само док списак има тастатуру.

## Тастери

| Тастер | Шта ради |
|---|---|
| Up, Down | Претходни или следећи ред |
| PgUp, PgDn | Страница навише или наниже |
| Home, End | Први или последњи ред |
| Enter | `choose()`: ништа, док поткласа не каже другачије |

Клик помера курсор, а задржан тастер га превлачи, померајући списак преко ивица; двоклик је `choose()`; точкић
миша помера за три реда.

## Видети такође

- [`ListViewer` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
