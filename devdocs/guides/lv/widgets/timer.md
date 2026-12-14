<!-- source: 2693d2f09389 -->
# Timer

Neredzams logrīks, kas ik pēc `interval` milisekundēm rada `TimerEvent`, lai to apstrādātu kā `on_timer` tas, kurā
taimeris atrodas. Tas neko nezīmē un neaizņem vietu: ielieciet to kokā, un tas tikšķ, kamēr ir piemontēts.

![Dialogs, kas saka, ka aizvērsies pēc 10 sekundēm; tā tekstu atjaunina taimeris](../../en/widgets/shots/timer.svg)

## Iezīmēšanā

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

Taimeris maina īpašību, un tai piesaistītais teksts seko. Rinda `on_timer:` iezīmēšanā ir priekšraksts, ko izpilda
katrā tikšķī; lai tā vietā nosauktu metodi, dodiet taimerim `id` un ar roku rakstītajā pusē uzrakstiet `on_<id>_timer`.

## Python kodā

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

`TimerEvent` iet no taimera uz āru kā jebkurš izsūtīts notikums, tāpēc to saņem tuvākais logrīks ar `on_timer`;
atgrieziet `True`, lai teiktu, ka tas apstrādāts. Tikšķis tiek piegādāts caur notikumu rindu, tāpēc apstrādātājs
izpildās paketē tāpat kā taustiņa apstrādātājs, un tas, ko tas maina, tiek uzzīmēts nākamajā kadrā.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `interval` | `1000` | Milisekundes starp notikumiem. `0` vai mazāk to aptur; izmaiņa sāk skaitīšanu no jauna. |

| Notikums | Apstrādātājs | Ko nes |
|---|---|---|
| `TimerEvent` | `on_timer` | Neko. |

Tas skaita tikai tad, kad ir piemontēts: no brīža, kad pievienojas dzīvam kokam, vai, ja koks piemontēts agrāk, no
lietotnes starta, līdz tas tiek noņemts. Ieliekot to atpakaļ, skaitīšana sākas no jauna. Tā pulkstenis ir lietotnes
`call_every`; atkārtojumam, kam logrīks nav vajadzīgs, izmantojiet to tieši.

## Skatīt arī

- [`Timer` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), kas griežas pēc tā paša pulksteņa
- [Notikumi, komandas un taustiņi](../05-events-commands-keys.md) par to, kā ceļo izsūtīts notikums
