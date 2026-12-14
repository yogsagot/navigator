<!-- source: c05477d6bb32 -->
# Button

Ortalanmış bir başlığı ve yarım bloktan bir gölgesi olan, basılabilen bir kutu: Turbo Vision'ın `TButton`'ı, DOS Navigator'ın çizdiği biçimiyle. `►` ve `◄`, Enter'ın basacağı düğmeyi gösterir. Basıldığında `command`'ını ister ya da bir tıklama yayar.

![Bir alanın yanında Browse düğmesi, altında OK ve Cancel bulunan bir iletişim kutusu](../../en/widgets/shots/button.svg)

## İşaretleme dilinde

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Bir düğme iki satır yüksekliğindedir (yüzü ve gölgesi) ve yüzünden bir sütun geniştir. `on_click:` tek satırlık bir işleyicidir; böyle bir satır yoksa, `id`'si olan bir alt öğeye yapılan tıklama Python yarısına `on_<id>_click` olarak ulaşır:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Python'da

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Tıklama yaymak yerine bir komut çalıştıran düğme, bunu `command=` olarak alır: bir komut sınıfı ya da örneği; bir tuşun ya da menü öğesinin isteyeceği gibi istenir.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `text` | `""` | Başlık; içinde ona basan harfi gösteren tek bir `~A~` dizisi bulunur. |
| `default` | `False` | Enter'ın bu düğmeye iletişim kutusunun her yerinden basıp basmadığı. İletişim kutusu başına bir tane. |
| `command` | `None` | Basıldığında istenecek komut sınıfı ya da örneği; `None` ise bunun yerine bir tıklama yayar. |
| `flat` | `False` | Gölgesiz çizilir, yüzü dikdörtgeni doldurur: bir satırın yanında tek satırlık küçük bir düğme. |
| `down` | `False` | Basılı çizilip çizilmediği: fare ya da Space altında tutulurken. |

## Olaylar ve tuşlar

| Olay | Ne zaman |
|---|---|
| `ClickEvent` (`on_click`) | Enter, Space, kendi Alt+harf'i ya da bir tıklamayla basıldığında ve `command`'ı yoksa |

| Tuş | Ne yapar |
|---|---|
| Enter, Space | Ona basar; Space bırakıldığında tıklar |
| Alt+harf | Klavyeyi alır ve basar; iletişim kutusunun her yerinden |
| Left, Up, Right, Down | Klavyeyi sıradaki komşu düğmeye taşır |

Tıklama, fare düğmesi onun üzerinde bırakıldığında gelir. Araç ipucu (tooltip), ona basan tuşları adlandırır.

## Ayrıca bakınız

- [`Button`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md), [Olaylar, komutlar ve tuşlar](../05-events-commands-keys.md)
