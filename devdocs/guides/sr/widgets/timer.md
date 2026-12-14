<!-- source: 2693d2f09389 -->
# Timer

Невидљиви виџет који сваких `interval` милисекунди подиже `TimerEvent`, да га оно у чему се налази обради као
`on_timer`. Ништа не исцртава и не заузима простор: ставите га у стабло и он откуцава док је монтиран.

![Дијалог који каже да се затвара за 10 секунди, а његов текст ажурира тајмер](../../en/widgets/shots/timer.svg)

## У означавању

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

Тајмер мења својство, а текст везан за њега га прати. Ред `on_timer:` у означавању је наредба која се извршава при
сваком откуцају; да бисте уместо тога навели методу, дајте тајмеру `id` и напишите `on_<id>_timer` у ручно писаној
половини.

## У Python-у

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

`TimerEvent` иде од тајмера ка споља као сваки емитовани догађај, па га добија најближи виџет са `on_timer`;
вратите `True` да кажете да је обрађен. Откуцај се испоручује кроз ред догађаја, па се руковалац извршава у групи
као и руковалац тастера, а оно што промени исцртава се у следећем кадру.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `interval` | `1000` | Милисекунде између догађаја. `0` или мање га зауставља; промена поново почиње бројање. |

| Догађај | Руковалац | Шта носи |
|---|---|---|
| `TimerEvent` | `on_timer` | Ништа. |

Броји само док је монтиран: од када се придружи живом стаблу, или од покретања апликације за стабло монтирано пре
тога, док не буде уклоњен. Враћање га почиње ново бројање. Његов сат је `call_every` апликације; користите њега
директно за понављање коме није потребан виџет.

## Видети такође

- [`Timer` у референтном приручнику библиотеке](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), који се окреће по истом сату
- [Догађаји, наредбе и тастери](../05-events-commands-keys.md) о томе како емитовани догађај путује
