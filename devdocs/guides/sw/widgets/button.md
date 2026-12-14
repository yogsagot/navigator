<!-- source: c05477d6bb32 -->
# Button

Kisanduku kinachoweza kubonyezwa, chenye maelezo (caption) katikati na kivuli cha nusu-kizuizi: `TButton` ya Turbo Vision kama DOS Navigator inavyoichora. `►` na `◄` huonyesha kitufe ambacho Enter ingebonyeza. Kikibonyezwa, huomba `command` yake, au hutoa mbofyo (click).

![Kisanduku cha mazungumzo chenye kitufe cha Browse kando ya sehemu, juu ya OK na Cancel](../../en/widgets/shots/button.svg)

## Katika markup

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Kitufe kina urefu wa mistari miwili (uso wake na kivuli chake) na ni safu moja pana kuliko uso wake. `on_click:` ni kishughulikiaji cha mstari mmoja; bila mstari huo, mbofyo kwenye mtoto mwenye `id` hufika nusu ya Python kama `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Katika Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Kitufe kinachoendesha amri badala ya kutoa mbofyo huipokea kama `command=`: darasa au mfano (instance) wa amri, ikiombwa kama kitufe cha kibodi au kipengee cha menyu kingeiomba.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `text` | `""` | Maelezo, yenye kipande kimoja `~A~` kinachoonyesha herufi inayokibonyeza. |
| `default` | `False` | Kama Enter hubonyeza kitufe hiki kutoka popote katika kisanduku cha mazungumzo. Kimoja kwa kila kisanduku. |
| `command` | `None` | Darasa au mfano wa amri ya kuomba kinapobonyezwa; `None` hutoa mbofyo badala yake. |
| `flat` | `False` | Huchorwa bila kivuli, uso ukijaza mstatili: kitufe kidogo cha mstari mmoja kando ya mstari wa kuingiza. |
| `down` | `False` | Kama kinachorwa kikiwa kimebonyezwa: kimeshikiliwa chini ya kipanya au chini ya Space. |

## Matukio na vitufe

| Tukio | Lini |
|---|---|
| `ClickEvent` (`on_click`) | Kimebonyezwa kwa Enter, Space, Alt+herufi yake au kubofya, na hakina `command` |

| Kitufe | Hufanya nini |
|---|---|
| Enter, Space | Hukibonyeza; Space hubofya kinapoachiliwa |
| Alt+herufi | Huchukua kibodi na kubonyeza, kutoka popote katika kisanduku cha mazungumzo |
| Left, Up, Right, Down | Kibodi kwenda kwenye kitufe jirani cha safu |

Mbofyo huja kitufe cha kipanya kinapoachiliwa juu yake. Kidokezo (tooltip) chake hutaja vitufe vinavyokibonyeza.

## Tazama pia

- [`Button` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md), [Matukio, amri na vitufe](../05-events-commands-keys.md)
