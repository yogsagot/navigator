<!-- source: ced21dbcbf18 -->
# ScrollBar

Har bir uchida strelka bor satr va koʻrinish oʻzidan uzunroq narsaning qayerida turganini koʻrsatadigan surgich: Turbo
Vision ning `TScrollBar` i. Bu sichqoncha uchun element va u hech qachon klaviaturani olmaydi; tugmalar uning
yonidagi koʻrinishda boʻladi. [ListViewer](list-viewer.md) da u allaqachon bor; bu sahifa oʻzingizning
koʻrinishingiz uchun.

![Muloqot oynasidagi vertikal va gorizontal aylantirish satrlari](../../en/widgets/shots/scroll-bar.svg)

## Belgilashda

**Aylantirish satri oʻzini surish oʻrniga hodisa chiqaradi.** Bosish, sudrash yoki gʻildirak soʻralgan qiymatni olib
keladigan `ScrollEvent` ni yuzaga chiqaradi; egasi qaror qiladi va `value` ni belgilab, satrni (va uning
koʻrinishini) suradi:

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

Bogʻlangan `value` (`value: parent.top`) -- odatiy shakl: ishlovchi buning oʻrniga u bogʻlangan narsani suradi.

## Python da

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

`await bar.scroll_to(value)` kod ichidan xuddi shuni soʻraydi: u hodisa chiqaradi va hech narsani surmaydi.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` yoki `horizontal`. |
| `value` | `0` | Koʻrinish qayerdan boshlanishi, 0 dan `maximum` gacha. |
| `maximum` | `0` | Eng katta `value`. Nol: aylantiradigan narsa yoʻq, toʻliq yoʻlak va surgich yoʻq. |
| `page` | `1` | Yoʻlakni bosish qancha surishi va surgich qanchalik uzun chizilishi. |
| `step` | `1` | Strelkani bosish qancha surishi. |

| Uslub xususiyati | Standart | Nima u |
|---|---|---|
| `chars` | terminalniki | Strelkalar, yoʻlak va surgich qaysi belgilardan chiziladi. |

Uning qismlari -- `arrow` va `thumb`, uslublar jadvali ularni yoʻlakdan alohida boʻyashi uchun.

## Hodisalar va sichqoncha

| Hodisa | Nimani olib keladi | Qachon |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: foydalanuvchi qayerga borishni soʻragani | Bosish, surgichni sudrash, gʻildirak |

- Strelkani bosish `step` ga, yoʻlakni bosish `page` ga suradi va ikkalasi ham bosilgan qism ustida ushlab turilganda
  takrorlanadi.
- Surgichni bosish uni sudraydi: tugma qoʻyib yuborilguncha satr sichqonchani egallaydi.
- Gʻildirakning har bir pogʻonasi uch qadam suradi.

## Shuningdek qarang

- [`ScrollBar` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Hodisalar, buyruqlar va tugmalar](../05-events-commands-keys.md)
