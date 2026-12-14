<!-- source: ca0c83f4b971 -->
# StaticText

Blok teks yang dibungkus dan tidak pernah mengambil papan ketik: `TStaticText` dari Turbo Vision. Kata-kata kotak
dialog sendiri ditaruh di dalamnya. Keterangan yang menjadi milik sebuah kontrol dan memfokuskannya adalah
[Label](label.md).

![Teks statis dalam kotak dialog: paragraf yang dibungkus dan sebaris teks di tengah](../../en/widgets/shots/static-text.svg)

## Dalam markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` setinggi satu baris kecuali dinyatakan lain: berikan `height` untuk teks yang dibungkus.

## Dalam Python

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

Ubah isinya dengan memberi nilai pada `text`; ia digambar ulang.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `text` | `""` | Teksnya. Boleh berisi baris baru dan satu bagian `~A~`, yang digambar dengan warna pintasan. |
| `align` | `"left"` | `left`, `center` atau `right`, untuk setiap baris secara terpisah. |
| `wrap` | `False` | Memindahkan bagian baris yang lebih panjang daripada widget ke baris berikutnya; bila mati, baris dipotong. |
| `links` | `False` | Menulis alamat `http://` atau `https://` dalam teks sebagai hyperlink yang dapat dibuka oleh terminal. |

## Lihat juga

- [`StaticText` di referensi pustaka](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
