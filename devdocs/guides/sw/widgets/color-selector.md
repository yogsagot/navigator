<!-- source: 54ae5f94b021 -->
# ColorSelector

Gridi ya nne kwa nne ya rangi kumi na sita za PC, moja yake ikiwa imechaguliwa: `TColorSelector` ya Turbo Vision. Mwenzake `ColorDisplay` huonyesha sampuli ya maandishi katika rangi zinazochaguliwa. *Chaguo > Rangi* katika Navigator imejengwa kutokana nazo.

![Kiteuzi cha rangi ya mbele na cha rangi ya usuli chenye sampuli ya maandishi katika jozi iliyochaguliwa](../../en/widgets/shots/color-selector.svg)

## Katika markup

`color` ni faharasa ndani ya `COLORS`, majina kumi na sita kwa mpangilio wa baiti ya atribuuti. `ColorDisplay` iliyofungwa kwa viteuzi viwili huvifuata vinapobadilika:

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

## Katika Python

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

Kiteuzi kina safu kumi na mbili (visanduku vinne vya safu tatu) kwa mistari minne. `choose(index)` ndicho kitufe au kubofya hufanya; `color` ni `-1` wakati kile mpigaji anachoshikilia si mojawapo ya zile kumi na sita, na hapo hakuna kisanduku kinachowekwa alama.

## Sifa

| Wijeti | Sifa | Chaguomsingi | Ni nini |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Faharasa ya rangi iliyochaguliwa katika `COLORS`, au `-1` kwa hakuna. |
| `ColorDisplay` | `sample` | `Style()` | Mtindo ambao sampuli huchorwa nao. |
| `ColorDisplay` | `text` | `" Text "` | Kinachoonyeshwa, kikirudiwa katika mwonekano wote (kimetafsiriwa). |

Rangi huchorwa kwa jina, kwa hiyo `blue` ni chochote ambacho terminal, au paleti iliyobanwa, huchora kwa buluu. `ColorDisplay` haichukui kibodi kamwe.

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| Left, Right | Rangi iliyotangulia au inayofuata, ikizunguka |
| Up, Down | Mstari mmoja juu au chini; ukitoka ukingoni huenda safu inayofuata, hivyo kitufe kilichoshikiliwa hupitia kila rangi |

Kubofya huchagua kisanduku kilicho chini ya kielekezi cha kipanya; kuelea juu ya kimoja huonyesha jina la rangi.

## Tazama pia

- [`ColorSelector` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Laha za mitindo](../06-stylesheets.md)
