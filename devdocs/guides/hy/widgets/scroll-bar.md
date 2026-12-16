<!-- source: ced21dbcbf18 -->
# ScrollBar

Գոտի՝ յուրաքանչյուր ծայրում սլաքով և սողնակով, որը ցույց է տալիս, թե որտեղ է գտնվում տեսքը (view) իրենից ավելի երկար ինչ-որ բանի մեջ. Turbo Vision-ի `TScrollBar`-ը։ Այն մկնիկի համար է և երբեք ստեղնաշարը չի վերցնում. ստեղները նրա կողքի տեսքինն են։ [ListViewer](list-viewer.md)-ն արդեն ունի այդպիսին. այս էջը ձեր սեփական տեսքի համար է։

![Ուղղահայաց և հորիզոնական ոլորման գոտիներ երկխոսության պատուհանում](../../en/widgets/shots/scroll-bar.svg)

## Նշագրման մեջ

**Ոլորման գոտին արձակում է իրադարձություն, ոչ թե ինքն իրեն տեղաշարժում։** Սեղմումը, քաշելը կամ անիվը արձակում են `ScrollEvent`՝ պահանջված արժեքով. տերը որոշում է և տեղաշարժում գոտին (և նրա տեսքը)՝ նշանակելով `value`.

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

Սովորական ձևը կապված `value`-ն է (`value: parent.top`). մշակիչն այդ դեպքում տեղաշարժում է այն, ինչին այն կապված է։

## Python-ում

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

`await bar.scroll_to(value)` կանչը նույնը խնդրում է կոդից. այն արձակում է իրադարձություն և ոչինչ չի տեղաշարժում։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` կամ `horizontal`։ |
| `value` | `0` | Որտեղից է սկսվում տեսքը՝ 0-ից մինչև `maximum`։ |
| `maximum` | `0` | Ամենամեծ `value`-ն։ Զրո՝ ոլորելու բան չկա, ամբողջական ուղի և առանց սողնակի։ |
| `page` | `1` | Որքան է տեղաշարժում սեղմումը ուղու վրա, և որքան երկար է նկարվում սողնակը։ |
| `step` | `1` | Որքան է տեղաշարժում սեղմումը սլաքի վրա։ |

| Ոճի հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `chars` | տերմինալինը | Որ նիշերով են նկարվում սլաքները, ուղին և սողնակը։ |

Նրա մասերն են `arrow`-ը և `thumb`-ը, որպեսզի ոճերի աղյուսակը դրանք գունավորի ուղուց առանձին։

## Իրադարձություններ և մկնիկ

| Իրադարձություն | Ինչ է կրում | Երբ |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`. որտեղ է օգտատերը խնդրել գնալ | Սեղմում, սողնակի քաշում, անիվ |

- Սլաքի վրա սեղմումը տեղաշարժում է `step`-ով, ուղու վրա՝ `page`-ով, և երկուսն էլ կրկնվում են, քանի դեռ կոճակը պահված է սեղմված մասի վրա։
- Սողնակի վրա սեղմումը քաշում է այն. գոտին վերցնում է մկնիկը մինչև բաց թողնելը։
- Անիվը մեկ կտկոցով տեղաշարժում է երեք քայլ։

## Տե՛ս նաև

- [`ScrollBar` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Իրադարձություններ, հրամաններ և ստեղներ](../05-events-commands-keys.md)
