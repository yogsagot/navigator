<!-- source: 4c2eabd8dc21 -->
# Toast

Sepatah kata yang lewat: kotak kecil berbingkai yang mengabarkan bahwa sesuatu telah terjadi, misalnya penyalinan di
latar belakang selesai, lalu hilang sendiri setelah beberapa detik atau saat diklik. Ia tidak pernah mengambil papan
ketik dan tidak menunggu jawaban; untuk itu, gunakan [Dialog](dialog.md).

![Toast berjudul Copy yang mengatakan 12 files copied, di kanan bawah layar](../../en/widgets/shots/toast.svg)

## Dalam markup

Toast (notifikasi singkat) dibuat ketika sesuatu terjadi, sehingga ia dimunculkan dari sebuah handler alih-alih
dideklarasikan. Namun sebuah jendela tetap dapat memberinya tempat sendiri:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` membuat toast yang dideklarasikan tetap ada selamanya. Toast yang hilang sendiri akan dilepas dari
pohon, dan markup tidak lagi punya apa pun untuk ditampilkan lain kali.

## Dalam Python

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

Tambahkan ke widget yang ditimpanya, biasanya root: `app.root.add(toast)`. Tinggi dan lebarnya diikat, bukan diberi
nilai, karena jika tidak, tata letak root membuatnya sebesar layar; ikat juga `x` dan `y` agar tetap di sudut ketika
ukuran berubah. Ia menghitung `seconds`-nya sejak dipasang (mount), dan melepas dirinya sendiri ketika waktunya habis
atau ketika diklik; berikan sebuah callable pada `gone` untuk mendapat kabarnya, misalnya untuk merapatkan tumpukan
toast:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` menyingkirkan satu toast seketika.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `text` | `""` | Isinya, dalam satu baris. |
| `title` | `""` | Di tepi atas, seperti judul jendela. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Berapa lama ia tetap tampil; `0.0` atau kurang berarti sampai diklik. Sebuah float: `seconds=0` ditolak. |
| `natural_width` | terhitung | Lebar yang diinginkannya: teks dengan spasi dan bingkai di kedua sisinya, atau ruang untuk judulnya. |
| `gone` | `None` | Dipanggil dengan toast itu setelah ia hilang. |

Tingginya 3 baris. Klik kiri padanya menyingkirkannya. Warnanya adalah warna aturan `Toast` di stylesheet, yaitu
warna tooltip pada tema-tema Navigator.

## Lihat juga

- [`Toast` di referensi pustaka](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), kotak lain yang muncul dan hilang sendiri
- [Dialog](dialog.md) untuk pesan yang menunggu jawaban
