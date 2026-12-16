<!-- source: ea6e78e6edaf -->
# DropDown

Қуттие, ки тугма онро бар сатри равзанаи гуфтугӯ мекушояд: чаҳорчӯбадор, бо соя, ҳамчун модалӣ бар равзанаи гуфтугӯ гузошта мешавад ва бо Esc, бо интихоб ё бо зер кардан берун аз он боз пӯшида мешавад. Ин виҷете нест, ки шумо ҷойгир мекунед, балки асосест, ки се рӯйхати кушодашавандаи китобхона онро тақсим мекунанд -- [HistoryList](history-list.md) (рӯйхат), `Calendar`-и [DateButton](date-button.md) (моҳ) ва `TimePicker`-и [TimeButton](time-button.md) (сафҳаи соат) -- ва асоси рӯйхати кушодашавандаи худи шумо.

![Майдони интихоб бо рӯйхати корбаронаш, ки бар равзанаи гуфтугӯ кушода шудааст](../../en/widgets/shots/drop-down.svg)

## Дар нишонагузорӣ

Рӯйхати кушодашаванда ҳеҷ гоҳ эълон намешавад: тугмае, ки онро мекушояд, эълон мешавад. Дар ин ҷо `▐↓▌`-и [ChoiceField](choice-field.md) `HistoryList`-и `choices`-и худро мекушояд:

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

## Дар Python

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

`dialog.owner.entry.drop()` онро аз код мекушояд, чунон ки тугма ё зер кардан дар сатр мекунад.

## Рӯйхати кушодашавандаи худ

`DropDown`-ро пас аз намуде, ки он аст, омехта кунед, онро бо `pin_rect` дар координатаҳои экран ҷойгир кунед ва ба `overlay`-и барнома супоред. `close()` онро мепӯшад:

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

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `close_on_outside_click` | `True` | Оё зер кардан берун аз он онро мепӯшад, чунон ки Esc мекунад. |
| `shadow` | `True` | Сояи тирезаро меандозад (атрибути синф). |

Он аз аввал модалӣ аст: клавиатура то пӯшидани он дар он мемонад.

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Esc | Онро мепӯшад, ҳеҷ чиз интихоб намекунад |
| Enter, ду бор зер кардан | Интихоб (`choose()`-и худи намуд) |

Тугмаҳои худи намуд аввал меоянд: `HistoryList` бо тирчаҳо ҳаракат мекунад ва ҳангоми чоп кардан ҷустуҷӯ мекунад.

## Инчунин нигаред

- [`DropDown` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md), [TimeButton](time-button.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
