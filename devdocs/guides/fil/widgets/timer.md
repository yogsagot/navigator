<!-- source: 2693d2f09389 -->
# Timer

Isang di-nakikitang widget na nagre-raise ng `TimerEvent` bawat `interval` na millisecond, para hawakan bilang `on_timer` ng kung anuman ang kinalalagyan nito. Wala itong ipinipinta at hindi ito kumukuha ng puwang: ilagay ito sa isang puno at tumitiktak ito habang naka-mount.

![Isang dialog box na nagsasabing magsasara ito sa loob ng 10 segundo, ang teksto nito ay pinananatiling bago ng isang timer](../../en/widgets/shots/timer.svg)

## Sa markup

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

Binabago ng timer ang isang property, at sumusunod ang tekstong naka-bind dito. Ang linyang `on_timer:` sa markup ay isang statement na pinapatakbo sa bawat tik; upang magpangalan ng method sa halip, bigyan ang timer ng `id` at isulat ang `on_<id>_timer` sa kalahating sinulat ng kamay.

## Sa Python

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

Ang `TimerEvent` ay lumalabas mula sa timer gaya ng anumang ini-emit na event, kaya ang pinakamalapit na widget na may `on_timer` ang tumatanggap nito; ibalik ang `True` upang sabihing nahawakan na ito. Inihahatid ang tik sa pamamagitan ng event queue, kaya tumatakbo ang handler sa isang batch gaya ng sa isang key, at ang binabago nito ay ipinipinta sa susunod na frame.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `interval` | `1000` | Mga millisecond sa pagitan ng mga event. Pinahihinto ito ng `0` o mas mababa; sinisimulan muli ng pagbabago ang bilang. |

| Event | Handler | Dala nito |
|---|---|---|
| `TimerEvent` | `on_timer` | Wala. |

Nagbibilang lamang ito habang naka-mount: mula nang sumali ito sa isang buhay na puno, o mula nang magsimula ang application para sa punong na-mount bago noon, hanggang alisin ito. Ang pagbabalik dito ay nagsisimula ng bagong bilang. Ang orasan nito ay ang `call_every` ng application; gamitin iyon nang direkta para sa pag-uulit na hindi nangangailangan ng widget.

## Tingnan din

- [`Timer` sa sanggunian ng library](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), na umiikot sa parehong orasan
- [Mga event, utos at key](../05-events-commands-keys.md) para sa kung paano naglalakbay ang ini-emit na event
