<!-- source: ca0c83f4b971 -->
# StaticText

Blok besedila, ki se prelamlja in nikoli ne prevzame tipkovnice: `TStaticText` iz Turbo Visiona. Vanj gredo besede
samega pogovornega okna. Napis, ki pripada kontrolniku in ga fokusira, je namesto tega [Label](label.md).

![Statično besedilo v pogovornem oknu: prelomljen odstavek in sredinsko poravnana vrstica](../../en/widgets/shots/static-text.svg)

## V oznakah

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

`StaticText` je visok eno vrstico, razen če reče drugače: prelomljenemu besedilu dajte `height`.

## V Pythonu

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

Kar pove, spremenite tako, da dodelite `text`; ponovno se izriše.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `text` | `""` | Besedilo. Lahko vsebuje nove vrstice in eno zaporedje `~A~`, izrisano v barvi bližnjice. |
| `align` | `"left"` | `left`, `center` ali `right`, za vsako vrstico posebej. |
| `wrap` | `False` | Vrstico, daljšo od gradnika, prelomi v naslednjo; izklopljeno vrstico obreže. |
| `links` | `False` | Naslov `http://` ali `https://` v besedilu zapiše kot hiperpovezavo, ki jo terminal lahko odpre. |

## Glejte tudi

- [`StaticText` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
