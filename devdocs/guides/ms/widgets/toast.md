<!-- source: 4c2eabd8dc21 -->
# Toast

Satu pesanan lalu: kotak kecil berbingkai yang mengatakan sesuatu telah berlaku, salinan di latar belakang telah selesai, dan hilang dengan sendirinya selepas beberapa saat atau apabila diklik. Ia tidak pernah mengambil papan kekunci dan tidak menunggu jawapan; untuk itu, gunakan [Dialog](dialog.md).

![Toast bertajuk Copy yang mengatakan 12 files copied, di bahagian bawah kanan skrin](../../en/widgets/shots/toast.svg)

## Dalam penanda

Toast dibuat apabila sesuatu berlaku, jadi ia dipaparkan dari pengendali dan bukannya diisytiharkan. Namun, tetingkap masih boleh memberinya tempat sendiri:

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

`seconds: 0.0` mengekalkan toast yang diisytiharkan untuk selama-lamanya. Toast yang hilang dengan sendirinya akan dikeluarkan dari pepohon, dan penanda tidak akan mempunyai apa-apa lagi untuk ditunjukkan pada kali seterusnya.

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

Tambahkannya kepada widget yang dipaparkan di atasnya, biasanya akar: `app.root.add(toast)`. Tinggi dan lebarnya diikat, bukan diberikan nilai, jika tidak susun atur akar menjadikannya sebesar skrin; ikat juga `x` dan `y` untuk mengekalkannya di satu sudut apabila saiz diubah. Ia mengira `seconds`nya dari saat ia dilekapkan, dan mengeluarkan dirinya apabila masa itu berlalu atau apabila ia diklik; berikan objek boleh panggil kepada `gone` untuk dimaklumkan tentangnya, bagi merapatkan timbunan toast:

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

`dismiss()` mengeluarkan satu toast serta-merta.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `text` | `""` | Apa yang dikatakannya, pada satu baris. |
| `title` | `""` | Pada tepi atas, seperti tajuk tetingkap. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Berapa lama ia kekal dipaparkan; `0.0` atau kurang untuk kekal sehingga diklik. Nombor apungan: `seconds=0` ditolak. |
| `natural_width` | terkira | Lebar yang diingininya: teks dengan satu ruang dan bingkai di setiap sisi, atau ruang untuk tajuk. |
| `gone` | `None` | Dipanggil dengan toast itu setelah ia hilang. |

Tingginya 3 baris. Klik kiri padanya menghilangkannya. Warnanya ialah warna peraturan `Toast` dalam helaian gaya, iaitu warna petua alat dalam tema Navigator.

## Lihat juga

- [`Toast` dalam rujukan pustaka](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), kotak lain yang datang dan pergi dengan sendirinya
- [Dialog](dialog.md) untuk mesej yang menunggu jawapan
