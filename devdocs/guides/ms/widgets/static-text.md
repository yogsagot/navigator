<!-- source: ca0c83f4b971 -->
# StaticText

Satu blok teks yang dibalut dan tidak pernah mengambil papan kekunci: `TStaticText` Turbo Vision. Kata-kata kotak dialog itu sendiri dimasukkan ke dalamnya. Kapsyen yang menjadi milik sesuatu kawalan dan memfokuskannya pula ialah [Label](label.md).

![Teks statik dalam kotak dialog: satu perenggan yang dibalut dan satu baris di tengah](../../en/widgets/shots/static-text.svg)

## Dalam penanda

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

`StaticText` setinggi satu baris melainkan ia menyatakan sebaliknya: berikan `height` untuk teks yang dibalut.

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

Ubah apa yang dikatakannya dengan memberikan nilai kepada `text`; ia dilukis semula.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `text` | `""` | Teksnya. Ia boleh membawa baris baharu dan satu larian `~A~`, dilukis dalam warna pintasan. |
| `align` | `"left"` | `left`, `center` atau `right`, bagi setiap baris secara berasingan. |
| `wrap` | `False` | Memecahkan baris yang lebih panjang daripada widget ke baris seterusnya; jika dimatikan, baris itu dipotong. |
| `links` | `False` | Menulis alamat `http://` atau `https://` dalam teks sebagai pautan hiper yang boleh dibuka oleh terminal. |

## Lihat juga

- [`StaticText` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
