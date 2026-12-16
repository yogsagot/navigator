<!-- source: 2693d2f09389 -->
# Timer

Widgeteke nexuya ku her `interval` mîlîsaniyeyan `TimerEvent`-ekê derdixe, ji bo ku çi tê de be wê wek `on_timer`
bigire dest. Ew tiştekî xêz nake û cih nagire: wê têxe darekê û dema ku mount kirî ye, ew lê dide.

![Diyalogek ku dibêje di 10 saniyeyan de tê girtin, nivîsa wê bi timer-ekê nû dibe](../../en/widgets/shots/timer.svg)

## Di nîşankirinê de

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

Timer taybetmendiyekê diguherîne, û nivîsa bi wê ve girêdayî li pey wê diçe. Rêzeke `on_timer:` di nîşankirinê de
gotinek e ku di her lêdanê de dixebite; da ku li şûna wê navê metodekê bidî, `id`-ekê bide timer-ê û di nîvê bi destan
nivîsandî de `on_<id>_timer` binivîse.

## Di Python-ê de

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

`TimerEvent` wek her bûyereke şandî ji timer-ê ber bi derve ve diçe, ji ber vê yekê widgeta herî nêzîk a bi `on_timer`
wê distîne; `True` vegerîne da ku bibêjî ku hatiye girtin dest. Lêdanek di rêza bûyeran re tê gihandin, ji ber vê yekê
handler wek ya bişkojkekê di komekê de dixebite, û ya ku diguherîne di çarçoveya (frame) din de tê xêz kirin.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `interval` | `1000` | Mîlîsaniyeyên di navbera bûyeran de. `0` an kêmtir wê radiwestîne; guherînek hejmartinê ji nû ve dide destpêkirin. |

| Bûyer | Handler | Çi hildigire |
|---|---|---|
| `TimerEvent` | `on_timer` | Tiştekî nahilgire. |

Ew tenê dema mount kirî ye dihejmêre: ji dema ku dikeve dareke zindî, an ji dema ku sepan dest pê dike ji bo dareke berê
mount kirî, heta ku tê rakirin. Vegerandina wê hejmartineke nû dide destpêkirin. Saeta wê `call_every`-ya sepanê ye;
ji bo dubarekirineke ku hewceyî widgetê nîne, wê rasterast bi kar bîne.

## Binêre jî

- [`Timer` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), ku li ser heman saetê dizivire
- [Bûyer, ferman û bişkojk](../05-events-commands-keys.md) ji bo ka bûyereke şandî çawa diçe
