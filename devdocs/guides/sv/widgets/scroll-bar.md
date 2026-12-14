<!-- source: ced21dbcbf18 -->
# ScrollBar

En list med en pil i varje ände och ett reglage som visar var en vy befinner sig i något som är längre än den själv:
Turbo Visions `TScrollBar`. Den är till för musen och tar aldrig tangentbordet; vyn bredvid den har tangenterna.
En [ListViewer](list-viewer.md) har redan en; den här sidan gäller en egen vy.

![En lodrät och en vågrät rullningslist i en dialogruta](../../en/widgets/shots/scroll-bar.svg)

## I märkspråket

**En rullningslist skickar en händelse i stället för att flytta sig själv.** Ett klick, en dragning eller hjulet
skickar en `ScrollEvent` med det begärda värdet; ägaren bestämmer, och flyttar listen (och dess vy) genom att sätta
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

Ett bundet `value` (`value: parent.top`) är den vanliga formen: hanteraren flyttar i stället det som det är bundet
till.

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

`await bar.scroll_to(value)` begär samma sak från kod: den skickar en händelse och flyttar ingenting.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` eller `horizontal`. |
| `value` | `0` | Var vyn börjar, från 0 till `maximum`. |
| `maximum` | `0` | Det största `value`. Noll: inget att rulla, ett helt spår och inget reglage. |
| `page` | `1` | Hur långt ett klick på spåret flyttar, och hur långt reglaget ritas. |
| `step` | `1` | Hur långt ett klick på en pil flyttar. |

| Stilegenskap | Standard | Vad det är |
|---|---|---|
| `chars` | terminalens | Vilka tecken pilarna, spåret och reglaget ritas med. |

Dess delar är `arrow` och `thumb`, så att en formatmall kan färga dem annorlunda än spåret.

## Händelser och musen

| Händelse | Bär med sig | När |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: dit användaren bad att gå | Ett klick, en dragning av reglaget, hjulet |

- Ett tryck på en pil stegar med `step`, på spåret med `page`, och båda upprepas medan knappen hålls nere över delen
  som trycktes.
- Ett tryck på reglaget drar det: listen tar musen tills knappen släpps.
- Hjulet flyttar tre steg per hack.

## Se även

- [`ScrollBar` i biblioteksreferensen](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Händelser, kommandon och tangenter](../05-events-commands-keys.md)
