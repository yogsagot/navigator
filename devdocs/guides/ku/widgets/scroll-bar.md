<!-- source: ced21dbcbf18 -->
# ScrollBar

Barikek bi tîrekê li her serî û destikekê ku nîşan dide nêrînek li ku derê di tiştekî ji xwe dirêjtir de ye: `TScrollBar`-a Turbo Vision. Ew ji bo mişkê ye û qet klavyeyê nagire; bişkojk yên nêrîna li kêleka wê ne. [ListViewer](list-viewer.md)-ek jixwe yek heye; ev rûpel ji bo nêrîneke te ya xwe ye.

![Barikeke gerandinê ya stûnî û yeke asoyî di diyalogekê de](../../en/widgets/shots/scroll-bar.svg)

## Di nîşankirinê de

**Barika gerandinê dişîne (emit), xwe bi xwe naçe.** Tikandinek, kişandinek an tekerê mişkê `ScrollEvent`-ekê derdixe ku nirxa xwestî hildigire; xwedî biryarê dide, û barikê (û nêrîna wê) bi danîna `value` dibe:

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

`value`-eke girêdayî (`value: parent.top`) şêweya asayî ye: handler li şûna wê tiştê ku ew pê ve girêdayî ye dibe.

## Di Python-ê de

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

`await bar.scroll_to(value)` heman tiştî ji kodê dipirse: dişîne, û tiştekî nabe.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` an `horizontal`. |
| `value` | `0` | Nêrîn li ku dest pê dike, ji 0 heta `maximum`. |
| `maximum` | `0` | `value`-a herî mezin. Sifir: tiştek ji bo gerandinê tune, rêyeke tije û bê destik. |
| `page` | `1` | Tikandinek li ser rêyê çiqas dibe, û destik çiqas dirêj tê xêz kirin. |
| `step` | `1` | Tikandinek li ser tîrekê çiqas dibe. |

| Taybetmendiya şêwazê | Pêşdanasîn | Çi ye |
|---|---|---|
| `chars` | yên termînalê | Tîr, rê û destik ji kîjan tîpan têne xêz kirin. |

Beşên wê `arrow` û `thumb` in, da ku pelê şêwazan wan ji rêyê cuda reng bike.

## Bûyer û mişk

| Bûyer | Çi hildigire | Kengî |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: bikarhêner xwest biçe ku | Tikandinek, kişandina destik, teker |

- Pêlkirinek li ser tîrekê bi `step` diçe, li ser rêyê bi `page`, û her du jî dubare dibin heta ku li ser beşa pêlkirî tê girtin.
- Pêlkirinek li ser destik wê dikişîne: barik mişkê digire heta berdanê.
- Teker her derecekê sê gavan diçe.

## Binêre jî

- [`ScrollBar` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Bûyer, ferman û bişkojk](../05-events-commands-keys.md)
