<!-- source: 2693d2f09389 -->
# Timer

Әр `interval` миллисекунд сайын `TimerEvent` оқиғасын көтеретін көрінбейтін виджет; ол орналасқан виджет оны
`on_timer` ретінде өңдейді. Ол ештеңе салмайды және орын алмайды: оны ағашқа қойыңыз, сонда ол монтаждалып
тұрғанда тықылдайды.

![10 секундтан кейін жабылатынын хабарлайтын диалог терезесі, оның мәтінін таймер жаңартып тұрады](../../en/widgets/shots/timer.svg)

## Белгілеуде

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

Таймер қасиетті өзгертеді, ал оған байланған мәтін соған ереді. Белгілеудегі `on_timer:` жолы -- әр тықылда
орындалатын оператор; оның орнына әдісті атау үшін таймерге `id` беріп, қолмен жазылған жартысында
`on_<id>_timer` жазыңыз.

## Python-да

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

`TimerEvent` кез келген жіберілген оқиға сияқты таймерден сыртқа қарай таралады, сондықтан оны `on_timer`-і бар ең
жақын виджет алады; оның өңделгенін білдіру үшін `True` қайтарыңыз. Тықыл оқиғалар кезегі арқылы жеткізіледі, сондықтан
өңдеуіш перненікі сияқты топтамада орындалады, ал оның өзгерткені келесі кадрда салынады.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `interval` | `1000` | Оқиғалар арасындағы миллисекундтар. `0` немесе одан аз болса, тоқтайды; өзгерту санауды қайта бастайды. |

| Оқиға | Өңдеуіш | Не алып жүреді |
|---|---|---|
| `TimerEvent` | `on_timer` | Ештеңе. |

Ол тек монтаждалып тұрғанда санайды: тірі ағашқа қосылған кезден бастап, немесе бұрын монтаждалған ағаш үшін қолданба
іске қосылған кезден бастап, алынып тасталғанша. Оны қайта қою санауды жаңадан бастайды. Оның сағаты -- қолданбаның
`call_every`-і; виджет керек емес қайталау үшін соны тікелей пайдаланыңыз.

## Сондай-ақ қараңыз

- [`Timer` кітапхана анықтамалығында](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), ол да сол сағатпен айналады
- [Оқиғалар, пәрмендер және пернелер](../05-events-commands-keys.md) -- жіберілген оқиға қалай таралатыны туралы
