<!-- source: a743ccc0260b -->
# Modal

Kotak tetap, di tengah, berbingkai, yang menahan semua masukan sampai ditutup: bingkai, judul dan ikon tutup yang
dimiliki setiap [Dialog](dialog.md), tanpa tombol dan jawaban. Pakailah untuk kotak yang menampilkan sesuatu dan
diturunkan oleh kode, seperti "harap tunggu"; pakailah `Dialog` untuk apa pun yang bertanya.

![Kotak modal yang mengatakan sedang membaca sebuah direktori](../../en/widgets/shots/modal.svg)

## Dalam markup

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

Ukurannya diikat ke `modal_width` dan `modal_height`, dan kotaknya diletakkan di tengah: setel keduanya, jangan
pernah `width` dan `height`, atau kotak itu direntangkan ke seluruh layar saat ditampilkan.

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

Sebuah modal tidak memiliki `execute()`: tampilkan dengan `overlay()` milik aplikasi dan turunkan dengan `close()`.
Tombol dan klik di luarnya tidak mencapai apa pun selama ia tampil, dan fokus kembali ke tempatnya semula saat ia
ditutup.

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

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `title` | `""` | Di tengah tepi atas, dengan satu spasi di kedua sisinya. |
| `modal_width`, `modal_height` | `50`, `10` | Ukuran yang dimintanya; ia diletakkan di tengah. |
| `closable` | `True` | Apakah sudut `[■]` digambar dan klik padanya menutup kotak. |
| `first_focus` | `None` | Kontrol yang pertama kali menerima papan ketik, atau yang pertama dalam urutan tab. |
| `help_topic` | `""` | Apa yang ditampilkan F1 selama papan ketik berada di sini. |

Properti gaya: `border` (`double` secara bawaan) dan bagian `::title` serta `::icon`. Sebuah modal memiliki bayangan.

## Tombol

| Tombol | Fungsinya |
|---|---|
| Alt+huruf | Mengaktifkan kontrol yang keterangannya menandai huruf itu dengan `~` |

Tab dan Esc adalah milik [Dialog](dialog.md); modal polos menyerahkannya kepada kontrol-kontrolnya.

## Lihat juga

- [`Modal` di referensi pustaka](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
