<!-- source: bb334b16b18d -->
# Control

Bir iletişim kutusunun klavyeyi verebileceği her şeyin temeli: Turbo Vision'ın odak alabilen görünümü. Bir `Control`,
devre dışı olmadıkça odak alan, `~X~` harfine yanıt veren ve bildirilen özelliklerini kurucu anahtar sözcükleri olarak
alan bir [Widget](widget.md)'tır. Kütüphanede olmayan bir denetim öğesi için ondan alt sınıf türetin.

![Control üzerine kurulmuş bir miktar ayarlayıcısı ve bir OK düğmesi bulunan bir iletişim kutusu](../../en/widgets/shots/control.svg)

## İşaretleme dilinde

Bir denetim öğesinin işaretleme yarısı neyi tuttuğunu bildirir; nasıl çizildiği ve tuşların ne yaptığı elle yazılmış
yarıya aittir (`stepper.nml`'nin yanındaki `stepper.py`):

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

Bir iletişim kutusuna yerleştirildiğinde her denetim öğesi gibidir: `text: "~Q~uantity"`, `value: 3` ile `Stepper:`;
iletişim kutusunun Tab sırası, harfi ve `disabled` hemen çalışır.

## Python'da

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`Stepper(value=3)`'ün çalışmasını sağlayan `take_declared`'dir: sınıfın bildirdiği her reaktif değer bir anahtar
sözcüktür. Klavyeyi iletişim kutusunun ilk denetim öğesi alır, bu yüzden resim ayarlayıcıyı odaklanmış gösterir.

Bir stil sayfası onu sınıf adıyla, parçalarıyla ve durumlarıyla biçimlendirir (temanın kendi değişkenleri onu iletişim
kutusunun görünümünde tutar):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Widget'a kattıkları

| Ad | Nedir |
|---|---|
| `accepts_focus` | Sınıf özniteliği: etkin olsaydı klavyeyi alıp almayacağı. Bir [Label](label.md) için `False`. |
| `disabled` | Onu Tab sırasından çıkarır ve griler; o ya da bir üst öğesi devre dışıyken `inert` doğrudur. |
| `can_focus` | `accepts_focus and not inert`'e bağlıdır: okuyun, atamayın. |
| `key` | Neyi düzenlediği, adıyla; denetim öğelerini buna göre dolduran ve toplayan bir sayfa için. |
| `shortcut` | Hesaplanan değer: `text`'in `~letter~`'ı, küçük harfle, ya da `""`. |
| `shortcut_match(letter)` | Harfin şu anda ona ulaşıp ulaşmadığı. |
| `activate(letter)` | Harfin yaptığı: alt sınıf daha fazlasını söylemedikçe odaklamak (bir düğme basılır). |
| `on_mouse_click` | Sol basışta odaklanır ve hiçbir şeyi üstlenmez: geçersiz kılan bir metotta önce onu çağırın. |

`parse_shortcut("~O~K")` `("OK", 0, "o")` verir; `shortcut_runs` ve `draw_caption` bir başlığı, harfi vurgulanmış
olarak tek çağrıda çizer.

## Ayrıca bakınız

- [`Control`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), onay kutularının ve seçenek düğmelerinin arkasındaki denetim öğesi
- [Widget](widget.md) ve [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
