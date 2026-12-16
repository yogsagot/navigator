<!-- source: c05477d6bb32 -->
# Button

Hnappur sem má ýta á, með miðjaðri yfirskrift og skugga úr hálfum reitum: `TButton` úr Turbo Vision eins og DOS
Navigator teiknar hann. `►` og `◄` merkja hnappinn sem Enter myndi ýta á. Þegar ýtt er á hann biður hann um skipun
sína, `command`, eða sendir smell.

![Svargluggi með hnappinn Browse við hlið reits, fyrir ofan OK og Cancel](../../en/widgets/shots/button.svg)

## Í ívafi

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

Hnappur er tvær línur á hæð (framhliðin og skugginn) og einum dálki breiðari en framhliðin. `on_click:` er
meðhöndlari í einni línu; án hennar berst smellur á barn með `id` til Python-helmingsins sem `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Í Python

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

Hnappur sem keyrir skipun í stað þess að senda smell fær hana sem `command=`: skipanaklasa eða tilvik, sem beðið er
um eins og lykill eða valmyndaratriði myndi biðja um hana.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `text` | `""` | Yfirskriftin, með einni `~A~`-runu sem merkir stafinn sem ýtir á hnappinn. |
| `default` | `False` | Hvort Enter ýtir á þennan hnapp hvaðan sem er í svarglugganum. Einn í hverjum svarglugga. |
| `command` | `None` | Skipanaklasi eða tilvik sem beðið er um þegar ýtt er á hnappinn; `None` sendir smell í staðinn. |
| `flat` | `False` | Teiknaður án skugga, framhliðin fyllir rétthyrninginn: lítill hnappur í einni línu við hlið línu. |
| `down` | `False` | Hvort hann er teiknaður niðri: haldið niðri með músinni eða með Space. |

## Atburðir og lyklar

| Atburður | Hvenær |
|---|---|
| `ClickEvent` (`on_click`) | Ýtt á hann með Enter, Space, Alt+staf hans eða smelli, og hann hefur enga `command` |

| Lykill | Hvað hann gerir |
|---|---|
| Enter, Space | Ýtir á hann; Space smellir þegar honum er sleppt |
| Alt+stafur | Tekur lyklaborðið og ýtir á hann, hvaðan sem er í svarglugganum |
| Left, Up, Right, Down | Lyklaborðið á næsta hnapp í röðinni |

Smellur kemur þegar músarhnappinum er sleppt yfir honum. Ábending hans nefnir lyklana sem ýta á hann.

## Sjá einnig

- [`Button` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md), [Atburðir, skipanir og lyklar](../05-events-commands-keys.md)
