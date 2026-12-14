<!-- source: 2693d2f09389 -->
# Timer

Her `interval` milisaniyede bir `TimerEvent` üreten görünmez bir widget; içinde bulunduğu öğe bunu `on_timer` olarak işler. Hiçbir şey çizmez ve yer kaplamaz: onu bir ağaca koyun, ağaca takılı (mounted) olduğu sürece tetiklenir.

![10 saniye içinde kapanacağını söyleyen bir iletişim kutusu; metni bir zamanlayıcı güncel tutuyor](../../en/widgets/shots/timer.svg)

## İşaretleme dilinde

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

Zamanlayıcı bir özelliği değiştirir ve ona bağlı metin onu izler. İşaretlemedeki bir `on_timer:` satırı her tetiklenişte çalışan bir deyimdir; bunun yerine bir metodu adlandırmak için zamanlayıcıya bir `id` verin ve elle yazılmış yarıya `on_<id>_timer` yazın.

## Python'da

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

Bir `TimerEvent`, yayılan her olay gibi zamanlayıcıdan dışarıya doğru gider; bu yüzden onu `on_timer`'ı olan en yakın widget alır. İşlendiğini söylemek için `True` döndürün. Her tetikleniş olay kuyruğu üzerinden teslim edilir; bu yüzden işleyici, bir tuşunki gibi bir olay grubunda çalışır ve değiştirdiği şey bir sonraki karede çizilir.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `interval` | `1000` | Olaylar arasındaki milisaniye. `0` ya da daha azı onu durdurur; bir değişiklik sayımı yeniden başlatır. |

| Olay | İşleyici | Taşıdığı |
|---|---|---|
| `TimerEvent` | `on_timer` | Hiçbir şey. |

Yalnızca ağaca takılıyken sayar: canlı bir ağaca katıldığı andan, ya da daha önce takılmış bir ağaç için uygulamanın başladığı andan, kaldırılana dek. Onu geri koymak yeni bir sayım başlatır. Saati, uygulamanın `call_every`'sidir; widget gerektirmeyen bir yineleme için onu doğrudan kullanın.

## Ayrıca bakınız

- [`Timer`, kütüphane başvurusunda](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), aynı saatle döner
- Yayılan bir olayın nasıl ilerlediği için [Olaylar, komutlar ve tuşlar](../05-events-commands-keys.md)
