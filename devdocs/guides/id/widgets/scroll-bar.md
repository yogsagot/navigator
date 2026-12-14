<!-- source: ced21dbcbf18 -->
# ScrollBar

Bilah dengan panah di setiap ujungnya dan thumb (penggeser) yang menunjukkan letak sebuah tampilan di dalam sesuatu
yang lebih panjang daripada dirinya: `TScrollBar` dari Turbo Vision. Ini adalah sarana untuk mouse dan tidak pernah
mengambil papan ketik; tampilan di sampingnya yang memegang tombol-tombol. Sebuah [ListViewer](list-viewer.md) sudah
memilikinya; halaman ini untuk tampilan buatan Anda sendiri.

![Bilah gulir vertikal dan horizontal dalam sebuah kotak dialog](../../en/widgets/shots/scroll-bar.svg)

## Dalam markup

**Bilah gulir memancarkan peristiwa alih-alih menggerakkan dirinya sendiri.** Klik, seretan atau roda mouse
memunculkan `ScrollEvent` yang membawa nilai yang diminta; pemiliknya yang memutuskan, dan menggerakkan bilah (serta
tampilannya) dengan menetapkan `value`:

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

`value` yang diikat (`value: parent.top`) adalah bentuk yang biasa: handler menggerakkan apa yang diikatnya sebagai
gantinya.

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

`await bar.scroll_to(value)` meminta hal yang sama dari kode: ia memancarkan peristiwa, dan tidak menggerakkan apa pun.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` atau `horizontal`. |
| `value` | `0` | Tempat tampilan dimulai, dari 0 sampai `maximum`. |
| `maximum` | `0` | `value` terbesar. Nol: tidak ada yang digulir, jalur penuh dan tanpa penggeser. |
| `page` | `1` | Seberapa jauh klik pada jalur menggeser, dan seberapa panjang penggeser digambar. |
| `step` | `1` | Seberapa jauh klik pada panah menggeser. |

| Properti gaya | Bawaan | Artinya |
|---|---|---|
| `chars` | milik terminal | Karakter yang dipakai untuk menggambar panah, jalur dan penggeser. |

Bagian-bagiannya adalah `arrow` dan `thumb`, agar stylesheet dapat mewarnainya terpisah dari jalur.

## Peristiwa dan mouse

| Peristiwa | Membawa | Kapan |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: ke mana pengguna meminta untuk pergi | Klik, seretan penggeser, roda mouse |

- Menekan panah menggeser sebesar `step`, menekan jalur sebesar `page`, dan keduanya berulang selama ditahan di atas
  bagian yang ditekan.
- Menekan penggeser menyeretnya: bilah mengambil mouse sampai tombol dilepas.
- Roda mouse menggeser tiga langkah per takik.

## Lihat juga

- [`ScrollBar` di referensi pustaka](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Peristiwa, perintah dan tombol](../05-events-commands-keys.md)
