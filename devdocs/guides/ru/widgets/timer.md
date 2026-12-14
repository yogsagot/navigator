<!-- source: 2693d2f09389 -->
# Timer

Невидимый виджет, который каждые `interval` миллисекунд выпускает `TimerEvent`, чтобы то, внутри чего он находится,
обработало его как `on_timer`. Он ничего не рисует и не занимает места: поместите его в дерево, и он тикает, пока
смонтирован.

![Диалог, сообщающий, что закроется через 10 секунд; его текст обновляет таймер](../../en/widgets/shots/timer.svg)

## В разметке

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

Таймер меняет свойство, и привязанный к нему текст следует за ним. Строка `on_timer:` в разметке — это оператор,
выполняемый на каждом тике; чтобы вместо этого назвать метод, дайте таймеру `id` и напишите `on_<id>_timer` в
написанной вручную половине.

## На Python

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

`TimerEvent` идёт от таймера наружу, как любое выпущенное событие, так что его получает ближайший виджет с
`on_timer`; верните `True`, чтобы сказать, что оно обработано. Тик доставляется через очередь событий, так что
обработчик выполняется в пакете, как обработчик клавиши, а то, что он меняет, рисуется в следующем кадре.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `interval` | `1000` | Миллисекунды между событиями. `0` или меньше останавливает его; изменение начинает отсчёт заново. |

| Событие | Обработчик | Что несёт |
|---|---|---|
| `TimerEvent` | `on_timer` | Ничего. |

Он считает, только пока смонтирован: с момента, когда попадает в живое дерево, или, для дерева, смонтированного раньше,
с запуска приложения, и до удаления. Если вернуть его на место, отсчёт начнётся заново. Его часы — это `call_every`
приложения; используйте его напрямую для повторения, которому не нужен виджет.

## См. также

- [`Timer` в справочнике по библиотеке](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), который вращается по тем же часам
- [События, команды и клавиши](../05-events-commands-keys.md) — о том, как распространяется выпущенное событие
