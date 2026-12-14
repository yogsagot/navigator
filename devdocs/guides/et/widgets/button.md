<!-- source: c05477d6bb32 -->
# Button

Vajutatav kast keskele paigutatud pealdise ja poolploki-varjuga: Turbo Visioni `TButton` nii, nagu DOS Navigator
selle joonistab. `►` ja `◄` märgivad nuppu, mida Enter vajutaks. Vajutamisel küsib see oma käsku `command` või
saadab klõpsusündmuse.

![Dialoogiaken nupuga Browse välja kõrval, nuppude OK ja Cancel kohal](../../en/widgets/shots/button.svg)

## Märgistuses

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

Nupp on kaks rida kõrge (selle pind ja vari) ja oma pinnast ühe veeru võrra laiem. `on_click:` on üherealine
käsitleja; kui seda rida pole, jõuab klõps lapsel, millel on `id`, Pythoni poolde kui `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Pythonis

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

Nupp, mis klõpsusündmuse saatmise asemel käivitab käsu, saab selle argumendina `command=`: käsuklassi või -eksemplari,
mida küsitakse samamoodi, nagu küsiks klahv või menüükäsk.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `text` | `""` | Pealdis, milles üks `~A~` märgib tähe, mis nuppu vajutab. |
| `default` | `False` | Kas Enter vajutab seda nuppu dialoogis ükskõik kust. Üks dialoogi kohta. |
| `command` | `None` | Käsuklass või -eksemplar, mida vajutamisel küsitakse; `None` saadab selle asemel klõpsusündmuse. |
| `flat` | `False` | Joonistatakse varjuta, pind täidab ristküliku: väike üherealine nupp rea kõrval. |
| `down` | `False` | Kas see joonistatakse vajutatuna: hoitakse hiire või tühiku all. |

## Sündmused ja klahvid

| Sündmus | Millal |
|---|---|
| `ClickEvent` (`on_click`) | Vajutatud klahviga Enter, tühikuga, oma Alt+tähega või klõpsuga, ja nupul pole käsku `command` |

| Klahv | Mida see teeb |
|---|---|
| Enter, Space | Vajutab nuppu; tühik klõpsab klahvi vabastamisel |
| Alt+täht | Võtab klaviatuuri ja vajutab, dialoogis ükskõik kust |
| Left, Up, Right, Down | Viib klaviatuuri rea naabernupule |

Klõps tuleb siis, kui hiirenupp nupu kohal vabastatakse. Nupu vihje (tooltip) nimetab klahvid, mis seda vajutavad.

## Vaata ka

- [`Button` teegi teatmikus](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md), [Sündmused, käsud ja klahvid](../05-events-commands-keys.md)
