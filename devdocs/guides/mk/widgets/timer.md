<!-- source: 2693d2f09389 -->
# Timer

Невидлив виџет што подига `TimerEvent` на секои `interval` милисекунди, за она во што се наоѓа да го обработи како
`on_timer`. Не црта ништо и не зазема простор: ставете го во дрво и тој отчукува додека е монтиран.

![Дијалог што кажува дека се затвора за 10 секунди, а текстот го одржува тајмер](../../en/widgets/shots/timer.svg)

## Во јазикот за означување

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

Тајмерот менува својство, а текстот врзан за него го следи. Редот `on_timer:` во јазикот за означување е наредба што
се извршува при секое отчукување; за наместо тоа да именувате метод, дајте му на тајмерот `id` и напишете
`on_<id>_timer` во рачно напишаната половина.

## Во Python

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

`TimerEvent` оди нанадвор од тајмерот како секој емитуван настан, па го добива најблискиот виџет со `on_timer`;
вратете `True` за да кажете дека е обработен. Отчукувањето се доставува преку редицата на настани, па ракувачот се
извршува во пакет како оној на тастер, а она што го менува се исцртува во следниот кадар.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `interval` | `1000` | Милисекунди меѓу настаните. `0` или помалку го запира; промената го почнува броењето одново. |

| Настан | Ракувач | Што носи |
|---|---|---|
| `TimerEvent` | `on_timer` | Ништо. |

Брои само додека е монтиран: од кога ќе се приклучи на живо дрво, или од кога ќе стартува апликацијата за дрво
монтирано пред тоа, сè додека не се отстрани. Враќањето назад почнува ново броење. Неговиот часовник е `call_every` на
апликацијата; користете го тоа директно за повторување на кое не му треба виџет.

## Видете исто така

- [`Timer` во референцата за библиотеката](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), кој се врти на истиот часовник
- [Настани, команди и тастери](../05-events-commands-keys.md) за тоа како патува емитуван настан
