<!-- source: ced21dbcbf18 -->
# ScrollBar

Bar dengan anak panah di setiap hujung dan ibu jari (thumb) yang menunjukkan kedudukan sebuah paparan dalam sesuatu
yang lebih panjang daripada dirinya: `TScrollBar` Turbo Vision. Ia ialah kemudahan tetikus dan tidak pernah menerima
papan kekunci; paparan di sebelahnya memegang kekunci. [ListViewer](list-viewer.md) sudah mempunyai satu; halaman ini
untuk paparan anda sendiri.

![Bar skrol menegak dan mendatar dalam kotak dialog](../../en/widgets/shots/scroll-bar.svg)

## Dalam penanda

**Bar skrol memancarkan peristiwa dan bukannya menggerakkan dirinya sendiri.** Klik, seretan atau roda tetikus
menimbulkan `ScrollEvent` yang membawa nilai yang diminta; pemiliknya yang memutuskan, dan menggerakkan bar itu (serta
paparannya) dengan menetapkan `value`:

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

`value` yang diikat (`value: parent.top`) ialah bentuk yang biasa: pengendali menggerakkan apa yang diikat kepadanya
sebagai gantinya.

## Dalam Python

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

`await bar.scroll_to(value)` meminta perkara yang sama dari kod: ia memancarkan peristiwa, dan tidak menggerakkan
apa-apa.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` atau `horizontal`. |
| `value` | `0` | Tempat paparan bermula, dari 0 hingga `maximum`. |
| `maximum` | `0` | `value` terbesar. Sifar: tiada apa untuk diskrol, trek penuh dan tiada ibu jari. |
| `page` | `1` | Sejauh mana klik pada trek bergerak, dan sepanjang mana ibu jari dilukis. |
| `step` | `1` | Sejauh mana klik pada anak panah bergerak. |

| Sifat gaya | Lalai | Maksudnya |
|---|---|---|
| `chars` | milik terminal | Aksara yang digunakan untuk melukis anak panah, trek dan ibu jari. |

Bahagian-bahagiannya ialah `arrow` dan `thumb`, supaya helaian gaya boleh mewarnakannya berbeza daripada trek.

## Peristiwa dan tetikus

| Peristiwa | Membawa | Bila |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: tempat yang diminta oleh pengguna | Klik, seretan ibu jari, roda tetikus |

- Tekanan pada anak panah melangkah sebanyak `step`, pada trek sebanyak `page`, dan kedua-duanya berulang selagi
  ditahan di atas bahagian yang ditekan.
- Tekanan pada ibu jari menyeretnya: bar itu memegang tetikus sehingga dilepaskan.
- Roda tetikus bergerak tiga langkah setiap takuk.

## Lihat juga

- [`ScrollBar` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Peristiwa, arahan dan kekunci](../05-events-commands-keys.md)
