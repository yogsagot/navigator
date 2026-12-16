<!-- source: ced21dbcbf18 -->
# ScrollBar

Навор бо тирча дар ҳар ду сар ва ғалтаки навори варақзанӣ (thumb), ки нишон медиҳад намуд дар куҷои чизи аз худаш
дарозтар ҷой дорад: `TScrollBar`-и Turbo Vision. Он воситаи муш аст ва ҳеҷ гоҳ клавиатураро намегирад; тугмаҳо аз они
намуди паҳлӯи он мебошанд. [ListViewer](list-viewer.md) аллакай яке дорад; ин саҳифа барои намуди худатон аст.

![Навори варақзании амудӣ ва уфуқӣ дар равзанаи гуфтугӯ](../../en/widgets/shots/scroll-bar.svg)

## Дар нишонагузорӣ

**Навори варақзанӣ худаш ҳаракат намекунад, балки ҳодиса мефиристад.** Зер кардан, кашидан ё чархак `ScrollEvent`-ро
бо қимати дархостшуда мебарорад; соҳиб қарор медиҳад ва наворро (ва намуди онро) бо таъин кардани `value` ҳаракат
медиҳад:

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

`value`-и пайвастшуда (`value: parent.top`) шакли муқаррарӣ аст: ба ҷои он коркардкунанда чизеро ҳаракат медиҳад, ки
`value` ба он пайваст аст.

## Дар Python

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

`await bar.scroll_to(value)` ҳаминро аз код мепурсад: ҳодиса мефиристад ва ҳеҷ чизро ҳаракат намедиҳад.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` ё `horizontal`. |
| `value` | `0` | Намуд аз куҷо оғоз мешавад, аз 0 то `maximum`. |
| `maximum` | `0` | Бузургтарин `value`. Сифр: чизе барои варақзанӣ нест, роҳ пурра ва ғалтак нест. |
| `page` | `1` | Зер кардан дар роҳ чӣ қадар ҳаракат медиҳад ва ғалтак чӣ қадар дароз кашида мешавад. |
| `step` | `1` | Зер кардан дар тирча чӣ қадар ҳаракат медиҳад. |

| Хосияти услуб | Пешфарз | Чист |
|---|---|---|
| `chars` | аз они терминал | Тирчаҳо, роҳ ва ғалтак аз кадом аломатҳо кашида мешаванд. |

Қисмҳои он `arrow` ва `thumb` мебошанд, то ҷадвали услубҳо онҳоро аз роҳ ҷудо ранг кунад.

## Ҳодисаҳо ва муш

| Ҳодиса | Чӣ мебарад | Кай |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: ҷое, ки корбар хост биравад | Зер кардан, кашидани ғалтак, чархак |

- Пахш кардан дар тирча ба андозаи `step`, дар роҳ ба андозаи `page` қадам мезанад, ва ҳар ду то даме ки тугма болои
  қисми пахшшуда нигоҳ дошта мешавад, такрор мешаванд.
- Пахш кардан дар ғалтак онро мекашад: навор то раҳо кардани тугма мушро мегирад.
- Чархак дар ҳар гардиш се қадам ҳаракат медиҳад.

## Инчунин нигаред

- [`ScrollBar` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Ҳодисаҳо, фармонҳо ва тугмаҳо](../05-events-commands-keys.md)
