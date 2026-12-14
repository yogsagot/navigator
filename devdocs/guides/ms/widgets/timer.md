<!-- source: 2693d2f09389 -->
# Timer

Widget yang tidak kelihatan yang menimbulkan `TimerEvent` setiap `interval` milisaat, untuk dikendalikan sebagai `on_timer` oleh apa sahaja yang memuatkannya. Ia tidak melukis apa-apa dan tidak mengambil ruang: letakkannya dalam pepohon dan ia berdetik selagi ia dipasang (mounted).

![Kotak dialog yang menyatakan ia akan ditutup dalam 10 saat, teksnya dikemas kini oleh pemasa](../../en/widgets/shots/timer.svg)

## Dalam penanda

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

Pemasa mengubah sesuatu sifat, dan teks yang diikat kepadanya mengikut. Baris `on_timer:` dalam penanda ialah pernyataan yang dijalankan pada setiap detik; untuk menamakan kaedah sebagai gantinya, berikan pemasa itu sebuah `id` dan tulis `on_<id>_timer` dalam separuh tulisan tangan.

## Dalam Python

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

`TimerEvent` bergerak ke luar daripada pemasa seperti mana-mana peristiwa yang dipancarkan, jadi widget terdekat yang mempunyai `on_timer` menerimanya; pulangkan `True` untuk menyatakan ia sudah dikendalikan. Detik dihantar melalui baris gilir peristiwa, jadi pengendali dijalankan dalam kelompok seperti pengendali kekunci, dan apa yang diubahnya dilukis dalam bingkai seterusnya.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `interval` | `1000` | Milisaat antara peristiwa. `0` atau kurang menghentikannya; perubahan memulakan kiraan semula. |

| Peristiwa | Pengendali | Membawa |
|---|---|---|
| `TimerEvent` | `on_timer` | Tiada apa-apa. |

Ia mengira hanya selagi dipasang: dari saat ia menyertai pepohon yang hidup, atau dari saat aplikasi bermula bagi pepohon yang dipasang lebih awal, sehingga ia dikeluarkan. Meletakkannya semula memulakan kiraan baharu. Jamnya ialah `call_every` aplikasi; gunakannya secara terus untuk ulangan yang tidak memerlukan widget.

## Lihat juga

- [`Timer` dalam rujukan pustaka](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), yang berputar mengikut jam yang sama
- [Peristiwa, arahan dan kekunci](../05-events-commands-keys.md) untuk cara peristiwa yang dipancarkan bergerak
