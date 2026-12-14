<!-- source: a743ccc0260b -->
# Modal

Kisanduku kisichosogea, kilicho katikati, chenye fremu, kinachoshikilia ingizo lote hadi kifungwe: fremu, kichwa na ikoni ya kufunga ambayo kila [Dialog](dialog.md) inayo, bila vitufe na jibu. Kitumie kwa kisanduku kinachoonyesha kitu na kuondolewa na msimbo, kama "tafadhali subiri"; tumia `Dialog` kwa chochote kinachouliza.

![Kisanduku cha modali kinachosema kinasoma saraka](../../en/widgets/shots/modal.svg)

## Katika markup

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

Ukubwa umefungwa kwa `modal_width` na `modal_height`, na kisanduku kiko katikati: weka hizo, kamwe si `width` na `height`, la sivyo kisanduku hunyooshwa hadi skrini nzima kinapoonyeshwa.

## Katika Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Modali haina `execute()`: kiweke kwa `overlay()` ya programu na ukiondoe kwa `close()`. Vitufe na mibofyo nje yake havifiki popote kikiwa juu, na lengo hurudi pale lilipokuwa kinapofungwa.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `title` | `""` | Katikati ya ukingo wa juu, nafasi moja kila upande. |
| `modal_width`, `modal_height` | `50`, `10` | Ukubwa kinaoomba; kiko katikati. |
| `closable` | `True` | Kama kona ya `[■]` huchorwa na kuibofya hufunga kisanduku. |
| `first_focus` | `None` | Kidhibiti ambacho kibodi huenda kwanza, au cha kwanza katika mpangilio wa Tab. |
| `help_topic` | `""` | Kile F1 huonyesha wakati kibodi iko humu. |

Sifa za mtindo: `border` (`double` kwa chaguomsingi) na sehemu `::title` na `::icon`. Modali hutoa kivuli.

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| Alt+herufi | Huwasha kidhibiti ambacho maelezo yake huiwekea herufi hiyo alama kwa `~` |

Tab na Esc ni vya [Dialog](dialog.md); modali tupu huviachia vidhibiti vyake.

## Tazama pia

- [`Modal` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
