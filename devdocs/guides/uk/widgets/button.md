<!-- source: c05477d6bb32 -->
# Button

Прямокутник, який можна натиснути, з надписом посередині й тінню з півблоків: `TButton` з Turbo Vision так, як його малює DOS Navigator. `►` і `◄` позначають кнопку, яку натисне Enter. Натиснута кнопка запитує свою команду `command` або надсилає клацання.

![Діалог із кнопкою Browse поруч із полем, над кнопками OK і Cancel](../../en/widgets/shots/button.svg)

## У розмітці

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

Кнопка має висоту у два рядки (лицьова частина й тінь) і на одну колонку ширша за лицьову частину. `on_click:` — однорядковий обробник; без такого рядка клацання дочірнього віджета з `id` доходить до половини на Python як `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## У Python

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

Кнопка, яка замість надсилання клацання виконує команду, отримує її як `command=`: клас команди або екземпляр, який запитується так само, як його запитала б клавіша чи пункт меню.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `text` | `""` | Надпис з однією ділянкою `~A~`, що позначає літеру, яка натискає кнопку. |
| `default` | `False` | Чи натискає Enter цю кнопку з будь-якого місця діалогу. Одна на діалог. |
| `command` | `None` | Клас команди або екземпляр, який запитується при натисканні; `None` натомість надсилає клацання. |
| `flat` | `False` | Малюється без тіні, лицьова частина заповнює прямокутник: маленька однорядкова кнопка поруч із рядком. |
| `down` | `False` | Чи малюється вона натиснутою: утримана під мишею або під Space. |

## Події та клавіші

| Подія | Коли |
|---|---|
| `ClickEvent` (`on_click`) | Натиснута клавішею Enter, Space, своєю Alt+літерою або клацанням, і не має `command` |

| Клавіша | Що робить |
|---|---|
| Enter, Space | Натиснути її; Space клацає, коли її відпускають |
| Alt+літера | Перевести клавіатуру на кнопку й натиснути її з будь-якого місця діалогу |
| Left, Up, Right, Down | Клавіатура переходить до сусідньої кнопки ряду |

Клацання відбувається, коли кнопку миші відпускають над кнопкою. Її підказка називає клавіші, які її натискають.

## Див. також

- [`Button` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md), [Події, команди та клавіші](../05-events-commands-keys.md)
