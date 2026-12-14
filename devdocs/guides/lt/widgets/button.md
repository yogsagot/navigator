<!-- source: c05477d6bb32 -->
# Button

Paspaudžiamas langelis su centruota antrašte ir pusės langelio šešėliu: Turbo Vision `TButton`, kaip jį piešia DOS
Navigator. `►` ir `◄` žymi mygtuką, kurį paspaustų Enter. Paspaustas jis paprašo savo `command` arba siunčia
spustelėjimą.

![Dialogo langas su mygtuku Browse šalia lauko, virš OK ir Cancel](../../en/widgets/shots/button.svg)

## Žymėjime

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

Mygtukas yra dviejų eilučių aukščio (jo paviršius ir šešėlis) ir vienu stulpeliu platesnis už paviršių. `on_click:` yra
vienos eilutės apdorojimo funkcija; be šios eilutės vaiko su `id` spustelėjimas pasiekia Python pusę kaip
`on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Python kalba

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

Mygtukas, kuris vietoj spustelėjimo siuntimo vykdo komandą, ją gauna kaip `command=`: komandos klasę arba egzempliorių,
kurio paprašoma taip, kaip paprašytų klavišas ar meniu punktas.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `text` | `""` | Antraštė su viena `~A~` atkarpa, žyminčia raidę, kuri jį paspaudžia. |
| `default` | `False` | Ar Enter paspaudžia šį mygtuką iš bet kurios dialogo lango vietos. Vienas dialogo lange. |
| `command` | `None` | Komandos klasė arba egzempliorius, kurio prašoma paspaudus; `None` vietoj to siunčia spustelėjimą. |
| `flat` | `False` | Piešiamas be šešėlio, paviršiui užpildant visą stačiakampį: mažas vienos eilutės mygtukas šalia eilutės. |
| `down` | `False` | Ar jis piešiamas paspaustas: laikomas po pele arba po tarpo klavišu. |

## Įvykiai ir klavišai

| Įvykis | Kada |
|---|---|
| `ClickEvent` (`on_click`) | Paspaustas Enter, Space, jo Alt+raide ar spustelėjimu, ir jis neturi `command` |

| Klavišas | Ką jis daro |
|---|---|
| Enter, Space | Paspaudžia jį; Space spusteli, kai klavišas atleidžiamas |
| Alt+raidė | Perima klaviatūrą ir paspaudžia, iš bet kurios dialogo lango vietos |
| Left, Up, Right, Down | Perkelia klaviatūrą į gretimą eilutės mygtuką |

Spustelėjimas įvyksta, kai pelės mygtukas atleidžiamas virš jo. Jo patarimas nurodo klavišus, kurie jį paspaudžia.

## Taip pat žr.

- [`Button` bibliotekos žinyne](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md), [Įvykiai, komandos ir klavišai](../05-events-commands-keys.md)
