<!-- source: ca0c83f4b971 -->
# StaticText

Textablokk sem brotnar á milli lína og tekur aldrei lyklaborðið: `TStaticText` úr Turbo Vision. Eigin orð svarglugga
fara í einn slíkan. Yfirskrift sem tilheyrir stýringu og færir fókus á hana er hins vegar [Label](label.md).

![Fastur texti í svarglugga: málsgrein sem brotnar á milli lína og miðjuð lína](../../en/widgets/shots/static-text.svg)

## Í ívafi

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` er ein röð á hæð nema annað sé sagt: gefðu honum `height` fyrir texta sem brotnar á milli lína.

## Í Python

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

Breyttu því sem hann segir með því að gefa `text` gildi; hann endurteiknast.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `text` | `""` | Textinn. Hann má innihalda línuskil og eina `~A~` runu, teiknaða í lit flýtilykla. |
| `align` | `"left"` | `left`, `center` eða `right`, fyrir hverja línu fyrir sig. |
| `wrap` | `False` | Brýtur línu sem er lengri en viðmótshlutinn yfir á þá næstu; af er línan skorin af. |
| `links` | `False` | Skrifar `http://` eða `https://` vistfang í textanum sem tengil sem skjáhermirinn getur opnað. |

## Sjá einnig

- [`StaticText` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
