<!-- source: ea6e78e6edaf -->
# DropDown

Вікно, яке кнопка розгортає над рядком діалогу: з рамкою, з тінню, покладене над діалогом як модальне, і знову
прибране клавішею Esc, вибором або клацанням поза ним. Це не віджет, який ви розміщуєте, а основа, спільна для трьох
розкривних списків бібліотеки -- [HistoryList](history-list.md) (список), `Calendar` у
[DateButton](date-button.md) (місяць) і `TimePicker` у [TimeButton](time-button.md) (циферблат) -- та основа
вашого власного.

![Поле вибору з розгорнутим над діалогом списком користувачів](../../en/widgets/shots/drop-down.svg)

## У розмітці

Розкривний список ніколи не оголошують: оголошують кнопку, яка його розгортає. Тут `▐↓▌` поля
[ChoiceField](choice-field.md) розгортає `HistoryList` його `choices`:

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

`dialog.owner.entry.drop()` розгортає його з коду, як це робить клавіша чи клацання на рядку.

## Власний розкривний список

Додайте домішку `DropDown` після виду, яким він є, розмістіть його через `pin_rect` в екранних координатах і
передайте в `overlay` застосунку. `close()` прибирає його:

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

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `close_on_outside_click` | `True` | Чи закриває його клацання ззовні, як Esc. |
| `shadow` | `True` | Відкидає тінь вікна (атрибут класу). |

Він модальний від самого початку: клавіатура лишається в ньому, доки він не закриється.

## Клавіші

| Клавіша | Що робить |
|---|---|
| Esc | Закрити, нічого не вибравши |
| Enter, подвійне клацання | Вибрати (власний `choose()` виду) |

Власні клавіші виду мають перевагу: `HistoryList` рухається стрілками й шукає, поки ви набираєте.

## Див. також

- [`DropDown` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
