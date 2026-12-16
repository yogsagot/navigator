<!-- source: ea6e78e6edaf -->
# DropDown

Скрынка, якую кнопка разгортвае над радком дыялога: у рамцы, з ценем, пакладзеная над дыялогам як мадальная і зноў прыбраная клавішай Esc, выбарам або пстрычкай па-за ёй. Гэта не віджэт, які вы размяшчаеце, а аснова, агульная для трох выпадальных спісаў бібліятэкі — [HistoryList](history-list.md) (спіс), `Calendar` у [DateButton](date-button.md) (месяц) і `TimePicker` у [TimeButton](time-button.md) (цыферблат), — і аснова вашага ўласнага.

![Поле выбару з разгорнутым над дыялогам спісам карыстальнікаў](../../en/widgets/shots/drop-down.svg)

## У разметцы

Выпадальны спіс ніколі не аб'яўляецца: аб'яўляецца кнопка, якая яго разгортвае. Тут `▐↓▌` у [ChoiceField](choice-field.md) разгортвае `HistoryList` з яго `choices`:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## У Python

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` разгортвае яго з кода, як гэта робіць клавіша або пстрычка па радку.

## Уласны выпадальны спіс

Дадайце `DropDown` як дамешак пасля прадстаўлення, якім ён з'яўляецца, размясціце яго праз `pin_rect` у каардынатах экрана і перадайце ў `overlay` праграмы. `close()` прыбірае яго:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `close_on_outside_click` | `True` | Ці закрывае яго пстрычка звонку, як гэта робіць Esc. |
| `shadow` | `True` | Кідае цень акна (атрыбут класа). |

Ён мадальны з самага пачатку: клавіятура застаецца ў ім, пакуль ён не закрыецца.

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Esc | Закрыць яго, нічога не выбраўшы |
| Enter, падвойная пстрычка | Выбраць (уласны `choose()` прадстаўлення) |

Спачатку ідуць уласныя клавішы прадстаўлення: `HistoryList` перамяшчаецца стрэлкамі і шукае, пакуль вы набіраеце.

## Глядзіце таксама

- [`DropDown` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md), [TimeButton](time-button.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
