<!-- source: 5b7e60cc24ee -->
# ListViewer

Превъртащ се списък с курсор в собствена рамка: `TListViewer` на Turbo Vision. Той сам рисува редовете си, затова
редът е произволна стойност, никога уиджет; лента за превъртане се появява в дясната рамка, щом списъкът стане
по-дълъг от редовете си. [TreeView](tree-view.md), [FileList](file-list.md) и [HistoryList](history-list.md) са
списъци от този вид.

![Списък с цветови схеми в диалогов прозорец, курсорът е върху „nord“](../../en/widgets/shots/list-viewer.svg)

## В маркирането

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

В диалогов прозорец списъкът е без собствена рамка (`framed: False`), както в DOS Navigator: рамката на диалоговия
прозорец е достатъчна, а лентата за превъртане заема последната колона. `items` и `cursor` получават начална
стойност, никога не се обвързват: списъкът сам движи курсора, а списъкът се заменя, не се променя на място, за да се
счита за променен (`schemes.items = [*schemes.items, "ember"]`).

## В Python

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

`selected` е елементът под курсора (`schemes.selected == "nord"`) или `None` в празен списък.

Какво казва редът, надписите в рамката и какво означава Enter са методи за предефиниране:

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

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `items` | `[]` | Какво се показва. Получава начална стойност, никога не се обвързва; заменете го, за да го промените. |
| `cursor` | `0` | Редът, на който е курсорът. Получава начална стойност, никога не се обвързва. |
| `scroll` | `0` | Първият показан ред; сам следва курсора. |
| `header` | `0` | Редове, запазени под горната рамка, за заглавия на колони. |
| `framed` | `True` | Дали списъкът рисува собствена рамка; без нея лентата за превъртане заема последната колона. |
| `tooltips` | `[]` | По една подсказка за всеки елемент, в реда на елементите. |
| `page_keys` | `True` | Дали PgUp и PgDn прелистват списъка; без тях клавишите отиват навън (към изглед с раздели). |
| `error` | `None` | Съобщение, показано вместо редовете. |

Редът с курсора се вижда само докато списъкът има клавиатурата.

## Клавиши

| Клавиш | Какво прави |
|---|---|
| Up, Down | Предишният или следващият ред |
| PgUp, PgDn | Страница нагоре или надолу |
| Home, End | Първият или последният ред |
| Enter | `choose()`: нищо, докато подклас не каже друго |

Щракването премества курсора, а задържаният бутон го влачи, като превърта отвъд краищата; двойното щракване е
`choose()`; колелцето на мишката превърта с три реда.

## Вижте също

- [`ListViewer` в справочника на библиотеката](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
