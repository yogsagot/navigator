<!-- source: a743ccc0260b -->
# Modal

Kotak tetap berbingkai di tengah skrin yang memegang semua input sehingga ia ditutup: bingkai, tajuk dan ikon tutup yang ada pada setiap [Dialog](dialog.md), tanpa butang dan jawapan. Gunakannya untuk kotak yang menunjukkan sesuatu dan diturunkan oleh kod, seperti "sila tunggu"; gunakan `Dialog` untuk apa sahaja yang bertanya.

![Kotak modal yang menyatakan ia sedang membaca direktori](../../en/widgets/shots/modal.svg)

## Dalam penanda

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

Saiznya diikat kepada `modal_width` dan `modal_height`, dan kotak itu berada di tengah: tetapkan kedua-duanya, jangan sekali-kali `width` dan `height`, atau kotak itu diregangkan ke seluruh skrin apabila ditunjukkan.

## Dalam Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Modal tidak mempunyai `execute()`: naikkannya dengan `overlay()` aplikasi dan turunkannya dengan `close()`. Kekunci dan klik di luarnya tidak sampai ke mana-mana selagi ia dinaikkan, dan fokus kembali ke tempat asalnya apabila ia ditutup.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `title` | `""` | Di tengah tepi atas, dengan satu ruang di setiap sisi. |
| `modal_width`, `modal_height` | `50`, `10` | Saiz yang dimintanya; ia berada di tengah. |
| `closable` | `True` | Sama ada penjuru `[■]` dilukis dan klik padanya menutup kotak itu. |
| `first_focus` | `None` | Kawalan yang mula-mula menerima papan kekunci, atau yang pertama dalam tertib tab. |
| `help_topic` | `""` | Apa yang ditunjukkan oleh F1 selagi papan kekunci berada di sini. |

Sifat gaya: `border` (`double` secara lalai) dan bahagian `::title` serta `::icon`. Modal melemparkan bayang.

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| Alt+huruf | Mengaktifkan kawalan yang kapsyennya menandakan huruf itu dengan `~` |

Tab dan Esc milik [Dialog](dialog.md); modal kosong menyerahkannya kepada kawalan-kawalannya.

## Lihat juga

- [`Modal` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
