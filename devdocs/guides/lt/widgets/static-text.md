<!-- source: ca0c83f4b971 -->
# StaticText

Teksto blokas, kuris laužomas į eilutes ir niekada negauna klaviatūros: Turbo Vision `TStaticText`. Į jį dedami paties
dialogo lango žodžiai. Antraštė, kuri priklauso valdymo elementui ir perkelia į jį fokusą, yra [Label](label.md).

![Statinis tekstas dialogo lange: į eilutes laužyta pastraipa ir centruota eilutė](../../en/widgets/shots/static-text.svg)

## Žymėjime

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

`StaticText` yra vienos eilutės aukščio, nebent nurodyta kitaip: laužomam tekstui duokite `height`.

## Python kalba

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

Tai, ką jis sako, pakeiskite priskirdami `text`; jis persipieš.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `text` | `""` | Tekstas. Jame gali būti naujų eilučių simbolių ir viena `~A~` atkarpa, piešiama sparčiojo klavišo spalva. |
| `align` | `"left"` | `left`, `center` arba `right`, kiekvienai eilutei atskirai. |
| `wrap` | `False` | Už valdiklį ilgesnę eilutę perkelia į kitą; išjungus eilutė nukerpama. |
| `links` | `False` | Tekste esantį `http://` ar `https://` adresą rašo kaip hipersaitą, kurį terminalas gali atverti. |

## Taip pat žr.

- [`StaticText` bibliotekos žinyne](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
