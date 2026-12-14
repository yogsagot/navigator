<!-- source: a743ccc0260b -->
# Modal

Неподвижное окно в рамке по центру экрана, которое забирает весь ввод, пока не закроется: рамка, заголовок и значок
закрытия, как у любого [Dialog](dialog.md), но без кнопок и ответа. Используйте его для окна, которое что-то
показывает и убирается кодом, например «подождите»; для всего, что спрашивает, используйте `Dialog`.

![Модальное окно, сообщающее, что идёт чтение каталога](../../en/widgets/shots/modal.svg)

## В разметке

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

Размер привязан к `modal_width` и `modal_height`, а окно стоит по центру: задавайте их, но никогда `width` и `height`,
иначе при показе окно растянется на весь экран.

## На Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

У модального окна нет `execute()`: выводите его через `overlay()` приложения и убирайте через `close()`. Пока оно на
экране, клавиши и щелчки вне его никуда не попадают, а когда оно закрывается, фокус возвращается туда, где был.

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

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `title` | `""` | По центру верхней кромки, с пробелом с каждой стороны. |
| `modal_width`, `modal_height` | `50`, `10` | Размер, который оно запрашивает; окно стоит по центру. |
| `closable` | `True` | Рисуется ли угол `[■]` и закрывает ли окно щелчок по нему. |
| `first_focus` | `None` | Элемент управления, к которому клавиатура переходит первой, иначе первый в порядке обхода. |
| `help_topic` | `""` | Что показывает F1, пока клавиатура здесь. |

Свойства стиля: `border` (по умолчанию `double`) и части `::title` и `::icon`. Модальное окно отбрасывает тень.

## Клавиши

| Клавиша | Что делает |
|---|---|
| Alt+буква | Активирует элемент управления, в подписи которого эта буква отмечена `~` |

Tab и Esc — клавиши [Dialog](dialog.md); голое модальное окно оставляет их своим элементам управления.

## См. также

- [`Modal` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
