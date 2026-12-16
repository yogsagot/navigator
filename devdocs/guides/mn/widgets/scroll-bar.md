<!-- source: ced21dbcbf18 -->
# ScrollBar

Хоёр үзүүртээ сумтай, харагдац өөрөөсөө урт зүйлийн аль хэсэгт байгааг харуулдаг гулсагчтай мөр: Turbo Vision-ий `TScrollBar`. Энэ нь хулганад зориулсан хэрэгсэл бөгөөд хэзээ ч гарыг авдаггүй; товчнууд хажуудах харагдацад байдаг. [ListViewer](list-viewer.md)-д аль хэдийн нэг байдаг; энэ хуудас таны өөрийн харагдацад зориулагдсан.

![Харилцах цонх доторх босоо ба хэвтээ гүйлгэх мөр](../../en/widgets/shots/scroll-bar.svg)

## Тэмдэглэгээнд

**Гүйлгэх мөр өөрөө хөдлөхийн оронд үйл явдал илгээдэг.** Дарах, чирэх эсвэл дугуй нь хүссэн утгыг агуулсан `ScrollEvent` үүсгэнэ; эзэмшигч нь шийдэж, `value`-г тохируулснаар мөрийг (ба түүний харагдацыг) хөдөлгөнө:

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

Холбосон `value` (`value: parent.top`) бол түгээмэл хэлбэр: боловсруулагч оронд нь холбогдсон зүйлийг нь хөдөлгөнө.

## Python-д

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

`await bar.scroll_to(value)` кодоос мөн адил хүсэлт гаргана: үйл явдал илгээж, юу ч хөдөлгөхгүй.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` эсвэл `horizontal`. |
| `value` | `0` | Харагдац хаанаас эхлэх, 0-ээс `maximum` хүртэл. |
| `maximum` | `0` | Хамгийн их `value`. Тэг: гүйлгэх зүйлгүй, бүтэн зам, гулсагчгүй. |
| `page` | `1` | Зам дээр дарахад хэр хол шилжих, гулсагч хэр урт зурагдах. |
| `step` | `1` | Сум дээр дарахад хэр хол шилжих. |

| Загварын шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `chars` | терминалынх | Сум, зам ба гулсагчийг аль тэмдэгтүүдээр зурах. |

Түүний хэсгүүд нь `arrow` ба `thumb`, загварын хүснэгт тэдгээрийг замаас өөр өнгөөр будахад зориулагдсан.

## Үйл явдал ба хулгана

| Үйл явдал | Юу дамжуулдаг | Хэзээ |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: хэрэглэгчийн очихыг хүссэн газар | Дарах, гулсагчийг чирэх, дугуй |

- Сум дээр дарвал `step`-ээр, зам дээр дарвал `page`-ээр алхах ба дарсан хэсгийн дээр барьж байх хооронд хоёулаа давтагдана.
- Гулсагч дээр дарвал түүнийг чирнэ: мөр суллах хүртэл хулганыг эзэмшинэ.
- Дугуйг нэг шатаар эргүүлэхэд гурван алхам шилжинэ.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `ScrollBar`](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Үйл явдал, тушаал ба товч](../05-events-commands-keys.md)
