<!-- source: 2693d2f09389 -->
# Timer

Widget ikusezina, `interval` milisegundoro `TimerEvent` bat sortzen duena, barruan duen edozerk `on_timer` gisa kudea dezan. Ez du ezer margotzen eta ez du lekurik hartzen: jarri zuhaitz batean eta tic egiten du muntatuta dagoen bitartean.

![Elkarrizketa-koadro bat 10 segundotan itxiko dela dioena, bere testua tenporizadore batek eguneratuta](../../en/widgets/shots/timer.svg)

## Markaketan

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

Tenporizadoreak propietate bat aldatzen du, eta hari lotutako testuak jarraitzen dio. Markaketako `on_timer:` lerro bat tic bakoitzean exekutatzen den sententzia da; horren ordez metodo bat izendatzeko, eman tenporizadoreari `id` bat eta idatzi `on_<id>_timer` eskuz idatzitako erdian.

## Pythonen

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

`TimerEvent` bat tenporizadoretik kanporantz doa igorritako beste edozein gertaera bezala, beraz `on_timer` duen widget hurbilenak jasotzen du; itzuli `True` kudeatuta dagoela esateko. Tic bat gertaera-ilararen bidez entregatzen da, beraz kudeatzailea sorta batean exekutatzen da tekla batena bezala, eta aldatzen duena hurrengo fotograman margotzen da.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `interval` | `1000` | Gertaeren arteko milisegundoak. `0` edo gutxiagok gelditzen du; aldaketa batek kontaketa berriro hasten du. |

| Gertaera | Kudeatzailea | Zer darama |
|---|---|---|
| `TimerEvent` | `on_timer` | Ezer ez. |

Muntatuta dagoen bitartean baino ez du kontatzen: zuhaitz bizi batera batzen denetik, edo aurretik muntatutako zuhaitz baterako aplikazioa abiatzen denetik, kentzen den arte. Berriro jartzeak kontaketa berri bat hasten du. Haren erlojua aplikazioaren `call_every` da; erabili hori zuzenean widgetik behar ez duen errepikapen baterako.

## Ikusi hauek ere

- [`Timer` liburutegiaren erreferentzian](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), erloju berean biratzen dena
- [Gertaerak, komandoak eta teklak](../05-events-commands-keys.md), igorritako gertaera batek nola bidaiatzen duen ikusteko
