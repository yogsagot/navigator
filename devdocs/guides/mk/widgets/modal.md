<!-- source: a743ccc0260b -->
# Modal

Фиксна, центрирана, врамена кутија што го задржува целиот внес додека не се затвори: рамката, насловот и иконата за
затворање што ги има секој [Dialog](dialog.md), без копчињата и одговорот. Користете ја за кутија што нешто прикажува
и што ја симнува кодот, на пример „почекајте“; за сè што прашува користете `Dialog`.

![Модална кутија што кажува дека чита папка](../../en/widgets/shots/modal.svg)

## Во јазикот за означување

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

Големината е врзана за `modal_width` и `modal_height`, а кутијата е центрирана: поставете ги нив, никогаш `width` и
`height`, инаку кутијата се развлекува на целиот екран кога ќе се прикаже.

## Во Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Модалната кутија нема `execute()`: поставете ја со `overlay()` на апликацијата и симнете ја со `close()`. Тастерите и
кликовите надвор од неа не стигнуваат никаде додека е горе, а фокусот се враќа таму каде што бил кога таа ќе се
затвори.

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

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `title` | `""` | Центриран на горниот раб, со по едно празно место од двете страни. |
| `modal_width`, `modal_height` | `50`, `10` | Големината што ја бара; центрирана е. |
| `closable` | `True` | Дали аголот `[■]` се црта и дали клик на него ја затвора кутијата. |
| `first_focus` | `None` | Контролата до која тастатурата оди прво, или првата по редоследот со Tab. |
| `help_topic` | `""` | Што прикажува F1 додека тастатурата е тука. |

Својства на стилот: `border` (`double` по основно) и деловите `::title` и `::icon`. Модалната кутија фрла сенка.

## Тастери

| Тастер | Што прави |
|---|---|
| Alt+буква | Ја активира контролата чиј натпис ја означува таа буква со `~` |

Tab и Esc се на [Dialog](dialog.md); голата модална кутија ги остава на своите контроли.

## Видете исто така

- [`Modal` во референцата за библиотеката](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
