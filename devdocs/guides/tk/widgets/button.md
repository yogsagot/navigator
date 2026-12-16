<!-- source: c05477d6bb32 -->
# Button

Ortasynda ýazgysy we ýarym blokly kölegesi bolan basylýan guty: DOS Navigator-yň çyzyşy ýaly Turbo Vision-yň
`TButton`-y. `►` we `◄` Enter-iň basjak düwmesini belleýär. Basylanda ol öz `command`-yny soraýar ýa-da basyş wakasyny
iberýär.

![Meýdanyň ýanynda Browse düwmesi, aşagynda OK we Cancel bolan dialog penjiresi](../../en/widgets/shots/button.svg)

## Belgilemede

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

Düwme iki hatar beýiklikde (ýüzi we kölegesi) we ýüzünden bir sütün giňdir. `on_click:` bir setirlik işleýji; şeýle
setir ýok bolsa, `id`-li çaga basylmagy Python ýarymyna `on_<id>_click` hökmünde ýetýär:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Python-da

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

Basyş wakasyny ibermegiň ýerine buýruk işledýän düwme ony `command=` hökmünde alýar: buýruk klasy ýa-da nusgasy, ol
düwme ýa-da menýu elementi soraýşy ýaly soralýar.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `text` | `""` | Ýazgy, ony basýan harpy belleýän bir `~A~` bölegi bilen. |
| `default` | `False` | Enter-iň bu düwmäni dialog penjiresiniň islendik ýerinden basýandygy. Dialog penjiresine birje. |
| `command` | `None` | Basylanda soraljak buýruk klasy ýa-da nusgasy; `None` bolsa, onuň ýerine basyş wakasy iberilýär. |
| `flat` | `False` | Kölegesiz çyzylýar, ýüzi gönüburçlugy doldurýar: setiriň ýanyndaky bir hatarly kiçi düwme. |
| `down` | `False` | Onuň basylan görnüşde çyzylýandygy: syçanyň ýa-da Space-iň astynda saklananda. |

## Wakalar we düwmeler

| Waka | Haçan |
|---|---|
| `ClickEvent` (`on_click`) | Enter, Space, öz Alt+harpy ýa-da syçan bilen basylanda, `command`-y ýok bolsa |

| Düwme | Näme edýär |
|---|---|
| Enter, Space | Ony basýar; Space goýberilende basýar |
| Alt+harp | Klawiaturany alýar we dialog penjiresiniň islendik ýerinden basýar |
| Left, Up, Right, Down | Klawiaturany hataryň goňşy düwmesine geçirýär |

Basyş syçanyň düwmesi onuň üstünde goýberilende gelýär. Onuň maslahaty ony basýan düwmeleri atlandyrýar.

## Şeýle hem serediň

- [`Button` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md), [Wakalar, buýruklar we düwmeler](../05-events-commands-keys.md)
