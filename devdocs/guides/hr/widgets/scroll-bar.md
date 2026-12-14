<!-- source: ced21dbcbf18 -->
# ScrollBar

Traka sa strelicom na svakom kraju i klizačem koji pokazuje gdje se prikaz nalazi u nečemu duljem od sebe: Turbo Visionov `TScrollBar`. Namijenjena je mišu i nikad ne preuzima tipkovnicu; tipke ima prikaz pokraj nje. [ListViewer](list-viewer.md) je već ima; ova je stranica za vlastiti prikaz.

![Okomita i vodoravna traka za pomicanje u dijaloškom okviru](../../en/widgets/shots/scroll-bar.svg)

## U označavanju

**Traka za pomicanje odašilje događaj umjesto da se sama pomakne.** Klik, povlačenje ili kotačić miša podižu `ScrollEvent` koji nosi traženu vrijednost; vlasnik odlučuje i pomiče traku (i njezin prikaz) postavljanjem svojstva `value`:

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

Vezani `value` (`value: parent.top`) uobičajen je oblik: rukovatelj tada pomiče ono na što je vezan.

## U Pythonu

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

`await bar.scroll_to(value)` traži isto iz koda: odašilje događaj i ništa ne pomiče.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` ili `horizontal`. |
| `value` | `0` | Gdje prikaz počinje, od 0 do `maximum`. |
| `maximum` | `0` | Najveći `value`. Nula: nema se što pomicati, puna staza i bez klizača. |
| `page` | `1` | Koliko pomiče klik na stazu i koliko se dug klizač crta. |
| `step` | `1` | Koliko pomiče klik na strelicu. |

| Svojstvo stila | Zadano | Što je |
|---|---|---|
| `chars` | terminalovi | Od kojih se znakova crtaju strelice, staza i klizač. |

Njezini su dijelovi `arrow` i `thumb`, kako bi ih stilska tablica obojila drukčije od staze.

## Događaji i miš

| Događaj | Nosi | Kada |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: kamo je korisnik zatražio ići | Klik, povlačenje klizača, kotačić miša |

- Pritisak na strelicu pomiče za `step`, na stazu za `page`, i oba se ponavljaju dok se drže iznad pritisnutog dijela.
- Pritisak na klizač povlači ga: traka preuzima miš do otpuštanja.
- Kotačić miša pomiče za tri koraka po zarezu.

## Vidi također

- [`ScrollBar` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Događaji, naredbe i tipke](../05-events-commands-keys.md)
