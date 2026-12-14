<!-- source: ea6e78e6edaf -->
# DropDown

Батырма диалог терезесінің жолының үстіне ашатын терезе: жақтаумен қоршалған, көлеңке түсіреді, диалог терезесінің
үстіне модальды түрде қойылады және Esc арқылы, таңдау арқылы немесе одан тыс шерту арқылы қайта жабылады. Бұл сіз
орналастыратын виджет емес, кітапхананың үш ашылмалы тізімі ортақ пайдаланатын негіз -- [HistoryList](history-list.md)
(тізім), [DateButton](date-button.md)-ның `Calendar` (ай) және [TimeButton](time-button.md)-ның `TimePicker`
(сағат беті) -- әрі өз ашылмалы тізіміңіздің негізі.

![Диалог терезесінің үстінде пайдаланушылар тізімі ашылған таңдау өрісі](../../en/widgets/shots/drop-down.svg)

## Белгілеуде

Ашылмалы тізім ешқашан жарияланбайды: оны ашатын батырма жарияланады. Мұнда [ChoiceField](choice-field.md)-тің
`▐↓▌` батырмасы өзінің `choices` тізімінің `HistoryList` тізімін ашады:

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

## Python-да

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

`dialog.owner.entry.drop()` оны кодтан ашады, жолдағы перне немесе шерту істейтіндей.

## Өз ашылмалы тізіміңіз

`DropDown` класын ол болып табылатын көріністен кейін қоспа ретінде қосыңыз, оны экран координаталарында
`pin_rect` арқылы орналастырыңыз да, қолданбаның `overlay` әдісіне беріңіз. `close()` оны жабады:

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

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `close_on_outside_click` | `True` | Сырттағы шерту оны Esc сияқты жаба ма. |
| `shadow` | `True` | Терезенің көлеңкесін түсіреді (класс атрибуты). |

Ол басынан бастап модальды: ол жабылғанша пернетақта онда қалады.

## Пернелер

| Перне | Не істейді |
|---|---|
| Esc | Ештеңе таңдамай жабу |
| Enter, қос шерту | Таңдау (көріністің өз `choose()` әдісі) |

Алдымен көріністің өз пернелері жұмыс істейді: `HistoryList` көрсеткілермен жылжиды және сіз тере бастағанда
іздейді.

## Сондай-ақ қараңыз

- [`DropDown` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
