<!-- source: ca0c83f4b971 -->
# StaticText

Blokeke nivîsê ku dipeçe û qet klavyeyê nagire: `TStaticText`-a Turbo Vision. Gotinên diyalogekê bi xwe dikevin
yekê. Sernavek ku ya kontrolekê ye û fokusê dide wê, li şûna wê [Label](label.md) e.

![Nivîsa statîk di diyalogekê de: paragrafeke pêçayî û rêzeke li navendê](../../en/widgets/shots/static-text.svg)

## Di nîşankirinê de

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

`StaticText` yek rêz bilind e heke wekî din nebêje: ji bo nivîsa pêçayî `height`-ekê bidiyê.

## Di Python-ê de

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

Tiştê ku dibêje bi dayîna `text`-ê biguherîne; ew dîsa tê xêz kirin.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `text` | `""` | Nivîs. Ew dikare rêzên nû û yek beşeke `~A~` hilgire, ku bi rengê bişkojka bilez tê xêz kirin. |
| `align` | `"left"` | `left`, `center` an `right`, ji bo her rêzê bi serê xwe. |
| `wrap` | `False` | Rêzeke ji widgetê dirêjtir li rêza din dişikîne; girtî be, rêz tê birîn. |
| `links` | `False` | Navnîşaneke `http://` an `https://` di nivîsê de wek girêdaneke hîperlînkê dinivîse ku termînal dikare veke. |

## Binêre jî

- [`StaticText` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
