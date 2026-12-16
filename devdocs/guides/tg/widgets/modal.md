<!-- source: a743ccc0260b -->
# Modal

Қуттии собит, дар марказ ва чаҳорчӯбадор, ки то пӯшида шуданаш тамоми воридро нигоҳ медорад: чаҳорчӯба, унвон ва
нишонаи пӯшидане, ки ҳар [Dialog](dialog.md) дорад, бе тугмаҳо ва ҷавоб. Онро барои қуттие истифода баред, ки чизеро
нишон медиҳад ва аз ҷониби код бардошта мешавад, масалан «лутфан интизор шавед»; барои ҳар чизе, ки мепурсад,
`Dialog`-ро истифода баред.

![Қуттии модалӣ, ки мегӯяд ҷузвдонро мехонад](../../en/widgets/shots/modal.svg)

## Дар нишонагузорӣ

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

Андоза ба `modal_width` ва `modal_height` пайваст аст ва қуттӣ дар марказ ҷойгир мешавад: онҳоро таъин кунед, ҳеҷ гоҳ
`width` ва `height`-ро не, вагарна ҳангоми нишон дода шудан қуттӣ ба тамоми экран кашида мешавад.

## Дар Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Модал `execute()` надорад: онро бо `overlay()`-и барнома нишон диҳед ва бо `close()` бардоред. То даме ки он кушода
аст, тугмаҳо ва зер карданҳо берун аз он ба ҳеҷ чиз намерасанд, ва ҳангоми пӯшида шудан фокус ба ҷои пештарааш
бармегардад.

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

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `title` | `""` | Дар маркази канори боло, бо як фосила аз ҳар ду тараф. |
| `modal_width`, `modal_height` | `50`, `10` | Андозае, ки он мехоҳад; он дар марказ ҷойгир мешавад. |
| `closable` | `True` | Оё гӯшаи `[■]` кашида мешавад ва зер кардан дар он қуттиро мепӯшад. |
| `first_focus` | `None` | Унсури идоракуние, ки клавиатура аввал ба он меравад, ё аввалин дар тартиби Tab. |
| `help_topic` | `""` | Он чи F1 нишон медиҳад, то даме ки клавиатура дар ин ҷост. |

Хосиятҳои услуб: `border` (бо пешфарз `double`) ва қисмҳои `::title` ва `::icon`. Модал соя меандозад.

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Alt+ҳарф | Унсури идоракуниеро фаъол мекунад, ки навиштаҷоташ ҳамон ҳарфро бо `~` нишон медиҳад |

Tab ва Esc ба [Dialog](dialog.md) тааллуқ доранд; модали оддӣ онҳоро ба унсурҳои идоракунии худ мегузорад.

## Инчунин нигаред

- [`Modal` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
