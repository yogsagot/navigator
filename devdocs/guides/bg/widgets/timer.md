<!-- source: 2693d2f09389 -->
# Timer

Невидим уиджет, който на всеки `interval` милисекунди предизвиква `TimerEvent`, за да го обработи онова, в което се
намира, като `on_timer`. Не рисува нищо и не заема място: поставете го в дърво и той тиктака, докато е монтиран.

![Диалогов прозорец, който съобщава, че ще се затвори след 10 секунди; текстът му се поддържа от таймер](../../en/widgets/shots/timer.svg)

## В маркирането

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

Таймерът променя свойство, а обвързаният с него текст го следва. Ред `on_timer:` в маркирането е израз, изпълняван
при всяко тиктакане; за да посочите метод вместо това, дайте на таймера `id` и напишете `on_<id>_timer` в ръчно
написаната половина.

## В Python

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

`TimerEvent` се разпространява навън от таймера като всяко изпратено събитие, така че го получава най-близкият уиджет с
`on_timer`; върнете `True`, за да кажете, че е обработено. Тиктакането се доставя през опашката на събитията, така че
обработчикът се изпълнява в пакет като този на клавиш, а онова, което той промени, се рисува в следващия кадър.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `interval` | `1000` | Милисекунди между събитията. `0` или по-малко го спира; промяна започва броенето отначало. |

| Събитие | Обработчик | Какво носи |
|---|---|---|
| `TimerEvent` | `on_timer` | Нищо. |

Брои само докато е монтиран: от момента, в който се присъедини към живо дърво, или от старта на приложението за дърво,
монтирано преди това, докато не бъде премахнат. Поставянето му обратно започва ново броене. Часовникът му е
`call_every` на приложението; използвайте него директно за повторение, което не се нуждае от уиджет.

## Вижте също

- [`Timer` в справочника на библиотеката](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), който се върти по същия часовник
- [Събития, команди и клавиши](../05-events-commands-keys.md) за това как пътува изпратено събитие
