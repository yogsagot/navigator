<!-- source: ced21dbcbf18 -->
# ScrollBar

Hər ucunda bir ox olan və görünüşün özündən uzun bir şeyin harasında durduğunu göstərən sürgüsü olan zolaq: Turbo
Vision-un `TScrollBar`-ı. Bu, siçan üçün vasitədir və heç vaxt klaviaturanı götürmür; düymələr onun yanındakı
görünüşdədir. [ListViewer](list-viewer.md)-da artıq biri var; bu səhifə öz görünüşünüz üçündür.

![Dialoqda şaquli və üfüqi sürüşdürmə zolağı](../../en/widgets/shots/scroll-bar.svg)

## Nişanlamada

**Sürüşdürmə zolağı özünü hərəkət etdirmir, hadisə göndərir.** Klik, sürükləmə və ya təkər istənilən qiyməti daşıyan
`ScrollEvent` yaradır; sahibi qərar verir və zolağı (və onun görünüşünü) `value`-nu təyin etməklə hərəkət etdirir:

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

Bağlanmış `value` (`value: parent.top`) adi formadır: emaledici bunun əvəzinə onun bağlandığı şeyi hərəkət etdirir.

## Python-da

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

`await bar.scroll_to(value)` koddan eyni şeyi istəyir: hadisə göndərir və heç nəyi hərəkət etdirmir.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` və ya `horizontal`. |
| `value` | `0` | Görünüşün başladığı yer, 0-dan `maximum`-a qədər. |
| `maximum` | `0` | Ən böyük `value`. Sıfır: sürüşdürüləcək heç nə yoxdur, tam yol və sürgü yoxdur. |
| `page` | `1` | Yol üzərində klikin nə qədər hərəkət etdirdiyi və sürgünün nə uzunluqda çəkildiyi. |
| `step` | `1` | Ox üzərində klikin nə qədər hərəkət etdirdiyi. |

| Üslub xassəsi | Standart | Nədir |
|---|---|---|
| `chars` | terminalınkı | Oxların, yolun və sürgünün hansı simvollardan çəkildiyi. |

Onun hissələri `arrow` və `thumb`-dır ki, üslub cədvəli onları yoldan ayrı rəngləyə bilsin.

## Hadisələr və siçan

| Hadisə | Nə daşıyır | Nə vaxt |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: istifadəçinin getmək istədiyi yer | Klik, sürgünün sürüklənməsi, təkər |

- Ox üzərində basmaq `step` qədər, yol üzərində isə `page` qədər addımlayır; hər ikisi basılan hissənin üzərində
  saxlandıqca təkrarlanır.
- Sürgü üzərində basmaq onu sürükləyir: zolaq buraxılana qədər siçanı özünə götürür.
- Təkər hər çentikdə üç addım hərəkət etdirir.

## Həmçinin baxın

- [`ScrollBar` kitabxana arayışında](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Hadisələr, əmrlər və düymələr](../05-events-commands-keys.md)
