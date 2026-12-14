<!-- source: 1cf80c3f3072 -->
# Dialog

Bir düğme satırı ve bir yanıtı olan, çerçeveli, ortalanmış, kipli (modal) bir kutu: Turbo Vision'ın `TDialog`'u. Bu
vitrindeki diğer denetim öğelerinin her biri genellikle bunun içinde yaşar. İletişim kutusu, düğmeleri olan bir
[Modal](modal.md)'dır.

![Bir dosyanın silinip silinmeyeceğini Yes ve No ile soran bir iletişim kutusu](../../en/widgets/shots/dialog.svg)

## İşaretleme dilinde

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## Python'da

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## Çalıştırmak ve yanıtı okumak

`execute(app)` iletişim kutusunu gösterir ve kapandığında yanıt verir. Bir işleyici onu asla beklemez (await): onu
bekleyen bir görev başlatır, yoksa kare döngüsü kilitlenir.

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

Ne yanıt verdiği düğme satırına bağlıdır; OK, `accept()` ne döndürürse onu yanıt verir:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `title` | `""` | Üst kenardaki başlık. |
| `buttons` | `"ok-cancel"` | Satır: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` ya da `none`. |
| `prompt` | `""` | Düğmelerin üstünde bir satır metin. |
| `modal_width`, `modal_height` | `50`, `10` | İstediği boyut; ortalanır. |
| `first_focus` | `None` | Klavyenin ilk gittiği denetim öğesi. |
| `help_topic` | `""` | Klavye buradayken F1'in gösterdiği. |
| `closable` | `True` | `[■]` köşesinin çizilip çizilmediği ve onu kapatıp kapatmadığı. |
| `close_on_outside_click` | `False` | Dışarıya bir tıklamanın, Esc gibi, onu iptal edip etmediği. |
| `buttons_row` | kendi düğmeleri | İletişim kutusunun kendi düğmeleri, sekme sırasında en sonda; kendi düğmelerinizi `buttons: "none"` ile listeleyin. |

| Yanıt | Satır |
|---|---|
| `accept()` / `None` | OK / Cancel ya da Esc |
| `True` / `False` / `None` | Yes / No / Cancel ya da Esc |

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| Tab, Shift+Tab | Sonraki ya da önceki denetim öğesi; iletişim kutusunun düğmeleri en son gelir |
| Alt+harf | Başlığı o harfi `~` ile işaretleyen denetim öğesi |
| Enter | Varsayılan düğme (OK, Yes) |
| Esc | İptal: iletişim kutusu `None` yanıtını verir |

## Ayrıca bakınız

- [`Dialog`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
