<!-- source: 2693d2f09389 -->
# Timer

Wijeti isiyoonekana inayotoa `TimerEvent` kila milisekunde `interval`, kwa chochote ilichomo kukishughulikia kama `on_timer`. Haichori chochote na haichukui nafasi: iweke katika mti na hutoa mdundo wakati imepachikwa (mounted).

![Kisanduku cha mazungumzo kinachosema kitafungwa baada ya sekunde 10, maandishi yake yakisasishwa na kipima muda](../../en/widgets/shots/timer.svg)

## Katika markup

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

Kipima muda hubadilisha sifa, na maandishi yaliyofungwa kwayo hufuata. Mstari wa `on_timer:` katika markup ni kauli inayoendeshwa kwa kila mdundo; ili kutaja mbinu badala yake, kipe kipima muda `id` na uandike `on_<id>_timer` katika nusu iliyoandikwa kwa mkono.

## Katika Python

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

`TimerEvent` husafiri kwenda nje kutoka kwa kipima muda kama tukio lolote linalotolewa, kwa hiyo wijeti iliyo karibu zaidi yenye `on_timer` hulipata; rudisha `True` kusema limeshughulikiwa. Mdundo huwasilishwa kupitia foleni ya matukio, kwa hiyo kishughulikiaji huendeshwa katika kundi kama cha kitufe, na kile kinachobadilisha huchorwa katika fremu inayofuata.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `interval` | `1000` | Milisekunde kati ya matukio. `0` au chini huisimamisha; badiliko huanzisha hesabu upya. |

| Tukio | Kishughulikiaji | Hubeba |
|---|---|---|
| `TimerEvent` | `on_timer` | Hakuna kitu. |

Huhesabu tu ikiwa imepachikwa: tangu inapojiunga na mti hai, au tangu programu inapoanza kwa mti uliopachikwa kabla, hadi inapoondolewa. Kuirudisha huanzisha hesabu mpya. Saa yake ni `call_every` ya programu; itumie hiyo moja kwa moja kwa marudio yasiyohitaji wijeti.

## Tazama pia

- [`Timer` katika marejeo ya maktaba](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), inayozunguka kwa saa ileile
- [Matukio, amri na vitufe](../05-events-commands-keys.md) kwa jinsi tukio linalotolewa linavyosafiri
