<!-- source: 2693d2f09389 -->
# Timer

Нябачны віджэт, які кожныя `interval` мілісекунд выклікае `TimerEvent`, каб віджэт, у якім ён знаходзіцца, апрацаваў
яго як `on_timer`. Ён нічога не малюе і не займае месца: пакладзіце яго ў дрэва, і ён будзе цікаць, пакуль
змантаваны.

![Дыялог, які паведамляе, што закрыецца праз 10 секунд; яго тэкст абнаўляе таймер](../../en/widgets/shots/timer.svg)

## У разметцы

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

Таймер мяняе ўласцівасць, а прывязаны да яе тэкст ідзе за ёй. Радок `on_timer:` у разметцы — гэта інструкцыя, якая
выконваецца на кожным ціку; каб замест гэтага назваць метад, дайце таймеру `id` і напішыце `on_<id>_timer` у
напісанай уручную палове.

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

`TimerEvent` ідзе ад таймера вонкі, як любая адпраўленая падзея, таму яе атрымлівае бліжэйшы віджэт з `on_timer`;
вярніце `True`, каб сказаць, што яна апрацавана. Цік дастаўляецца праз чаргу падзей, таму апрацоўшчык выконваецца ў
пакеце, як і для клавішы, а тое, што ён мяняе, малюецца ў наступным кадры.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `interval` | `1000` | Мілісекунды паміж падзеямі. `0` або менш спыняе яго; змена пачынае адлік нанава. |

| Падзея | Апрацоўшчык | Што нясе |
|---|---|---|
| `TimerEvent` | `on_timer` | Нічога. |

Ён лічыць толькі пакуль змантаваны: з моманту, калі далучаецца да жывога дрэва, або, для дрэва, змантаванага раней,
з запуску праграмы — і да таго, як яго выдаляць. Калі яго вярнуць назад, адлік пачынаецца нанава. Яго гадзіннік — гэта
`call_every` праграмы; для паўтору, якому не патрэбны віджэт, ужывайце яго наўпрост.

## Глядзіце таксама

- [`Timer` у даведніку па бібліятэцы](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), які круціцца на тым самым гадзінніку
- [Падзеі, каманды і клавішы](../05-events-commands-keys.md) — як рухаецца адпраўленая падзея
