<!-- source: c05477d6bb32 -->
# Button

Nūspīžams lūdzeņš ar centrā nūliktu parakstu i pusbloka ēnu: Turbo Vision `TButton` taidā izskatā, kaidā jū zeimej DOS Navigator. `►` i `◄` atzeimoj pogu, kuru nūspīstu Enter. Nūspīsta jei prosa sovu `command` voi izsyuta klikšķi.

![Dialogs ar pogu Browse blakus laukam, viersā pogom OK i Cancel](../../en/widgets/shots/button.svg)

## Īzeimēšonā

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

Poga ir divu rindu augstuma (juos virsa i juos ēna) i par vīnu kolonu plotuoka nakai juos virsa. `on_click:` ir vīnys rindys apstruoduotuojs; ka taidys rindys nav, klikšķs iz bārna ar `id` sasnīdz Python pusi kai `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Python kodā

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

Poga, kura klikšķa izsyuteišonys vītā izpylda komandu, jū daboj kai `command=`: komandys klasi voi instanci, kū jei prosa taipat, kai jū prasātu tausteņs voi izvieļnis īraksts.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `text` | `""` | Paraksts ar vīnu `~A~` puosmu, kurs atzeimoj burtu, ar kū pogu nūspīž. |
| `default` | `False` | Voi Enter nūspīž itū pogu nu jebkurys dialoga vītys. Vīna dialogā. |
| `command` | `None` | Komandys klase voi instance, kū prasēt, kod poga nūspīsta; `None` taiņ vītā izsyuta klikšķi. |
| `flat` | `False` | Zeimēta bez ēnys, virsai aizpyldūt taisnstyuri: maza vīnys rindys poga blakus rindai. |
| `down` | `False` | Voi jei zeimēta nūspīsta: turāta zam pelis voi ar Space. |

## Nūtykumi i tausteni

| Nūtykums | Kod |
|---|---|
| `ClickEvent` (`on_click`) | Nūspīsta ar Enter, Space, sovu Alt+burtu voi klikšķi, i jai nav `command` |

| Tausteņs | Kū dora |
|---|---|
| Enter, Space | Nūspīž jū; Space nūklikšķynoj, kod jū atlaiž |
| Alt+burts | Pajem tastaturu i nūspīž, nu jebkurys dialoga vītys |
| Left, Up, Right, Down | Tastatura puorīt iz kaimiņu pogu rindā |

Klikšķs nūteik, kod pelis pogu atlaiž viers juos. Juos padūms nūsauc taustenus, kuri jū nūspīž.

## Verīs ari

- [`Button` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md), [Nūtykumi, komandys i tausteni](../05-events-commands-keys.md)
