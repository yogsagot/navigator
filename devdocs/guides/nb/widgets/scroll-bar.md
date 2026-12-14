<!-- source: ced21dbcbf18 -->
# ScrollBar

Et felt med en pil i hver ende og en glidebryter som viser hvor en visning står i noe som er lengre enn den selv: Turbo
Visions `TScrollBar`. Det er noe for musen og tar aldri tastaturet; visningen ved siden av har tastene. En
[ListViewer](list-viewer.md) har allerede ett; denne siden er for en visning du lager selv.

![Et loddrett og et vannrett rullefelt i en dialogboks](../../en/widgets/shots/scroll-bar.svg)

## I markering

**Et rullefelt sender en hendelse i stedet for å flytte seg selv.** Et klikk, en dragning eller hjulet utløser en
`ScrollEvent` som bærer verdien det ble bedt om; eieren bestemmer, og flytter feltet (og visningen sin) ved å sette
`value`:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

En bundet `value` (`value: parent.top`) er den vanlige formen: behandleren flytter i stedet det den er bundet til.

## I Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` ber om det samme fra kode: den sender hendelsen, og flytter ingenting.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` eller `horizontal`. |
| `value` | `0` | Hvor visningen begynner, fra 0 til `maximum`. |
| `maximum` | `0` | Den største `value`. Null: ingenting å rulle, et fullt spor og ingen glidebryter. |
| `page` | `1` | Hvor langt et klikk på sporet flytter, og hvor lang glidebryteren tegnes. |
| `step` | `1` | Hvor langt et klikk på en pil flytter. |

| Stilegenskap | Standard | Hva den er |
|---|---|---|
| `chars` | terminalens | Hvilke tegn pilene, sporet og glidebryteren tegnes med. |

Delene er `arrow` og `thumb`, slik at et stilark kan farge dem annerledes enn sporet.

## Hendelser og musen

| Hendelse | Bærer | Når |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: dit brukeren ba om å gå | Et klikk, en dragning av glidebryteren, hjulet |

- Et trykk på en pil går ett `step`, på sporet en `page`, og begge gjentas mens knappen holdes over delen som ble
  trykket.
- Et trykk på glidebryteren drar den: feltet tar musen til knappen slippes.
- Hjulet flytter tre trinn per hakk.

## Se også

- [`ScrollBar` i bibliotekreferansen](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Hendelser, kommandoer og taster](../05-events-commands-keys.md)
