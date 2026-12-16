<!-- source: 2693d2f09389 -->
# Timer

Ар бир `interval` миллисекунд сайын `TimerEvent` окуясын чыгарган көзгө көрүнбөгөн виджет: ал жайгашкан виджет аны `on_timer` катары иштетет. Ал эч нерсе тартпайт жана орун ээлебейт: аны даракка коюңуз, ал орнотулуп турганча чыкылдай берет.

![10 секунддан кийин жабыларын айткан диалог, анын текстин таймер жаңылап турат](../../en/widgets/shots/timer.svg)

## Белгилөөдө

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

Таймер касиетти өзгөртөт, ага байланыштырылган текст аны ээрчийт. Белгилөөдөгү `on_timer:` сабы ар бир чыкылдаганда аткарылуучу оператор; анын ордуна методду атоо үчүн таймерге `id` берип, кол менен жазылган жарымда `on_<id>_timer` жазыңыз.

## Python'до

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

`TimerEvent` жөнөтүлгөн ар кандай окуя сыяктуу таймерден сыртты карай тарайт, ошондуктан аны `on_timer` иштеткичи бар эң жакын виджет алат; иштетилгенин билдирүү үчүн `True` кайтарыңыз. Чыкылдоо окуялар кезеги аркылуу жеткирилет, ошондуктан иштеткич баскычтыкы сыяктуу пакетте аткарылат, ал өзгөрткөн нерсе кийинки кадрда тартылат.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `interval` | `1000` | Окуялардын ортосундагы миллисекунддар. `0` же андан аз болсо, токтойт; өзгөртүү эсепти кайра баштайт. |

| Окуя | Иштеткич | Эмнени алып жүрөт |
|---|---|---|
| `TimerEvent` | `on_timer` | Эч нерсе. |

Ал орнотулуп турганда гана эсептейт: тирүү даракка кошулган учурдан, же мурда орнотулган дарак үчүн тиркеме башталган учурдан тартып, алынып салынганга чейин. Кайра коюу эсепти жаңыдан баштайт. Анын сааты — тиркеменин `call_every` методу; виджет талап кылбаган кайталоо үчүн аны түздөн-түз колдонуңуз.

## Ошондой эле караңыз

- [`Timer` китепкананын маалымдамасында](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), ал ошол эле саат менен айланат
- [Окуялар, буйруктар жана баскычтар](../05-events-commands-keys.md): жөнөтүлгөн окуя кантип жүрөрү
