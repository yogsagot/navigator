<!-- source: c05477d6bb32 -->
# Button

Nospiežams lodziņš ar centrētu parakstu un pusbloka ēnu: Turbo Vision `TButton` tādā izskatā, kādā to zīmē DOS
Navigator. `►` un `◄` iezīmē pogu, ko nospiestu Enter. Nospiesta tā pieprasa savu `command` vai izsūta klikšķi.

![Dialogs ar pogu „Pārlūkot” blakus laukam, virs pogām OK un Atcelt](../../en/widgets/shots/button.svg)

## Iezīmēšanā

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

Poga ir divas rindas augsta (tās virsma un ēna) un par vienu kolonnu platāka nekā virsma. `on_click:` ir vienrindas
apstrādātājs; ja šādas rindas nav, klikšķis uz bērna ar `id` sasniedz Python pusi kā `on_<id>_click`:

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

Poga, kas klikšķa izsūtīšanas vietā izpilda komandu, saņem to kā `command=`: komandas klasi vai instanci, ko tā
pieprasa tāpat, kā to pieprasītu taustiņš vai izvēlnes vienums.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `text` | `""` | Paraksts ar vienu `~A~` posmu, kas iezīmē burtu, ar kuru pogu nospiež. |
| `default` | `False` | Vai Enter nospiež šo pogu no jebkuras dialoga vietas. Viena dialogā. |
| `command` | `None` | Komandas klase vai instance, ko pieprasīt, kad poga nospiesta; `None` tā vietā izsūta klikšķi. |
| `flat` | `False` | Zīmēta bez ēnas, virsmai aizpildot taisnstūri: maza vienrindas poga blakus rindai. |
| `down` | `False` | Vai tā zīmēta nospiesta: turēta zem peles vai ar Space. |

## Notikumi un taustiņi

| Notikums | Kad |
|---|---|
| `ClickEvent` (`on_click`) | Nospiesta ar Enter, Space, savu Alt+burtu vai klikšķi, un tai nav `command` |

| Taustiņš | Ko tas dara |
|---|---|
| Enter, Space | Nospiež to; Space noklikšķina, kad to atlaiž |
| Alt+burts | Paņem tastatūru un nospiež, no jebkuras dialoga vietas |
| Left, Up, Right, Down | Tastatūra pāriet uz kaimiņpogu rindā |

Klikšķis notiek, kad peles pogu atlaiž virs tās. Tās rīka padoms nosauc taustiņus, kas to nospiež.

## Skatīt arī

- [`Button` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md), [Notikumi, komandas un taustiņi](../05-events-commands-keys.md)
