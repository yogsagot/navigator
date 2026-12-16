<!-- source: ea6e78e6edaf -->
# DropDown

Товч харилцах цонхны мөрөн дээгүүр унжуулдаг хайрцаг: хүрээтэй, сүүдэр тусгадаг, харилцах цонхны дээр модал байдлаар
давхарладаг бөгөөд Esc, сонголт эсвэл гадна талд нь дарахад дахин хаагдана. Энэ нь таны байрлуулдаг виджет биш, харин
сангийн гурван унждаг жагсаалтын хуваалцдаг үндэс юм -- [HistoryList](history-list.md) (жагсаалт),
[DateButton](date-button.md)-ийн `Calendar` (сар) ба [TimeButton](time-button.md)-ийн `TimePicker` (цагийн нүүр) --
мөн таны өөрийн унждаг жагсаалтын үндэс болно.

![Хэрэглэгчдийн жагсаалтаа харилцах цонхон дээр унжуулсан сонголтын талбар](../../en/widgets/shots/drop-down.svg)

## Тэмдэглэгээнд

Унждаг жагсаалтыг хэзээ ч зарладаггүй: түүнийг унжуулдаг товчийг зарладаг. Энд [ChoiceField](choice-field.md)-ийн
`▐↓▌` нь өөрийн `choices`-ийн `HistoryList`-ийг унжуулна:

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

## Python-д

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

`dialog.owner.entry.drop()` нь мөрөн дээр товч дарах эсвэл хулганаар дарахтай адилаар үүнийг кодоос унжуулна.

## Өөрийн унждаг жагсаалт

`DropDown`-ийг өөрийн харагдацын дараа миксин болгон нэмж, `pin_rect`-ээр дэлгэцийн координатад байрлуулаад
програмын `overlay`-д өгнө үү. `close()` нь үүнийг хаана:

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

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `close_on_outside_click` | `True` | Гадна талд дарахад Esc-тэй адил хаагдах эсэх. |
| `shadow` | `True` | Цонхны сүүдэр тусгана (классын атрибут). |

Энэ нь эхнээсээ модал: хаагдах хүртлээ гарыг барина.

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| Esc | Юу ч сонгохгүйгээр хаах |
| Enter, давхар дарах | Сонгох (харагдацын өөрийн `choose()`) |

Харагдацын өөрийн товчнууд түрүүлж ажиллана: `HistoryList` сумаар шилжиж, бичих тусам хайна.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `DropDown`](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
