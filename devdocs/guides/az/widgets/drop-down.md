<!-- source: ea6e78e6edaf -->
# DropDown

Düymənin dialoqun sətrinin üzərinə açdığı qutu: çərçivəli, kölgə salan, dialoqun üzərinə modal kimi qoyulan və Esc,
seçim və ya ondan kənara klik ilə yenidən bağlanan. Bu, yerləşdirdiyiniz vidcet deyil, kitabxananın üç açılan
siyahısının ortaq bazasıdır -- [HistoryList](history-list.md) (siyahı), [DateButton](date-button.md)-un `Calendar`-ı
(ay) və [TimeButton](time-button.md)-un `TimePicker`-i (saat siferblatı) -- və sizin öz açılan siyahınızın da
bazasıdır.

![Dialoqun üzərində istifadəçilər siyahısı açılmış seçim sahəsi](../../en/widgets/shots/drop-down.svg)

## Nişanlamada

Açılan siyahı heç vaxt elan olunmur: onu açan düymə elan olunur. Burada [ChoiceField](choice-field.md)-in `▐↓▌`-u
öz `choices`-inin `HistoryList`-ini açır:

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

## Python-da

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

`dialog.owner.entry.drop()` onu koddan açır, sətirdə düymə və ya klik etdiyi kimi.

## Öz açılan siyahınız

`DropDown`-u olduğu görünüşdən sonra qarışdırın (mixin), onu ekran koordinatlarında `pin_rect` ilə yerləşdirin və
tətbiqin `overlay`-inə verin. `close()` onu bağlayır:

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

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `close_on_outside_click` | `True` | Kənara klikin onu Esc kimi bağlayıb-bağlamadığı. |
| `shadow` | `True` | Pəncərə kölgəsi salır (sinif atributu). |

O, əvvəldən modaldır: klaviatura bağlanana qədər onda qalır.

## Düymələr

| Düymə | Nə edir |
|---|---|
| Esc | Heç nə seçmədən bağlamaq |
| Enter, cüt klik | Seçmək (görünüşün öz `choose()`-u) |

Əvvəlcə görünüşün öz düymələri işləyir: `HistoryList` oxlarla hərəkət edir və yazdıqca axtarır.

## Həmçinin baxın

- [`DropDown` kitabxana arayışında](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
