<!-- source: ca0c83f4b971 -->
# StaticText

Tekstilohko, joka rivittyy eikä koskaan ota näppäimistöä: Turbo Visionin `TStaticText`. Valintaikkunan omat sanat
kirjoitetaan siihen. Teksti, joka kuuluu ohjausobjektille ja kohdistaa sen, on sen sijaan [Label](label.md).

![Staattista tekstiä valintaikkunassa: rivitetty kappale ja keskitetty rivi](../../en/widgets/shots/static-text.svg)

## Merkintäkielellä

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

`StaticText` on yhden rivin korkuinen, ellei se toisin sano: anna rivitetylle tekstille `height`.

## Pythonilla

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

Muuta sen sanomaa sijoittamalla `text`; se piirtyy uudelleen.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `text` | `""` | Teksti. Siinä voi olla rivinvaihtoja ja yksi `~A~`-jakso, joka piirretään pikanäppäimen värillä. |
| `align` | `"left"` | `left`, `center` tai `right`, kullekin riville erikseen. |
| `wrap` | `False` | Katkaisee widgetiä pidemmän rivin seuraavalle; pois päältä rivi leikataan. |
| `links` | `False` | Kirjoittaa tekstissä olevan `http://`- tai `https://`-osoitteen hyperlinkiksi, jonka pääte voi avata. |

## Katso myös

- [`StaticText` kirjastoviitteessä](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
