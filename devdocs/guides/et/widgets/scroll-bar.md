<!-- source: ced21dbcbf18 -->
# ScrollBar

Riba, mille kummaski otsas on nool ja liugur, mis näitab, kus vaade asub millegi sees, mis on temast pikem: Turbo
Visioni `TScrollBar`. See on hiire jaoks ja ei võta kunagi klaviatuuri; klahvid on selle kõrval oleval vaatel.
Vidinal [ListViewer](list-viewer.md) on see juba olemas; see leht on teie enda vaate jaoks.

![Vertikaalne ja horisontaalne kerimisriba dialoogiaknas](../../en/widgets/shots/scroll-bar.svg)

## Märgistuses

**Kerimisriba saadab sündmuse, selle asemel et end ise liigutada.** Klõps, lohistamine või hiireratas tekitab sündmuse
`ScrollEvent`, mis kannab soovitud väärtust; omanik otsustab ja liigutab riba (ja selle vaadet), seades `value`:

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

Seotud `value` (`value: parent.top`) on tavaline kuju: käsitleja liigutab selle asemel seda, millega see on seotud.

## Pythonis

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

`await bar.scroll_to(value)` küsib sama koodist: see saadab sündmuse ega liiguta midagi.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` või `horizontal`. |
| `value` | `0` | Kust vaade algab, 0-st kuni `maximum`-ini. |
| `maximum` | `0` | Suurim `value`. Null: pole midagi kerida, täis rada ja liugurit pole. |
| `page` | `1` | Kui kaugele klõps rajal liigutab ja kui pikana liugur joonistatakse. |
| `step` | `1` | Kui kaugele klõps noolel liigutab. |

| Stiiliomadus | Vaikimisi | Mis see on |
|---|---|---|
| `chars` | terminali omad | Millistest märkidest nooled, rada ja liugur joonistatakse. |

Selle osad on `arrow` ja `thumb`, et stiilileht saaks neid rajast eraldi värvida.

## Sündmused ja hiir

| Sündmus | Kannab | Millal |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: kuhu kasutaja soovis minna | Klõps, liuguri lohistamine, hiireratas |

- Vajutus noolel liigub `step` võrra, rajal `page` võrra, ja mõlemad korduvad, kuni nuppu hoitakse vajutatud osa kohal.
- Vajutus liuguril lohistab seda: riba hoiab hiirt endal kuni vabastamiseni.
- Hiireratas liigub iga nõksuga kolm sammu.

## Vaata ka

- [`ScrollBar` teegi teatmikus](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Sündmused, käsud ja klahvid](../05-events-commands-keys.md)
