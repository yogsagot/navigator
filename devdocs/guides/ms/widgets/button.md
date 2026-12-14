<!-- source: c05477d6bb32 -->
# Button

Kotak yang boleh ditekan dengan kapsyen di tengah dan bayang separuh blok: `TButton` Turbo Vision sebagaimana DOS Navigator melukisnya. `►` dan `◄` menandakan butang yang akan ditekan oleh Enter. Apabila ditekan, ia meminta `command` miliknya, atau memancarkan klik.

![Kotak dialog dengan butang Browse di sebelah medan, di atas OK dan Cancel](../../en/widgets/shots/button.svg)

## Dalam penanda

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

Butang setinggi dua baris (mukanya dan bayangnya) dan satu lajur lebih lebar daripada mukanya. `on_click:` ialah pengendali satu baris; tanpa baris itu, klik pada anak yang mempunyai `id` sampai ke separuh Python sebagai `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Dalam Python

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

Butang yang menjalankan arahan dan bukannya memancarkan klik menerimanya sebagai `command=`: kelas atau tika arahan, yang diminta sebagaimana kekunci atau item menu memintanya.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `text` | `""` | Kapsyen, dengan satu larian `~A~` yang menandakan huruf yang menekannya. |
| `default` | `False` | Sama ada Enter menekan butang ini dari mana-mana sahaja dalam kotak dialog. Satu bagi setiap kotak dialog. |
| `command` | `None` | Kelas atau tika arahan yang diminta apabila ditekan; `None` memancarkan klik sebagai gantinya. |
| `flat` | `False` | Dilukis tanpa bayang, mukanya memenuhi segi empat: butang kecil sebaris di sebelah sesuatu baris. |
| `down` | `False` | Sama ada ia dilukis dalam keadaan ditekan: ditahan di bawah tetikus atau di bawah Space. |

## Peristiwa dan kekunci

| Peristiwa | Bila |
|---|---|
| `ClickEvent` (`on_click`) | Ditekan oleh Enter, Space, Alt+hurufnya atau klik, dan ia tidak mempunyai `command` |

| Kekunci | Fungsinya |
|---|---|
| Enter, Space | Menekannya; Space mengklik apabila dilepaskan |
| Alt+huruf | Mengambil papan kekunci dan menekan, dari mana-mana sahaja dalam kotak dialog |
| Left, Up, Right, Down | Papan kekunci ke butang jiran dalam baris itu |

Klik berlaku apabila butang tetikus dilepaskan di atasnya. Petua alatnya menamakan kekunci yang menekannya.

## Lihat juga

- [`Button` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md), [Peristiwa, arahan dan kekunci](../05-events-commands-keys.md)
