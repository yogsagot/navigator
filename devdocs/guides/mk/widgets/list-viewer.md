<!-- source: 5b7e60cc24ee -->
# ListViewer

Листа што лизга, со курсор, во своја рамка: `TListViewer` на Turbo Vision. Сама ги исцртува своите редови, па редот
е која било вредност, никогаш виџет; на десната рамка се појавува лента за лизгање штом листата стане подолга од
своите редови. [TreeView](tree-view.md), [FileList](file-list.md) и [HistoryList](history-list.md) се листи од
овој вид.

![Листа на шеми на бои во дијалог, курсорот е на „nord“](../../en/widgets/shots/list-viewer.svg)

## Во јазикот за означување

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

Во дијалог листата е без своја рамка (`framed: False`), како кај DOS Navigator: рамката на дијалогот е доволна, а
лентата за лизгање ја зема последната колона. `items` и `cursor` се пополнуваат, никогаш не се врзуваат: листата
сама го движи курсорот, а листата се заменува, не се менува на место, за да се смета за променета
(`schemes.items = [*schemes.items, "ember"]`).

## Во Python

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

`selected` е ставката под курсорот (`schemes.selected == "nord"`), или `None` во празна листа.

Што кажува редот, натписите на рамката и што значи Enter се методи за препокривање:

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

| Својство | Основно | Што е |
|---|---|---|
| `items` | `[]` | Што се листа. Се пополнува, никогаш не се врзува; заменете ја за да ја промените. |
| `cursor` | `0` | Редот на кој е курсорот. Се пополнува, никогаш не се врзува. |
| `scroll` | `0` | Првиот прикажан ред; сам го следи курсорот. |
| `header` | `0` | Редови задржани под горната рамка, за наслови на колоните. |
| `framed` | `True` | Дали листата црта своја рамка; без неа лентата за лизгање ја зема последната колона. |
| `tooltips` | `[]` | Совет (tooltip) за секоја ставка, по редоследот на ставките. |
| `page_keys` | `True` | Дали PgUp и PgDn ја листаат листата по страници; ако не, продолжуваат нанадвор (до приказ со јазичиња). |
| `error` | `None` | Порака прикажана наместо редовите. |

Редот со курсорот се гледа само додека листата ја има тастатурата.

## Тастери

| Тастер | Што прави |
|---|---|
| Up, Down | Претходниот или следниот ред |
| PgUp, PgDn | Една страница нагоре или надолу |
| Home, End | Првиот или последниот ред |
| Enter | `choose()`: ништо, додека подкласата не каже |

Клик го поместува курсорот, а задржано копче го влече, лизгајќи преку рабовите; двоен клик е `choose()`;
тркалцето на глушецот лизга по три реда.

## Видете исто така

- [`ListViewer` во референцата за библиотеката](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
