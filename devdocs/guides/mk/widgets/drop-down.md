<!-- source: ea6e78e6edaf -->
# DropDown

Кутијата што копчето ја спушта над линијата на дијалогот: врамена, фрла сенка, поставена над дијалогот како
модална и повторно тргната со Esc, со избор или со клик надвор од неа. Тоа не е виџет што го поставувате, туку
основата што ја делат трите паѓачки листи на библиотеката -- [HistoryList](history-list.md) (листа), `Calendar` на
[DateButton](date-button.md) (месец) и `TimePicker` на [TimeButton](time-button.md) (бројчаник на часовник) -- и
основата на ваша сопствена.

![Поле за избор со неговата листа на корисници спуштена над дијалогот](../../en/widgets/shots/drop-down.svg)

## Во јазикот за означување

Паѓачката листа никогаш не се декларира: се декларира копчето што ја спушта. Тука `▐↓▌` на
[ChoiceField](choice-field.md) спушта `HistoryList` од неговите `choices`:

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

## Во Python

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

`dialog.owner.entry.drop()` ја спушта од кодот, како што тоа го прави тастер или клик на линијата.

## Сопствена паѓачка листа

Вмешајте го `DropDown` по погледот што е таа, поставете ја со `pin_rect` во координати на екранот и предајте ја на
`overlay` на апликацијата. `close()` ја трга:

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

| Својство | Основно | Што е |
|---|---|---|
| `close_on_outside_click` | `True` | Дали клик надвор ја затвора, како што прави Esc. |
| `shadow` | `True` | Фрла сенка на прозорец (атрибут на класата). |

Таа е модална од почетокот: тастатурата останува во неа додека не се затвори.

## Тастери

| Тастер | Што прави |
|---|---|
| Esc | Ја затвора без да избере ништо |
| Enter, двоен клик | Избира (сопствениот `choose()` на погледот) |

Сопствените тастери на погледот имаат предност: `HistoryList` се движи со стрелките и пребарува додека пишувате.

## Видете исто така

- [`DropDown` во референцата за библиотеката](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
