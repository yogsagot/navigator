<!-- source: ea6e78e6edaf -->
# DropDown

Кутията, която бутон разгъва над ред на диалоговия прозорец: с рамка, хвърляща сянка, положена над диалоговия
прозорец като модален прозорец и прибирана отново с Esc, с избор или с щракване извън нея. Това не е уиджет, който
поставяте, а основата, обща за трите падащи списъка на библиотеката -- [HistoryList](history-list.md) (списък),
`Calendar` на [DateButton](date-button.md) (месец) и `TimePicker` на [TimeButton](time-button.md) (циферблат) -- и
основата на ваш собствен.

![Поле за избор с разгънат над диалоговия прозорец списък с потребители](../../en/widgets/shots/drop-down.svg)

## В маркирането

Падащият списък никога не се декларира: декларира се бутонът, който го разгъва. Тук `▐↓▌` на
[ChoiceField](choice-field.md) разгъва `HistoryList` със своите `choices`:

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

## В Python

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

`dialog.owner.entry.drop()` го разгъва от кода, както го правят клавиш или щракване върху реда.

## Собствен падащ списък

Смесете `DropDown` след изгледа, който е, поставете го с `pin_rect` в екранни координати и го предайте на `overlay`
на приложението. `close()` го прибира:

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

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `close_on_outside_click` | `True` | Дали щракване извън него го затваря, както Esc. |
| `shadow` | `True` | Хвърля сянката на прозорец (атрибут на класа). |

Той е модален от самото начало: клавиатурата остава в него, докато не се затвори.

## Клавиши

| Клавиш | Какво прави |
|---|---|
| Esc | Затваря го, без да избира нищо |
| Enter, двойно щракване | Избира (собственото `choose()` на изгледа) |

Собствените клавиши на изгледа са първи: `HistoryList` се движи със стрелките и търси, докато пишете.

## Вижте също

- [`DropDown` в справочника на библиотеката](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
