<!-- source: ced21dbcbf18 -->
# ScrollBar

En bjælke med en pil i hver ende og en skyder, der viser, hvor en visning står i noget, der er længere end den selv:
Turbo Visions `TScrollBar`. Den er til musen og tager aldrig tastaturet; visningen ved siden af den har tasterne.
En [ListViewer](list-viewer.md) har allerede en; denne side er til en visning af din egen.

![En lodret og en vandret rullebjælke i en dialogboks](../../en/widgets/shots/scroll-bar.svg)

## I markup

**En rullebjælke udsender i stedet for at flytte sig selv.** Et klik, et træk eller musehjulet rejser en `ScrollEvent`,
der bærer den ønskede værdi; ejeren bestemmer og flytter bjælken (og dens visning) ved at sætte `value`:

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

En bundet `value` (`value: parent.top`) er den sædvanlige form: handleren flytter så det, den er bundet til.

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

`await bar.scroll_to(value)` beder om det samme fra kode: den udsender og flytter intet.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` eller `horizontal`. |
| `value` | `0` | Hvor visningen begynder, fra 0 til `maximum`. |
| `maximum` | `0` | Den største `value`. Nul: intet at rulle, et helt spor og ingen skyder. |
| `page` | `1` | Hvor langt et klik på sporet flytter, og hvor lang skyderen tegnes. |
| `step` | `1` | Hvor langt et klik på en pil flytter. |

| Stilegenskab | Standard | Hvad den er |
|---|---|---|
| `chars` | terminalens | Hvilke tegn pilene, sporet og skyderen tegnes med. |

Dens dele er `arrow` og `thumb`, så et stylesheet kan farve dem anderledes end sporet.

## Hændelser og musen

| Hændelse | Bærer | Hvornår |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: hvor brugeren bad om at gå hen | Et klik, et træk i skyderen, musehjulet |

- Et tryk på en pil flytter med `step`, på sporet med `page`, og begge gentages, mens knappen holdes over den
  trykkede del.
- Et tryk på skyderen trækker den: bjælken tager musen indtil slip.
- Musehjulet flytter tre trin pr. hak.

## Se også

- [`ScrollBar` i biblioteksreferencen](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Hændelser, kommandoer og taster](../05-events-commands-keys.md)
