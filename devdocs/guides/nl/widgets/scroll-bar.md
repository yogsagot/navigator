<!-- source: ced21dbcbf18 -->
# ScrollBar

Een balk met een pijl aan elk uiteinde en een schuifblokje dat laat zien waar een weergave staat in iets dat langer
is dan zijzelf: de `TScrollBar` van Turbo Vision. Hij is er voor de muis en krijgt nooit het toetsenbord; de
weergave ernaast heeft de toetsen. Een [ListViewer](list-viewer.md) heeft er al een; deze pagina is voor een eigen
weergave.

![Een verticale en een horizontale schuifbalk in een dialoogvenster](../../en/widgets/shots/scroll-bar.svg)

## In opmaak

**Een schuifbalk zendt uit in plaats van zichzelf te verplaatsen.** Een klik, slepen of het wieltje roept een
`ScrollEvent` op met de gevraagde waarde; de eigenaar beslist, en verplaatst de balk (en zijn weergave) door `value`
te zetten:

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

Een gebonden `value` (`value: parent.top`) is de gebruikelijke vorm: de handler verplaatst dan waaraan hij gebonden
is.

## In Python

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

`await bar.scroll_to(value)` vraagt hetzelfde vanuit code: hij zendt uit, en verplaatst niets.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` of `horizontal`. |
| `value` | `0` | Waar de weergave begint, van 0 tot `maximum`. |
| `maximum` | `0` | De grootste `value`. Nul: niets te scrollen, een volle baan en geen schuifblokje. |
| `page` | `1` | Hoe ver een klik op de baan verplaatst, en hoe lang het schuifblokje getekend wordt. |
| `step` | `1` | Hoe ver een klik op een pijl verplaatst. |

| Stijleigenschap | Standaard | Wat het is |
|---|---|---|
| `chars` | die van de terminal | Uit welke tekens de pijlen, de baan en het schuifblokje getekend worden. |

Zijn delen zijn `arrow` en `thumb`, zodat een stylesheet ze een andere kleur kan geven dan de baan.

## Events en de muis

| Event | Draagt | Wanneer |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: waar de gebruiker naartoe wilde | Een klik, het slepen van het schuifblokje, het wieltje |

- Een druk op een pijl verzet met `step`, op de baan met `page`, en beide herhalen zolang de knop boven het ingedrukte
  deel vastgehouden wordt.
- Een druk op het schuifblokje sleept het: de balk houdt de muis vast tot het loslaten.
- Het wieltje verzet drie stappen per klik.

## Zie ook

- [`ScrollBar` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Events, opdrachten en toetsen](../05-events-commands-keys.md)
