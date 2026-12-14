<!-- source: ea6e78e6edaf -->
# DropDown

Bir düğmenin iletişim kutusundaki bir satırın üzerine açtığı kutu: çerçeveli, gölge düşüren, iletişim kutusunun
üzerine kipli (modal) olarak serilen ve Esc, bir seçim ya da dışına bir tıklamayla yeniden kaldırılan. Yerleştirdiğiniz
bir widget değildir; kütüphanenin üç açılır listesinin paylaştığı temeldir -- [HistoryList](history-list.md) (bir
liste), [DateButton](date-button.md)'ın `Calendar`'ı (bir ay) ve [TimeButton](time-button.md)'ın `TimePicker`'ı
(bir saat kadranı) -- ve sizin kendi açılır listenizin de temelidir.

![Kullanıcı listesi iletişim kutusunun üzerine açılmış bir seçim alanı](../../en/widgets/shots/drop-down.svg)

## İşaretleme dilinde

Bir açılır liste hiçbir zaman bildirilmez: onu açan düğme bildirilir. Burada bir [ChoiceField](choice-field.md)'ın
`▐↓▌`'ı, `choices`'ının bir `HistoryList`'ini açar:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## Python'da

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` onu koddan açar, tıpkı bir tuşun ya da satıra bir tıklamanın yaptığı gibi.

## Kendi açılır listeniz

`DropDown`'ı, olduğu görünümün ardından karıştırın (mixin), `pin_rect` ile ekran koordinatlarında yerleştirin ve
uygulamanın `overlay`'ine verin. `close()` onu kaldırır:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `close_on_outside_click` | `True` | Dışarıya bir tıklamanın onu Esc gibi kapatıp kapatmadığı. |
| `shadow` | `True` | Bir pencerenin gölgesini düşürür (bir sınıf özniteliği). |

Baştan kiplidir: klavye, kapanana kadar onda kalır.

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| Esc | Hiçbir şey seçmeden kapatır |
| Enter, çift tıklama | Seçer (görünümün kendi `choose()`'u) |

Önce görünümün kendi tuşları gelir: bir `HistoryList` oklarla hareket eder ve siz yazdıkça arar.

## Ayrıca bakınız

- [`DropDown`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
