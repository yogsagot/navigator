<!-- source: ced21dbcbf18 -->
# ScrollBar

Bar na may arrow sa bawat dulo at thumb na nagpapakita kung saan nakapuwesto ang isang view sa isang bagay na mas
mahaba kaysa rito: ang `TScrollBar` ng Turbo Vision. Para ito sa mouse at hindi kailanman kinukuha ang keyboard; nasa
view sa tabi nito ang mga key. May isa na ang [ListViewer](list-viewer.md); para sa sarili mong view ang pahinang ito.

![Patayo at pahigang scroll bar sa isang dialog box](../../en/widgets/shots/scroll-bar.svg)

## Sa markup

**Nag-e-emit ang scroll bar sa halip na igalaw ang sarili nito.** Nagre-raise ang click, ang pag-drag o ang wheel ng
mouse ng `ScrollEvent` na may dalang value na hinihingi; ang may-ari ang nagpapasya, at ginagalaw nito ang bar (at ang
view nito) sa pamamagitan ng pag-set ng `value`:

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

Ang naka-bind na `value` (`value: parent.top`) ang karaniwang hugis: ginagalaw ng handler ang naka-bind dito sa
halip.

## Sa Python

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

Hinihingi rin ng `await bar.scroll_to(value)` ang pareho mula sa code: nag-e-emit ito, at walang ginagalaw.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` o `horizontal`. |
| `value` | `0` | Kung saan nagsisimula ang view, mula 0 hanggang `maximum`. |
| `maximum` | `0` | Ang pinakamalaking `value`. Sero: walang i-scroll, buong track at walang thumb. |
| `page` | `1` | Gaano kalayo ang ginagalaw ng click sa track, at gaano kahaba iginuguhit ang thumb. |
| `step` | `1` | Gaano kalayo ang ginagalaw ng click sa isang arrow. |

| Style property | Default | Ano ito |
|---|---|---|
| `chars` | ang sa terminal | Kung aling mga character ang pinagguguhitan ng mga arrow, ng track at ng thumb. |

Ang mga part nito ay `arrow` at `thumb`, para makulayan ng stylesheet nang hiwalay sa track.

## Mga event at ang mouse

| Event | Dala nito | Kailan |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: kung saan hiniling ng user na pumunta | Click, pag-drag ng thumb, ang wheel ng mouse |

- Humahakbang ang pagpindot sa arrow nang `step`, sa track nang `page`, at umuulit ang dalawa habang nakadiin sa
  ibabaw ng part na pinindot.
- Idina-drag ng pagpindot sa thumb ang thumb: kinukuha ng bar ang mouse hanggang sa pagbitaw.
- Gumagalaw ang wheel ng mouse nang tatlong hakbang sa bawat ikot.

## Tingnan din

- [`ScrollBar` sa sanggunian ng library](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Mga event, utos at key](../05-events-commands-keys.md)
