<!-- source: ced21dbcbf18 -->
# ScrollBar

Her ucunda bir ok ve bir görünümün kendisinden uzun bir şeyin neresinde durduğunu gösteren bir kaydırma tutamacı
olan bir çubuk: Turbo Vision'ın `TScrollBar`'ı. Fare için bir olanaktır ve klavyeyi asla almaz; tuşlar yanındaki
görünümündür. Bir [ListViewer](list-viewer.md)'ın zaten bir tane vardır; bu sayfa kendi görünümünüz içindir.

![Bir iletişim kutusunda dikey ve yatay bir kaydırma çubuğu](../../en/widgets/shots/scroll-bar.svg)

## İşaretleme dilinde

**Kaydırma çubuğu kendini hareket ettirmez, olay yayar.** Bir tıklama, bir sürükleme ya da tekerlek, istenen değeri
taşıyan bir `ScrollEvent` oluşturur; sahibi karar verir ve `value` değerini atayarak çubuğu (ve görünümünü) taşır:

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

Bağlanmış bir `value` (`value: parent.top`) olağan biçimdir: işleyici bunun yerine onun bağlı olduğu şeyi taşır.

## Python'da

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

`await bar.scroll_to(value)` aynısını koddan ister: olay yayar ve hiçbir şeyi taşımaz.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` ya da `horizontal`. |
| `value` | `0` | Görünümün başladığı yer, 0'dan `maximum` değerine kadar. |
| `maximum` | `0` | En büyük `value`. Sıfır: kaydırılacak bir şey yok, dolu bir iz ve tutamaç yok. |
| `page` | `1` | İz üzerine bir tıklamanın ne kadar taşıdığı ve tutamacın ne uzunlukta çizildiği. |
| `step` | `1` | Bir ok üzerine bir tıklamanın ne kadar taşıdığı. |

| Stil özelliği | Varsayılan | Nedir |
|---|---|---|
| `chars` | terminalinki | Okların, izin ve tutamacın hangi karakterlerden çizildiği. |

Parçaları `arrow` ve `thumb`'dır; bir stil sayfası bunları izden ayrı renklendirebilsin diye.

## Olaylar ve fare

| Olay | Taşıdığı | Ne zaman |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: kullanıcının gitmek istediği yer | Bir tıklama, tutamacın sürüklenmesi, tekerlek |

- Bir ok üzerine basmak `step` kadar, iz üzerine basmak `page` kadar adımlar ve ikisi de basılan parçanın üzerinde
  basılı tutuldukça yinelenir.
- Tutamaç üzerine basmak onu sürükler: çubuk bırakılana kadar fareyi alır.
- Tekerlek her çentikte üç adım taşır.

## Ayrıca bakınız

- [`ScrollBar`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Olaylar, komutlar ve tuşlar](../05-events-commands-keys.md)
