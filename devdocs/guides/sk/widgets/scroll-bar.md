<!-- source: ced21dbcbf18 -->
# ScrollBar

Lišta so šípkou na každom konci a jazdcom, ktorý ukazuje, kde sa zobrazenie nachádza v niečom dlhšom, než je samo:
`TScrollBar` z Turbo Vision. Je to pomôcka pre myš a nikdy nedostane klávesnicu; klávesy má zobrazenie vedľa neho.
[ListViewer](list-viewer.md) už jeden má; táto stránka je pre vaše vlastné zobrazenie.

![Zvislý a vodorovný posuvník v dialógovom okne](../../en/widgets/shots/scroll-bar.svg)

## V značkovaní

**Posuvník vysiela udalosť, namiesto toho, aby sa posúval sám.** Kliknutie, ťahanie alebo koliesko vyvolá
`ScrollEvent` s požadovanou hodnotou; vlastník rozhodne a posuvník (aj jeho zobrazenie) posunie nastavením `value`:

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

Naviazaná `value` (`value: parent.top`) je obvyklý tvar: obsluha namiesto toho posunie to, na čo je naviazaná.

## V Pythone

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

`await bar.scroll_to(value)` žiada to isté z kódu: vyšle udalosť a nič neposunie.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` alebo `horizontal`. |
| `value` | `0` | Kde zobrazenie začína, od 0 po `maximum`. |
| `maximum` | `0` | Najväčšia `value`. Nula: nie je čo posúvať, celá dráha a žiadny jazdec. |
| `page` | `1` | O koľko posunie kliknutie na dráhu a aký dlhý je nakreslený jazdec. |
| `step` | `1` | O koľko posunie kliknutie na šípku. |

| Vlastnosť štýlu | Predvolená hodnota | Čo to je |
|---|---|---|
| `chars` | podľa terminálu | Z ktorých znakov sa kreslia šípky, dráha a jazdec. |

Jeho časti sú `arrow` a `thumb`, aby ich šablóna štýlov mohla zafarbiť inak ako dráhu.

## Udalosti a myš

| Udalosť | Nesie | Kedy |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: kam chcel používateľ ísť | Kliknutie, ťahanie jazdca, koliesko |

- Stlačenie na šípke posunie o `step`, na dráhe o `page` a obe sa opakujú, kým sa drží nad stlačenou časťou.
- Stlačenie na jazdci ho ťahá: posuvník drží myš až do uvoľnenia.
- Koliesko posunie o tri kroky na jeden zárez.

## Pozri tiež

- [`ScrollBar` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Udalosti, príkazy a klávesy](../05-events-commands-keys.md)
