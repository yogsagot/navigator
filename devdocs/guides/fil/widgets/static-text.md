<!-- source: ca0c83f4b971 -->
# StaticText

Isang bloke ng teksto na bumabalot at hindi kailanman kumukuha ng keyboard: ang `TStaticText` ng Turbo Vision. Dito
inilalagay ang sariling mga salita ng isang dialog box. Ang caption na pag-aari ng isang control at naglilipat ng focus
dito ay isang [Label](label.md) sa halip.

![Static text sa isang dialog box: isang talatang nakabalot at isang linyang nasa gitna](../../en/widgets/shots/static-text.svg)

## Sa markup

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

Isang hilera ang taas ng `StaticText` maliban kung iba ang sinasabi nito: bigyan ito ng `height` para sa nakabalot na
teksto.

## Sa Python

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

Baguhin ang sinasabi nito sa pag-assign sa `text`; iginuguhit itong muli.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `text` | `""` | Ang teksto. Maaari itong may mga newline at isang bahaging `~A~`, na iginuguhit sa kulay ng shortcut. |
| `align` | `"left"` | `left`, `center` o `right`, para sa bawat linya nang hiwalay. |
| `wrap` | `False` | Inililipat sa susunod na linya ang bahagi ng linyang mas mahaba kaysa sa widget; kapag naka-off, pinuputol ang linya. |
| `links` | `False` | Isinusulat ang isang address na `http://` o `https://` sa teksto bilang hyperlink na mabubuksan ng terminal. |

## Tingnan din

- [`StaticText` sa sanggunian ng library](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
