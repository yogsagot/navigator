<!-- source: ced21dbcbf18 -->
# ScrollBar

Trak s puščico na vsakem koncu in drsnikom, ki kaže, kje stoji pogled v nečem, kar je daljše od njega samega:
`TScrollBar` iz Turbo Visiona. Je pripomoček za miško in nikoli ne prevzame tipkovnice; tipke ima pogled ob njem.
[ListViewer](list-viewer.md) ga že ima; ta stran je za lasten pogled.

![Navpični in vodoravni drsni trak v pogovornem oknu](../../en/widgets/shots/scroll-bar.svg)

## V oznakah

**Drsni trak odda dogodek, namesto da bi se premaknil sam.** Klik, vlečenje ali kolesce miške sproži `ScrollEvent`, ki
nosi zahtevano vrednost; lastnik odloči in premakne trak (in njegov pogled) tako, da nastavi `value`:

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

Vezan `value` (`value: parent.top`) je običajna oblika: obravnavalnik namesto tega premakne tisto, na kar je vezan.

## V Pythonu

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

`await bar.scroll_to(value)` zahteva isto iz kode: odda dogodek in ničesar ne premakne.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` ali `horizontal`. |
| `value` | `0` | Kje se pogled začne, od 0 do `maximum`. |
| `maximum` | `0` | Največji `value`. Nič: ničesar ni za pomikanje, poln tir in brez drsnika. |
| `page` | `1` | Za koliko premakne klik na tir in kako dolg je izrisan drsnik. |
| `step` | `1` | Za koliko premakne klik na puščico. |

| Slogovna lastnost | Privzeto | Kaj je |
|---|---|---|
| `chars` | terminalovi | Iz katerih znakov so izrisani puščici, tir in drsnik. |

Njegova dela sta `arrow` in `thumb`, da ju slogovna datoteka lahko obarva drugače kot tir.

## Dogodki in miška

| Dogodek | Nosi | Kdaj |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: kam je uporabnik zahteval | Klik, vlečenje drsnika, kolesce miške |

- Pritisk na puščico premakne za `step`, na tir za `page`; oba se ponavljata, dokler je gumb držan nad pritisnjenim delom.
- Pritisk na drsnik ga vleče: trak zaseže miško do spusta.
- Kolesce miške premakne za tri korake na zarezo.

## Glejte tudi

- [`ScrollBar` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Dogodki, ukazi in tipke](../05-events-commands-keys.md)
