<!-- source: ea6e78e6edaf -->
# DropDown

Окно, которое кнопка выбрасывает поверх строки диалога: в рамке, с тенью, наложенное на диалог как модальное и
убираемое снова клавишей Esc, выбором или щелчком мимо него. Это не виджет, который вы размещаете, а основа, общая для
трёх выпадающих окон библиотеки, -- [HistoryList](history-list.md) (список), `Calendar` у
[DateButton](date-button.md) (месяц) и `TimePicker` у [TimeButton](time-button.md) (циферблат), -- и основа для
вашего собственного.

![Поле выбора с выпавшим поверх диалога списком пользователей](../../en/widgets/shots/drop-down.svg)

## В разметке

Выпадающее окно никогда не объявляется: объявляется кнопка, которая его выбрасывает. Здесь `▐↓▌` у
[ChoiceField](choice-field.md) выбрасывает `HistoryList` из его `choices`:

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

## На Python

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

`dialog.owner.entry.drop()` выбрасывает его из кода, как это делает клавиша или щелчок по строке.

## Собственное выпадающее окно

Подмешайте `DropDown` после представления, которым оно является, разместите его с помощью `pin_rect` в экранных
координатах и передайте в `overlay` приложения. `close()` убирает его:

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

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `close_on_outside_click` | `True` | Закрывает ли его щелчок снаружи, как Esc. |
| `shadow` | `True` | Отбрасывает тень окна (атрибут класса). |

Оно модально с самого начала: клавиатура остаётся в нём, пока оно не закроется.

## Клавиши

| Клавиша | Что делает |
|---|---|
| Esc | Закрыть, ничего не выбрав |
| Enter, двойной щелчок | Выбрать (собственный `choose()` представления) |

Собственные клавиши представления срабатывают первыми: `HistoryList` перемещается стрелками и ищет по мере ввода.

## См. также

- [`DropDown` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
