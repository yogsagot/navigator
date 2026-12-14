<!-- source: a743ccc0260b -->
# Modal

Kapanana dek bütün girdiyi tutan sabit, ortalanmış, çerçeveli bir kutu: her [Dialog](dialog.md)'un sahip olduğu çerçeve, başlık ve kapatma simgesi; düğmeler ve yanıt olmadan. Bir şey gösteren ve kodla kaldırılan bir kutu için kullanın, örneğin bir "lütfen bekleyin"; soru soran her şey için bir `Dialog` kullanın.

![Bir dizini okuduğunu söyleyen kipli bir kutu](../../en/widgets/shots/modal.svg)

## İşaretleme dilinde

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

Boyut `modal_width` ve `modal_height`'a bağlıdır ve kutu ortalanır: bunları atayın, hiçbir zaman `width` ve `height`'ı değil; yoksa kutu gösterildiğinde bütün ekrana gerilir.

## Python'da

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Kipli (modal) bir kutunun `execute()`'u yoktur: onu uygulamanın `overlay()`'iyle gösterin ve `close()` ile kaldırın. Kutu açıkken dışındaki tuşlar ve tıklamalar hiçbir yere ulaşmaz ve kutu kapanınca odak eski yerine döner.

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

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `title` | `""` | Üst kenarda ortalanır, iki yanında birer boşlukla. |
| `modal_width`, `modal_height` | `50`, `10` | İstediği boyut; ortalanır. |
| `closable` | `True` | `[■]` köşesinin çizilip çizilmediği ve ona bir tıklamanın kutuyu kapatıp kapatmadığı. |
| `first_focus` | `None` | Klavyenin önce gittiği denetim öğesi, ya da sekme sırasındaki ilk öğe. |
| `help_topic` | `""` | Klavye buradayken F1'in gösterdiği. |

Stil özellikleri: `border` (varsayılan olarak `double`) ve `::title` ile `::icon` parçaları. Kipli bir kutu gölge düşürür.

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| Alt+harf | Başlığı o harfi `~` ile işaretleyen denetim öğesini etkinleştirir |

Tab ve Esc bir [Dialog](dialog.md)'a aittir; yalın bir kipli kutu bunları denetim öğelerine bırakır.

## Ayrıca bakınız

- [`Modal`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
