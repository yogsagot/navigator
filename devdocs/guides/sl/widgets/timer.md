<!-- source: 2693d2f09389 -->
# Timer

Neviden gradnik, ki vsakih `interval` milisekund sproži `TimerEvent`, da ga tisto, v čemer je, obravnava kot
`on_timer`. Ne riše ničesar in ne zaseda prostora: postavite ga v drevo in tiktaka, dokler je vpet.

![Pogovorno okno, ki pravi, da se zapre čez 10 sekund, njegovo besedilo pa sproti posodablja časovnik](../../en/widgets/shots/timer.svg)

## V oznakah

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

Časovnik spremeni lastnost, besedilo, vezano nanjo, pa ji sledi. Vrstica `on_timer:` v oznakah je stavek, ki se
izvede ob vsakem tiku; da namesto tega navedete metodo, dajte časovniku `id` in v ročno napisani polovici napišite
`on_<id>_timer`.

## V Pythonu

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

`TimerEvent` gre od časovnika navzven kot vsak oddani dogodek, zato ga dobi najbližji gradnik z `on_timer`; vrnite
`True`, da poveste, da je obravnavan. Tik se dostavi prek čakalne vrste dogodkov, zato se obravnavalnik izvede v
paketu kot pri tipki, kar spremeni, pa se izriše v naslednji sličici.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `interval` | `1000` | Milisekunde med dogodki. `0` ali manj ga ustavi; sprememba začne štetje znova. |

| Dogodek | Obravnavalnik | Nosi |
|---|---|---|
| `TimerEvent` | `on_timer` | Nič. |

Šteje samo, dokler je vpet: od trenutka, ko se pridruži živemu drevesu, ali od zagona aplikacije za drevo, vpeto pred
tem, dokler ni odstranjen. Ponovna postavitev začne štetje na novo. Njegova ura je aplikacijina `call_every`; za
ponavljanje, ki ne potrebuje gradnika, uporabite kar njo.

## Glejte tudi

- [`Timer` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), ki se vrti na isti uri
- [Dogodki, ukazi in tipke](../05-events-commands-keys.md) o tem, kako potuje oddani dogodek
