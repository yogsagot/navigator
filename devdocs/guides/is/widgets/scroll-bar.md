<!-- source: ced21dbcbf18 -->
# ScrollBar

Stika með ör á hvorum enda og sleða sem sýnir hvar sýn situr í einhverju lengra en hún sjálf: `TScrollBar` úr Turbo Vision. Hún er fyrir músina og tekur aldrei lyklaborðið; sýnin við hlið hennar hefur lyklana. [ListViewer](list-viewer.md) hefur þegar eina; þessi síða er fyrir þína eigin sýn.

![Lóðrétt og lárétt skrunstika í svarglugga](../../en/widgets/shots/scroll-bar.svg)

## Í ívafi

**Skrunstika sendir atburð frekar en að færa sig sjálf.** Smellur, dráttur eða músarhjólið kallar fram `ScrollEvent` sem ber gildið sem beðið var um; eigandinn ákveður, og færir stikuna (og sýn hennar) með því að setja `value`:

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

Bundið `value` (`value: parent.top`) er venjulega lögunin: meðhöndlarinn færir þá það sem það er bundið við í staðinn.

## Í Python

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

`await bar.scroll_to(value)` biður um það sama úr kóða: hann sendir atburð og færir ekkert.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` eða `horizontal`. |
| `value` | `0` | Hvar sýnin byrjar, frá 0 upp í `maximum`. |
| `maximum` | `0` | Stærsta `value`. Núll: ekkert að skruna, full braut og enginn sleði. |
| `page` | `1` | Hve langt smellur á brautina færir, og hve langur sleðinn er teiknaður. |
| `step` | `1` | Hve langt smellur á ör færir. |

| Stíleiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `chars` | útstöðvarinnar | Úr hvaða táknum örvarnar, brautin og sleðinn eru teiknuð. |

Hlutar hennar eru `arrow` og `thumb`, svo að stílblað geti litað þá öðruvísi en brautina.

## Atburðir og músin

| Atburður | Ber með sér | Hvenær |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: hvert notandinn bað um að fara | Smellur, dráttur sleðans, músarhjólið |

- Þrýstingur á ör færir um `step`, á brautina um `page`, og hvort tveggja endurtekur sig meðan haldið er niðri yfir hlutanum sem ýtt var á.
- Þrýstingur á sleðann dregur hann: stikan tekur músina þar til sleppt er.
- Músarhjólið færir um þrjú skref á hvert hak.

## Sjá einnig

- [`ScrollBar` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Atburðir, skipanir og lyklar](../05-events-commands-keys.md)
