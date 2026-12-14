<!-- source: 78e589ee2582 -->
# ProgressBar

Isang bar na napupuno habang natatapos ang gawain: `value` sa `total`, iginuguhit gamit ang mga character ng gauge ng
DOS Navigator, `█` para sa bahaging tapos na at `▒` para sa natitira. Kasinghaba ito ng sinasabi ng naglalagay nito;
ikaw ang magsusulat ng porsiyento o bilang sa tabi nito.

![Isang dialog box na kumokopya ng mga file, dalawang-ikalima ang puno ng bar nito at 40% sa ilalim nito](../../en/widgets/shots/progress-bar.svg)

## Sa markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

I-bind ang `value` at `total` sa anumang nagbibilang ng gawain; iginuguhit muli ang bar tuwing nagbabago ang alinman.

## Sa Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

Ang gawaing ginagawa sa isang thread ay nag-uulat sa mga simpleng field; kopyahin sila sa `value` sa loop (isang
timer, o isang ipinost na event), hindi kailanman mula sa thread mismo.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `value` | `0` | Kung gaano na kalayo ang gawain. |
| `total` | `0` | Kung gaano kalayo ito aabot. Ang `0` o mas mababa ay gawaing walang laman, ipinapakitang tapos na. |
| `fraction` | computed | Gaano karami ang tapos na, mula 0 hanggang 1. |
| `percent` | computed | Buong porsiyento, ibinaba ang pag-round: 100 lamang kapag tapos na. |

| Style property | Default | Ano ito |
|---|---|---|
| `chars` | `dos` | Ang mga character: `dos` (`█▒`) o `ascii` (`#.`). |
| `::done` part | ang style ng widget | Ang bahaging tapos na, para makulayan ito ng sheet nang hiwalay sa natitira. |

Isang hilera ang default na taas nito. Kapag walang sariling `tooltip`, ang pagpapatong ng mouse dito ay nagpapakita
kung gaano kalaki talaga ang tapos na, sa gaano kalaki, at kung ano ang natitira.

## Tingnan din

- [`ProgressBar` sa sanggunian ng library](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) para sa gawaing hindi masasabi ang katapusan
- [Ang event loop](../02-event-loop.md) para sa pag-uulat mula sa isang thread
