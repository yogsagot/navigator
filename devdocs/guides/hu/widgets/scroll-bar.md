<!-- source: ced21dbcbf18 -->
# ScrollBar

Egy sáv, mindkét végén nyíllal és egy csúszkával, amely megmutatja, hol áll egy nézet valamiben, ami hosszabb nála:
a Turbo Vision `TScrollBar`-ja. Egérrel kezelhető elem, és soha nem kapja meg a billentyűzetet; a billentyűk a
mellette álló nézetéi. Egy [ListViewer](list-viewer.md)-nek már van ilyenje; ez az oldal saját nézethez szól.

![Egy függőleges és egy vízszintes görgetősáv egy párbeszédablakban](../../en/widgets/shots/scroll-bar.svg)

## A jelölőnyelvben

**A görgetősáv eseményt bocsát ki ahelyett, hogy maga mozdulna.** Egy kattintás, egy húzás vagy a görgő egy
`ScrollEvent` eseményt vált ki, amely a kért értéket viszi; a tulajdonos dönt, és a `value` beállításával mozgatja
a sávot (és a nézetét):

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

A kötött `value` (`value: parent.top`) a szokásos alak: a kezelő ehelyett azt mozgatja, amihez kötve van.

## Pythonban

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

Az `await bar.scroll_to(value)` ugyanezt kéri kódból: eseményt bocsát ki, és semmit sem mozgat.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` vagy `horizontal`. |
| `value` | `0` | Ahol a nézet kezdődik, 0-tól `maximum`-ig. |
| `maximum` | `0` | A legnagyobb `value`. Nulla: nincs mit görgetni, teljes pálya, csúszka nélkül. |
| `page` | `1` | Mennyit mozdít egy kattintás a pályán, és milyen hosszúra rajzolódik a csúszka. |
| `step` | `1` | Mennyit mozdít egy kattintás egy nyílon. |

| Stílustulajdonság | Alapérték | Mi ez |
|---|---|---|
| `chars` | a terminálé | Mely karakterekből rajzolódnak a nyilak, a pálya és a csúszka. |

Részei az `arrow` és a `thumb`, hogy egy stíluslap a pályától eltérően színezhesse őket.

## Események és az egér

| Esemény | Mit visz | Mikor |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: ahová a felhasználó menni kért | Kattintás, a csúszka húzása, a görgő |

- Egy nyílon való lenyomás `step` értékkel léptet, a pályán `page` értékkel, és mindkettő ismétlődik, amíg a
  lenyomott rész fölött nyomva tartja.
- A csúszkán való lenyomás húzza azt: a sáv az elengedésig magánál tartja az egeret.
- A görgő rovátkánként három lépést mozdít.

## Lásd még

- [`ScrollBar` a könyvtári referenciában](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Események, parancsok és billentyűk](../05-events-commands-keys.md)
