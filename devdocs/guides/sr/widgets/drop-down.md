<!-- source: ea6e78e6edaf -->
# DropDown

Оквир који дугме спусти преко реда у дијалогу: уоквирен, баца сенку, положен преко дијалога као модални прозор и
поново уклоњен тастером Esc, избором или кликом изван њега. То није виџет који постављате, већ основа коју деле три
падајућа списка библиотеке -- [HistoryList](history-list.md) (списак), `Calendar` из [DateButton](date-button.md)
(месец) и `TimePicker` из [TimeButton](time-button.md) (бројчаник сата) -- и основа вашег сопственог.

![Поље за избор са спуштеним списком корисника преко дијалога](../../en/widgets/shots/drop-down.svg)

## У означавању

Падајући списак се никада не декларише: декларише се дугме које га отвара. Овде `▐↓▌` из [ChoiceField](choice-field.md)
отвара `HistoryList` са његовим `choices`:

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

## У Python-у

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

`dialog.owner.entry.drop()` га отвара из кода, као што то чини тастер или клик на ред.

## Сопствени падајући списак

Умешајте `DropDown` после погледа који он јесте, поставите га помоћу `pin_rect` у координатама екрана и предајте га
методи `overlay` апликације. `close()` га уклања:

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

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `close_on_outside_click` | `True` | Да ли га клик изван затвара, као што то чини Esc. |
| `shadow` | `True` | Баца сенку прозора (атрибут класе). |

Модалан је од почетка: тастатура остаје у њему док се не затвори.

## Тастери

| Тастер | Шта ради |
|---|---|
| Esc | Затвара га, не бирајући ништа |
| Enter, двоклик | Бира (сопствена `choose()` погледа) |

Сопствени тастери погледа имају предност: `HistoryList` се помера стрелицама и претражује док куцате.

## Видети такође

- [`DropDown` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
