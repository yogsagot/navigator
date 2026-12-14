<!-- source: 54ae5f94b021 -->
# ColorSelector

Isang grid na apat-sa-apat ng labing-anim na kulay ng PC, na may isang napili: ang `TColorSelector` ng Turbo Vision. Ang kapares nitong `ColorDisplay` ay nagpapakita ng halimbawang teksto sa mga kulay na pinipili. Mula sa mga ito binuo ang *Mga opsyon > Mga Kulay* sa Navigator.

![Isang color selector para sa foreground at isa para sa background, na may halimbawang teksto sa napiling pares](../../en/widgets/shots/color-selector.svg)

## Sa markup

Ang `color` ay index sa `COLORS`, ang labing-anim na pangalan sa pagkakasunod ng attribute byte. Sinusundan ng `ColorDisplay` na naka-bind sa dalawang selector ang mga ito habang nagbabago:

```nml
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

#: Pick a pair of colours.
ColoursDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colours"

    Label:
        x: 2
        y: 2
        width: 12
        text: "~F~oreground"
        link: fore

    ColorSelector:
        id: fore
        x: 2
        y: 3
        width: 12
        height: 4
        color: 14

    Label:
        x: 18
        y: 2
        width: 12
        text: "~B~ackground"
        link: back

    ColorSelector:
        id: back
        x: 18
        y: 3
        width: 12
        height: 4
        color: 1

    ColorDisplay:
        x: 2
        y: 8
        width: 28
        height: 1
        sample: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]], bg=COLOR_NAMES[COLORS[max(0, back.color)]])
```

## Sa Python

<!-- shot: 42x16 -->
```python
from navkit.reactive import bind
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Colours", modal_width=36, modal_height=14)
    fore = ColorSelector(parent=dialog, x=2, y=3, width=12, height=4, color=COLORS.index("yellow"))
    back = ColorSelector(parent=dialog, x=18, y=3, width=12, height=4, color=COLORS.index("blue"))
    Label(parent=dialog, x=2, y=2, width=12, text="~F~oreground", link=fore)
    Label(parent=dialog, x=18, y=2, width=12, text="~B~ackground", link=back)
    sample = ColorDisplay(parent=dialog, x=2, y=8, width=28, height=1)
    sample.sample = bind(lambda _: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]],
                                          bg=COLOR_NAMES[COLORS[max(0, back.color)]]))
    return dialog
```

Ang selector ay labindalawang column (apat na cell na tig-tatlo) sa apat na hilera. Ang `choose(index)` ang ginagawa ng key o ng click; ang `color` ay `-1` kapag ang hawak ng tumatawag ay wala sa labing-anim, at sa gayon walang cell na minamarkahan.

## Mga property

| Widget | Property | Default | Ano ito |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Ang index ng napiling kulay sa `COLORS`, o `-1` kung wala. |
| `ColorDisplay` | `sample` | `Style()` | Ang style kung saan iginuguhit ang halimbawa. |
| `ColorDisplay` | `text` | `" Text "` | Ang ipinapakita, inuulit sa kabuuan ng view (isinasalin). |

Ipinipinta ang mga kulay ayon sa pangalan, kaya ang `blue` ay kung anuman ang iginuguhit ng terminal, o ng naka-pin na palette, para sa asul. Hindi kailanman kinukuha ng `ColorDisplay` ang keyboard.

## Mga key

| Key | Ginagawa nito |
|---|---|
| Left, Right | Ang naunang kulay o ang susunod, umiikot pabalik |
| Up, Down | Isang hilera pataas o pababa; lampas sa gilid ay papunta sa susunod na column, kaya dinadaanan ng key na nakadiin ang bawat kulay |

Pinipili ng click ang cell sa ilalim ng pointer; ipinapakita ng pag-hover sa isa ang pangalan ng kulay.

## Tingnan din

- [`ColorSelector` sa sanggunian ng library](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Mga stylesheet](../06-stylesheets.md)
