<!-- source: ced21dbcbf18 -->
# ScrollBar

Jūsla ar bultu kotrā golā i slīdni, kas ruoda, kur skots atsarūn kaidā lītā, kas garuoka par jū pošu: Turbo Vision
`TScrollBar`. Jei ir pelis leidzeklis i nikod najam tastaturu; tausteni pīdar skotam blokus jai. [ListViewer](list-viewer.md)
jau ir sova ritjūsla; itei lopa ir sovam skotam.

![Vertikala i horizontala ritjūsla dialogā](../../en/widgets/shots/scroll-bar.svg)

## Īzeimēšonā

**Ritjūsla izsyuta nūtykumu, a na kustynoj pati sevi.** Klikšķs, vylkšona voi pelis ritenis izraisa `ScrollEvent` ar
prasētū vierteibu; eipašnīks izškir i puorvītoj jūslu (i juos skotu), īstotūt `value`:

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

Pīsaisteita `value` (`value: parent.top`) ir parostuo forma: apstruoduotuojs taiņ vītā puorvītoj tū, pi kuo jei
pīsaisteita.

## Python kodā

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

`await bar.scroll_to(value)` tū pošu prosa nu koda: jis izsyuta nūtykumu i nikuo napuorvītoj.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` voi `horizontal`. |
| `value` | `0` | Kur suocās skots, nu 0 da `maximum`. |
| `maximum` | `0` | Leluokuo `value`. Nulle: nav kū ritynuot, pylns celiņs i nav slīdņa. |
| `page` | `1` | Cik tuoli puorvītoj klikšķs iz celiņa i cik garu zeimej slīdni. |
| `step` | `1` | Cik tuoli puorvītoj klikšķs iz bultys. |

| Stila eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `chars` | terminala | Nu kurom zeimem zeimej bultys, celiņu i slīdni. |

Juos daļys ir `arrow` i `thumb`, kab stilu lopa jūs varātu nūkruosuot cytaiž nakai celiņu.

## Nūtykumi i pele

| Nūtykums | Kū nas | Kod |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: kurp lītuotuojs prasēja īt | Klikšķs, slīdņa vylkšona, pelis ritenis |

- Nūspīšona iz bultys puorvītoj par `step`, iz celiņa par `page`, i obeji atkuortojās, kamār poga turāta viers
  nūspīstuos daļys.
- Nūspīšona iz slīdņa jū vylk: jūsla jam peli leidz atlaisšonai.
- Pelis ritenis kotrā īrūbā puorvītoj par treis sūļim.

## Verīs ari

- [`ScrollBar` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Nūtykumi, komandys i tausteni](../05-events-commands-keys.md)
