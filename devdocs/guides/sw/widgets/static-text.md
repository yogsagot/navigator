<!-- source: ca0c83f4b971 -->
# StaticText

Kipande cha maandishi kinachokunjwa mistari na kamwe hakichukui kibodi: `TStaticText` ya Turbo Vision. Maneno ya kisanduku cha mazungumzo chenyewe huwekwa ndani ya kimoja. Maelezo yaliyo mali ya kidhibiti na yanayokilenga ni [Label](label.md) badala yake.

![Maandishi tuli katika kisanduku cha mazungumzo: aya iliyokunjwa na mstari uliowekwa katikati](../../en/widgets/shots/static-text.svg)

## Katika markup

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

`StaticText` ina urefu wa safu moja isipokuwa iseme vinginevyo: ipe `height` kwa maandishi yanayokunjwa.

## Katika Python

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

Badilisha inachosema kwa kukabidhi `text`; huchorwa upya.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `text` | `""` | Maandishi. Yanaweza kubeba mistari mipya na mfuatano mmoja wa `~A~`, unaochorwa kwa rangi ya njia ya mkato. |
| `align` | `"left"` | `left`, `center` au `right`, kwa kila mstari peke yake. |
| `wrap` | `False` | Hukunja mstari mrefu kuliko wijeti kwenda kwenye unaofuata; ikizimwa, mstari hukatwa. |
| `links` | `False` | Huandika anwani ya `http://` au `https://` iliyo katika maandishi kama kiungo ambacho terminali inaweza kufungua. |

## Tazama pia

- [`StaticText` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
