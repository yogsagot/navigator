<!-- source: a743ccc0260b -->
# Modal

Нерухоме вікно в рамці посередині екрана, яке забирає все введення, доки не закриється: рамка, заголовок і значок закриття, які має кожен [Dialog](dialog.md), без кнопок і відповіді. Використовуйте його для вікна, яке щось показує і яке прибирає код, наприклад «зачекайте»; для всього, що щось запитує, використовуйте `Dialog`.

![Модальне вікно, яке повідомляє, що читає каталог](../../en/widgets/shots/modal.svg)

## У розмітці

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

Розмір прив'язано до `modal_width` і `modal_height`, а вікно розміщується посередині: задавайте їх, ніколи не `width` і `height`, інакше під час показу вікно розтягнеться на весь екран.

## У Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Модальне вікно не має `execute()`: покажіть його методом застосунку `overlay()` і приберіть методом `close()`. Поки воно показане, клавіші й клацання поза ним нікуди не доходять, а після закриття фокус повертається туди, де був.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `title` | `""` | Посередині верхнього краю, з пробілом з кожного боку. |
| `modal_width`, `modal_height` | `50`, `10` | Розмір, який вікно просить; воно розміщується посередині. |
| `closable` | `True` | Чи малюється кут `[■]` і чи закриває вікно клацання на ньому. |
| `first_focus` | `None` | Елемент керування, на який клавіатура переходить першим, або перший у порядку табуляції. |
| `help_topic` | `""` | Що показує F1, поки клавіатура тут. |

Властивості стилю: `border` (типово `double`) і частини `::title` та `::icon`. Модальне вікно відкидає тінь.

## Клавіші

| Клавіша | Що робить |
|---|---|
| Alt+літера | Активує елемент керування, у надписі якого ця літера позначена `~` |

Tab і Esc належать [Dialog](dialog.md); просте модальне вікно залишає їх своїм елементам керування.

## Див. також

- [`Modal` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
