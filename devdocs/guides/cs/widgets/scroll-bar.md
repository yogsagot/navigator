<!-- source: ced21dbcbf18 -->
# ScrollBar

Pruh se šipkou na každém konci a jezdcem, který ukazuje, kde se pohled nachází v něčem delším, než je sám: `TScrollBar`
z Turbo Vision. Slouží myši a nikdy nepřebírá klávesnici; klávesy má pohled vedle něj. [ListViewer](list-viewer.md)
ho už má; tato stránka je pro vlastní pohled.

![Svislý a vodorovný posuvník v dialogovém okně](../../en/widgets/shots/scroll-bar.svg)

## Ve značkování

**Posuvník vysílá událost, místo aby se posunul sám.** Kliknutí, tažení nebo kolečko vyvolá `ScrollEvent` nesoucí
požadovanou hodnotu; vlastník rozhodne a posune posuvník (a jeho pohled) nastavením `value`:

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

Navázaná `value` (`value: parent.top`) je obvyklý tvar: obsluha místo toho posune to, na co je navázaná.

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

`await bar.scroll_to(value)` žádá totéž z kódu: vyšle událost a nic neposune.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` nebo `horizontal`. |
| `value` | `0` | Kde pohled začíná, od 0 do `maximum`. |
| `maximum` | `0` | Největší `value`. Nula: není co posouvat, celá dráha a žádný jezdec. |
| `page` | `1` | O kolik posune kliknutí na dráhu a jak dlouhý se jezdec vykreslí. |
| `step` | `1` | O kolik posune kliknutí na šipku. |

| Vlastnost stylu | Výchozí | Co to je |
|---|---|---|
| `chars` | terminálu | Ze kterých znaků se kreslí šipky, dráha a jezdec. |

Jeho části jsou `arrow` a `thumb`, aby je šablona stylů mohla obarvit jinak než dráhu.

## Události a myš

| Událost | Nese | Kdy |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: kam chtěl uživatel přejít | Kliknutí, tažení jezdce, kolečko |

- Stisk na šipce posune o `step`, na dráze o `page`, a obojí se opakuje, dokud se drží nad stisknutou částí.
- Stisk na jezdci ho táhne: posuvník drží myš až do uvolnění.
- Kolečko posune o tři kroky na jeden zub.

## Viz také

- [`ScrollBar` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Události, příkazy a klávesy](../05-events-commands-keys.md)
