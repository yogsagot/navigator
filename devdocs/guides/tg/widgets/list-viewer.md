<!-- source: 5b7e60cc24ee -->
# ListViewer

Рӯйхати варақзананда бо курсор, дар дохили чаҳорчӯбаи худ: `TListViewer`-и Turbo Vision. Сатрҳои худро худаш мекашад, бинобар ин сатр ҳар гуна қимат аст, ҳеҷ гоҳ виҷет не; вақте ки рӯйхат аз сатрҳояш дарозтар шавад, дар чаҳорчӯбаи рост навори варақзанӣ пайдо мешавад. [TreeView](tree-view.md), [FileList](file-list.md) ва [HistoryList](history-list.md) рӯйхатҳои ҳамин навъанд.

![Рӯйхати схемаҳои рангҳо дар равзанаи гуфтугӯ, курсор дар "nord"](../../en/widgets/shots/list-viewer.svg)

## Дар нишонагузорӣ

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

Дар равзанаи гуфтугӯ рӯйхат бе чаҳорчӯбаи худ меояд (`framed: False`), чунон ки дар DOS Navigator буд: чаҳорчӯбаи равзанаи гуфтугӯ басанда аст ва навори варақзанӣ сутуни охиринро мегирад. Ба `items` ва `cursor` қимати аввала дода мешавад, ҳеҷ гоҳ пайваст намешаванд: рӯйхат курсорро худаш ҳаракат медиҳад ва рӯйхат, то тағйирёфта ҳисоб шавад, иваз карда мешавад, на дар ҷояш тағйир дода (`schemes.items = [*schemes.items, "ember"]`).

## Дар Python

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

`selected` банди зери курсор аст (`schemes.selected == "nord"`), ё дар рӯйхати холӣ `None`.

Он чи сатр мегӯяд, навиштаҷоти чаҳорчӯба ва маънои Enter методҳое мебошанд, ки аз нав муайян карда мешаванд:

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

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `items` | `[]` | Он чи дар рӯйхат аст. Қимати аввала дода мешавад, ҳеҷ гоҳ пайваст намешавад; барои тағйир онро иваз кунед. |
| `cursor` | `0` | Сатре, ки курсор дар он аст. Қимати аввала дода мешавад, ҳеҷ гоҳ пайваст намешавад. |
| `scroll` | `0` | Сатри якуми нишондодашуда; худаш аз пайи курсор меравад. |
| `header` | `0` | Сатрҳое, ки зери чаҳорчӯбаи боло нигоҳ дошта мешаванд, барои сарлавҳаҳои сутунҳо. |
| `framed` | `True` | Оё рӯйхат чаҳорчӯбаи худро мекашад; хомӯш бошад, навори варақзанӣ сутуни охиринро мегирад. |
| `tooltips` | `[]` | Барои ҳар банд як маслиҳат, бо тартиби бандҳо. |
| `page_keys` | `True` | Оё PgUp ва PgDn рӯйхатро саҳифа ба саҳифа варақ мезананд; хомӯш бошад, онҳо ба берун мегузаранд (ба намуди варақаҳо). |
| `error` | `None` | Паёме, ки ба ҷои сатрҳо нишон дода мешавад. |

Сатри курсор танҳо то он даме нишон дода мешавад, ки клавиатура дар рӯйхат аст.

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Up, Down | Сатри қаблӣ ё навбатӣ |
| PgUp, PgDn | Як саҳифа боло ё поён |
| Home, End | Сатри якум ё охирин |
| Enter | `choose()`: ҳеҷ чиз, то зерсинф чизе гӯяд |

Зер кардан курсорро ҳаракат медиҳад ва тугмаи нигоҳдошташуда онро мекашад ва аз канорҳо гузашта варақ мезанад; ду бор зер кардан `choose()` аст; чархаки муш се сатр варақ мезанад.

## Инчунин нигаред

- [`ListViewer` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
