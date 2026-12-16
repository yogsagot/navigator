<!-- source: a743ccc0260b -->
# Modal

Нерухомая скрынка ў рамцы па цэнтры экрана, якая забірае ўвесь увод, пакуль не закрыецца: рамка, загаловак і значок
закрыцця, якія мае кожны [Dialog](dialog.md), без кнопак і адказу. Ужывайце яе для скрынкі, якая нешта паказвае і
якую прыбірае код, напрыклад «пачакайце»; для ўсяго, што нешта пытае, ужывайце `Dialog`.

![Мадальная скрынка, якая паведамляе, што чытае тэчку](../../en/widgets/shots/modal.svg)

## У разметцы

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

Памер прывязаны да `modal_width` і `modal_height`, а скрынка выраўноўваецца па цэнтры: задавайце іх, а ніколі не
`width` і `height`, інакш пры паказе скрынка расцягнецца на ўвесь экран.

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

У мадальнай скрынкі няма `execute()`: паказвайце яе метадам праграмы `overlay()` і прыбірайце метадам `close()`.
Пакуль яна паказана, клавішы і пстрычкі па-за ёй нікуды не трапляюць, а калі яна закрываецца, фокус вяртаецца туды,
дзе быў.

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

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `title` | `""` | Па цэнтры верхняга краю, з прабелам з кожнага боку. |
| `modal_width`, `modal_height` | `50`, `10` | Памер, які яна запытвае; яна выраўноўваецца па цэнтры. |
| `closable` | `True` | Ці малюецца вугал `[■]` і ці закрывае пстрычка па ім скрынку. |
| `first_focus` | `None` | Элемент кіравання, да якога клавіятура трапляе першай, інакш першы ў парадку Tab. |
| `help_topic` | `""` | Што паказвае F1, пакуль клавіятура тут. |

Уласцівасці стылю: `border` (па змаўчанні `double`) і часткі `::title` і `::icon`. Мадальная скрынка адкідае цень.

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Alt+літара | Актывуе элемент кіравання, у подпісе якога гэтая літара пазначана `~` |

Tab і Esc належаць [Dialog](dialog.md); голая мадальная скрынка пакідае іх сваім элементам кіравання.

## Глядзіце таксама

- [`Modal` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
