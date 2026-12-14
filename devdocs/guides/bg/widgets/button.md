<!-- source: c05477d6bb32 -->
# Button

Кутия за натискане с центриран надпис и сянка от половин блок: `TButton` на Turbo Vision, както го рисува DOS
Navigator. `►` и `◄` отбелязват бутона, който Enter би натиснал. Когато бъде натиснат, той поисква своята `command`
или изпраща щракване.

![Диалогов прозорец с бутон Browse до поле, над OK и Cancel](../../en/widgets/shots/button.svg)

## В маркирането

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Бутонът е висок два реда (лицето и сянката му) и с една колона по-широк от лицето си. `on_click:` е обработчик на един
ред; без такъв ред щракването върху дъщерен уиджет с `id` достига до Python половината като `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## В Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Бутон, който изпълнява команда, вместо да изпраща щракване, я получава като `command=`: клас или инстанция на команда,
поискана така, както би я поискал клавиш или елемент на менюто.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `text` | `""` | Надписът, с една поредица `~A~`, която отбелязва буквата, натискаща бутона. |
| `default` | `False` | Дали Enter натиска този бутон от всяко място в диалоговия прозорец. По един на диалогов прозорец. |
| `command` | `None` | Клас или инстанция на команда, която се поисква при натискане; `None` вместо това изпраща щракване. |
| `flat` | `False` | Рисува се без сянка, като лицето запълва правоъгълника: малък бутон на един ред до поле. |
| `down` | `False` | Дали се рисува натиснат: задържан под мишката или под Space. |

## Събития и клавиши

| Събитие | Кога |
|---|---|
| `ClickEvent` (`on_click`) | Натиснат с Enter, Space, своята Alt+буква или щракване, когато няма `command` |

| Клавиш | Какво прави |
|---|---|
| Enter, Space | Натиска го; Space щраква, когато бъде отпуснат |
| Alt+буква | Взема клавиатурата и го натиска от всяко място в диалоговия прозорец |
| Left, Up, Right, Down | Клавиатурата към съседния бутон от реда |

Щракването идва, когато бутонът на мишката бъде отпуснат над него. Подсказката му назовава клавишите, които го натискат.

## Вижте също

- [`Button` в справочника на библиотеката](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md), [Събития, команди и клавиши](../05-events-commands-keys.md)
