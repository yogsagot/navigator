<!-- source: ced21dbcbf18 -->
# ScrollBar

Eine Leiste mit einem Pfeil an jedem Ende und einem Schieber, der zeigt, wo eine Ansicht in etwas steht, das länger
ist als sie selbst: `TScrollBar` von Turbo Vision. Sie ist ein Angebot an die Maus und erhält nie die Tastatur; die
Ansicht daneben hat die Tasten. Ein [ListViewer](list-viewer.md) hat schon eine; diese Seite ist für eine eigene
Ansicht.

![Eine senkrechte und eine waagerechte Bildlaufleiste in einem Dialog](../../en/widgets/shots/scroll-bar.svg)

## In Markup

**Eine Bildlaufleiste sendet ein Ereignis, statt sich selbst zu bewegen.** Ein Klick, ein Ziehen oder das Mausrad
löst ein `ScrollEvent` mit dem gewünschten Wert aus; der Besitzer entscheidet und bewegt die Leiste (und ihre Ansicht),
indem er `value` setzt:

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

Ein gebundenes `value` (`value: parent.top`) ist die übliche Form: Der Handler bewegt dann stattdessen das, woran es
gebunden ist.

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

`await bar.scroll_to(value)` verlangt dasselbe aus dem Code: Es sendet das Ereignis und bewegt nichts.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` oder `horizontal`. |
| `value` | `0` | Wo die Ansicht beginnt, von 0 bis `maximum`. |
| `maximum` | `0` | Der größte `value`. Null: nichts zu scrollen, eine volle Spur und kein Schieber. |
| `page` | `1` | Wie weit ein Klick auf die Spur bewegt und wie lang der Schieber gezeichnet wird. |
| `step` | `1` | Wie weit ein Klick auf einen Pfeil bewegt. |

| Stileigenschaft | Standard | Bedeutung |
|---|---|---|
| `chars` | die des Terminals | Aus welchen Zeichen Pfeile, Spur und Schieber gezeichnet werden. |

Ihre Teile sind `arrow` und `thumb`, damit ein Stylesheet sie anders als die Spur färben kann.

## Ereignisse und die Maus

| Ereignis | Enthält | Wann |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: wohin der Benutzer wollte | Ein Klick, ein Ziehen des Schiebers, das Mausrad |

- Ein Druck auf einen Pfeil bewegt um `step`, auf die Spur um `page`, und beides wiederholt sich, solange die Taste
  über dem gedrückten Teil gehalten wird.
- Ein Druck auf den Schieber zieht ihn: Die Leiste behält die Maus bis zum Loslassen.
- Das Mausrad bewegt drei Schritte pro Raste.

## Siehe auch

- [`ScrollBar` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Ereignisse, Befehle und Tasten](../05-events-commands-keys.md)
