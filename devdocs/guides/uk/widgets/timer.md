<!-- source: 2693d2f09389 -->
# Timer

Невидимий віджет, який кожні `interval` мілісекунд надсилає `TimerEvent`, щоб те, у чому він міститься, обробило його як `on_timer`. Він нічого не малює й не займає місця: покладіть його в дерево, і він цокає, поки змонтований.

![Діалог, який повідомляє, що закриється за 10 секунд; його текст оновлює таймер](../../en/widgets/shots/timer.svg)

## У розмітці

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

Таймер змінює властивість, а прив'язаний до неї текст іде за нею. Рядок `on_timer:` у розмітці — це інструкція, що виконується на кожному цоканні; щоб натомість назвати метод, дайте таймеру `id` і напишіть `on_<id>_timer` у написаній вручну половині.

## У Python

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

`TimerEvent` іде від таймера назовні, як будь-яка надіслана подія, тож його отримує найближчий віджет з `on_timer`; поверніть `True`, щоб сказати, що його оброблено. Цокання доставляється через чергу подій, тож обробник виконується в пакеті, як обробник клавіші, а те, що він змінює, малюється в наступному кадрі.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `interval` | `1000` | Мілісекунди між подіями. `0` або менше зупиняє його; зміна починає відлік наново. |

| Подія | Обробник | Що несе |
|---|---|---|
| `TimerEvent` | `on_timer` | Нічого. |

Він відлічує лише поки змонтований: з моменту, коли приєднується до живого дерева, або з моменту запуску застосунку для дерева, змонтованого раніше, і доки його не вилучать. Повернення на місце починає новий відлік. Його годинник — `call_every` застосунку; використовуйте його напряму для повторення, якому не потрібен віджет.

## Див. також

- [`Timer` у довіднику бібліотеки](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), який обертається на тому самому годиннику
- [Події, команди та клавіші](../05-events-commands-keys.md) — про те, як рухається надіслана подія
