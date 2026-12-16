<!-- source: ced21dbcbf18 -->
# ScrollBar

Iki ujunda ok we görnüşiň özünden uzyn bir zadyň nirede durandygyny görkezýän süýrgüji bolan zolak: Turbo Vision-yň `TScrollBar`-y. Ol syçan üçin niýetlenen element bolup, hiç haçan klawiaturany almaýar; düwmeler onuň ýanyndaky görnüşiňkidir. [ListViewer](list-viewer.md)-yň eýýäm birisi bar; bu sahypa öz görnüşiňiz üçin.

![Dialog penjiresinde dik we kese aýlaýyş zolagy](../../en/widgets/shots/scroll-bar.svg)

## Belgilemede

**Aýlaýyş zolagy özi süýşmän, waka iberýär.** Basmak, süýremek ýa-da tigirjik soralan bahany göterýän `ScrollEvent` döredýär; eýesi çözýär we `value`-ny bellemek bilen zolagy (we onuň görnüşini) süýşürýär:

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

Baglanan `value` (`value: parent.top`) adaty görnüşdir: işleýji onuň ýerine baglanan zadyny süýşürýär.

## Python-da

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

`await bar.scroll_to(value)` koddan şol bir zady soraýar: ol waka iberýär we hiç zady süýşürmeýär.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` ýa-da `horizontal`. |
| `value` | `0` | Görnüşiň başlaýan ýeri, 0-dan `maximum`-a çenli. |
| `maximum` | `0` | Iň uly `value`. Nol: aýlamaga hiç zat ýok, doly ýol we süýrgüç ýok. |
| `page` | `1` | Ýola basmagyň näçe süýşürýändigi we süýrgüjiň näçe uzyn çyzylýandygy. |
| `step` | `1` | Oka basmagyň näçe süýşürýändigi. |

| Stil häsiýeti | Adaty baha | Näme |
|---|---|---|
| `chars` | terminalyňky | Oklaryň, ýoluň we süýrgüjiň haýsy nyşanlardan çyzylýandygy. |

Onuň bölekleri `arrow` we `thumb`, stil tablisasy olary ýoldan aýratyn reňklemek üçin.

## Wakalar we syçan

| Waka | Näme göterýär | Haçan |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: ulanyjynyň gitmek isleýän ýeri | Basmak, süýrgüji süýremek, tigirjik |

- Oka basmak `step` boýunça, ýola basmak `page` boýunça süýşürýär, ikisi hem basylan bölegiň üstünde saklanýança gaýtalanýar.
- Süýrgüje basmak ony süýreýär: goýberilýänçä zolak syçany özüne alýar.
- Tigirjik her çykyşda üç ädim süýşürýär.

## Şeýle hem serediň

- [`ScrollBar` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Wakalar, buýruklar we düwmeler](../05-events-commands-keys.md)
